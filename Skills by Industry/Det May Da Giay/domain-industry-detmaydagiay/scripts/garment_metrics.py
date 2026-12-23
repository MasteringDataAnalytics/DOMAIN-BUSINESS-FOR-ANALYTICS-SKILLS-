#!/usr/bin/env python3
"""Công cụ tính chỉ số phân tích dữ liệu ngành Dệt may - Da giày (skill domain-industry-detmaydagiay).

Cách dùng:
  python3 scripts/garment_metrics.py list                 # liệt kê lệnh kèm ví dụ đầu vào
  python3 scripts/garment_metrics.py <lệnh> '<json>'      # chạy một lệnh, đầu vào JSON
  python3 scripts/garment_metrics.py <lệnh> @file.json    # đầu vào từ file

Kết quả in ra JSON. Đầu vào vô lý thì báo lỗi kèm lý do: đó là tín hiệu về dữ liệu,
hãy tìm nguyên nhân thay vì sửa số cho chạy được. Mọi ví dụ đều là số giả định.
"""
import json, math, sys

CMDS = {}


def cmd(example):
    def deco(f):
        CMDS[f.__name__] = (f, example)
        return f
    return deco


class InputError(ValueError):
    pass


def need(cond, msg):
    if not cond:
        raise InputError(msg)


def pct(a, b, d=2):
    return None if not b else round(a / b * 100, d)


def r(x, d=2):
    return None if x is None else round(x + math.copysign(1e-9, x), d)


# ---------------- lệnh dùng chung ----------------
@cmd({"ky_truoc": {"A": [100, 50], "B": [200, 30]}, "ky_nay": {"A": [110, 48], "B": [180, 33]}})
def gia_luong_co_cau(d):
    """Tách thay đổi doanh thu gia công thành giá mỗi phút, tổng phút và cơ cấu khách. Mỗi nhóm: [phút, giá mỗi phút]."""
    p0, p1 = d["ky_truoc"], d["ky_nay"]
    keys = sorted(set(p0) | set(p1))
    g0 = lambda k: p0.get(k, [0, 0])
    g1 = lambda k: p1.get(k, [0, 0])
    q0t, q1t = sum(g0(k)[0] for k in keys), sum(g1(k)[0] for k in keys)
    need(q0t > 0, "Tổng phút kỳ trước phải lớn hơn 0")
    rev0 = sum(g0(k)[0] * g0(k)[1] for k in keys)
    rev1 = sum(g1(k)[0] * g1(k)[1] for k in keys)
    gia = sum(g1(k)[0] * (g1(k)[1] - (g0(k)[1] if k in p0 else g1(k)[1])) for k in keys)
    luong = (q1t - q0t) * (rev0 / q0t)
    return {"doanh_thu_truoc": r(rev0), "doanh_thu_nay": r(rev1), "chenh_lech": r(rev1 - rev0), "do_gia": r(gia),
            "do_tong_luong": r(luong), "do_co_cau": r(rev1 - rev0 - gia - luong),
            "ghi_chu": "Khách mới không có giá kỳ trước được tính vào cơ cấu."}


@cmd({"nguyen_nhan": {"Hàng không": 9200, "Giảm giá do trễ": 5400, "Bồi hoàn chất lượng": 3800, "Hủy một phần đơn": 2100, "Khác": 1500}})
def pareto(d):
    """Xếp hạng nguyên nhân và tỷ trọng lũy kế; đánh dấu nhóm tạo ra 80%."""
    items = sorted(d["nguyen_nhan"].items(), key=lambda x: -x[1])
    tot = sum(v for _, v in items)
    need(tot > 0, "Tổng phải lớn hơn 0")
    acc, out = 0, []
    for k, v in items:
        acc += v
        out.append({"nguyen_nhan": k, "gia_tri": v, "ty_trong": pct(v, tot), "luy_ke": pct(acc, tot), "nhom_80": pct(acc - v, tot) < 80})
    return {"tong": tot, "xep_hang": out}


@cmd({"ty_trong": {"A": 46, "B": 18, "C": 12, "D": 9, "E1": 3, "E2": 3, "E3": 3, "E4": 3, "E5": 3}, "nguong_noi_bo": 30})
def tap_trung(d):
    """Mức phụ thuộc khách hàng, thị trường hay nhà cung cấp: tỷ trọng lớn nhất, ba lớn nhất, HHI."""
    v = sorted(d["ty_trong"].values(), reverse=True)
    tot = sum(v)
    need(tot > 0 and min(v) >= 0, "Tỷ trọng phải không âm và tổng lớn hơn 0")
    s = [x / tot * 100 for x in v]
    hhi = sum(x * x for x in s)
    out = {"lon_nhat": r(s[0]), "ba_lon_nhat": r(sum(s[:3])), "hhi_thang_10000": r(hhi, 0), "hhi_thang_1": r(hhi / 10000, 3)}
    if "nguong_noi_bo" in d:
        out["vuot_nguong_noi_bo"] = s[0] > d["nguong_noi_bo"]
    out["mat_doanh_thu_neu_khach_lon_nhat_giam_mot_nua"] = r(s[0] / 2)
    return out


