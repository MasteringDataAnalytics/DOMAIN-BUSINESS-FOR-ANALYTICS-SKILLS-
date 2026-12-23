#!/usr/bin/env python3
"""Công cụ tính chỉ số phân tích dữ liệu ngành Sản xuất (skill domain-industry-sanxuat).

Cách dùng:
  python3 scripts/mfg_metrics.py list                 # liệt kê lệnh kèm ví dụ đầu vào
  python3 scripts/mfg_metrics.py <lệnh> '<json>'      # chạy một lệnh, đầu vào JSON
  python3 scripts/mfg_metrics.py <lệnh> @file.json    # đầu vào từ file

Kết quả in ra JSON. Đầu vào vô lý thì báo lỗi kèm lý do: đó là tín hiệu về dữ liệu,
hãy tìm nguyên nhân thay vì sửa số cho chạy được.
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


def pct(a, b):
    return None if not b else round(a / b * 100, 2)


def r(x, d=2):
    return None if x is None else round(x, d)


# ---------------- lệnh dùng chung ----------------
@cmd({"ky_truoc": {"A": [100, 50], "B": [200, 30]}, "ky_nay": {"A": [110, 48], "B": [180, 33]}})
def gia_luong_co_cau(d):
    """Tách thay đổi doanh thu thành phần do giá, do tổng lượng và do cơ cấu. Mỗi nhóm: [lượng, giá]."""
    p0, p1 = d["ky_truoc"], d["ky_nay"]
    keys = sorted(set(p0) | set(p1))
    q0t = sum(p0.get(k, [0, 0])[0] for k in keys)
    q1t = sum(p1.get(k, [0, 0])[0] for k in keys)
    need(q0t > 0, "Tổng lượng kỳ trước phải lớn hơn 0")
    rev0 = sum(p0.get(k, [0, 0])[0] * p0.get(k, [0, 0])[1] for k in keys)
    rev1 = sum(p1.get(k, [0, 0])[0] * p1.get(k, [0, 0])[1] for k in keys)
    gia = sum(p1.get(k, [0, 0])[0] * (p1.get(k, [0, 0])[1] - p0.get(k, [0, p1.get(k, [0, 0])[1]])[1]) for k in keys)
    luong = (q1t - q0t) * (rev0 / q0t)
    co_cau = rev1 - rev0 - gia - luong
    return {"doanh_thu_truoc": r(rev0), "doanh_thu_nay": r(rev1), "chenh_lech": r(rev1 - rev0),
            "do_gia": r(gia), "do_tong_luong": r(luong), "do_co_cau": r(co_cau),
            "ghi_chu": "Nhóm mới không có giá kỳ trước được tính vào cơ cấu."}


@cmd({"nguyen_nhan": {"Hỏng máy": 42, "Thiếu vật tư": 25, "Đổi khuôn": 18, "Khác": 9}})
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


@cmd({"ty_trong": {"NCC A": 45, "NCC B": 30, "NCC C": 25}})
def tap_trung(d):
    """Mức tập trung: tỷ trọng lớn nhất, ba lớn nhất và HHI (thang 0-10.000)."""
    v = sorted(d["ty_trong"].values(), reverse=True)
    tot = sum(v)
    need(tot > 0, "Tổng phải lớn hơn 0")
    s = [x / tot * 100 for x in v]
    hhi = sum(x * x for x in s)
    muc = "thấp" if hhi < 1000 else ("trung bình" if hhi < 1800 else "cao")
    return {"lon_nhat": r(s[0]), "ba_lon_nhat": r(sum(s[:3])), "hhi": r(hhi, 0), "muc_tap_trung": muc,
            "ghi_chu": "Mốc 1.000 và 1.800 theo hướng dẫn sáp nhập của Mỹ năm 2023; chỉ dùng làm mốc đọc nhanh."}


@cmd({"von": 1000, "dong_tien": [250, 300, 300, 300, 250], "lai_suat": 10})
def dau_tu(d):
    """NPV, IRR và thời gian hoàn vốn giản đơn của một khoản đầu tư."""
    c0, cf, i = d["von"], d["dong_tien"], d["lai_suat"] / 100
    need(c0 > 0 and cf, "Cần vốn đầu tư và dòng tiền các năm")
    npv = -c0 + sum(x / (1 + i) ** (t + 1) for t, x in enumerate(cf))

    def f(rate):
        return -c0 + sum(x / (1 + rate) ** (t + 1) for t, x in enumerate(cf))
    lo, hi, irr = -0.99, 5.0, None
    if f(lo) * f(hi) < 0:
        for _ in range(200):
            mid = (lo + hi) / 2
            if f(lo) * f(mid) <= 0:
                hi = mid
            else:
                lo = mid
        irr = mid * 100
    acc, pb = 0, None
    for t, x in enumerate(cf):
        if acc + x >= c0:
            pb = t + (c0 - acc) / x if x else None
            break
        acc += x
    return {"npv": r(npv), "irr_phan_tram": r(irr), "hoan_von_nam": r(pb)}


@cmd({"truoc": 120, "sau": 96, "nhom_doi_chung_truoc": 118, "nhom_doi_chung_sau": 110})
def doi_chung(d):
    """Hiệu quả của một thay đổi so với nhóm đối chứng (chênh lệch của chênh lệch)."""
    a = d["sau"] - d["truoc"]
    b = d["nhom_doi_chung_sau"] - d["nhom_doi_chung_truoc"]
    return {"thay_doi_nhom_ap_dung": r(a), "thay_doi_doi_chung": r(b), "hieu_qua_rieng": r(a - b),
            "hieu_qua_phan_tram": pct(a - b, d["truoc"]),
            "ghi_chu": "Không có nhóm đối chứng thì phần thay đổi chung (mùa vụ, thị trường) bị gán nhầm cho thay đổi."}


@cmd({"gia_tri": [100, 104, 99, 120, 130, 98, 101, 97, 103, 125, 140, 105]})
def chi_so_mua_vu(d):
    """Chỉ số mùa vụ = giá trị từng kỳ / bình quân các kỳ × 100."""
    v = d["gia_tri"]
    need(len(v) >= 2, "Cần ít nhất hai kỳ")
    m = sum(v) / len(v)
    return {"binh_quan": r(m), "chi_so": [r(x / m * 100, 1) for x in v],
            "dinh": v.index(max(v)) + 1, "day": v.index(min(v)) + 1}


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
    d = json.load(open(raw[1:], encoding="utf-8")) if raw.startswith("@") else json.loads(raw)
    print(json.dumps(f(d), ensure_ascii=False, indent=2))


# ---------------- lệnh riêng của ngành ----------------
@cmd({"thoi_gian_ke_hoach_phut": 960, "dung_may_phut": 150, "chu_ky_ly_tuong_giay": 30, "tong_san_pham": 1400, "san_pham_dat": 1330})
def oee(d):
    """OEE = Khả dụng × Hiệu suất × Chất lượng; chỉ ra thành phần kéo xuống nhiều nhất."""
    plan, stop = d["thoi_gian_ke_hoach_phut"], d["dung_may_phut"]
    need(0 <= stop < plan, "Thời gian dừng phải nhỏ hơn thời gian kế hoạch")
    run = plan - stop
    A = run / plan
    P = d["chu_ky_ly_tuong_giay"] * d["tong_san_pham"] / (run * 60)
    need(P <= 1.05, "Hiệu suất trên 100%: chu kỳ lý tưởng đặt sai hoặc sản lượng ghi thừa")
    need(0 <= d["san_pham_dat"] <= d["tong_san_pham"], "Sản phẩm đạt phải nằm trong 0 và tổng sản phẩm")
    Q = d["san_pham_dat"] / d["tong_san_pham"]
    mat = {"kha_dung": 1 - A, "hieu_suat": 1 - min(P, 1), "chat_luong": 1 - Q}
    return {"kha_dung": pct(A, 1), "hieu_suat": pct(P, 1), "chat_luong": pct(Q, 1), "oee": pct(A * P * Q, 1),
            "keo_xuong_nhieu_nhat": max(mat, key=mat.get)}


@cmd({"san_luong_thuc_te": 8200, "cong_suat_thiet_ke": 12000, "cong_suat_kha_dung": 10000})
def cong_suat(d):
    """Mức sử dụng công suất so với thiết kế và so với khả dụng (sau bảo trì, ca làm)."""
    need(d["cong_suat_thiet_ke"] > 0, "Công suất thiết kế phải lớn hơn 0")
    return {"so_thiet_ke": pct(d["san_luong_thuc_te"], d["cong_suat_thiet_ke"]),
            "so_kha_dung": pct(d["san_luong_thuc_te"], d.get("cong_suat_kha_dung") or d["cong_suat_thiet_ke"]),
            "ghi_chu": "Luôn nói rõ mẫu số: thiết kế, khả dụng hay kế hoạch."}


@cmd({"gio_chay": 1800, "so_lan_hong": 12, "tong_gio_sua": 30})
def mtbf_mttr(d):
    """MTBF, MTTR và khả dụng do hỏng hóc."""
    need(d["so_lan_hong"] > 0, "Cần ít nhất một lần hỏng")
    mtbf = d["gio_chay"] / d["so_lan_hong"]
    mttr = d["tong_gio_sua"] / d["so_lan_hong"]
    return {"mtbf_gio": r(mtbf, 1), "mttr_gio": r(mttr, 2), "kha_dung_phan_tram": pct(mtbf, mtbf + mttr)}


@cmd({"cong_doan": {"Cắt": 140, "Hàn": 95, "Sơn": 120, "Lắp ráp": 110}, "nhu_cau_gio": 105})
def diem_nghen(d):
    """Năng lực dây chuyền = công đoạn chậm nhất; so với nhu cầu theo giờ."""
    cd = d["cong_doan"]
    need(cd, "Cần năng lực từng công đoạn (sản phẩm/giờ)")
    k = min(cd, key=cd.get)
    return {"diem_nghen": k, "nang_luc_day_chuyen": cd[k], "thieu_so_nhu_cau": r(max(0, d.get("nhu_cau_gio", 0) - cd[k])),
            "muc_dung_tung_cong_doan": {x: pct(cd[k], v) for x, v in cd.items()},
            "ghi_chu": "Tăng năng lực ở công đoạn không phải điểm nghẽn không làm tăng sản lượng."}


@cmd({"cong_doan": [["Ép", 1000, 960], ["Gia công", 960, 931], ["Lắp ráp", 931, 912]]})
def fpy(d):
    """Tỷ lệ đạt lần đầu từng công đoạn và tỷ lệ đạt xuyên suốt (RTY). Mỗi bước: [tên, đưa vào, đạt ngay]."""
    rty, out = 1.0, []
    for name, vao, dat in d["cong_doan"]:
        need(0 < vao and 0 <= dat <= vao, f"Bước {name}: số đạt phải nằm trong 0 và số đưa vào")
        rty *= dat / vao
        out.append({"cong_doan": name, "fpy": pct(dat, vao)})
    return {"tung_buoc": out, "rty_phan_tram": r(rty * 100)}


@cmd({"dinh_muc": {"Thép tấm": [12.0, 18500], "Sơn": [0.4, 95000]}, "thuc_te": {"Thép tấm": [12.6, 19200], "Sơn": [0.38, 97000]}, "san_luong": 2000})
def chenh_lech_dinh_muc(d):
    """Tách chênh lệch chi phí vật tư thành phần do lượng tiêu hao và phần do đơn giá. Mỗi vật tư: [lượng/sp, đơn giá]."""
    q = d["san_luong"]
    out, tl, tg = [], 0, 0
    for k, (q0, p0) in d["dinh_muc"].items():
        q1, p1 = d["thuc_te"].get(k, [q0, p0])
        luong = (q1 - q0) * p0 * q
        gia = (p1 - p0) * q1 * q
        tl += luong
        tg += gia
        out.append({"vat_tu": k, "do_luong": r(luong, 0), "do_gia": r(gia, 0)})
    return {"tung_vat_tu": out, "tong_do_luong": r(tl, 0), "tong_do_gia": r(tg, 0), "tong": r(tl + tg, 0)}


@cmd({"nha_cung_cap": {"A": {"gia": 100, "van_chuyen": 4, "thue": 0, "kiem_tra_luu_kho": 2, "ppm": 1500, "chi_phi_moi_loi": 300},
                        "B": {"gia": 94, "van_chuyen": 9, "thue": 5, "kiem_tra_luu_kho": 3, "ppm": 4000, "chi_phi_moi_loi": 300}}})
def tco(d):
    """Tổng chi phí sở hữu trên mỗi đơn vị mua của từng nhà cung cấp."""
    out = {}
    for k, v in d["nha_cung_cap"].items():
        loi = v.get("ppm", 0) / 1e6 * v.get("chi_phi_moi_loi", 0)
        out[k] = r(v["gia"] + v.get("van_chuyen", 0) + v.get("thue", 0) + v.get("kiem_tra_luu_kho", 0) + loi)
    best = min(out, key=out.get)
    return {"tco_moi_don_vi": out, "re_nhat_theo_tco": best}


@cmd({"vat_tu": 42, "nhan_cong": 15, "nang_luong": 6, "chung_bien_doi": 5, "gia_thue_ngoai": 70, "chi_phi_quan_ly_thue_ngoai": 3, "con_cong_suat_trong": True})
def tu_lam_hay_thue(d):
    """So chi phí tự làm biên với giá thuê ngoài cộng chi phí quản lý."""
    tu_lam = d["vat_tu"] + d["nhan_cong"] + d["nang_luong"] + d["chung_bien_doi"]
    thue = d["gia_thue_ngoai"] + d.get("chi_phi_quan_ly_thue_ngoai", 0)
    return {"tu_lam_bien": r(tu_lam), "thue_ngoai_day_du": r(thue), "chenh_moi_don_vi": r(thue - tu_lam),
            "ghi_chu": "Chi phí cố định chỉ tính vào tự làm khi phải đầu tư thêm; không còn công suất trống thì cộng chi phí cơ hội."
                       if d.get("con_cong_suat_trong", True) else "Không còn công suất trống: cộng chi phí cơ hội của sản phẩm bị đẩy ra."}


@cmd({"dien_kwh": 1200000, "khi_gj": 3000, "san_luong": 8000, "he_so_dien": 0.5, "he_so_khi": 0.05})
def nang_luong(d):
    """Cường độ năng lượng và phát thải ước tính (tấn CO2e). Hệ số phát thải phải lấy từ văn bản công bố mới nhất."""
    need(d["san_luong"] > 0, "Sản lượng phải lớn hơn 0")
    gj = d["dien_kwh"] * 0.0036 + d.get("khi_gj", 0)
    co2 = d["dien_kwh"] / 1000 * d["he_so_dien"] + d.get("khi_gj", 0) * d.get("he_so_khi", 0)
    return {"gj_tren_san_pham": r(gj / d["san_luong"], 4), "tan_co2e": r(co2, 1), "co2e_tren_san_pham": r(co2 / d["san_luong"], 4),
            "ghi_chu": "Hệ số trong ví dụ là số giả định (tấn CO2e/MWh điện, tấn CO2e/GJ khí); dùng hệ số chính thức công bố cho năm báo cáo."}


@cmd({"so_su_co": 6, "tong_gio_cong": 950000, "ngay_nghi_viec": 40})
def trir(d):
    """TRIR và tỷ lệ ngày nghỉ việc do tai nạn trên 200.000 giờ công."""
    need(d["tong_gio_cong"] > 0, "Tổng giờ công phải lớn hơn 0")
    return {"trir": r(d["so_su_co"] * 200000 / d["tong_gio_cong"]),
            "ngay_nghi_tren_200k_gio": r(d.get("ngay_nghi_viec", 0) * 200000 / d["tong_gio_cong"])}


@cmd({"doanh_thu": 1200, "gia_von": 950, "phai_thu": 180, "ton_kho": 210, "phai_tra": 120})
def vong_quay_tien(d):
    """DSO, DIO, DPO và chu kỳ chuyển đổi tiền mặt (ngày)."""
    need(d["doanh_thu"] > 0 and d["gia_von"] > 0, "Doanh thu và giá vốn phải lớn hơn 0")
    dso = d["phai_thu"] / d["doanh_thu"] * 365
    dio = d["ton_kho"] / d["gia_von"] * 365
    dpo = d["phai_tra"] / d["gia_von"] * 365
    return {"dso": r(dso, 1), "dio": r(dio, 1), "dpo": r(dpo, 1), "ccc": r(dso + dio - dpo, 1)}


@cmd({"loi_nhuan_hoat_dong": 180, "thue_suat": 20, "von_dau_tu_binh_quan": 1100, "wacc": 11})
def roic(d):
    """ROIC = NOPAT / vốn đầu tư bình quân; so với chi phí vốn."""
    need(d["von_dau_tu_binh_quan"] > 0, "Vốn đầu tư phải lớn hơn 0")
    nopat = d["loi_nhuan_hoat_dong"] * (1 - d["thue_suat"] / 100)
    x = nopat / d["von_dau_tu_binh_quan"] * 100
    return {"nopat": r(nopat), "roic_phan_tram": r(x), "chenh_so_wacc": r(x - d.get("wacc", 0)),
            "tao_gia_tri": x > d.get("wacc", 0)}


@cmd({"thuc_te": [100, 120, 90, 110, 130], "du_bao": [95, 110, 100, 108, 120]})
def du_bao(d):
    """Sai số dự báo: MAPE, WAPE và độ lệch (bias) có dấu."""
    a, f = d["thuc_te"], d["du_bao"]
    need(len(a) == len(f) and a, "Hai chuỗi phải cùng độ dài")
    need(all(x > 0 for x in a), "Nhu cầu thực tế phải dương để tính MAPE")
    mape = sum(abs(x - y) / x for x, y in zip(a, f)) / len(a) * 100
    wape = sum(abs(x - y) for x, y in zip(a, f)) / sum(a) * 100
    bias = (sum(f) - sum(a)) / sum(a) * 100
    return {"mape": r(mape), "wape": r(wape), "bias_phan_tram": r(bias), "do_chinh_xac_wape": r(100 - wape),
            "ghi_chu": "Bias dương là dự báo cao hơn thực tế, kéo theo tồn kho; âm là dự báo thấp, kéo theo thiếu hàng."}


@cmd({"chi_phi_thiet_lap": 2000000, "chi_phi_bien_doi": 15000, "co_lo": [100, 300, 600, 1200]})
def co_lo(d):
    """Giá thành mỗi đơn vị theo cỡ lô."""
    return {"theo_co_lo": {str(q): r(d["chi_phi_thiet_lap"] / q + d["chi_phi_bien_doi"], 0) for q in d["co_lo"] if q > 0}}


if __name__ == "__main__":
    try:
        main()
    except InputError as e:
        print(json.dumps({"loi": str(e)}, ensure_ascii=False))
        sys.exit(2)
