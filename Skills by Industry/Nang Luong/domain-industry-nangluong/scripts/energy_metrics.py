#!/usr/bin/env python3
"""Công cụ tính chỉ số phân tích dữ liệu ngành Năng lượng: điện, than, dầu khí, xăng dầu (skill domain-industry-nangluong).

Cách dùng:
  python3 scripts/energy_metrics.py list                 # liệt kê lệnh kèm ví dụ đầu vào
  python3 scripts/energy_metrics.py <lệnh> '<json>'      # chạy một lệnh, đầu vào JSON
  python3 scripts/energy_metrics.py <lệnh> @file.json    # đầu vào từ file

Kết quả in ra JSON. Đầu vào vô lý thì báo lỗi kèm lý do: đó là tín hiệu về dữ liệu,
hãy tìm nguyên nhân thay vì sửa số cho chạy được. Số trong ví dụ là số giả định.
"""
import json
import math
import sys

CMDS = {}


class InputError(ValueError):
    pass


def cmd(example):
    def deco(f):
        CMDS[f.__name__] = (f, example)
        return f
    return deco


def need(cond, msg):
    if not cond:
        raise InputError(msg)


def pct(a, b):
    return None if not b else round(a / b * 100, 2)


def r(x, d=2):
    if x is None:
        return None
    return round(x, d) if d else int(round(x))


# ---------------- A. Cung cầu ----------------
@cmd({"thuc_te": [100, 104, 112, 118, 115, 108], "du_bao": [101, 103, 106, 110, 109, 107]})
def sai_so_du_bao(d):
    """MAPE, sai số tuyệt đối, độ lệch hệ thống có dấu, chuỗi lệch cùng chiều. Thêm nguong_cao để tính tỷ lệ bắt đúng giờ giá cao. (PT 01, 11, 21)"""
    a, f = d["thuc_te"], d["du_bao"]
    need(len(a) == len(f) and a, "Hai chuỗi phải cùng độ dài và không rỗng")
    need(min(a) > 0, "Giá trị thực tế phải dương; với công suất bằng 0 (mặt trời ban đêm) hãy chuẩn hóa theo cong_suat_dat ở lệnh bien_dong")
    e = [y - x for x, y in zip(a, f)]
    run = best = 0
    prev = 0
    for v in e:
        s = (v > 0) - (v < 0)
        run = run + 1 if s and s == prev else (1 if s else 0)
        prev = s
        best = max(best, run)
    out = {"so_ky": len(a), "mape": r(sum(abs(v) / x for v, x in zip(e, a)) / len(a) * 100), "sai_so_tuyet_doi_binh_quan": r(sum(map(abs, e)) / len(a)),
           "do_lech_he_thong": pct(sum(e), sum(a)), "sai_so_tung_ky": [pct(v, x) for v, x in zip(e, a)], "so_ky_lech_cung_chieu_dai_nhat": best}
    if "nguong_cao" in d:
        t = d["nguong_cao"]
        hi = [i for i, x in enumerate(a) if x >= t]
        out["so_ky_cao_thuc_te"] = len(hi)
        out["ty_le_bat_dung_ky_cao"] = pct(sum(f[i] >= t for i in hi), len(hi))
        out["bao_cao_nham"] = sum(1 for i, x in enumerate(f) if x >= t and a[i] < t)
    out["ghi_chu"] = "Độ lệch âm nghĩa là dự báo thấp hơn thực tế. Ba kỳ liên tiếp lệch cùng dấu là lúc xem lại mô hình."
    return out


@cmd({"vung": {"Bắc": {"kha_dung": 29.1, "cuc_dai": 28.0}, "Trung": {"kha_dung": 10.2, "cuc_dai": 6.3}, "Nam": {"kha_dung": 24.8, "cuc_dai": 20.5}}, "muc_tieu": 15, "su_co_lon_nhat": 1.2})
def bien_du_phong(d):
    """Biên dự phòng theo vùng trước, gộp sau; thử mất một khối công suất lớn nhất ở từng vùng. Công suất khả dụng, không phải công suất đặt. (PT 02)"""
    rows, k, c = [], 0, 0
    for v, x in d["vung"].items():
        need(x["cuc_dai"] > 0 and x["kha_dung"] >= 0, f"{v}: công suất cực đại phải dương")
        k += x["kha_dung"]
        c += x["cuc_dai"]
        m = x["kha_dung"] - x["cuc_dai"]
        rows.append({"vung": v, "du": r(m), "bien_du_phong": pct(m, x["cuc_dai"]), "dat_muc_tieu": m / x["cuc_dai"] * 100 >= d.get("muc_tieu", 0),
                     "con_lai_sau_su_co": r(m - d["su_co_lon_nhat"]) if "su_co_lon_nhat" in d else None})
    rows.sort(key=lambda x: x["bien_du_phong"])
    return {"theo_vung": rows, "gop_ca_he_thong": pct(k - c, c), "ghi_chu": "Số gộp cộng các đỉnh vùng và giả định truyền tải không giới hạn, nên chỉ để tham khảo."}


@cmd({"thang": {"3": [1090, 990], "4": [1040, 1010], "5": [1056, 1071], "6": [1094, 1129], "7": [1150, 1105]}, "so_ngay": {"5": 31, "6": 30}})
def du_nguon(d):
    """Mức đủ nguồn từng tháng: [khả dụng, nhu cầu], triệu kWh mỗi ngày; tổng thiếu và phần dư có thể bù nếu trữ được. (PT 03)"""
    rows, thieu, du = [], 0, 0
    for m, (k, n) in d["thang"].items():
        need(n > 0 and k >= 0, f"Tháng {m}: nhu cầu phải dương")
        ng = d.get("so_ngay", {}).get(m, 30)
        rows.append({"thang": m, "muc_du_nguon": pct(k, n), "thieu_moi_ngay": r(max(0, n - k)), "du_moi_ngay": r(max(0, k - n))})
        thieu += max(0, n - k) * ng
        du += max(0, k - n) * ng
    return {"theo_thang": rows, "tong_thieu": r(thieu), "tong_du_cac_thang_khac": r(du), "ghi_chu": "Dư chỉ bù được thiếu khi dư đến trước và hồ hoặc kho nhiên liệu còn chỗ chứa."}


@cmd({"truoc": [330, 340, 420, 470, 480, 460, 400, 350], "sau": [350, 360, 415, 440, 442, 438, 415, 390], "cam_ket_mw": 45})
def phu_tai(d):
    """Hệ số phụ tải, mức hạ đỉnh, tỷ lệ thực hiện cam kết và đỉnh mới sau khi dời tải. Chuỗi công suất các khoảng thời gian bằng nhau. (PT 04, 18)"""
    a = d["truoc"]
    need(a and min(a) >= 0 and max(a) > 0, "Chuỗi công suất phải không âm và có giá trị dương")
    hs = lambda v: pct(sum(v) / len(v), max(v))
    out = {"dinh_truoc": max(a), "he_so_phu_tai_truoc": hs(a)}
    if "sau" in d:
        b = d["sau"]
        need(len(a) == len(b), "Hai chuỗi phải cùng số khoảng thời gian")
        i = a.index(max(a))
        out.update({"dinh_sau": max(b), "he_so_phu_tai_sau": hs(b), "ha_dinh": r(max(a) - max(b)), "ha_dinh_phan_tram": pct(max(a) - max(b), max(a)),
                    "thay_doi_dien_nang_phan_tram": pct(sum(b) - sum(a), sum(a)), "tang_manh_nhat_o_khoang": max(range(len(a)), key=lambda j: b[j] - a[j]) + 1,
                    "giam_tai_gio_dinh_cu": r(a[i] - b[i])})
        if d.get("cam_ket_mw"):
            out["ty_le_thuc_hien_cam_ket"] = pct(a[i] - b[i], d["cam_ket_mw"])
        out["ghi_chu"] = "Điện năng gần như không đổi là dời giờ; giảm rõ là cắt giảm. Hai việc này không báo cáo chung."
    return out