@cmd({"buoc": [["Yêu cầu báo giá", 420], ["Mẫu đã làm", 260], ["Mẫu được duyệt", 150], ["Đơn hàng", 78]]})
def pheu(d):
    """Tỷ lệ chuyển qua từng bước và bước rơi nhiều nhất (mẫu thành đơn PT 02, độ phủ truy xuất PT 42)."""
    b = d["buoc"]
    need(len(b) >= 2 and b[0][1] > 0, "Cần ít nhất hai bước, bước đầu lớn hơn 0")
    out = []
    for i, (k, v) in enumerate(b):
        if i:
            need(v <= b[i - 1][1], f"Bước '{k}' lớn hơn bước trước: hai bước đang đếm khác đơn vị hoặc khác kỳ")
        out.append({"buoc": k, "so_luong": v, "tren_buoc_truoc": None if not i else pct(v, b[i - 1][1]), "tren_buoc_dau": pct(v, b[0][1])})
    ti = min(range(1, len(b)), key=lambda i: b[i][1] / b[i - 1][1] if b[i - 1][1] else 1)
    tu = max(range(1, len(b)), key=lambda i: b[i - 1][1] - b[i][1])
    return {"cac_buoc": out, "ty_le_giu_thap_nhat_o": b[ti][0], "mat_nhieu_don_vi_nhat_o": b[tu][0]}


@cmd({"truoc": 48, "sau": 54, "nhom_doi_chung_truoc": 49, "nhom_doi_chung_sau": 51})
def doi_chung(d):
    """Hiệu quả của một thay đổi (đào tạo, máy mới, đổi lương) so với chuyền đối chứng: chênh lệch của chênh lệch."""
    a, b = d["sau"] - d["truoc"], d["nhom_doi_chung_sau"] - d["nhom_doi_chung_truoc"]
    return {"thay_doi_nhom_ap_dung": r(a), "thay_doi_doi_chung": r(b), "hieu_qua_rieng": r(a - b),
            "ghi_chu": "Không có chuyền đối chứng cùng nhóm hàng thì phần do đổi mã dễ bị gán nhầm cho thay đổi."}


# ---------------- giá, giá thành, lợi nhuận ----------------
@cmd({"phuong_thuc": {"CMT": {"doanh_thu": 220, "trieu_phut": 70.2, "loi_nhuan_gop": 30},
                      "FOB": {"doanh_thu": 640, "trieu_phut": 70.2, "loi_nhuan_gop": 52},
                      "ODM": {"doanh_thu": 140, "trieu_phut": 15.6, "loi_nhuan_gop": 18}}, "chi_phi_moi_phut": 3005})
def co_cau_phuong_thuc(d):
    """Cơ cấu CMT, FOB, ODM theo doanh thu, phút chuẩn và lợi nhuận gộp; lợi nhuận mỗi phút. Doanh thu, lợi nhuận: tỷ đồng."""
    p = d["phuong_thuc"]
    t = {k: sum(x[k] for x in p.values()) for k in ("doanh_thu", "trieu_phut", "loi_nhuan_gop")}
    need(all(x["trieu_phut"] > 0 for x in p.values()), "Phút chuẩn phải lớn hơn 0")
    bq = t["loi_nhuan_gop"] / t["trieu_phut"]
    out, canh_bao = {}, []
    for k, x in p.items():
        lp = x["loi_nhuan_gop"] / x["trieu_phut"]
        out[k] = {"ty_trong_doanh_thu": pct(x["doanh_thu"], t["doanh_thu"], 1), "ty_trong_phut": pct(x["trieu_phut"], t["trieu_phut"], 1),
                  "ty_trong_loi_nhuan": pct(x["loi_nhuan_gop"], t["loi_nhuan_gop"], 1), "loi_nhuan_moi_phut_dong": r(lp * 1000, 0),
                  "so_voi_binh_quan": r(lp / bq) if bq else None}
        if k.upper().startswith("CMT"):
            gia = x["doanh_thu"] * 1000 / x["trieu_phut"]
            out[k]["gia_moi_phut_dong"] = r(gia, 0)
            c = d.get("chi_phi_moi_phut")
            if c and gia < c and x["loi_nhuan_gop"] > 0:
                canh_bao.append(f"{k}: giá {gia:.0f} đồng/phút thấp hơn chi phí {c} đồng/phút nhưng vẫn ghi lợi nhuận gộp dương; kiểm tra bộ phút chuẩn hoặc cách phân bổ chi phí")
    return {"phuong_thuc": out, "canh_bao": canh_bao, "ghi_chu": "Không so biên phần trăm giữa CMT và FOB: doanh thu FOB gồm cả tiền vải."}


@cmd({"gia_gia_cong_usd": 2.6, "smv": 22, "ty_gia": 26000, "chi_phi_moi_phut_dong": 3005})
def gia_moi_phut(d):
    """Giá gia công quy về phút chuẩn (xu và đồng), so với chi phí mỗi phút."""
    need(d["smv"] > 0, "Phút chuẩn (SMV) phải lớn hơn 0")
    xu = d["gia_gia_cong_usd"] / d["smv"] * 100
    dong = xu / 100 * d["ty_gia"]
    out = {"xu_moi_phut": r(xu), "dong_moi_phut": r(dong, 0)}
    if "chi_phi_moi_phut_dong" in d:
        c = d["chi_phi_moi_phut_dong"]
        out.update(bien_moi_phut_dong=r(dong - c, 0), bien_phan_tram=pct(dong - c, dong), gia_san_usd=r(c * d["smv"] / d["ty_gia"], 3))
    return out


