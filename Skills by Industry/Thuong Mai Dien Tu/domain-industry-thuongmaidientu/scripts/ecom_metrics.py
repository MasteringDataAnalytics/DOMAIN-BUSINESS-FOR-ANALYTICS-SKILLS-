#!/usr/bin/env python3
"""Công cụ tính chỉ số phân tích dữ liệu ngành Thương mại điện tử (skill domain-industry-thuongmaidientu).

Cách dùng:
  python3 scripts/ecom_metrics.py list                 # liệt kê lệnh kèm ví dụ đầu vào
  python3 scripts/ecom_metrics.py <lệnh> '<json>'      # chạy một lệnh, đầu vào JSON
  python3 scripts/ecom_metrics.py <lệnh> @file.json    # đầu vào từ file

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
@cmd({"buoc": [["Xem sản phẩm", 100000], ["Thêm giỏ", 9000], ["Bắt đầu thanh toán", 4200], ["Đặt đơn", 2600]]})
def pheu(d):
    """Chuyển đổi từng bước của phễu, chuyển đổi tổng và bước rơi nhiều nhất. Mỗi bước: [tên, số lượt]."""
    b = d["buoc"]
    need(len(b) >= 2 and b[0][1] > 0, "Cần ít nhất hai bước, bước đầu lớn hơn 0")
    out, worst = [], None
    for (n0, v0), (n1, v1) in zip(b, b[1:]):
        need(v1 <= v0, f"Bước {n1} lớn hơn bước {n0}: hai bước có thể lấy từ hai nguồn đo khác nhau")
        rate = v1 / v0 if v0 else 0
        out.append({"tu": n0, "den": n1, "chuyen_doi_phan_tram": r(rate * 100), "roi": v0 - v1})
        if worst is None or rate < worst[1]:
            worst = (f"{n0} → {n1}", rate)
    return {"tung_buoc": out, "chuyen_doi_tong_phan_tram": pct(b[-1][1], b[0][1]), "buoc_roi_nhieu_nhat": worst[0]}


@cmd({"gmv": 1000, "huy": 60, "hoan": 45, "voucher_nguoi_ban_chiu": 40, "phi_san": 150})
def gmv_doanh_thu_rong(d):
    """Cầu nối GMV → NMV → doanh thu ròng sau voucher người bán chịu và phí sàn."""
    need(d["gmv"] > 0, "GMV phải lớn hơn 0")
    nmv = d["gmv"] - d["huy"] - d["hoan"]
    rong = nmv - d.get("voucher_nguoi_ban_chiu", 0) - d.get("phi_san", 0)
    return {"nmv": r(nmv), "doanh_thu_rong": r(rong), "nmv_tren_gmv_phan_tram": pct(nmv, d["gmv"]),
            "doanh_thu_rong_tren_gmv_phan_tram": pct(rong, d["gmv"])}


@cmd({"truoc": {"so_don": 10000, "gmv": 2500}, "nay": {"so_don": 11500, "gmv": 2760}})
def phan_ra_gmv(d):
    """Tách tăng GMV thành phần do số đơn và do giá trị đơn bình quân (log, cộng được)."""
    a, b = d["truoc"], d["nay"]
    for x in (a, b):
        need(x["so_don"] > 0 and x["gmv"] > 0, "Số đơn và GMV phải lớn hơn 0")
    tong = math.log(b["gmv"] / a["gmv"])
    aov0, aov1 = a["gmv"] / a["so_don"], b["gmv"] / b["so_don"]
    return {"tang_gmv_phan_tram": pct(b["gmv"] - a["gmv"], a["gmv"]), "aov": [r(aov0, 4), r(aov1, 4)],
            "dong_gop_so_don_phan_tram": pct(math.log(b["so_don"] / a["so_don"]), tong),
            "dong_gop_aov_phan_tram": pct(math.log(aov1 / aov0), tong)}


@cmd({"cohort": {"2026-07": [1000, 220, 160, 130], "2026-08": [1200, 240, 170], "2026-09": [900, 200]}})
def cohort(d):
    """Tỷ lệ giữ chân theo tháng mua đầu. Mỗi cohort: số khách còn mua ở tháng 0, 1, 2..."""
    out = {}
    for k, v in d["cohort"].items():
        need(v and v[0] > 0, f"Cohort {k} cần số khách tháng 0 lớn hơn 0")
        out[k] = [pct(x, v[0]) for x in v]
    m = max(len(v) for v in d["cohort"].values())
    tb = []
    for i in range(m):
        vals = [v[i] / v[0] for v in d["cohort"].values() if len(v) > i]
        tb.append(r(sum(vals) / len(vals) * 100))
    return {"giu_chan_phan_tram": out, "binh_quan_theo_thang": tb}


@cmd({"aov": 250000, "so_don_nam": 3, "so_nam": 2, "bien_lai_gop_sau_phi_san_phan_tram": 22, "cac": 90000})
def ltv_cac(d):
    """LTV theo lãi gộp sau phí sàn và tỷ lệ LTV/CAC."""
    ltv = d["aov"] * d["so_don_nam"] * d["so_nam"] * d["bien_lai_gop_sau_phi_san_phan_tram"] / 100
    need(d["cac"] > 0, "CAC phải lớn hơn 0")
    return {"ltv_lai_gop": r(ltv, 0), "ltv_tren_cac": r(ltv / d["cac"]),
            "ghi_chu": "Dùng lãi gộp sau phí sàn, không dùng GMV; số năm lấy từ cohort thật, không đoán."}


@cmd({"khach": [{"ma": "K1", "ngay_tu_lan_cuoi": 12, "so_don": 6, "gia_tri": 1800000}, {"ma": "K2", "ngay_tu_lan_cuoi": 200, "so_don": 1, "gia_tri": 150000},
                 {"ma": "K3", "ngay_tu_lan_cuoi": 45, "so_don": 3, "gia_tri": 700000}, {"ma": "K4", "ngay_tu_lan_cuoi": 90, "so_don": 2, "gia_tri": 400000}]})
def rfm(d):
    """Chấm điểm RFM 1-3 theo hạng tương đối trong tập và gán nhóm."""
    k = d["khach"]
    need(len(k) >= 3, "Cần ít nhất 3 khách")

    def score(key, rev=False):
        vals = sorted(x[key] for x in k)
        n = len(vals)
        def s(v):
            rank = sum(1 for y in vals if y < v) / n
            sc = 1 + int(rank * 3)
            sc = min(sc, 3)
            return 4 - sc if rev else sc
        return s
    sr, sf, sm = score("ngay_tu_lan_cuoi", rev=True), score("so_don"), score("gia_tri")
    out = []
    for x in k:
        a, b, c = sr(x["ngay_tu_lan_cuoi"]), sf(x["so_don"]), sm(x["gia_tri"])
        nhom = "trung thành" if a == 3 and b >= 2 else ("có nguy cơ rời" if a == 1 and b >= 2 else ("đã ngủ" if a == 1 else "cần nuôi dưỡng"))
        out.append({"ma": x["ma"], "R": a, "F": b, "M": c, "nhom": nhom})
    return {"khach": out}


@cmd({"chi_quang_cao": 12000000, "doanh_thu_sau_huy_hoan": 48000000, "bien_lai_truoc_quang_cao_phan_tram": 30})
def roas(d):
    """ROAS, ACOS và ROAS hòa vốn theo biên lãi trước quảng cáo."""
    need(d["chi_quang_cao"] > 0 and d["doanh_thu_sau_huy_hoan"] > 0, "Chi quảng cáo và doanh thu phải lớn hơn 0")
    ro = d["doanh_thu_sau_huy_hoan"] / d["chi_quang_cao"]
    m = d["bien_lai_truoc_quang_cao_phan_tram"] / 100
    need(m > 0, "Biên lãi trước quảng cáo phải dương")
    return {"roas": r(ro), "acos_phan_tram": pct(d["chi_quang_cao"], d["doanh_thu_sau_huy_hoan"]),
            "roas_hoa_von": r(1 / m), "co_lai": ro > 1 / m}


@cmd({"gmv": 500000000, "phi": {"Hoa hồng": 40000000, "Xử lý giao dịch": 30000000, "Voucher của sàn": 12000000, "Phí mỗi đơn": 6000000}})
def take_rate(d):
    """Take rate thực tế = tổng phí sàn trong đối soát / GMV cùng kỳ, kèm tỷ trọng từng loại phí."""
    need(d["gmv"] > 0, "GMV phải lớn hơn 0")
    tot = sum(d["phi"].values())
    return {"take_rate_phan_tram": pct(tot, d["gmv"]), "tong_phi": tot,
            "tung_loai_phan_tram_gmv": {k: pct(v, d["gmv"]) for k, v in d["phi"].items()}}


@cmd({"gia_ban": 250000, "gia_von": 120000, "phi_san_phan_tram": 18, "phi_co_dinh_don": 3000, "quang_cao_moi_don": 20000,
      "van_chuyen_nguoi_ban_chiu": 8000, "dong_goi": 4000, "ty_le_hoan_phan_tram": 6, "chi_phi_moi_don_hoan": 35000})
def lai_moi_don(d):
    """Lãi đóng góp mỗi đơn sau phí sàn, quảng cáo, vận chuyển, đóng gói và chi phí hoàn kỳ vọng."""
    p = d["gia_ban"]
    need(p > 0, "Giá bán phải lớn hơn 0")
    phi = p * d["phi_san_phan_tram"] / 100 + d.get("phi_co_dinh_don", 0)
    hoan = d.get("ty_le_hoan_phan_tram", 0) / 100 * d.get("chi_phi_moi_don_hoan", 0)
    lai = p - d["gia_von"] - phi - d.get("quang_cao_moi_don", 0) - d.get("van_chuyen_nguoi_ban_chiu", 0) - d.get("dong_goi", 0) - hoan
    bien_bien_doi = 1 - d["phi_san_phan_tram"] / 100 - d["gia_von"] / p
    co_dinh = d.get("phi_co_dinh_don", 0) + d.get("quang_cao_moi_don", 0) + d.get("van_chuyen_nguoi_ban_chiu", 0) + d.get("dong_goi", 0) + hoan
    return {"lai_moi_don": r(lai, 0), "bien_lai_phan_tram": pct(lai, p),
            "gia_ban_hoa_von_cung_ty_le_gia_von": r(co_dinh / bien_bien_doi, 0) if bien_bien_doi > 0 else None,
            "ghi_chu": "Giá hòa vốn giả định giá vốn giữ cùng tỷ lệ trên giá bán; dùng để thấy đơn nhỏ dễ lỗ vì chi phí cố định mỗi đơn."}


@cmd({"don_gui": 10000, "giao_thanh_cong": 9300, "cuoc_di": 16500, "cuoc_hoan": 10000, "phi_cod_phan_tram": 1, "gia_tri_cod_binh_quan": 300000, "ty_le_cod_phan_tram": 75})
def giao_hang(d):
    """Chi phí giao thực tế trên mỗi đơn thành công, gồm cước đơn thất bại, cước hoàn và phí COD."""
    need(0 < d["giao_thanh_cong"] <= d["don_gui"], "Đơn giao thành công phải nằm trong (0, số đơn gửi]")
    that_bai = d["don_gui"] - d["giao_thanh_cong"]
    cod = d["giao_thanh_cong"] * d.get("ty_le_cod_phan_tram", 0) / 100 * d.get("gia_tri_cod_binh_quan", 0) * d.get("phi_cod_phan_tram", 0) / 100
    tong = d["don_gui"] * d["cuoc_di"] + that_bai * d.get("cuoc_hoan", 0) + cod
    return {"ty_le_thanh_cong_phan_tram": pct(d["giao_thanh_cong"], d["don_gui"]), "don_that_bai": that_bai,
            "chi_phi_moi_don_thanh_cong": r(tong / d["giao_thanh_cong"], 0), "so_voi_cuoc_niem_yet_phan_tram": pct(tong / d["giao_thanh_cong"] - d["cuoc_di"], d["cuoc_di"])}


@cmd({"ngay_giao_den_thanh_cong": 3, "ngay_cho_doi_soat": 7, "ngay_tien_ve_tai_khoan": 2, "doanh_so_ngay": 50000000})
def doi_soat(d):
    """Số ngày tiền nằm ở hãng vận chuyển và sàn, và số tiền bị giữ bình quân."""
    n = d["ngay_giao_den_thanh_cong"] + d["ngay_cho_doi_soat"] + d["ngay_tien_ve_tai_khoan"]
    return {"so_ngay_tien_bi_giu": n, "tien_bi_giu_binh_quan": r(n * d["doanh_so_ngay"], 0)}


if __name__ == "__main__":
    try:
        main()
    except InputError as e:
        print(json.dumps({"loi": str(e)}, ensure_ascii=False))
        sys.exit(2)
