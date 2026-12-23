#!/usr/bin/env python3
"""Công cụ tính chỉ số phân tích dữ liệu ngành Viễn thông (skill domain-industry-vienthong).

Cách dùng:
  python3 scripts/telco_metrics.py list                 # liệt kê lệnh kèm ví dụ đầu vào
  python3 scripts/telco_metrics.py <lệnh> '<json>'      # chạy một lệnh, đầu vào JSON
  python3 scripts/telco_metrics.py <lệnh> @file.json    # đầu vào từ file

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
@cmd({"thue_bao_dau_ky": 1000000, "thue_bao_cuoi_ky": 1012000, "thue_bao_moi": 52000, "thue_bao_roi": 40000})
def roi_mang(d):
    """Tỷ lệ rời mạng tháng, quy năm và tăng ròng; kiểm tra số dư đầu cuối khớp với mới và rời."""
    a, b = d["thue_bao_dau_ky"], d["thue_bao_cuoi_ky"]
    need(a > 0, "Thuê bao đầu kỳ phải lớn hơn 0")
    lech = (a + d["thue_bao_moi"] - d["thue_bao_roi"]) - b
    tb = (a + b) / 2
    m = d["thue_bao_roi"] / tb
    return {"roi_mang_thang_phan_tram": r(m * 100), "roi_mang_nam_quy_doi_phan_tram": r((1 - (1 - m) ** 12) * 100),
            "tang_rong": d["thue_bao_moi"] - d["thue_bao_roi"], "lech_so_du": lech,
            "ghi_chu": "Lệch số dư khác 0 nghĩa là có thuê bao chuyển trạng thái (tạm khóa, chuyển gói) chưa được tính; tách ra trước khi kết luận."}


@cmd({"truoc": {"doanh_thu_dich_vu": 9000, "thue_bao_binh_quan": 100}, "nay": {"doanh_thu_dich_vu": 9450, "thue_bao_binh_quan": 102}})
def arpu(d):
    """ARPU và tách tăng doanh thu dịch vụ thành phần do thuê bao và do ARPU (log, cộng được)."""
    a, b = d["truoc"], d["nay"]
    for x in (a, b):
        need(x["doanh_thu_dich_vu"] > 0 and x["thue_bao_binh_quan"] > 0, "Doanh thu và thuê bao phải lớn hơn 0")
    ar0 = a["doanh_thu_dich_vu"] / a["thue_bao_binh_quan"]
    ar1 = b["doanh_thu_dich_vu"] / b["thue_bao_binh_quan"]
    tong = math.log(b["doanh_thu_dich_vu"] / a["doanh_thu_dich_vu"])
    return {"arpu": [r(ar0, 4), r(ar1, 4)], "tang_doanh_thu_phan_tram": pct(b["doanh_thu_dich_vu"] - a["doanh_thu_dich_vu"], a["doanh_thu_dich_vu"]),
            "dong_gop_thue_bao_phan_tram": pct(math.log(b["thue_bao_binh_quan"] / a["thue_bao_binh_quan"]), tong),
            "dong_gop_arpu_phan_tram": pct(math.log(ar1 / ar0), tong),
            "ghi_chu": "Dùng doanh thu dịch vụ, không dùng doanh thu hợp nhất; mẫu số là thuê bao hoạt động bình quân."}


@cmd({"arpu_thang": 95000, "bien_gop_phan_tram": 55, "roi_mang_thang_phan_tram": 2.5, "sac": 450000, "lai_chiet_khau_nam": 10})
def ltv_sac(d):
    """Giá trị vòng đời theo biên gộp, tỷ lệ LTV/SAC và số tháng hoàn vốn chi phí thu hút."""
    c = d["roi_mang_thang_phan_tram"] / 100
    need(0 < c < 1, "Tỷ lệ rời mạng tháng phải nằm trong (0, 100)")
    i = (1 + d.get("lai_chiet_khau_nam", 0) / 100) ** (1 / 12) - 1
    gm = d["arpu_thang"] * d["bien_gop_phan_tram"] / 100
    ltv = gm * (1 + i) / (i + c) if (i + c) > 0 else None
    pb = d["sac"] / gm if gm > 0 else None
    return {"bien_gop_thang": r(gm, 0), "vong_doi_thang": r(1 / c, 1), "ltv": r(ltv, 0), "ltv_tren_sac": r(ltv / d["sac"]) if ltv else None,
            "hoan_von_sac_thang": r(pb, 1)}


@cmd({"diem": {"0": 20, "5": 40, "6": 60, "7": 150, "8": 230, "9": 280, "10": 220}})
def nps(d):
    """NPS từ phân bố điểm 0-10 và sai số chuẩn xấp xỉ."""
    cnt = {int(k): v for k, v in d["diem"].items()}
    n = sum(cnt.values())
    need(n > 0, "Cần ít nhất một câu trả lời")
    pro = sum(v for k, v in cnt.items() if k >= 9) / n
    det = sum(v for k, v in cnt.items() if k <= 6) / n
    se = math.sqrt((pro + det - (pro - det) ** 2) / n) * 100
    return {"so_mau": n, "ung_ho_phan_tram": r(pro * 100), "phe_binh_phan_tram": r(det * 100), "nps": r((pro - det) * 100, 1),
            "sai_so_95_phan_tram": r(1.96 * se, 1),
            "ghi_chu": "Hai NPS chênh nhau ít hơn tổng hai sai số thì chưa đủ chắc là khác nhau."}


@cmd({"dan_so_vung": 2500000, "dan_so_trong_o_dat_nguong": 2310000, "thoi_gian_tren_5g_phan_tram": 13.7})
def phu_song(d):
    """Vùng phủ dân số và khoảng cách với thời gian thực sự dùng mạng 5G."""
    need(d["dan_so_vung"] > 0, "Dân số vùng phải lớn hơn 0")
    return {"phu_dan_so_phan_tram": pct(d["dan_so_trong_o_dat_nguong"], d["dan_so_vung"]),
            "thoi_gian_tren_5g_phan_tram": d.get("thoi_gian_tren_5g_phan_tram"),
            "ghi_chu": "Vùng phủ đo nơi có sóng; thời gian trên 5G đo trải nghiệm. Không đặt hai chỉ số trên cùng một trục."}


@cmd({"gia_goi": 120000, "dung_luong_goi_gb": 120, "dung_luong_thuc_dung_gb": 18})
def gia_gb(d):
    """Giá danh nghĩa và giá thực dùng trên mỗi GB."""
    need(d["dung_luong_thuc_dung_gb"] > 0 and d["dung_luong_goi_gb"] > 0, "Dung lượng phải lớn hơn 0")
    return {"gia_gb_danh_nghia": r(d["gia_goi"] / d["dung_luong_goi_gb"], 0), "gia_gb_thuc_dung": r(d["gia_goi"] / d["dung_luong_thuc_dung_gb"], 0),
            "muc_dung_goi_phan_tram": pct(d["dung_luong_thuc_dung_gb"], d["dung_luong_goi_gb"])}


@cmd({"muc_dung_gio_cao_diem_phan_tram": 62, "tang_luu_luong_nam_phan_tram": 25, "nguong_nang_cap_phan_tram": 80})
def tac_nghen(d):
    """Số tháng tới khi chạm ngưỡng nâng cấp, nếu lưu lượng giờ cao điểm tăng đều."""
    u, g, t = d["muc_dung_gio_cao_diem_phan_tram"], d["tang_luu_luong_nam_phan_tram"] / 100, d["nguong_nang_cap_phan_tram"]
    need(u > 0 and g > 0, "Mức dùng và tốc độ tăng phải dương")
    if u >= t:
        return {"so_thang": 0, "ghi_chu": "Đã vượt ngưỡng"}
    nam = math.log(t / u) / math.log(1 + g)
    return {"so_thang": r(nam * 12, 1)}


@cmd({"so_tram": 1200, "tong_luot_thue": 1700, "chi_phi_tram_rieng_nam": 300, "chi_phi_tram_chung_moi_nha_mang_nam": 190})
def chia_se_ha_tang(d):
    """Tỷ lệ dùng chung trạm và tiết kiệm chi phí so với mỗi nhà mạng tự xây."""
    need(d["so_tram"] > 0, "Số trạm phải lớn hơn 0")
    ti = d["tong_luot_thue"] / d["so_tram"]
    tk = (d["chi_phi_tram_rieng_nam"] - d["chi_phi_tram_chung_moi_nha_mang_nam"]) * d["tong_luot_thue"]
    return {"ty_le_dung_chung": r(ti), "tiet_kiem_nam": r(tk, 0)}


@cmd({"tien_trung_dau_gia": 7533, "so_nam_giay_phep": 15, "phi_su_dung_nam": 120, "bang_thong_mhz": 100, "dan_so_phu_trieu": 100})
def pho_tan(d):
    """Chi phí phổ tần phân bổ mỗi năm, giá trên MHz và trên MHz-dân số."""
    need(d["so_nam_giay_phep"] > 0 and d["bang_thong_mhz"] > 0, "Số năm và băng thông phải lớn hơn 0")
    nam = d["tien_trung_dau_gia"] / d["so_nam_giay_phep"] + d.get("phi_su_dung_nam", 0)
    return {"chi_phi_phan_bo_nam": r(nam), "gia_tren_mhz": r(d["tien_trung_dau_gia"] / d["bang_thong_mhz"]),
            "gia_tren_mhz_dan_so": r(d["tien_trung_dau_gia"] / d["bang_thong_mhz"] / d["dan_so_phu_trieu"], 4),
            "ghi_chu": "Đơn vị tiền theo đầu vào (thường là tỷ đồng); dân số tính bằng triệu người."}


@cmd({"chi_dau_tu": 28000, "doanh_thu": 160000, "dien_nang_mwh": 2400000, "luu_luong_tb": 9000000})
def dau_tu_nang_luong(d):
    """Tỷ lệ chi đầu tư trên doanh thu và cường độ năng lượng kWh trên TB lưu lượng."""
    need(d["doanh_thu"] > 0 and d["luu_luong_tb"] > 0, "Doanh thu và lưu lượng phải lớn hơn 0")
    return {"capex_tren_doanh_thu_phan_tram": pct(d["chi_dau_tu"], d["doanh_thu"]),
            "kwh_tren_tb": r(d["dien_nang_mwh"] * 1000 / d["luu_luong_tb"], 1)}


@cmd({"lenh": 5000, "lenh_quay_lai_7_ngay": 650, "lenh_dung_hen": 4400})
def hien_truong(d):
    """Tỷ lệ sửa đúng ngay lần đầu và tỷ lệ đúng hẹn của kỹ thuật hiện trường."""
    need(d["lenh"] > 0, "Số lệnh phải lớn hơn 0")
    need(d["lenh_quay_lai_7_ngay"] <= d["lenh"], "Lệnh quay lại nhiều hơn tổng lệnh")
    return {"sua_dung_lan_dau_phan_tram": pct(d["lenh"] - d["lenh_quay_lai_7_ngay"], d["lenh"]),
            "dung_hen_phan_tram": pct(d.get("lenh_dung_hen", 0), d["lenh"])}


if __name__ == "__main__":
    try:
        main()
    except InputError as e:
        print(json.dumps({"loi": str(e)}, ensure_ascii=False))
        sys.exit(2)