@cmd({"truoc": {"Thủy điện": 30, "Than": 45, "Khí": 15, "Gió, mặt trời": 10}, "nay": {"Thủy điện": 20, "Than": 55, "Khí": 17, "Gió, mặt trời": 8},
      "chi_phi_truoc": {"Thủy điện": 1000, "Than": 2000, "Khí": 2400, "Gió, mặt trời": 1700}})
def co_cau_nguon(d):
    """HHI theo nguồn hoặc quốc gia cung cấp, và tác động cơ cấu lên chi phí mỗi kWh theo chi phí kỳ trước. Nhận sản lượng hoặc tỷ trọng. (PT 05)"""
    def sh(x):
        t = sum(x.values())
        need(t > 0 and min(x.values()) >= 0, "Sản lượng không được âm và tổng phải dương")
        return {k: v / t * 100 for k, v in x.items()}
    a, b = sh(d["truoc"]), sh(d["nay"])
    out = {"hhi_truoc": r(sum(v * v for v in a.values()), 0), "hhi_nay": r(sum(v * v for v in b.values()), 0),
           "thay_doi_ty_trong": {k: r(b.get(k, 0) - a.get(k, 0)) for k in sorted(set(a) | set(b))}}
    if "chi_phi_truoc" in d:
        c = d["chi_phi_truoc"]
        need(set(a) | set(b) <= set(c), "Thiếu chi phí kỳ trước của ít nhất một nguồn")
        out["tac_dong_co_cau_len_chi_phi_moi_kwh"] = r(sum((b.get(k, 0) - a.get(k, 0)) / 100 * c[k] for k in set(a) | set(b)))
    return out


# ---------------- B. Nhà máy ----------------
@cmd({"cong_suat_mw": 1200, "so_gio": 8760, "san_luong_mwh": 6938000, "ke_hoach": 60, "mat_khong_san_sang_mwh": 1440000})
def he_so_cong_suat(d):
    """Hệ số công suất, lệch so với kế hoạch, sản lượng mất và phần đã giải thích. Thống nhất thô hoặc tinh. (PT 06)"""
    mx = d["cong_suat_mw"] * d["so_gio"]
    need(mx > 0, "Công suất và số giờ phải dương")
    s = d["san_luong_mwh"]
    need(0 <= s <= mx * 1.05, "Sản lượng vượt mức tối đa: kiểm tra đơn vị MWh, công suất đặt và số giờ")
    out = {"he_so_cong_suat": pct(s, mx), "san_luong_toi_da_mwh": r(mx, 0), "san_luong_mat_mwh": r(mx - s, 0)}
    if "ke_hoach" in d:
        out["chenh_so_ke_hoach_mwh"] = r(s - mx * d["ke_hoach"] / 100, 0)
    ly = {k: v for k, v in d.items() if k.startswith("mat_")}
    if ly:
        need(sum(ly.values()) <= (mx - s) * 1.001, "Tổng các nguyên nhân lớn hơn sản lượng mất: đang đếm trùng")
        out["ty_trong_nguyen_nhan"] = {k: pct(v, mx - s) for k, v in ly.items()}
        out["chua_giai_thich_mwh"] = r(mx - s - sum(ly.values()), 0)
    return out


@cmd({"gio_trong_ky": 17520, "ngung_ke_hoach": 1440, "ngung_su_co": 960, "du_phong": 920, "so_lan_su_co": 12, "nguyen_nhan": {"Rò ống lò hơi": 380, "Máy nghiền than": 268, "Quạt gió": 130, "Điện, điều khiển": 102, "Khác": 80}, "tai_mw": 600, "giam_mot_nua": ["Rò ống lò hơi", "Máy nghiền than"]})
def kha_dung(d):
    """Độ khả dụng, tỷ lệ ngừng sự cố (FOR), thời gian giữa hai lần hỏng, sản lượng thêm nếu giảm nửa một số nguyên nhân. (PT 07)"""
    h, kh, sc, dp = d["gio_trong_ky"], d["ngung_ke_hoach"], d["ngung_su_co"], d.get("du_phong", 0)
    vh = h - kh - sc - dp
    need(min(kh, sc, dp) >= 0 and vh > 0, "Tổng giờ ngừng và dự phòng vượt số giờ trong kỳ")
    out = {"gio_van_hanh": vh, "do_kha_dung": pct(h - kh - sc, h), "ty_le_ngung_su_co_FOR": pct(sc, sc + vh)}
    if d.get("so_lan_su_co"):
        out["gio_giua_hai_lan_hong"] = r(vh / d["so_lan_su_co"], 0)
    if "nguyen_nhan" in d:
        need(abs(sum(d["nguyen_nhan"].values()) - sc) <= max(1, 0.01 * sc), "Tổng giờ theo nguyên nhân không khớp giờ ngừng sự cố")
        if d.get("giam_mot_nua"):
            g = sum(d["nguyen_nhan"][k] for k in d["giam_mot_nua"]) / 2
            out["gio_them_neu_giam_mot_nua"] = r(g)
            if "tai_mw" in d:
                out["san_luong_them_mwh"] = r(g * d["tai_mw"], 0)
    return out


@cmd({"suat_hao_nhiet": 9940, "muc_chuan": 9560, "nhiet_tri": 21000, "gia_nhien_lieu": 2400, "san_luong_kwh": 3400000000})
def suat_hao_nhiet(d):
    """Hiệu suất và chi phí tiêu hao thêm. Suất hao kJ/kWh, nhiệt trị kJ/kg, giá đồng/kg. Có thể đưa nhien_lieu_kg thay cho suat_hao_nhiet. (PT 08)"""
    nt, sl = d["nhiet_tri"], d["san_luong_kwh"]
    need(nt > 0 and sl > 0, "Nhiệt trị và sản lượng phải dương")
    s = d["suat_hao_nhiet"] if "suat_hao_nhiet" in d else d["nhien_lieu_kg"] * nt / sl
    need(s >= 5000, "Suất hao nhiệt dưới 5.000 kJ/kWh (hiệu suất trên 72%) là phi thực tế: kiểm tra đơn vị kcal hay kJ, sản lượng thô hay tinh")
    out = {"suat_hao_nhiet": r(s, 1), "hieu_suat": r(3600 / s * 100)}
    if "muc_chuan" in d:
        dx = s - d["muc_chuan"]
        moi = dx / nt * d["gia_nhien_lieu"]
        out.update({"vuot_muc_chuan": r(dx, 1), "vuot_phan_tram": pct(dx, d["muc_chuan"]), "chi_phi_them_moi_kwh": r(moi), "chi_phi_them_ty_dong": r(moi * sl / 1e9, 1),
                    "ghi_chu": "Mức chuẩn phải hiệu chỉnh theo tải và nhiệt độ nước làm mát trước khi quy lỗi cho thiết bị."})
    return out


@cmd({"nguon": {"Than nội địa": {"gia": 2300000, "van_chuyen": 100000, "phat_cho": 0, "hao_hut": 15000, "nhiet_tri": 21000}, "Than nhập": {"gia": 2050000, "van_chuyen": 420000, "phat_cho": 60000, "hao_hut": 20000, "nhiet_tri": 23500}},
      "ton_kho": 160000, "tieu_thu_ngay": 10000})
