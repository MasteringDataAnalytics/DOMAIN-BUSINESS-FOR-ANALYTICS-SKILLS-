#!/usr/bin/env python3
"""Công cụ tính chỉ số phân tích dữ liệu ngành Bán lẻ (skill domain-industry-banle).

Cách dùng:
  python3 scripts/retail_metrics.py list                 # liệt kê lệnh kèm ví dụ đầu vào
  python3 scripts/retail_metrics.py <lệnh> '<json>'      # chạy một lệnh, đầu vào JSON
  python3 scripts/retail_metrics.py <lệnh> @file.json    # đầu vào từ file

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
@cmd({"cua_hang": [{"ma": "CH01", "mo_cua": "2023-03", "dt_truoc": 1200, "dt_nay": 1260},
                    {"ma": "CH02", "mo_cua": "2025-09", "dt_truoc": 300, "dt_nay": 900},
                    {"ma": "CH03", "mo_cua": "2022-01", "dt_truoc": 1500, "dt_nay": 1470, "dong_cua_trong_ky": False}],
      "ky_bat_dau": "2026-01", "so_thang_toi_thieu": 12})
def sssg(d):
    """Tăng trưởng doanh số cửa hàng hiện hữu: chỉ tính cửa hàng mở đủ số tháng và không đóng trong kỳ."""
    y0, m0 = map(int, d["ky_bat_dau"].split("-"))
    n = d.get("so_thang_toi_thieu", 12)
    vao, loai = [], []
    for c in d["cua_hang"]:
        y, m = map(int, c["mo_cua"].split("-"))
        thang = (y0 - y) * 12 + (m0 - m)
        if thang >= n and not c.get("dong_cua_trong_ky"):
            vao.append(c)
        else:
            loai.append({"ma": c["ma"], "ly_do": "chưa đủ tháng hoạt động" if thang < n else "đóng cửa trong kỳ"})
    need(vao, "Không còn cửa hàng nào trong tập so sánh")
    a = sum(c["dt_truoc"] for c in vao)
    b = sum(c["dt_nay"] for c in vao)
    tong_a = sum(c["dt_truoc"] for c in d["cua_hang"])
    tong_b = sum(c["dt_nay"] for c in d["cua_hang"])
    return {"so_cua_hang_so_sanh": len(vao), "sssg_phan_tram": pct(b - a, a),
            "tang_truong_tong_phan_tram": pct(tong_b - tong_a, tong_a), "bi_loai": loai,
            "ghi_chu": "Tăng trưởng tổng cao hơn SSSG nghĩa là phần lớn tăng trưởng đến từ cửa hàng mới."}


@cmd({"truoc": {"luot_khach": 10000, "hoa_don": 3000, "doanh_thu": 450},
      "nay": {"luot_khach": 9880, "hoa_don": 3050, "doanh_thu": 480}})
def luot_khach_chuyen_doi(d):
    """Tách thay đổi doanh thu cửa hàng thành lượt khách, tỷ lệ chuyển đổi và giá trị đơn (log, cộng được)."""
    a, b = d["truoc"], d["nay"]
    for x in (a, b):
        need(x["luot_khach"] > 0 and x["hoa_don"] > 0 and x["doanh_thu"] > 0, "Lượt khách, hóa đơn, doanh thu phải lớn hơn 0")
        need(x["hoa_don"] <= x["luot_khach"], "Số hóa đơn lớn hơn lượt khách: kiểm tra bộ đếm khách")
    ln = math.log
    tong = ln(b["doanh_thu"] / a["doanh_thu"])
    parts = {"luot_khach": ln(b["luot_khach"] / a["luot_khach"]),
             "chuyen_doi": ln((b["hoa_don"] / b["luot_khach"]) / (a["hoa_don"] / a["luot_khach"])),
             "gia_tri_don": ln((b["doanh_thu"] / b["hoa_don"]) / (a["doanh_thu"] / a["hoa_don"]))}
    return {"tang_doanh_thu_phan_tram": pct(b["doanh_thu"] - a["doanh_thu"], a["doanh_thu"]),
            "ty_le_chuyen_doi": [pct(a["hoa_don"], a["luot_khach"]), pct(b["hoa_don"], b["luot_khach"])],
            "aov": [r(a["doanh_thu"] / a["hoa_don"], 4), r(b["doanh_thu"] / b["hoa_don"], 4)],
            "dong_gop_phan_tram_cua_muc_tang": {k: pct(v, tong) for k, v in parts.items()}}


@cmd({"gia_tri_don": 250000, "so_lan_mua_nam": 6, "so_nam_gan_bo": 3, "bien_gop_phan_tram": 22, "lai_chiet_khau": 10})
def clv(d):
    """Giá trị vòng đời khách hàng theo doanh thu và theo lợi nhuận gộp, có chiết khấu theo năm."""
    nam = d["gia_tri_don"] * d["so_lan_mua_nam"]
    i = d.get("lai_chiet_khau", 0) / 100
    L = d["so_nam_gan_bo"]
    need(L > 0, "Số năm gắn bó phải lớn hơn 0")
    he_so = sum(1 / (1 + i) ** t for t in range(1, int(math.ceil(L)) + 1))
    return {"doanh_thu_mot_nam": r(nam, 0), "clv_doanh_thu": r(nam * L, 0),
            "clv_loi_nhuan_gop_chiet_khau": r(nam * d["bien_gop_phan_tram"] / 100 * he_so, 0),
            "ghi_chu": "So CLV với chi phí thu hút khách bằng CLV lợi nhuận gộp, không bằng CLV doanh thu."}


@cmd({"gia_von_ban": 36000, "ton_dau": 7000, "ton_cuoi": 8000, "loi_nhuan_gop": 9000, "so_ngay": 365})
def ton_kho(d):
    """Vòng quay tồn kho, số ngày tồn và GMROI (tồn kho theo giá vốn)."""
    tb = (d["ton_dau"] + d["ton_cuoi"]) / 2
    need(tb > 0, "Tồn kho bình quân phải lớn hơn 0")
    vq = d["gia_von_ban"] / tb
    return {"ton_binh_quan": r(tb), "vong_quay": r(vq), "so_ngay_ton": r(d.get("so_ngay", 365) / vq, 1),
            "gmroi": r(d["loi_nhuan_gop"] / tb),
            "ghi_chu": "GMROI dưới 1 nghĩa là mỗi đồng vốn tồn kho tạo ra chưa tới một đồng lợi nhuận gộp."}


@cmd({"ma_kiem_tra": 1200, "ma_co_hang": 1116, "ban_binh_quan_ngay_ma_het": 0.8, "gia_ban": 45000, "so_ngay": 30})
def co_hang(d):
    """Tỷ lệ có hàng và doanh thu ước mất do hết hàng."""
    need(0 <= d["ma_co_hang"] <= d["ma_kiem_tra"], "Số mã có hàng phải nằm trong 0 và số mã kiểm tra")
    het = d["ma_kiem_tra"] - d["ma_co_hang"]
    mat = het * d["ban_binh_quan_ngay_ma_het"] * d["gia_ban"] * d.get("so_ngay", 30)
    return {"ty_le_co_hang": pct(d["ma_co_hang"], d["ma_kiem_tra"]), "so_ma_het": het, "doanh_thu_uoc_mat": r(mat, 0),
            "ghi_chu": "Ước tính trần: một phần khách mua mã thay thế. Đo tỷ lệ thay thế trước khi báo con số này."}


@cmd({"ton_dau": 5000, "nhap": 21000, "gia_von_ban": 20500, "ton_kiem_ke": 5300, "doanh_thu": 26000})
def hao_hut(d):
    """Hao hụt = tồn kỳ vọng − tồn kiểm kê (cùng giá vốn), tỷ lệ trên doanh thu."""
    ky_vong = d["ton_dau"] + d["nhap"] - d["gia_von_ban"]
    hh = ky_vong - d["ton_kiem_ke"]
    need(hh >= -0.01 * max(ky_vong, 1), "Tồn kiểm kê cao hơn kỳ vọng quá 1%: kiểm tra phiếu nhập, giá vốn hoặc kỳ kiểm kê")
    return {"ton_ky_vong": r(ky_vong), "hao_hut": r(hh), "ty_le_tren_doanh_thu": pct(hh, d["doanh_thu"])}


@cmd({"doanh_so_nen": 100, "doanh_so_khuyen_mai": 160, "giam_mua_sau_khuyen_mai": 15, "an_mon_ma_khac": 10,
      "bien_gop_thuong_phan_tram": 25, "muc_giam_gia_phan_tram": 20, "chi_phi_khac": 3})
def khuyen_mai(d):
    """Doanh số tăng thêm thực và lợi nhuận tăng thêm của một chương trình khuyến mại."""
    tang = d["doanh_so_khuyen_mai"] - d["doanh_so_nen"]
    thuc = tang - d.get("giam_mua_sau_khuyen_mai", 0) - d.get("an_mon_ma_khac", 0)
    m, g = d["bien_gop_thuong_phan_tram"] / 100, d["muc_giam_gia_phan_tram"] / 100
    need(g < 1, "Mức giảm giá phải dưới 100%")
    # doanh số tính theo giá niêm yết; giá vốn = (1 - m)
    bien_km = (1 - g) - (1 - m)
    ln_km = d["doanh_so_khuyen_mai"] * bien_km
    ln_nen = d["doanh_so_nen"] * m
    ln_mat_sau = (d.get("giam_mua_sau_khuyen_mai", 0) + d.get("an_mon_ma_khac", 0)) * m
    tang_ln = ln_km - ln_nen - ln_mat_sau - d.get("chi_phi_khac", 0)
    return {"tang_ghi_nhan": r(tang), "tang_thuc": r(thuc), "loi_nhuan_tang_them": r(tang_ln),
            "bien_khi_giam_gia_phan_tram": r(bien_km * 100), "co_lai": tang_ln > 0,
            "ghi_chu": "Doanh số tính theo giá niêm yết. Doanh số nền lấy từ nhóm đối chứng hoặc cùng kỳ đã khử mùa vụ."}


@cmd({"gia_truoc": 50000, "gia_sau": 45000, "luong_truoc": 1000, "luong_sau": 1150})
def co_gian_gia(d):
    """Độ co giãn theo giá (công thức điểm giữa)."""
    dq = (d["luong_sau"] - d["luong_truoc"]) / ((d["luong_sau"] + d["luong_truoc"]) / 2)
    dp = (d["gia_sau"] - d["gia_truoc"]) / ((d["gia_sau"] + d["gia_truoc"]) / 2)
    need(dp != 0, "Giá không đổi thì không tính được độ co giãn")
    e = dq / dp
    return {"co_gian": r(e), "doc": "co giãn mạnh (giảm giá có thể tăng doanh thu)" if e < -1 else "co giãn yếu (giảm giá làm giảm doanh thu)",
            "doanh_thu_truoc": d["gia_truoc"] * d["luong_truoc"], "doanh_thu_sau": d["gia_sau"] * d["luong_sau"]}


@cmd({"doanh_thu_thang": 900, "tien_thue_thang": 90, "bien_gop_phan_tram": 24, "chi_phi_co_dinh_khac": 70})
def mat_bang(d):
    """Tỷ lệ chi phí thuê trên doanh thu và doanh thu hòa vốn của cửa hàng."""
    m = d["bien_gop_phan_tram"] / 100
    need(m > 0, "Biên gộp phải dương")
    hv = (d["tien_thue_thang"] + d["chi_phi_co_dinh_khac"]) / m
    return {"ty_le_thue_phan_tram": pct(d["tien_thue_thang"], d["doanh_thu_thang"]),
            "doanh_thu_hoa_von": r(hv), "khoang_cach_hoa_von_phan_tram": pct(d["doanh_thu_thang"] - hv, hv)}


@cmd({"doanh_thu_cu_truoc": 1000, "doanh_thu_cu_sau": 920, "doanh_thu_diem_moi": 400, "xu_huong_chung_phan_tram": 2})
def an_mon(d):
    """Tỷ lệ ăn mòn khi mở điểm mới gần cửa hàng hiện có, đã trừ xu hướng chung của chuỗi."""
    ky_vong = d["doanh_thu_cu_truoc"] * (1 + d.get("xu_huong_chung_phan_tram", 0) / 100)
    mat = ky_vong - d["doanh_thu_cu_sau"]
    need(d["doanh_thu_diem_moi"] > 0, "Doanh thu điểm mới phải lớn hơn 0")
    return {"doanh_thu_cu_mat": r(mat), "ty_le_an_mon_phan_tram": pct(mat, d["doanh_thu_diem_moi"]),
            "doanh_thu_tang_them_rong": r(d["doanh_thu_diem_moi"] - mat)}


@cmd({"nhap": 1000, "ban_gia_goc": 550, "ban_giam_gia": 300, "gia_goc": 400000, "gia_giam_binh_quan": 280000, "gia_von": 220000})
def xa_hang(d):
    """Tỷ lệ bán hết, mức giảm giá bình quân và biên gộp sau xả hàng."""
    ban = d["ban_gia_goc"] + d["ban_giam_gia"]
    need(ban <= d["nhap"], "Bán nhiều hơn nhập: kiểm tra hàng chuyển kho hoặc trả nhà cung cấp")
    dt = d["ban_gia_goc"] * d["gia_goc"] + d["ban_giam_gia"] * d["gia_giam_binh_quan"]
    gv = ban * d["gia_von"]
    return {"ty_le_ban_het": pct(ban, d["nhap"]), "muc_giam_phan_tram": pct(d["gia_goc"] - d["gia_giam_binh_quan"], d["gia_goc"]),
            "bien_gop_phan_tram": pct(dt - gv, dt), "ton_con_lai": d["nhap"] - ban}


if __name__ == "__main__":
    try:
        main()
    except InputError as e:
        print(json.dumps({"loi": str(e)}, ensure_ascii=False))
        sys.exit(2)