@cmd({"so_cong_nhan": 2000, "so_ngay": 26, "phut_moi_ngay": 480, "hieu_suat": 52, "tong_chi_phi_ty": 39, "ty_gia": 26000, "kich_ban_hieu_suat": [45, 50, 55, 60]})
def chi_phi_phut(d):
    """Chi phí mỗi phút chuẩn, giá trị của một điểm hiệu suất và độ nhạy theo hiệu suất (chi phí xưởng giữ nguyên)."""
    need(0 < d["hieu_suat"] <= 120, "Hiệu suất tính bằng phần trăm, trong khoảng 0-120")
    co_mat = d["so_cong_nhan"] * d["so_ngay"] * d["phut_moi_ngay"]
    f = lambda e: d["tong_chi_phi_ty"] * 1e9 / (co_mat * e / 100)
    c = f(d["hieu_suat"])
    out = {"phut_co_mat_trieu": r(co_mat / 1e6), "phut_chuan_lam_ra_trieu": r(co_mat * d["hieu_suat"] / 1e8), "chi_phi_moi_phut_dong": r(c, 0)}
    if d.get("ty_gia"):
        out["chi_phi_moi_phut_xu"] = r(c / d["ty_gia"] * 100)
    out["mot_diem_hieu_suat"] = {"phut_moi_thang": r(co_mat / 100, 0), "tri_gia_trieu_dong": r(co_mat / 100 * c / 1e6, 0)}
    out["do_nhay"] = {str(e): r(f(e), 0) for e in d.get("kich_ban_hieu_suat", [])}
    out["ghi_chu"] = "Chia cho phút chuẩn làm ra, không chia cho phút có mặt."
    return out


@cmd({"gia_ban": 9.10, "so_luong": 12000, "ke_hoach": {"nguyen_phu_lieu": 5.6, "gia_cong": 2.1, "khac": 0.5},
      "thuc_te": {"nguyen_phu_lieu": 5.73, "gia_cong": 2.46, "khac": 0.64}})
def gia_thanh(d):
    """Giá thành thực tế so với bảng giá đã chào, theo khoản mục, trên số lượng xuất. Cùng một đơn vị tiền mỗi sản phẩm."""
    k, t = d["ke_hoach"], d["thuc_te"]
    need(set(k) == set(t), "Hai bảng phải có cùng khoản mục; bảng giá có thể đã bị sửa cấu trúc sau khi chào")
    sk, st, g = sum(k.values()), sum(t.values()), d["gia_ban"]
    diff = {x: round(t[x] - k[x], 4) for x in k}
    return {"gia_thanh_ke_hoach": r(sk, 3), "gia_thanh_thuc_te": r(st, 3), "chenh_lech": r(st - sk, 3), "chenh_lech_phan_tram": pct(st - sk, sk),
            "theo_khoan_muc": dict(sorted(diff.items(), key=lambda x: -x[1])), "bien_ke_hoach": pct(g - sk, g), "bien_thuc_te": pct(g - st, g),
            "tong_mat_ca_don": r((st - sk) * d["so_luong"], 0)}


@cmd({"khach": {"A": {"doanh_thu": 460, "dong_gop": 29.9, "trieu_phut": 78}, "B": {"doanh_thu": 180, "dong_gop": 25.2, "trieu_phut": 40},
                "C": {"doanh_thu": 120, "dong_gop": 13.2, "trieu_phut": 15}}})
def dong_gop(d):
    """Biên đóng góp và đóng góp mỗi phút theo khách; báo khi hai cách xếp hạng khác nhau. Tiền: tỷ đồng."""
    rows = []
    for k, x in d["khach"].items():
        need(x["trieu_phut"] > 0 and x["doanh_thu"] > 0, f"Khách {k}: doanh thu và phút phải lớn hơn 0")
        rows.append({"khach": k, "bien_dong_gop": pct(x["dong_gop"], x["doanh_thu"]), "dong_gop_moi_phut_dong": r(x["dong_gop"] * 1000 / x["trieu_phut"], 0)})
    a = [x["khach"] for x in sorted(rows, key=lambda x: -x["bien_dong_gop"])]
    b = [x["khach"] for x in sorted(rows, key=lambda x: -x["dong_gop_moi_phut_dong"])]
    return {"khach": rows, "xep_theo_bien": a, "xep_theo_moi_phut": b, "hai_cach_khac_nhau": a != b,
            "ghi_chu": "Chuyền đã kín thì chọn đơn theo đóng góp mỗi phút; chuyền còn trống thì đơn đóng góp dương vẫn đáng nhận."}


@cmd({"fob": 9.10, "thue_mfn": 16.5, "thue_bo_sung_hien_tai": 12.5, "kich_ban": [20, 35]})
def thue_nhap_khau(d):
    """Giá sau thuế tại Mỹ theo kịch bản và mức giảm FOB cần có để giữ nguyên giá sau thuế."""
    f, m, h = d["fob"], d["thue_mfn"] / 100, d["thue_bo_sung_hien_tai"] / 100
    base = f * (1 + m + h)
    out = []
    for s in d["kich_ban"]:
        x = 1 + m + s / 100
        out.append({"thue_bo_sung": s, "tong_thue": r(m * 100 + s, 1), "gia_sau_thue": r(f * x), "tang_so_voi_hien_tai": r(f * x - base),
                    "fob_can_co": r(base / x), "giam_fob_phan_tram": r((1 - base / x / f) * 100, 1)})
    return {"hien_tai": {"tong_thue": r((m + h) * 100, 1), "gia_sau_thue": r(base)}, "kich_ban": out,
            "ghi_chu": "Cộng hai mức thuế trên cùng giá FOB, chưa gồm cước, bảo hiểm, phí. Thuế tối huệ quốc tra theo đúng mã HS."}


# ---------------- nguyên phụ liệu ----------------
@cmd({"dinh_muc_ky_thuat": 1.42, "vai_xuat_kho": 30400, "vai_tra_lai": 600, "san_pham_cat_dat": 20000, "gia_vai": 50000,
      "nguyen_nhan_met_moi_sp": {"Khổ vải hẹp": 0.028, "Hao đầu tấm": 0.021, "Thay thân lỗi": 0.014, "Vải lẻ cuối cây": 0.007}})