def nhien_lieu(d):
    """Chi phí thực theo đơn vị nhiệt (đồng/triệu kJ) và số ngày tồn kho. Chi phí đồng/tấn, nhiệt trị kJ/kg. (PT 09)"""
    rows = []
    for k, x in d["nguon"].items():
        need(x["nhiet_tri"] > 0, f"{k}: nhiệt trị phải dương")
        t = x["gia"] + x.get("van_chuyen", 0) + x.get("phat_cho", 0) + x.get("hao_hut", 0)
        rows.append({"nguon": k, "chi_phi_thuc_moi_tan": r(t, 0), "chi_phi_moi_trieu_kj": r(t / (x["nhiet_tri"] / 1000), 0)})
    rows.sort(key=lambda x: x["chi_phi_moi_trieu_kj"])
    out = {"xep_hang": rows}
    if d.get("tieu_thu_ngay"):
        out["so_ngay_ton_kho"] = r(d["ton_kho"] / d["tieu_thu_ngay"], 1)
    return out


@cmd({"truoc": {"san_luong": 6.31, "gia_dien": 1509, "suat_hao_nhiet": 9560, "gia_nhiet": 123.0}, "nay": {"san_luong": 6.94, "gia_dien": 1507, "suat_hao_nhiet": 9739, "gia_nhiet": 128.4}})
def bien_phat_dien(d):
    """Tách thay đổi lợi nhuận gộp phát điện: sản lượng, giá điện, giá nhiên liệu, suất hao nhiệt. Tỷ kWh; đồng/kWh; kJ/kWh; đồng/nghìn kJ. (cây nhóm B)"""
    a, b = d["truoc"], d["nay"]
    need(min(a["san_luong"], b["san_luong"]) > 0, "Sản lượng phải dương")
    m = lambda x: x["gia_dien"] - x["suat_hao_nhiet"] / 1000 * x["gia_nhiet"]
    q = b["san_luong"]
    sl = (q - a["san_luong"]) * m(a)
    gd = (b["gia_dien"] - a["gia_dien"]) * q
    gn = -(b["gia_nhiet"] - a["gia_nhiet"]) * a["suat_hao_nhiet"] / 1000 * q
    sh = -(b["suat_hao_nhiet"] - a["suat_hao_nhiet"]) / 1000 * b["gia_nhiet"] * q
    return {"bien_moi_kwh": [r(m(a), 1), r(m(b), 1)], "loi_nhuan_gop_ty_dong": [r(a["san_luong"] * m(a), 0), r(q * m(b), 0)], "thay_doi": r(q * m(b) - a["san_luong"] * m(a), 0),
            "do_san_luong": r(sl, 0), "do_gia_dien": r(gd, 0), "do_gia_nhien_lieu": r(gn, 0), "do_suat_hao_nhiet": r(sh, 0),
            "ghi_chu": "Bốn phần cộng lại đúng bằng thay đổi. Nhà máy tự kiểm soát phần suất hao nhiệt, một phần sản lượng."}


# ---------------- C. Thị trường điện ----------------
@cmd({"qm": 300, "pc": 2300, "ty_le_hop_dong": [70, 90], "gia_thi_truong": [900, 1500, 2600]})
def doanh_thu_hop_dong(d):
    """Doanh thu = Qc × Pc + (Qm − Qc) × FMP. Bảng theo kịch bản (qm triệu kWh), hoặc theo gio: [[qc, pc, qm, fmp], ...] theo kWh. Doanh thu tỷ đồng. (PT 10)"""
    if "gio" in d:
        need(d["gio"], "Cần ít nhất một giờ")
        rev = sum(qc * pc + (qm - qc) * f for qc, pc, qm, f in d["gio"])
        qm = sum(x[2] for x in d["gio"])
        qc = sum(x[0] for x in d["gio"])
        thieu = sum(max(0, x[0] - x[2]) * x[3] for x in d["gio"])
        n = len(d["gio"])
        gop = qc * (sum(x[1] for x in d["gio"]) / n) + (qm - qc) * (sum(x[3] for x in d["gio"]) / n)
        return {"doanh_thu_ty_dong": r(rev / 1e9, 4), "gia_ban_binh_quan": r(rev / qm) if qm else None, "ty_le_hop_dong": pct(qc, qm),
                "phai_mua_bu_ty_dong": r(thieu / 1e9, 4), "sai_neu_dung_gia_binh_quan_ty_dong": r((gop - rev) / 1e9, 4)}
    qm, pc = d["qm"], d["pc"]
    need(qm > 0, "Sản lượng đo đếm phải dương")
    rows = []
    for f in d["gia_thi_truong"]:
        x = {"gia_thi_truong": f}
        for t in d["ty_le_hop_dong"]:
            need(t >= 0, "Tỷ lệ hợp đồng không được âm")
            qc = qm * t / 100
            v = qc * pc + (qm - qc) * f
            x[f"hop_dong_{t}%"] = {"doanh_thu_ty_dong": r(v / 1000, 1), "gia_ban_binh_quan": r(v / qm, 0)}
        rows.append(x)
    return {"kich_ban": rows, "diem_hoa_giua_cac_ty_le": pc, "ghi_chu": "Khi máy ngừng, phần hợp đồng thành nghĩa vụ mua bù theo giá thị trường; dùng đầu vào theo giờ để thấy phần này."}


@cmd({"san_luong": 3000, "da_hop_dong": 2100, "gia_nen": 1400, "kich_ban": [-30, -15, 15, 30], "suc_hap_thu_ty_dong": 200})
def phan_ho(d):
    """Phần hở với giá thị trường và thay đổi lợi nhuận theo kịch bản. Triệu kWh, đồng/kWh. truyen_dan_nhien_lieu: % biến động giá điện được bù bởi giá nhiên liệu cùng chiều. (PT 12)"""
    ho = d["san_luong"] - d["da_hop_dong"]
    need(d["san_luong"] > 0, "Sản lượng phải dương")
    b = 1 - d.get("truyen_dan_nhien_lieu", 0) / 100
    kb = {f"{k:+}%": r(ho * d["gia_nen"] * k / 100 * b / 1000, 1) for k in d["kich_ban"]}
    out = {"phan_ho": ho, "ty_le_phong_ve": pct(d["da_hop_dong"], d["san_luong"]), "thay_doi_loi_nhuan_ty_dong": kb}
    xau = max(d["kich_ban"]) if ho < 0 else -min(d["kich_ban"])  # chiều giá gây lỗ: tăng nếu cam kết vượt, giảm nếu còn hở
    if "suc_hap_thu_ty_dong" in d and xau > 0:
        k = xau / 100
        mx = d["suc_hap_thu_ty_dong"] * 1000 / (d["gia_nen"] * k * b) if b > 0 else None
        out["phan_ho_toi_da_chiu_duoc"] = r(mx, 0)
        out["vuot_suc_chiu"] = mx is not None and abs(ho) > mx
    if ho < 0:
        out["canh_bao"] = "Cam kết vượt sản lượng dự kiến: rủi ro đảo chiều, giá tăng làm lỗ."
    return out


@cmd({"von": [450, 550], "san_luong": [0, 0] + [120] * 20, "nhien_lieu": [0, 0] + [0] * 20, "van_hanh": [0, 0] + [18] * 20, "chi_phi_von": 9.5, "cat_giam": 5})
def gia_thanh_quy_dan(d):
    """LCOE (đồng/kWh) từ chuỗi năm: vốn, nhiên liệu, vận hành (tỷ đồng), sản lượng (triệu kWh), sau khi trừ cắt giảm. (PT 13)"""
    sl = [x * (1 - d.get("cat_giam", 0) / 100) for x in d["san_luong"]]
    n, k = len(sl), d["chi_phi_von"] / 100
    pv = lambda v: sum(x / (1 + k) ** t for t, x in enumerate(list(v) + [0] * (n - len(v))))
    need(all(len(d.get(c, [])) <= n for c in ("von", "nhien_lieu", "van_hanh")), "Chuỗi chi phí dài hơn chuỗi sản lượng")
    q = pv(sl)
    need(q > 0, "Sản lượng chiết khấu phải dương")
    p = {c: pv(d.get(c, [])) / q * 1000 for c in ("von", "nhien_lieu", "van_hanh")}
    t = sum(p.values())
    return {"lcoe": r(t, 0), "co_cau": {c: r(v, 0) for c, v in p.items()}, "ty_trong": {c: pct(v, t) for c, v in p.items()}, "tang_neu_nhien_lieu_tang_20_phan_tram": r(p["nhien_lieu"] * 0.2, 0),
            "ghi_chu": "Năm đầu là năm 0. LCOE không nói về giờ phát; so thêm doanh thu theo giờ."}


@cmd({"nguon": {"Tuabin khí": {"nopat": 936, "von": 12000}, "Gió": {"nopat": 244, "von": 4000}, "Mặt trời": {"nopat": 178, "von": 2000}}, "chi_phi_von": 9.5})
def roic(d):
    """ROIC và giá trị tạo ra (hoặc hụt) theo nguồn so với chi phí vốn. nopat là lợi nhuận hoạt động sau thuế. (PT 14)"""
    rows, a, b = [], 0, 0
    for k, x in d["nguon"].items():
        need(x["von"] > 0, f"{k}: vốn đầu tư bình quân phải dương")
        a += x["nopat"]
        b += x["von"]
        rows.append({"nguon": k, "roic": pct(x["nopat"], x["von"]), "gia_tri_tao_ra": r(x["nopat"] - x["von"] * d["chi_phi_von"] / 100, 1)})
    return {"theo_nguon": sorted(rows, key=lambda x: x["gia_tri_tao_ra"]), "gop": {"roic": pct(a, b), "gia_tri_tao_ra": r(a - b * d["chi_phi_von"] / 100, 1)},
            "ghi_chu": "Nhà máy khấu hao gần hết có ROIC cao dù không cải thiện; đọc kèm ROIC trên nguyên giá."}


# ---------------- D. Lưới điện, khách hàng ----------------
@cmd({"dien_nhan": 5600, "thuong_pham": 5320, "ky_thuat_tinh_toan": 235, "muc_tieu": 4.8, "gia_mua": 1700, "gia_ban": 2150, "tram": {"T01": [120, 121.5], "T02": [118, 101], "T03": [95, 90.5]}})
def ton_that(d):
    """Tổn thất tổng, phi kỹ thuật, giá trị vượt mục tiêu, trạm bất thường. Triệu kWh; trạm: [nhận, bán]. (PT 15)"""
    n, t = d["dien_nhan"], d["thuong_pham"]
    need(n > 0, "Điện nhận phải dương")
    need(t <= n, "Điện thương phẩm lớn hơn điện nhận: lệch ngày ghi chỉ số hoặc sai ranh giới đo đếm")
    tt = n - t
    out = {"ton_that": r(tt), "ty_le_ton_that": pct(tt, n)}
    if "ky_thuat_tinh_toan" in d:
        p = tt - d["ky_thuat_tinh_toan"]
        out["phi_ky_thuat"] = r(p)
        out["ty_trong_phi_ky_thuat"] = pct(p, tt)
        if p < 0:
            out["canh_bao"] = "Tổn thất kỹ thuật tính toán lớn hơn tổng: sơ đồ lưới hoặc thông số dây sai."
        elif "gia_ban" in d:
            out["doanh_thu_neu_thu_hoi_mot_nua_ty_dong"] = r(p / 2 * d["gia_ban"] / 1000, 1)
    if "muc_tieu" in d and "gia_mua" in d:
        out["gia_tri_vuot_muc_tieu_ty_dong"] = r((tt / n - d["muc_tieu"] / 100) * n * d["gia_mua"] / 1000, 1)
    if "tram" in d:
        rows = sorted(({"tram": k, "ty_le": pct(a - b, a)} for k, (a, b) in d["tram"].items()), key=lambda x: -x["ty_le"])
        out["tram"] = rows
        am = [x["tram"] for x in rows if x["ty_le"] < 0]
        if am:
            out["tram_am"] = am
            out["goi_y"] = "Có trạm tổn thất âm: rà khách hàng gán sai trạm trước khi nghi gian lận ở trạm tổn thất cao."
    return out


@cmd({"tong_khach_hang": 100000, "su_kien": [["Kế hoạch", 40000, 100], ["Cây xanh", 30000, 80], ["Thiết bị", 50000, 90]], "nguong_thoang_qua_phut": 5})
def mat_dien(d):
    """SAIDI, SAIFI, MAIFI, thời gian khôi phục, đóng góp từng nguyên nhân. Sự kiện: [nguyên nhân, số khách hàng, số phút]. (PT 16)"""
    N, th = d["tong_khach_hang"], d.get("nguong_thoang_qua_phut", 5)
    need(N > 0, "Tổng khách hàng phải dương")
    g, sd, sf, mf = {}, 0, 0, 0
    for nn, kh, ph in d["su_kien"]:
        need(0 <= kh <= N and ph >= 0, f"{nn}: số khách hàng mất điện vượt tổng khách hàng hoặc thời gian âm")
        if ph <= th:
            mf += kh
            continue
        sd += kh * ph
        sf += kh
        g[nn] = g.get(nn, 0) + kh * ph
    return {"SAIDI": r(sd / N), "SAIFI": r(sf / N, 3), "MAIFI": r(mf / N, 3), "khoi_phuc_binh_quan_phut": r(sd / sf, 1) if sf else None,
            "theo_nguyen_nhan": [{"nguyen_nhan": k, "phut": r(v / N), "ty_trong": pct(v, sd)} for k, v in sorted(g.items(), key=lambda x: -x[1])],
            "ghi_chu": f"Mất điện từ {th} phút trở xuống tính là thoáng qua; đổi ngưỡng theo quy định đang áp dụng và ghi rõ quy tắc loại trừ sự kiện lớn."}


@cmd({"phan_tu": {"Đường dây 1": {"gioi_han": 250, "tai": [200, 230, 245, 260, 240]}, "Đường dây 2": {"gioi_han": 250, "tai": [180, 200, 235, 242, 210]}}, "nguong": 90,
      "san_luong_bi_giu_mwh": 1200, "chi_phi_thay_the": 2100, "chi_phi_nguon_bi_giu": 0})
def mang_tai(d):
    """Mức mang tải đỉnh, số giờ vượt ngưỡng, chi phí nghẽn. tai là chuỗi theo giờ, cùng đơn vị với gioi_han. (PT 17)"""
    ng, rows = d.get("nguong", 90), []
    for k, x in d["phan_tu"].items():
        need(x["gioi_han"] > 0 and x["tai"], f"{k}: thiếu giới hạn hoặc chuỗi tải")
        p = [v / x["gioi_han"] * 100 for v in x["tai"]]
        rows.append({"phan_tu": k, "dinh": r(max(p), 1), "gio_vuot_nguong": sum(v > ng for v in p), "gio_vuot_gioi_han": sum(v > 100 for v in p)})
    out = {"xep_hang": sorted(rows, key=lambda x: (-x["gio_vuot_nguong"], -x["dinh"]))}
    if "san_luong_bi_giu_mwh" in d:
        out["chi_phi_nghen_ty_dong"] = r(d["san_luong_bi_giu_mwh"] * 1000 * (d["chi_phi_thay_the"] - d.get("chi_phi_nguon_bi_giu", 0)) / 1e9, 3)
    return out