def dinh_muc(d):
    """Định mức thực tế, phần vượt, thành tiền và phần chưa giải thích được."""
    need(d["san_pham_cat_dat"] > 0 and d["vai_tra_lai"] <= d["vai_xuat_kho"], "Vải trả lại không thể nhiều hơn vải xuất kho")
    k = d["dinh_muc_ky_thuat"]
    t = (d["vai_xuat_kho"] - d["vai_tra_lai"]) / d["san_pham_cat_dat"]
    out = {"dinh_muc_thuc_te": r(t, 3), "vuot_moi_sp": r(t - k, 3), "vuot_phan_tram": pct(t - k, k), "gia_tri_vuot": r((t - k) * d["san_pham_cat_dat"] * d["gia_vai"], 0)}
    ng = d.get("nguyen_nhan_met_moi_sp")
    if ng and t != k:
        out["ty_trong_nguyen_nhan"] = {a: pct(b, t - k, 1) for a, b in ng.items()}
        out["chua_giai_thich"] = r(t - k - sum(ng.values()), 4)
    if t < k * 0.97:
        out["canh_bao"] = "Thấp hơn định mức quá 3%: kiểm tra phiếu xuất thiếu hoặc đếm trùng sản phẩm cắt"
    return out


@cmd({"hang": {"Hạng 1": [62, 78], "Hạng 2": [54, 71], "Hạng 3": [47, 62]}})
def hieu_suat_cat(d):
    """Giá da hoặc vải trên phần dùng được. Mỗi hạng: [giá mua, hiệu suất cắt %]."""
    o = {}
    for k, (g, h) in d["hang"].items():
        need(0 < h <= 100, f"{k}: hiệu suất cắt phải trong khoảng 0-100")
        o[k] = r(g / (h / 100), 1)
    return {"gia_tren_phan_dung_duoc": o, "re_nhat": min(o, key=o.get), "chenh_cao_thap_phan_tram": pct(max(o.values()) - min(o.values()), max(o.values()))}


# ---------------- năng lực, chuyền ----------------
@cmd({"thang": {"T4": [13.0, 13.9], "T5": [12.5, 14.4], "T6": [13.0, 9.6]}, "nguong_tren": 105, "nguong_duoi": 85})
def nang_luc(d):
    """Mức lấp đầy theo tháng. Mỗi tháng: [năng lực, đơn đã nhận], cùng đơn vị phút chuẩn."""
    o = {}
    for k, (n, x) in d["thang"].items():
        need(n > 0, f"{k}: năng lực phải lớn hơn 0")
        l = x / n * 100
        o[k] = {"lap_day": r(l, 0), "du_hoac_thieu": r(n - x), "doc": "quá năng lực" if l > d.get("nguong_tren", 105) else "còn trống nhiều" if l < d.get("nguong_duoi", 85) else "trong ngưỡng"}
    tn, tx = sum(v[0] for v in d["thang"].values()), sum(v[1] for v in d["thang"].values())
    return {"thang": o, "ca_ky": {"lap_day": pct(tx, tn, 1), "du_hoac_thieu": r(tn - tx)}, "ghi_chu": "Chuyền áo thun không bù được cho chuyền áo khoác: làm riêng cho từng nhóm chuyền."}


@cmd({"chuyen": {"05": {"san_luong": 720, "smv": 22, "cong_nhan": 50, "phut_lam_viec": 480}, "27": {"san_luong": 425, "smv": 22, "cong_nhan": 50, "phut_lam_viec": 480, "phut_dung_ngoai_chuyen": 2400}}})
def hieu_suat_chuyen(d):
    """Hiệu suất trên phút có mặt và trên phút có việc (trừ dừng do thiếu vải, hỏng máy). Sản lượng không tính hàng sửa lần hai."""
    o, sm, sp = {}, 0, 0
    for k, x in d["chuyen"].items():
        cm = x["cong_nhan"] * x["phut_lam_viec"]
        dg = x.get("phut_dung_ngoai_chuyen", 0)
        need(cm > 0 and 0 <= dg < cm, f"Chuyền {k}: phút dừng phải nhỏ hơn phút có mặt")
        m = x["san_luong"] * x["smv"]
        need(m / cm <= 1.3, f"Chuyền {k}: hiệu suất trên 130%, gần như chắc chắn phút chuẩn đặt rộng hoặc thiếu người trong chấm công")
        o[k] = {"hieu_suat": pct(m, cm, 1), "hieu_suat_khi_co_viec": pct(m, cm - dg, 1)}
        sm += m
        sp += cm
    return {"chuyen": o, "toan_bo_co_trong_so": pct(sm, sp, 1), "ghi_chu": "Bình quân có trọng số theo phút có mặt, không lấy trung bình cộng các chuyền."}


@cmd({"giay": {"Ráp vai": 42, "Vắt sổ": 48, "Tra cổ": 39, "Tra tay": 63, "Ráp sườn": 51, "Lên lai": 36, "Thùa, đính": 46, "Kiểm": 44}, "nhip_muc_tieu": 54})
def can_bang_chuyen(d):
    """Công đoạn thắt cổ chai, sản lượng tối đa mỗi giờ, mức cân bằng. Thời gian đã chia cho số người ở công đoạn."""
    g = d["giay"]
    need(len(g) > 1 and min(g.values()) > 0, "Cần từ hai công đoạn, thời gian lớn hơn 0")
    mx = max(g.values())
    out = {"that_co_chai": max(g, key=g.get), "giay_cham_nhat": mx, "san_luong_toi_da_gio": r(3600 / mx, 1), "tong_giay": sum(g.values()), "muc_can_bang": pct(sum(g.values()), len(g) * mx, 1)}
    if "nhip_muc_tieu" in d:
        out.update(san_luong_muc_tieu_gio=r(3600 / d["nhip_muc_tieu"], 1), vuot_nhip=[k for k, v in g.items() if v > d["nhip_muc_tieu"]])
    return out