@cmd({"nhom": {"Sinh hoạt": {"phai_thu": 400, "qua_han": 16, "tren_30_ngay": 5}, "Cơ quan, công cộng": {"phai_thu": 60, "qua_han": 18, "tren_30_ngay": 9.6}, "Thương mại": {"phai_thu": 150, "qua_han": 18, "tren_30_ngay": 6}}, "doanh_thu_ky": 960, "so_ngay_ky": 30})
def cong_no(d):
    """Tỷ lệ quá hạn theo nhóm và số ngày phải thu. (PT 19)"""
    rows, pt, qh = [], 0, 0
    for k, x in d["nhom"].items():
        need(0 <= x["qua_han"] <= x["phai_thu"], f"{k}: nợ quá hạn vượt phải thu")
        pt += x["phai_thu"]
        qh += x["qua_han"]
        rows.append({"nhom": k, "ty_le_qua_han": pct(x["qua_han"], x["phai_thu"]), "tren_30_ngay": pct(x.get("tren_30_ngay", 0), x["phai_thu"]), "ty_trong_no_qua_han": x["qua_han"]})
    for x in rows:
        x["ty_trong_no_qua_han"] = pct(x["ty_trong_no_qua_han"], qh)
    out = {"theo_nhom": sorted(rows, key=lambda x: -(x["ty_le_qua_han"] or 0)), "ty_le_qua_han_chung": pct(qh, pt)}
    if d.get("doanh_thu_ky"):
        out["so_ngay_phai_thu"] = r(pt / (d["doanh_thu_ky"] / d["so_ngay_ky"]), 1)
    return out


@cmd({"truoc": {"dien_nhan": 5600, "ton_that": 5.4, "gia_ban": 2100, "ty_le_thu": 99.9}, "nay": {"dien_nhan": 5600, "ton_that": 5.0, "gia_ban": 2150, "ty_le_thu": 98.5}})
def thuc_thu_moi_kwh(d):
    """Doanh thu thực thu trên mỗi kWh nhận, tách tác động tổn thất, giá bán, tỷ lệ thu. Triệu kWh, %, đồng/kWh. (cây nhóm D)"""
    a, b = d["truoc"], d["nay"]
    for x in (a, b):
        need(0 <= x["ton_that"] < 100 and 0 <= x["ty_le_thu"] <= 105, "Tỷ lệ tổn thất hoặc tỷ lệ thu ngoài khoảng hợp lý")
    f = lambda t, g, c: (1 - t / 100) * g * c / 100
    v0, v1 = f(a["ton_that"], a["gia_ban"], a["ty_le_thu"]), f(b["ton_that"], b["gia_ban"], b["ty_le_thu"])
    s1 = f(b["ton_that"], a["gia_ban"], a["ty_le_thu"])
    s2 = f(b["ton_that"], b["gia_ban"], a["ty_le_thu"])
    q = b["dien_nhan"] / 1000
    return {"truoc": r(v0), "nay": r(v1), "do_ton_that": r(s1 - v0), "do_gia_ban": r(s2 - s1), "do_ty_le_thu": r(v1 - s2),
            "quy_ra_ty_dong": {"ton_that": r((s1 - v0) * q, 1), "gia_ban": r((s2 - s1) * q, 1), "ty_le_thu": r((v1 - s2) * q, 1)}}


# ---------------- E. Tái tạo, lưu trữ ----------------
@cmd({"ky": [["Tháng 2", 31, 26.5, 4.2], ["Tháng 3", 38, 31.0, 7.0], ["Tháng 6", 32, 30.7, 1.3]], "gia_ban": 1750})
def cat_giam(d):
    """Tách sản lượng mất thành cắt giảm theo lệnh và tổn thất thiết bị. Kỳ: [tên, khả phát, thực phát, mất trong giờ có lệnh], triệu kWh. (PT 20)"""
    rows, K, C, E = [], 0, 0, 0
    for t, k, p, c in d["ky"]:
        need(k > 0 and p <= k * 1.02, f"{t}: thực phát lớn hơn khả phát, cảm biến gió hoặc bức xạ có thể bẩn hay sai")
        need(c <= k - p + 0.02 * k, f"{t}: phần cắt giảm lớn hơn tổng sản lượng mất")
        rows.append({"ky": t, "ty_le_cat_giam": pct(c, k), "ton_that_thiet_bi": pct(max(0, k - p - c), k)})
        K += k
        C += c
        E += max(0, k - p - c)
    return {"theo_ky": rows, "ty_le_cat_giam_chung": pct(C, K), "ty_le_thiet_bi_chung": pct(E, K), "doanh_thu_mat_vi_cat_giam_ty_dong": r(C * d["gia_ban"] / 1000, 1),
            "ghi_chu": "Chỉ phần có lệnh giới hạn mới là căn cứ làm việc với điều độ."}


@cmd({"cong_suat_dat": 100, "thuc_te": [60, 74, 82, 84, 48, 55], "du_bao": [61, 73, 81, 85, 83, 72], "phut_moi_moc": 60, "bi_gioi_han": [0, 0, 0, 0, 0, 0]})
def bien_dong(d):
    """Tốc độ thay đổi công suất lớn nhất và sai số dự báo chuẩn hóa, loại mốc bị giới hạn công suất. (PT 21)"""
    a, P = d["thuc_te"], d["cong_suat_dat"]
    need(P > 0 and len(a) > 1, "Cần công suất đặt dương và ít nhất hai mốc")
    need(max(a) <= P * 1.1, "Công suất phát vượt công suất đặt: kiểm tra đơn vị")
    h = 60 / d.get("phut_moi_moc", 60)
    dv = [a[i + 1] - a[i] for i in range(len(a) - 1)]
    out = {"giam_manh_nhat_moi_moc": min(dv), "tang_manh_nhat_moi_moc": max(dv), "giam_quy_mw_moi_gio": r(min(dv) * h), "giam_phan_tram_cong_suat_dat": pct(min(dv), P)}
    if "du_bao" in d:
        g = d.get("bi_gioi_han", [0] * len(a))
        need(len(d["du_bao"]) == len(a) == len(g), "Các chuỗi phải cùng độ dài")
        ok = [i for i in range(len(a)) if not g[i]]
        need(ok, "Mọi mốc đều bị giới hạn, không đánh giá được dự báo")
        out["sai_so_chuan_hoa"] = pct(sum(abs(d["du_bao"][i] - a[i]) for i in ok) / len(ok), P)
        out["lech_lon_nhat"] = max((d["du_bao"][i] - a[i] for i in ok), key=abs)
        out["so_moc_bi_loai"] = len(a) - len(ok)
    return out


@cmd({"von": 450, "thu": {"Chênh lệch giá, chưa trừ tổn thất": 62, "Dịch vụ phụ trợ": 28, "Giảm cắt giảm": 17}, "ton_that_sac_xa": 13, "van_hanh": 11, "suy_giam_nam": 2, "so_nam": 12, "chi_phi_von": 9.5})
def pin_luu_tru(d):
    """Dòng tiền ròng, hoàn vốn, độ nhạy khi từng nguồn thu giảm nửa, NPV có suy giảm dung lượng. Tỷ đồng. (PT 22)"""
    thu = d["thu"]
    rong = sum(thu.values()) - d["ton_that_sac_xa"] - d["van_hanh"]
    need(d["von"] > 0, "Vốn phải dương")
    hv = lambda x: r(d["von"] / x, 1) if x > 0 else None
    out = {"dong_tien_nam": r(rong, 1), "hoan_von_nam": hv(rong), "nguon_thu_lon_nhat": max(thu, key=thu.get), "ty_trong_lon_nhat": pct(max(thu.values()), sum(thu.values())),
           "hoan_von_neu_giam_nua": {k: hv(rong - v / 2) for k, v in thu.items()}}
    if "so_nam" in d:
        s, k = d.get("suy_giam_nam", 0) / 100, d["chi_phi_von"] / 100
        out["npv"] = r(-d["von"] + sum(((sum(thu.values()) - d["ton_that_sac_xa"]) * (1 - s) ** (t - 1) - d["van_hanh"]) / (1 + k) ** t for t in range(1, d["so_nam"] + 1)), 1)
    out["ghi_chu"] = "Nếu tiền chênh lệch giá đã tính Điện xả × Giá cao − Điện sạc × Giá thấp thì đặt ton_that_sac_xa = 0."
    return out


# ---------------- F. Thượng nguồn ----------------
@cmd({"mo": {"Mỏ A": [42, 18, 12], "Mỏ B": [28, 22, 15], "Mỏ C": [9, 14, 31]}, "san_luong_nam": 7.5, "tang_tru_luong": [4.5, 5.2, 6.0, 7.2, 8.0], "san_luong_cac_nam": [6.3, 8.0, 6.4, 6.7, 7.1]})
def tru_luong(d):
    """Tỷ trọng xác minh theo mỏ, số năm còn lại theo 2P, hệ số bù trữ lượng từng năm và cộng dồn. Mỏ: [xác minh, có khả năng, có thể]. (PT 23, 24)"""
    rows, p2 = [], 0
    for k, (a, b, c) in d["mo"].items():
        need(min(a, b, c) >= 0 and a + b + c > 0, f"{k}: trữ lượng không được âm")
        p2 += a + b
        rows.append({"mo": k, "1P": a, "2P": r(a + b), "3P": r(a + b + c), "ty_trong_xac_minh": pct(a, a + b + c)})
    out = {"theo_mo": rows}
    if d.get("san_luong_nam"):
        out["so_nam_con_lai_theo_2P"] = r(p2 / d["san_luong_nam"], 1)
    if "tang_tru_luong" in d:
        x, y = d["tang_tru_luong"], d["san_luong_cac_nam"]
        need(len(x) == len(y) and min(y) > 0, "Hai chuỗi phải cùng độ dài, sản lượng dương")
        out["he_so_bu_tung_nam"] = [r(i / j) for i, j in zip(x, y)]
        out["he_so_bu_cong_don"] = r(sum(x) / sum(y))
        out["ghi_chu"] = "Tách riêng phần tăng do giá dầu và do mua tài sản. Hệ số cộng dồn đáng tin hơn bình quân các hệ số năm."
    return out


@cmd({"thuc_te": [20, 19.1, 18.2, 17.4, 16.6, 15.9, 17.0, 16.5], "so_ky_nen": 6, "ky_moi_nam": 4})
def suy_giam(d):
    """Khớp hàm mũ trên các kỳ nền (trước can thiệp), suy giảm năm, đường nền và sản lượng giữ lại. (PT 25)"""
    q, n = d["thuc_te"], d["so_ky_nen"]
    need(3 <= n <= len(q) and min(q) > 0, "Cần ít nhất 3 kỳ nền và sản lượng dương; loại kỳ ngừng giếng trước")
    ln = [math.log(v) for v in q[:n]]
    tb, lb = (n - 1) / 2, sum(ln) / n
    b = sum((i - tb) * (v - lb) for i, v in enumerate(ln)) / sum((i - tb) ** 2 for i in range(n))
    q0 = math.exp(lb - b * tb)
    nen = [q0 * math.exp(b * i) for i in range(len(q))]
    D = -b * d.get("ky_moi_nam", 12)
    return {"he_so_D_nam": r(D, 4), "suy_giam_nam_phan_tram": r((1 - math.exp(-D)) * 100, 1), "duong_nen": [r(v) for v in nen], "giu_lai_tung_ky": [r(v - w) for v, w in zip(q[n:], nen[n:])],
            "ghi_chu": "D là hệ số liên tục, luôn lớn hơn tốc độ suy giảm năm tính bằng phần trăm. Không ngoại suy từ vài tháng đầu của giếng mới."}


@cmd({"truoc": {"co_dinh": 77, "bien_doi": 18.2, "san_luong": 7.0}, "nay": {"co_dinh": 79.8, "bien_doi": 19.95, "san_luong": 6.65}})
def chi_phi_moi_thung(d):
    """Tách tăng chi phí mỗi thùng thành phần do sản lượng giảm và phần chi phí tăng thật. Triệu USD, triệu thùng quy dầu. (PT 26)"""
    a, b = d["truoc"], d["nay"]
    need(a["san_luong"] > 0 and b["san_luong"] > 0, "Sản lượng phải dương")
    c0 = (a["co_dinh"] + a["bien_doi"]) / a["san_luong"]
    c1 = (b["co_dinh"] + b["bien_doi"]) / b["san_luong"]
    sl = a["co_dinh"] * (1 / b["san_luong"] - 1 / a["san_luong"])
    return {"truoc": r(c0), "nay": r(c1), "tang": r(c1 - c0), "do_san_luong": r(sl), "do_chi_phi_that": r(c1 - c0 - sl), "ty_trong_do_san_luong": pct(sl, c1 - c0)}


@cmd({"du_an": {"Sửa giếng": {"von": 24, "san_luong": [1.0, 0.8, 0.6], "chi_phi_thung": 8, "phan_doanh_nghiep": 70}, "Mỏ mới": {"von": 900, "san_luong": [0, 0, 5, 8, 8, 7, 6, 5, 4], "chi_phi_thung": 12, "phan_doanh_nghiep": 70}}, "gia_dau": 60, "chi_phi_von": 10, "ngan_sach": 500})
def kinh_te_du_an(d):
    """NPV, hiệu quả vốn, giá dầu hòa vốn, danh mục theo ngân sách. Triệu USD, triệu thùng; phan_doanh_nghiep là % doanh thu còn lại sau thuế và phần nước chủ nhà. (PT 27)"""
    k, g, rows = d["chi_phi_von"] / 100, d["gia_dau"], []
    for t, x in d["du_an"].items():
        need(x["von"] > 0 and sum(x["san_luong"]) > 0, f"{t}: vốn và sản lượng phải dương")
        s = x.get("phan_doanh_nghiep", 100) / 100
        need(0 < s <= 1, f"{t}: phan_doanh_nghiep phải trong khoảng 0-100")
        q = sum(v / (1 + k) ** (i + 1) for i, v in enumerate(x["san_luong"]))
        npv = q * (g * s - x["chi_phi_thung"]) - x["von"]
        rows.append({"du_an": t, "von": x["von"], "npv": r(npv, 1), "hieu_qua_von": r(npv / x["von"]), "gia_hoa_von": r((x["von"] / q + x["chi_phi_thung"]) / s, 1)})
    rows.sort(key=lambda x: -x["hieu_qua_von"])
    con = d.get("ngan_sach", float("inf"))
    for x in rows:
        x["chon"] = x["npv"] > 0 and x["von"] <= con
        if x["chon"]:
            con -= x["von"]
    return {"xep_hang": rows, "ghi_chu": "Mô hình rút gọn: chi vốn ở năm 0, một giá dầu cho mọi năm. Chạy lại với giá thận trọng trước khi chọn danh mục."}


# ---------------- G. Lọc dầu, xăng dầu ----------------
@cmd({"gia_tri_san_pham": 1134, "chi_phi_dau_tho": 1000, "so_thung": 10, "lai_ton_kho": 39})
def bien_loc_dau(d):
    """GRM có và không có tồn kho, USD/thùng. Triệu USD, triệu thùng. (PT 28)"""
    n = d["so_thung"]
    need(n > 0, "Số thùng phải dương")
    g = (d["gia_tri_san_pham"] - d["chi_phi_dau_tho"]) / n
    t = d.get("lai_ton_kho", 0) / n
    return {"grm": r(g), "ton_kho": r(t), "grm_khong_gom_ton_kho": r(g - t), "ty_trong_tu_ton_kho": pct(t, g) if g > 0 else None, "ghi_chu": "Dùng số không gồm tồn kho để đánh giá vận hành."}