@cmd({"hieu_suat_ngay": [22, 30, 37, 43, 48, 52, 54, 55, 56, 56], "on_dinh": 56, "cong_nhan": 50, "phut_moi_ngay": 480, "chi_phi_moi_phut": 3005, "so_luong": [1000, 10000]})
def hoc_viec(d):
    """Phút chuẩn mất khi đổi mã, ngày đạt 95% mức ổn định và chi phí học việc mỗi sản phẩm theo quy mô đơn."""
    o, h = d["on_dinh"], d["hieu_suat_ngay"]
    pm = d["cong_nhan"] * d["phut_moi_ngay"]
    mat = sum(max(o - x, 0) / 100 * pm for x in h)
    ng = next((i + 1 for i, x in enumerate(h) if x >= .95 * o), None)
    tien = mat * d["chi_phi_moi_phut"]
    out = {"phut_chuan_mat": r(mat, 0), "tri_gia_trieu_dong": r(tien / 1e6, 1), "ngay_dat_95": ng, "chi_phi_moi_sp": {str(q): r(tien / q, 0) for q in d.get("so_luong", [])}}
    if ng is None:
        out["canh_bao"] = "Mã kết thúc trước khi ổn định: dùng mức ổn định của mã cùng nhóm"
    return out


@cmd({"khau": {"Chờ sau cắt": 5200, "Trong chuyền may": 9600, "Hoàn thiện": 3200, "Chờ kiểm": 2000}, "san_luong_ngay": 2000, "phut_gia_cong": 22, "phut_moi_ngay": 480})
def ban_thanh_pham(d):
    """Số ngày hàng dở từng khâu và thời gian xuyên suốt theo định luật Little."""
    q = d["san_luong_ngay"]
    need(q > 0, "Sản lượng ngày phải lớn hơn 0")
    n = {k: r(v / q, 1) for k, v in d["khau"].items()}
    t = sum(d["khau"].values()) / q
    out = {"ngay_theo_khau": n, "thoi_gian_xuyen_suot_ngay": r(t, 1), "lau_nhat_o": max(n, key=n.get)}
    if "phut_gia_cong" in d:
        out["ty_le_thoi_gian_tao_gia_tri"] = pct(d["phut_gia_cong"], t * d.get("phut_moi_ngay", 480))
    return out


@cmd({"chuyen": {"1": [1350, 100, 10], "4": [940, 100, 10]}, "muc_tieu": 1.25})
def pph(d):
    """Năng suất chuyền giày, đôi trên người mỗi giờ. Mỗi chuyền: [số đôi, số người, số giờ]; phạm vi người phải giống nhau."""
    o = {k: s / (n * h) for k, (s, n, h) in d["chuyen"].items()}
    m = d["muc_tieu"]
    return {"pph": {k: r(v) for k, v in o.items()}, "so_voi_muc_tieu": {k: pct(v, m, 0) for k, v in o.items()},
            "tang_san_luong_neu_deu_bang_chuyen_tot_nhat": pct(max(o.values()) - sum(o.values()) / len(o), sum(o.values()) / len(o), 0)}


# ---------------- chất lượng ----------------
@cmd({"san_pham_kiem": 12500, "loi": {"Đứt chỉ, bỏ mũi": 310, "Lệch đường may": 245, "Bẩn, dính dầu": 140, "Nhăn": 105, "Sót công đoạn": 80, "Khác": 70}, "san_pham_co_loi": 800})
def dhu(d):
    """Số lỗi trên 100 sản phẩm (DHU), tỷ lệ sản phẩm lỗi và Pareto theo loại lỗi."""
    n, t = d["san_pham_kiem"], sum(d["loi"].values())
    need(n > 0, "Số sản phẩm kiểm phải lớn hơn 0")
    out = {"dhu": r(t / n * 100, 1), "tong_loi": t}
    if "san_pham_co_loi" in d:
        need(d["san_pham_co_loi"] <= t, "Sản phẩm có lỗi nhiều hơn tổng số lỗi: đang ghi lẫn hai cách đếm")
        need(d["san_pham_co_loi"] <= n, "Sản phẩm có lỗi nhiều hơn số kiểm")
        out["ty_le_san_pham_loi"] = pct(d["san_pham_co_loi"], n)
    out["xep_hang"] = pareto({"nguyen_nhan": d["loi"]})["xep_hang"] if t else []
    return out


@cmd({"san_luong": 200000, "dat_lan_dau": 87.0, "loai_b": 1.6, "phut_sua": 6, "chi_phi_moi_phut": 3005, "dat_lan_dau_muc_tieu": 94.0, "loai_b_muc_tieu": 0.9})
def chi_phi_sua(d):
    """Chi phí sửa hàng mỗi tháng và ngân sách cải tiến nếu đạt mức mục tiêu."""
    f = lambda a, b: d["san_luong"] * (100 - a - b) / 100 * d["phut_sua"] * d["chi_phi_moi_phut"] / 1e6
    sua = 100 - d["dat_lan_dau"] - d["loai_b"]
    need(sua >= 0, "Tỷ lệ đạt lần đầu cộng loại B vượt 100%")
    out = {"ty_le_phai_sua": r(sua, 1), "chi_phi_sua_trieu_dong": r(f(d["dat_lan_dau"], d["loai_b"]), 0)}
    if "dat_lan_dau_muc_tieu" in d:
        m = f(d["dat_lan_dau_muc_tieu"], d.get("loai_b_muc_tieu", d["loai_b"]))
        out.update(chi_phi_o_muc_tieu=r(m, 0), tiet_kiem_trieu_dong=r(f(d["dat_lan_dau"], d["loai_b"]) - m, 0))
    return out