@cmd({"dau_tho_tan": 500000, "cong_suat_tan": 541667, "ke_hoach": {"Xăng": 36, "Diesel": 41, "Nhiên liệu bay": 9, "LPG, hóa dầu": 8, "Dầu nhiên liệu, hao hụt": 6}, "thuc_te": {"Xăng": 34, "Diesel": 40, "Nhiên liệu bay": 8, "LPG, hóa dầu": 8, "Dầu nhiên liệu, hao hụt": 10},
      "gia": {"Xăng": 850, "Diesel": 850, "Nhiên liệu bay": 850, "LPG, hóa dầu": 700, "Dầu nhiên liệu, hao hụt": 600}})
def co_cau_san_pham(d):
    """Công suất vận hành, kiểm cân bằng 100% và giá trị mất do lệch cơ cấu. Giá USD/tấn. (PT 29)"""
    a, b, g = d["ke_hoach"], d["thuc_te"], d["gia"]
    need(set(a) == set(b) == set(g), "Kế hoạch, thực tế và giá phải cùng danh sách sản phẩm")
    sa, sb = sum(a.values()), sum(b.values())
    need(abs(sa - 100) <= 0.5 and abs(sb - 100) <= 0.5, f"Tổng cơ cấu phải bằng 100% (kế hoạch {r(sa)}, thực tế {r(sb)}); lệch trên 0,5 điểm là sai số đo")
    m = {k: (b[k] - a[k]) / 100 * g[k] for k in a}
    out = {"lech_diem_phan_tram": {k: r(b[k] - a[k]) for k in a}, "tac_dong_usd_moi_tan": r(sum(m.values())), "tac_dong_trieu_usd": r(sum(m.values()) * d["dau_tho_tan"] / 1e6)}
    if d.get("cong_suat_tan"):
        out["cong_suat_van_hanh"] = pct(d["dau_tho_tan"], d["cong_suat_tan"])
    return out


@cmd({"ban_moi_ngay": 4000, "gia": 18, "so_ngay_ton": [30, 15], "kich_ban": [-20, -10, 10, 20], "bat_buoc_ngay": 20})
def ton_kho_gia(d):
    """Lãi, lỗ tồn kho và vốn tăng thêm theo kịch bản giá. m³/ngày, triệu đồng/m³; tính cả hàng trên đường vào số ngày tồn. (PT 30)"""
    need(d["ban_moi_ngay"] > 0 and d["gia"] > 0, "Lượng bán và giá phải dương")
    rows = []
    for n in d["so_ngay_ton"]:
        gt = n * d["ban_moi_ngay"] * d["gia"] / 1000
        x = {"so_ngay_ton": n, "gia_tri_ty_dong": r(gt, 1), "lai_lo_ty_dong": {f"{k:+}%": r(gt * k / 100, 1) for k in d["kich_ban"]}}
        if "bat_buoc_ngay" in d:
            x["phan_vuot_muc_bat_buoc_ty_dong"] = r(max(0, n - d["bat_buoc_ngay"]) * d["ban_moi_ngay"] * d["gia"] / 1000, 1)
        rows.append(x)
    return {"phuong_an": rows, "ghi_chu": "Giá tăng: lãi trên sổ bằng đúng số vốn phải bỏ thêm để giữ cùng lượng hàng, nên lãi lớn mà dòng tiền vẫn có thể âm."}


@cmd({"cua_hang": {"CH01": 610, "CH02": 180, "CH03": 95}, "chi_phi_co_dinh_trieu": 112, "bien_dong_gop_moi_m3_trieu": 0.7})
def cua_hang(d):
    """Điểm hòa vốn cửa hàng, khoảng cách tới hòa vốn, nhóm. m³/tháng; chi phí cố định dùng chung hoặc theo từng cửa hàng (dict). (PT 31)"""
    b = d["bien_dong_gop_moi_m3_trieu"]
    need(b > 0, "Biên đóng góp phải dương; âm thì bán càng nhiều càng lỗ")
    rows = []
    for k, q in d["cua_hang"].items():
        c = d["chi_phi_co_dinh_trieu"]
        c = c[k] if isinstance(c, dict) else c
        h = c / b
        t = (q - h) / q * 100 if q else None
        rows.append({"cua_hang": k, "san_luong": q, "hoa_von": r(h, 1), "lai_trieu": r(q * b - c, 1), "duoc_phep_giam_phan_tram": r(t, 1), "nhom": "dưới hòa vốn" if q < h else ("sát hòa vốn" if t < 20 else "an toàn")})
    return {"xep_hang": sorted(rows, key=lambda x: x["lai_trieu"]), "ghi_chu": "Loại cửa hàng dưới 12-18 tháng tuổi và cửa hàng có nhiệm vụ cung ứng vùng xa trước khi xếp hạng."}


@cmd({"khau": {"Nhập kho": {"vao": 37200, "ra": 37190, "ton_tang": 0, "dinh_muc": 0.05}, "Vận chuyển": {"vao": 37200, "ra": 37159.1, "ton_tang": 0, "dinh_muc": 0.06}, "Cửa hàng": {"vao": 37200, "ra": 37079.3, "ton_tang": 50, "dinh_muc": 0.12}}, "gia_trieu_moi_m3": 18})
def hao_hut(d):
    """Tỷ lệ hao hụt theo khâu so với định mức, phần vượt và giá trị. Mọi thể tích m³ đã quy về 15°C; định mức %. (PT 32)"""
    rows, v = [], 0
    for k, x in d["khau"].items():
        need(x["vao"] > 0, f"{k}: lượng đầu vào phải dương")
        h = x["vao"] - x["ra"] - x.get("ton_tang", 0)
        t = h / x["vao"] * 100
        need(abs(t) < 5, f"{k}: hao hụt {r(t)}% quá lớn, kiểm tra đơn vị và quy đổi 15°C")
        vuot = max(0, (t - x["dinh_muc"]) / 100 * x["vao"])
        v += vuot
        y = {"khau": k, "ty_le": r(t, 3), "dinh_muc": x["dinh_muc"], "vuot_m3": r(vuot, 1)}
        if t < 0:
            y["canh_bao"] = "Hao hụt âm (thừa hàng): đo sai hoặc khâu trước giao thiếu."
        rows.append(y)
    return {"theo_khau": rows, "tong_vuot_m3": r(v, 1), "gia_tri_vuot_trieu_dong": r(v * d["gia_trieu_moi_m3"], 0)}


@cmd({"bien_gop": 1650, "chi_phi": {"Nhân công cửa hàng": 380, "Khấu hao, mặt bằng": 310, "Vận chuyển": 260, "Quản lý, bán hàng": 200, "Thanh toán": 90, "Hao hụt": 90}, "co_dinh": ["Nhân công cửa hàng", "Khấu hao, mặt bằng"], "tang_san_luong": 10})
def loi_nhuan_moi_lit(d):
    """Lợi nhuận mỗi lít và tác động khi sản lượng thay đổi trên cùng chi phí cố định. Đồng/lít. (PT 33)"""
    c = d["chi_phi"]
    need(set(d.get("co_dinh", [])) <= set(c), "co_dinh có khoản không nằm trong chi_phi")
    ln = d["bien_gop"] - sum(c.values())
    out = {"tong_chi_phi": r(sum(c.values())), "loi_nhuan_moi_lit": r(ln), "ty_trong_giu_lai": pct(ln, d["bien_gop"])}
    if "tang_san_luong" in d:
        k = 1 + d["tang_san_luong"] / 100
        need(k > 0, "Mức giảm sản lượng phải nhỏ hơn 100%")
        cd = sum(c[x] for x in d.get("co_dinh", []))
        m = ln + cd - cd / k
        out.update({"loi_nhuan_moi_lit_moi": r(m, 0), "thay_doi_tong_loi_nhuan_phan_tram": pct(m * k - ln, ln) if ln > 0 else None})
    return out