# ISO 2859-1, kiểm thường, bậc II, lấy mẫu một lần: (cỡ lô tối đa, cỡ mẫu, số chấp nhận theo AQL)
AQL = [(280, 32, {1.5: 1, 2.5: 2, 4.0: 3}), (500, 50, {1.5: 2, 2.5: 3, 4.0: 5}), (1200, 80, {1.5: 3, 2.5: 5, 4.0: 7}), (3200, 125, {1.5: 5, 2.5: 7, 4.0: 10}),
       (10000, 200, {1.5: 7, 2.5: 10, 4.0: 14}), (35000, 315, {1.5: 10, 2.5: 14, 4.0: 21}), (150000, 500, {1.5: 14, 2.5: 21})]


@cmd({"co_lo": 5000, "aql": 2.5, "san_pham_loi_nang": 9, "ty_le_loi_thuc": 4})
def aql(d):
    """Cỡ mẫu, số chấp nhận theo ISO 2859-1 (bậc II, kiểm thường) và xác suất lô đạt nếu biết tỷ lệ lỗi thật."""
    L, a = d["co_lo"], float(d["aql"])
    need(151 <= L <= 150000, "Bảng rút gọn chỉ có lô 151-150.000; ngoài khoảng này tra bảng gốc của tiêu chuẩn")
    n, ac = next((n, t.get(a)) for m, n, t in AQL if L <= m)
    need(ac is not None, "Bảng rút gọn chỉ có AQL 1,5; 2,5; 4,0 (lô trên 35.000 không có 4,0); tra bảng gốc")
    out = {"co_mau": n, "so_chap_nhan": ac, "so_bac_bo": ac + 1}
    if "san_pham_loi_nang" in d:
        need(d["san_pham_loi_nang"] <= n, "Số sản phẩm lỗi nhiều hơn cỡ mẫu")
        out["ket_qua"] = "đạt" if d["san_pham_loi_nang"] <= ac else "không đạt"
    if "ty_le_loi_thuc" in d:
        p = d["ty_le_loi_thuc"] / 100
        out["xac_suat_lo_dat"] = r(sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(ac + 1)) * 100, 1)
    out["ghi_chu"] = "Đếm sản phẩm có lỗi, không đếm số lỗi. Hợp đồng của khách có thể dùng bậc kiểm khác."
    return out


# ---------------- giao hàng, hải quan, xuất xứ ----------------
@cmd({"dung_han": 89, "du_so_luong": 97, "du_ho_so": 94, "ky_truoc": {"dung_han": 96, "du_so_luong": 97, "du_ho_so": 94}})
def giao_tron_ven(d):
    """OTIF và tỷ lệ giao trọn vẹn (thêm đủ hồ sơ). Tỷ lệ sau tính trên số lô đã đạt điều kiện trước."""
    ks = ("dung_han", "du_so_luong", "du_ho_so")

    def f(x):
        need(all(0 <= x[k] <= 100 for k in ks), "Tỷ lệ phải trong khoảng 0-100")
        return x[ks[0]] * x[ks[1]] / 100, x[ks[0]] * x[ks[1]] * x[ks[2]] / 1e4
    o, t = f(d)
    out = {"otif": r(o, 1), "giao_tron_ven": r(t, 1), "yeu_nhat": min(ks, key=lambda k: d[k])}
    if "ky_truoc" in d:
        o0, t0 = f(d["ky_truoc"])
        out.update(otif_ky_truoc=r(o0, 1), giao_tron_ven_ky_truoc=r(t0, 1), thay_doi_diem={k: r(d[k] - d["ky_truoc"][k], 1) for k in ks})
    return out


@cmd({"dat": 10000, "cat": 10300, "xuat": 9950, "mat": {"Lỗi cắt, thân vải": 70, "Hỏng khi may": 120, "Loại B": 90, "Thiếu không rõ lý do": 40, "Dư cỡ": 30}})
def cat_xuat(d):
    """Tỷ lệ cắt - xuất, đặt - xuất, cắt dư và phần mất chưa ghi nhận."""
    need(d["xuat"] <= d["cat"], "Xuất nhiều hơn cắt: có hàng tồn cũ hoặc hàng gia công ngoài trộn vào đơn")
    t = sum(d["mat"].values())
    return {"cat_xuat": pct(d["xuat"], d["cat"], 1), "dat_xuat": pct(d["xuat"], d["dat"], 1), "cat_du": pct(d["cat"] - d["dat"], d["dat"], 1),
            "mat_tong": d["cat"] - d["xuat"], "mat_da_ghi_nhan": t, "chua_ghi_nhan": d["cat"] - d["xuat"] - t, "lon_nhat": max(d["mat"], key=d["mat"].get)}


@cmd({"ton_dau": 60, "nhap": 460, "dung_theo_dinh_muc": 452, "phe_lieu_da_khai": 9.5, "ton_cuoi_thuc_te": 48.5})
def quyet_toan(d):
    """Chênh lệch nguyên liệu khi đối chiếu quyết toán hải quan và mức sai định mức đủ để giải thích."""
    t = d["ton_dau"] + d["nhap"]
    c = t - d["dung_theo_dinh_muc"] - d["phe_lieu_da_khai"] - d["ton_cuoi_thuc_te"]
    need(t > 0, "Tổng lượng có trong kỳ phải lớn hơn 0")
    return {"tong_co_trong_ky": r(t), "chenh_lech": r(c), "chenh_lech_phan_tram": pct(c, t, 1), "dinh_muc_thuc_cao_hon_phan_tram": pct(c, d["dung_theo_dinh_muc"], 1),
            "doc": "Dương: sổ sách còn mà kho không có, là chiều rủi ro cao" if c > 0 else "Âm: kho nhiều hơn sổ, kiểm tra định mức khai cao hoặc hàng nhập chưa ghi",
            "ghi_chu": "Kiểm tra đơn vị mét, kg, m² giữa kho và tờ khai trước khi kết luận."}


@cmd({"thi_truong": {"EU": {"kim_ngach": 100, "da_huong": 48, "dat_thieu_ho_so": 22, "thue_thuong": 12, "thue_uu_dai": 0}}})
def uu_dai(d):
    """Tỷ lệ tận dụng ưu đãi, phần bỏ lỡ vì thiếu hồ sơ và tiền thuế tương ứng. Tỷ trọng tính bằng %."""
    o = {}
    for k, x in d["thi_truong"].items():
        kq = 100 - x["da_huong"] - x["dat_thieu_ho_so"]
        need(kq >= 0, f"{k}: tổng tỷ trọng vượt 100%")
        bo = x["kim_ngach"] * x["dat_thieu_ho_so"] / 100
        o[k] = {"da_huong": x["da_huong"], "bo_lo_vi_ho_so": x["dat_thieu_ho_so"], "khong_dat_quy_tac": r(kq), "kim_ngach_bo_lo": r(bo), "thue_co_the_tiet_kiem": r(bo * (x["thue_thuong"] - x["thue_uu_dai"]) / 100),
                "viec_can_lam": "hồ sơ, chứng từ" if x["dat_thieu_ho_so"] >= kq else "nguồn vải, chọn nhà cung cấp"}
    return {"thi_truong": o, "ghi_chu": "Người nhập khẩu là bên trả thuế: lợi ích chỉ về nhà máy khi đưa vào đàm phán giá."}


# ---------------- lao động ----------------
@cmd({"nguoi": {"NV001": {"thang": 38, "luy_ke_nam": 190}, "NV002": {"thang": 52, "luy_ke_nam": 280}}, "ap_dung_300_gio": True})
def lam_them(d):
    """Người vượt hoặc sắp chạm giới hạn làm thêm giờ. Lũy kế gồm cả tháng này. Dùng mã nhân viên, không dùng tên."""
    b = bool(d.get("ap_dung_300_gio"))
    gt, gn = (60, 300) if b else (40, 200)
    o, vt, vn, sap = {}, [], [], []
    for k, x in d["nguoi"].items():
        need(x["luy_ke_nam"] >= x["thang"], f"{k}: lũy kế năm nhỏ hơn giờ của tháng")
        c = gn - x["luy_ke_nam"]
        o[k] = {"con_lai_nam": c}
        if x["thang"] > gt:
            vt.append(k)
        if c < 0:
            vn.append(k)
        elif c < 20:
            sap.append(k)
    return {"gioi_han": {"thang": gt, "nam": gn}, "nguoi": o, "vuot_thang": vt, "vuot_nam": vn, "con_duoi_20_gio": sap, "ty_le_vuot_thang": pct(len(vt), len(o), 1),
            "ghi_chu": "Mức 60 giờ/tháng, 300 giờ/năm chỉ dùng khi đủ điều kiện và người lao động đồng ý; quy tắc của khách có thể chặt hơn. Xác nhận với bộ phận pháp lý."}


LUONG_GIO_2027 = {"I": 27400, "II": 24400, "III": 21400, "IV": 19400}


@cmd({"vung": "I", "luong_san_pham_gio": {"Công nhân mới": 21500, "Thợ trung bình": 31200, "Thợ giỏi": 42800}, "so_nguoi": {"Công nhân mới": 200}, "gio_chuan_thang": 208})
def bu_luong(d):
    """Phần bù khi lương sản phẩm mỗi giờ thấp hơn lương tối thiểu giờ (mức từ 1/1/2027)."""
    m = d.get("luong_toi_thieu_gio") or LUONG_GIO_2027.get(str(d.get("vung")))
    need(m, "Cần vùng I, II, III, IV hoặc luong_toi_thieu_gio")
    o, tong = {}, 0
    for k, v in d["luong_san_pham_gio"].items():
        b = max(0, m - v)
        o[k] = {"bu_moi_gio": b, "cao_hon_san": v - m}
        tong += b * d.get("so_nguoi", {}).get(k, 0) * d.get("gio_chuan_thang", 208)
    return {"luong_toi_thieu_gio": m, "nhom": o, "tong_bu_thang_trieu_dong": r(tong / 1e6, 1), "ghi_chu": "Chỉ tính trong giờ chuẩn; gộp giờ làm thêm vào sẽ che mất phần thiếu."}


# ---------------- tài chính ----------------
@cmd({"phuong_thuc": {"CMT": [12, 35, 8], "FOB": [62, 48, 35], "ODM": [88, 60, 40]}, "doanh_thu_nam_ty": {"FOB": 640}})
def chu_ky_tien(d):
    """Chu kỳ tiền mặt. Mỗi nhóm: [ngày tồn kho, ngày phải thu, ngày phải trả]."""
    o = {}
    for k, (a, b, c) in d["phuong_thuc"].items():
        n = a + b - c
        o[k] = {"chu_ky_ngay": n}
        q = d.get("doanh_thu_nam_ty", {}).get(k)
        if q:
            o[k]["von_uoc_can_ty"] = r(q * n / 365, 1)
    return {"nhom": o, "ghi_chu": "Vốn ước tính theo doanh thu là mức trần gần đúng; chính xác thì tính tồn kho và phải trả theo giá vốn."}