# ---------------- H. Phát thải, an toàn, thời tiết ----------------
@cmd({"co_so": {"Nhà máy than": {"nhien_lieu_tj": 66300, "he_so_tan_moi_tj": 96.5, "san_luong_mwh": 6940000, "han_ngach": 6100000}, "Nhà máy khí": {"nhien_lieu_tj": 21400, "he_so_tan_moi_tj": 56.1, "san_luong_mwh": 3150000, "han_ngach": 1500000}}, "gia_han_ngach": 100000})
def phat_thai(d):
    """Phát thải, cường độ, vị thế hạn ngạch theo cơ sở. TJ, tấn CO₂/TJ, MWh, đồng/tấn. Hoặc đưa thẳng phat_thai_tan. (PT 34)"""
    rows = []
    for k, x in d["co_so"].items():
        p = x["phat_thai_tan"] if "phat_thai_tan" in x else x["nhien_lieu_tj"] * x["he_so_tan_moi_tj"]
        need(p >= 0 and x["san_luong_mwh"] > 0, f"{k}: phát thải không âm, sản lượng dương")
        c = p / x["san_luong_mwh"]
        need(c < 2, f"{k}: cường độ {r(c)} tấn/MWh quá cao, kiểm tra đơn vị")
        y = {"co_so": k, "phat_thai_tan": r(p, 0), "cuong_do": r(c, 3)}
        if "han_ngach" in x:
            y["vi_the_han_ngach"] = r(x["han_ngach"] - p, 0)
            if "gia_han_ngach" in d:
                y["chi_phi_neu_mua_ty_dong"] = r(max(0, p - x["han_ngach"]) * d["gia_han_ngach"] / 1e9, 1)
        rows.append(y)
    return {"theo_co_so": rows, "ghi_chu": "Hạn ngạch giao cho cơ sở, không tự bù trừ trong tập đoàn. Giá hạn ngạch là giả định cho tới khi có giá thị trường."}


@cmd({"don_vi": {"Nhân viên": {"su_co": 4, "gio_cong": 3250000, "suyt_xay_ra": 170}, "Nhà thầu": {"su_co": 6, "gio_cong": 1750000, "suyt_xay_ra": 90}}, "he_so": 200000})
def an_toan(d):
    """TRIR theo đơn vị và chung, tỷ lệ suýt xảy ra trên sự cố, tỷ trọng giờ công so với tỷ trọng sự cố. (PT 35)"""
    H = sum(x["gio_cong"] for x in d["don_vi"].values())
    S = sum(x["su_co"] for x in d["don_vi"].values())
    h = d.get("he_so", 200000)
    need(H > 0, "Tổng giờ công phải dương")
    rows = []
    for k, x in d["don_vi"].items():
        need(x["gio_cong"] > 0 or x["su_co"] == 0, f"{k}: có sự cố nhưng không có giờ công, đang bỏ sót giờ công")
        rows.append({"don_vi": k, "TRIR": r(x["su_co"] * h / x["gio_cong"]) if x["gio_cong"] else None, "ty_trong_gio_cong": pct(x["gio_cong"], H), "ty_trong_su_co": pct(x["su_co"], S),
                     "suyt_xay_ra_tren_su_co": r(x.get("suyt_xay_ra", 0) / x["su_co"], 1) if x["su_co"] else None})
    return {"TRIR_chung": r(S * h / H), "he_so_quy_doi": h, "theo_don_vi": rows, "ghi_chu": "Sự cố giảm mà báo cáo suýt xảy ra cũng giảm mạnh thì nghi ngờ ghi nhận thiếu. Nơi khác có thể dùng hệ số 1.000.000."}


@cmd({"su_kien": [["Ngập 10 năm một lần", 10, 60, 40], ["Ngập 50 năm một lần", 2, 120, 60]], "phuong_an": {"Nâng cao trình bồn chứa": {"chi_phi": 12, "ton_that_con_lai": 0.84}}})
def ton_that_nam(d):
    """Tổn thất bình quân năm và hoàn vốn của phương án gia cố. Sự kiện: [tên, xác suất %/năm, giá trị phơi nhiễm, mức hư hại %]. (PT 36)"""
    rows, t = [], 0
    for n, p, g, m in d["su_kien"]:
        need(0 <= p <= 100 and 0 <= m <= 100 and g >= 0, f"{n}: xác suất và mức hư hại phải trong 0-100%")
        v = p / 100 * g * m / 100
        t += v
        rows.append({"su_kien": n, "ton_that_nam": r(v)})
    out = {"ton_that_binh_quan_nam": r(t), "theo_su_kien": rows}
    if "phuong_an" in d:
        o = []
        for k, x in d["phuong_an"].items():
            li = t - x["ton_that_con_lai"]
            o.append({"phuong_an": k, "loi_ich_moi_nam": r(li), "hoan_von_nam": r(x["chi_phi"] / li, 1) if li > 0 else None})
        out["phuong_an"] = sorted(o, key=lambda x: x["hoan_von_nam"] if x["hoan_von_nam"] is not None else float("inf"))
    out["ghi_chu"] = "Các sự kiện phải tách rời nhau, nếu không sẽ đếm trùng. Cộng cả doanh thu mất và chi phí nguồn thay thế vào giá trị phơi nhiễm."
    return out


# ---------------- dùng chung ----------------
@cmd({"nguyen_nhan": {"Rò ống lò hơi": 380, "Máy nghiền than": 268, "Quạt gió": 130, "Điện, điều khiển": 102, "Khác": 80}})
def pareto(d):
    """Xếp hạng nguyên nhân và tỷ trọng lũy kế; đánh dấu nhóm tạo ra 80%. (PT 07, 16 và mọi bảng nguyên nhân)"""
    items = sorted(d["nguyen_nhan"].items(), key=lambda x: -x[1])
    tot = sum(v for _, v in items)
    need(tot > 0 and items[-1][1] >= 0, "Giá trị không được âm và tổng phải lớn hơn 0")
    acc, out = 0, []
    for k, v in items:
        acc += v
        out.append({"nguyen_nhan": k, "gia_tri": v, "ty_trong": pct(v, tot), "luy_ke": pct(acc, tot), "nhom_80": (acc - v) / tot < 0.8})
    return {"tong": r(tot), "xep_hang": out}


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help", "list"):
        print(__doc__)
        for k, (f, ex) in CMDS.items():
            print(f"{k}: {(f.__doc__ or '').strip()}")
            print(f"    ví dụ: {json.dumps(ex, ensure_ascii=False)}")
        return
    name = sys.argv[1]
    need(name in CMDS, f"Không có lệnh {name}; chạy 'list' để xem danh sách")
    f, ex = CMDS[name]
    if len(sys.argv) > 2:
        raw = sys.argv[2]
        if raw.startswith("@"):
            with open(raw[1:], encoding="utf-8") as fh:
                d = json.load(fh)
        else:
            d = json.loads(raw)
    else:
        d = ex
        print("Không có đầu vào, đang chạy với ví dụ giả định.", file=sys.stderr)
    print(json.dumps(f(d), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except InputError as e:
        print(json.dumps({"loi": str(e)}, ensure_ascii=False))
        sys.exit(2)
    except KeyError as e:
        print(json.dumps({"loi": f"Thiếu trường {e} trong đầu vào; chạy 'list' để xem ví dụ"}, ensure_ascii=False))
        sys.exit(2)
    except json.JSONDecodeError as e:
        print(json.dumps({"loi": f"JSON không hợp lệ: {e}"}, ensure_ascii=False))
        sys.exit(2)