@cmd({"usd_vao_trieu": 38, "usd_ra_trieu": 19, "ty_gia": 26000, "bien_dong": [-3, -1, 1, 3], "ty_le_phong_ve": 50})
def ty_gia(d):
    """Vị thế ròng USD và lãi lỗ tỷ giá theo kịch bản, có và không phòng vệ. Kết quả: tỷ đồng."""
    v = d["usd_vao_trieu"] - d["usd_ra_trieu"]
    h = d.get("ty_le_phong_ve", 0) / 100
    need(0 <= h <= 1, "Tỷ lệ phòng vệ trên 100% là đầu cơ, không còn là phòng vệ")
    ty = v * d["ty_gia"] / 1000
    return {"vi_the_rong_trieu_usd": r(v), "vi_the_rong_ty_dong": r(ty, 1), "kich_ban": {f"{b:+g}%": {"khong_phong_ve": r(ty * b / 100, 1), "phong_ve": r(ty * (1 - h) * b / 100, 1)} for b in d["bien_dong"]}}


@cmd({"nang_luc_trieu_phut": 13, "gia_moi_phut": 3120, "bien_doi_moi_phut": 620, "co_dinh_ty": 30.9, "kich_ban_lap_day": [80, 90, 100, 110], "don_gia_thap": 2000})
def hoa_von(d):
    """Mức lấp đầy hòa vốn, lợi nhuận tháng theo mức lấp đầy và có nên nhận đơn giá thấp."""
    g = d["gia_moi_phut"] - d["bien_doi_moi_phut"]
    need(g > 0, "Giá không đủ bù chi phí biến đổi: càng làm càng lỗ, không có điểm hòa vốn")
    n = d["nang_luc_trieu_phut"]
    hv = d["co_dinh_ty"] * 1000 / g
    out = {"dong_gop_moi_phut": g, "phut_hoa_von_trieu": r(hv), "lap_day_hoa_von": pct(hv, n, 1), "muoi_diem_lap_day_ty": r(n * .1 * g / 1000),
           "loi_nhuan_ty": {str(k): r(n * k / 100 * g / 1000 - d["co_dinh_ty"], 1) for k in d.get("kich_ban_lap_day", [])}}
    if "don_gia_thap" in d:
        x = d["don_gia_thap"] - d["bien_doi_moi_phut"]
        out["don_gia_thap"] = {"dong_gop_moi_phut": x, "chuyen_con_trong": "giảm lỗ, có thể nhận" if x > 0 else "không nhận", "chuyen_da_kin": f"mất {g - x} đồng mỗi phút so với đơn giá thường"}
    return out


@cmd({"thang": [[8.0, 398], [9.6, 430], [10.5, 452], [11.3, 468], [12.5, 497], [13.0, 505], [11.0, 522]], "nguong_lech_phan_tram": 8})
def dien_nen(d):
    """Điện nền và điện theo sản lượng bằng hồi quy, tìm tháng bất thường. Mỗi tháng: [triệu phút chuẩn, MWh]."""
    p = d["thang"]
    need(len(p) >= 5, "Cần ít nhất năm tháng")

    def fit(q):
        n = len(q)
        mx, my = sum(x for x, _ in q) / n, sum(y for _, y in q) / n
        s = sum((x - mx) ** 2 for x, _ in q)
        need(s > 0, "Sản lượng các tháng bằng nhau, không tách được điện nền")
        b = sum((x - mx) * (y - my) for x, y in q) / s
        return my - b * mx, b
    # bỏ lần lượt từng tháng, tháng nào lệch xa đường của các tháng còn lại là bất thường
    ng, bt = d.get("nguong_lech_phan_tram", 8), []
    for i, (x, y) in enumerate(p):
        a, b = fit(p[:i] + p[i + 1:])
        if abs(y / (a + b * x) - 1) * 100 > ng:
            bt.append(i)
    sach = [q for i, q in enumerate(p) if i not in bt]
    a, b = fit(sach if len(sach) >= 4 else p)
    return {"dien_nen_mwh": r(a, 0), "mwh_moi_trieu_phut": r(b, 1), "ty_trong_nen_o_san_luong_binh_quan": pct(a, a + b * sum(x for x, _ in p) / len(p), 0),
            "thang_bat_thuong": [{"thu_tu": i + 1, "thuc_te": p[i][1], "ky_vong": r(a + b * p[i][0], 0), "lech_phan_tram": pct(p[i][1] - a - b * p[i][0], a + b * p[i][0], 0)} for i in bt]}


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
    raw = sys.argv[2] if len(sys.argv) > 2 else json.dumps(ex)
    try:
        d = json.load(open(raw[1:], encoding="utf-8")) if raw.startswith("@") else json.loads(raw)
    except ValueError as e:
        raise InputError(f"JSON không hợp lệ: {e}")
    try:
        print(json.dumps(f(d), ensure_ascii=False, indent=2))
    except KeyError as e:
        raise InputError(f"Thiếu trường {e}; ví dụ đầu vào: {json.dumps(ex, ensure_ascii=False)}")


if __name__ == "__main__":
    try:
        main()
    except InputError as e:
        print(json.dumps({"loi": str(e)}, ensure_ascii=False))
        sys.exit(2)
