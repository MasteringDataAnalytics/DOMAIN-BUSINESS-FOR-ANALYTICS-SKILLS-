#!/usr/bin/env python3
"""Công cụ tính chỉ số phân tích dữ liệu ngành Điện tử - Bán dẫn (skill domain-industry-dientubandan).

Cách dùng:
  python3 scripts/electronics_metrics.py list                 # liệt kê lệnh kèm ví dụ đầu vào
  python3 scripts/electronics_metrics.py <lệnh> '<json>'      # chạy một lệnh, đầu vào JSON
  python3 scripts/electronics_metrics.py <lệnh> @file.json    # đầu vào từ file

Kết quả in ra JSON. Đầu vào vô lý thì báo lỗi kèm lý do: đó là tín hiệu về dữ liệu,
hãy tìm nguyên nhân thay vì sửa số cho chạy được. Mọi ví dụ đều là số giả định.
"""
import json, math, sys
from datetime import date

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


# ---------------- A. Doanh thu, đơn hàng, khách hàng ----------------
@cmd({"ky_truoc": {"Bo nguồn": [100, 50], "Bo điều khiển": [200, 30]}, "ky_nay": {"Bo nguồn": [110, 48], "Bo điều khiển": [180, 33], "Camera": [20, 40]}, "phu_phi_linh_kien_ky_nay": 300})
def gia_luong_co_cau(d):
    """PT 01. Tách thay đổi doanh thu thành giá, lượng, cơ cấu và mã mới. Mỗi mã: [số lượng, giá]."""
    p0, p1 = d["ky_truoc"], d["ky_nay"]
    q0, r0 = sum(q for q, _ in p0.values()), sum(q * g for q, g in p0.values())
    need(q0 > 0, "Tổng lượng kỳ trước phải lớn hơn 0")
    moi = {k: v for k, v in p1.items() if k not in p0}
    cu = {k: v for k, v in p1.items() if k in p0}
    q1, r1 = sum(q for q, _ in cu.values()), sum(q * g for q, g in cu.values())
    gia = sum(q * (g - p0[k][1]) for k, (q, g) in cu.items())
    luong = (q1 - q0) * r0 / q0
    rm = sum(q * g for q, g in moi.values())
    out = {"doanh_thu_truoc": r(r0), "doanh_thu_nay": r(r1 + rm), "chenh_lech": r(r1 + rm - r0), "do_luong": r(luong), "do_gia": r(gia),
           "do_co_cau": r(r1 - r0 - gia - luong), "ma_moi": r(rm)}
    if "phu_phi_linh_kien_ky_nay" in d:
        out["do_gia_sau_khi_bo_phu_phi"] = r(gia - d["phu_phi_linh_kien_ky_nay"])
        out["ghi_chu"] = "Phụ phí linh kiện đi qua doanh nghiệp mà không kèm lợi nhuận; đọc phần giá còn lại. Giả định kỳ trước không có phụ phí."
    return out


@cmd({"nhan_rong": [58, 60, 57, 55, 52, 50], "xuat_hoa_don": [55, 56, 57, 58, 57, 56], "don_cho_giao": 92, "tuan_moi_ky": 4.33})
def don_hang_doanh_thu(d):
    """PT 02. Tỷ lệ đơn hàng nhận ròng trên doanh thu từng kỳ, trượt ba kỳ, số kỳ liên tiếp dưới 1,0 và số tuần đơn chờ giao."""
    a, b = d["nhan_rong"], d["xuat_hoa_don"]
    need(len(a) == len(b) >= 1 and min(b) > 0, "Hai chuỗi phải cùng độ dài và doanh thu lớn hơn 0")
    ty = [x / y for x, y in zip(a, b)]
    lt = 0
    for x in reversed(ty):
        if x >= 1:
            break
        lt += 1
    out = {"tung_ky": [r(x, 3) for x in ty], "truot_ba_ky": [r(sum(a[i - 2:i + 1]) / sum(b[i - 2:i + 1]), 3) for i in range(2, len(a))], "so_ky_lien_tiep_duoi_1": lt}
    if "don_cho_giao" in d:
        n = min(3, len(b))
        out["so_tuan_cho_giao"] = r(d["don_cho_giao"] / (sum(b[-n:]) / n / d.get("tuan_moi_ky", 4.33)), 1)
    return out


@cmd({"ty_trong": {"A": 41, "B": 22, "C": 15, "D": 12, "E": 10}, "nguong_noi_bo": 30})
def tap_trung(d):
    """PT 03, 28. Mức phụ thuộc khách hàng, thị trường, nhà cung cấp: tỷ trọng lớn nhất, ba lớn nhất, HHI."""
    v = sorted(d["ty_trong"].values(), reverse=True)
    tot = sum(v)
    need(tot > 0 and min(v) >= 0, "Tỷ trọng phải không âm và tổng lớn hơn 0")
    s = [x / tot * 100 for x in v]
    out = {"lon_nhat": r(s[0]), "ba_lon_nhat": r(sum(s[:3])), "hhi": r(sum(x * x for x in s), 0)}
    if "nguong_noi_bo" in d:
        out["vuot_nguong_noi_bo"] = s[0] > d["nguong_noi_bo"]
    return out


@cmd({"gia_ban": [100, 99, 97, 96, 95, 94, 94, 93], "chi_phi_linh_kien": [100, 99, 98, 97, 100, 104, 108, 112]})
def khoang_cach_gia(d):
    """PT 04. Khoảng cách chỉ số giá bán và chỉ số chi phí linh kiện, quy về cùng gốc 100; kỳ bắt đầu bị âm."""
    a, b = d["gia_ban"], d["chi_phi_linh_kien"]
    need(len(a) == len(b) >= 2 and a[0] > 0 and b[0] > 0, "Hai chuỗi phải cùng độ dài, kỳ đầu lớn hơn 0")
    k = [x / a[0] * 100 - y / b[0] * 100 for x, y in zip(a, b)]
    am = len(k)
    while am and k[am - 1] < 0:
        am -= 1
    out = {"khoang_cach": [r(x, 1) for x in k], "bat_dau_am_lien_tuc_tu_ky": am + 1 if am < len(k) else None}
    if len(a) > 4:
        out["gia_giam_mot_nam_neu_la_quy"] = r((a[-1] / a[-5] - 1) * 100, 1)
    return out


# ---------------- B. Kế hoạch, tồn kho, linh kiện ----------------
@cmd({"khach": {"A": {"du_bao": [100, 120, 90], "thuc_te": [110, 100, 105]}, "B": {"du_bao": [140, 130, 150], "thuc_te": [100, 105, 110]}}})
def du_bao(d):
    """PT 06. Sai số WMAPE và độ lệch dự báo theo khách; độ lệch gần bằng sai số nghĩa là khách luôn báo cao (hoặc thấp)."""
    out = {}
    for k, v in d["khach"].items():
        f, t = v["du_bao"], v["thuc_te"]
        need(len(f) == len(t) and sum(t) > 0, f"Khách {k}: hai chuỗi phải cùng độ dài, tổng thực tế lớn hơn 0")
        w, b = pct(sum(abs(x - y) for x, y in zip(f, t)), sum(t), 1), pct(sum(f) - sum(t), sum(t), 1)
        out[k] = {"wmape": w, "do_lech": b, "cach_doc": "lệch một hướng, trừ phần báo cao trước khi mua" if w and abs(b) >= .7 * w and b > 0 else
                  "lệch một hướng, khách báo thấp" if w and abs(b) >= .7 * w else "lệch hai chiều, cần tồn kho an toàn hơn là hệ số điều chỉnh"}
    return out


@cmd({"ton": {"Nguyên vật liệu": 420, "Hàng đang làm": 66.7, "Thành phẩm": 126.7}, "gia_von_ky": 600, "so_ngay": 90, "ton_nam_truoc_ngay": {"Nguyên vật liệu": 52, "Hàng đang làm": 9, "Thành phẩm": 17}})
def ngay_ton_kho(d):
    """PT 07. Số ngày tồn kho theo tầng và tầng tạo ra mức tăng. Tồn kho dùng bình quân, cùng đơn vị tiền với giá vốn."""
    need(d["gia_von_ky"] > 0, "Giá vốn phải lớn hơn 0")
    n = {k: v / d["gia_von_ky"] * d["so_ngay"] for k, v in d["ton"].items()}
    out = {"theo_tang": {k: r(v, 1) for k, v in n.items()}, "tong_ngay": r(sum(n.values()), 1)}
    if "ton_nam_truoc_ngay" in d:
        c = {k: n[k] - d["ton_nam_truoc_ngay"][k] for k in n}
        t = sum(c.values())
        out.update(tang_ngay={k: r(v, 1) for k, v in c.items()}, tong_tang=r(t, 1), ty_trong_muc_tang={k: pct(v, t, 0) for k, v in c.items()} if t else None)
    return out


@cmd({"ton_kha_dung": {"VDK-01": 900, "TU-10": 9000, "BM-02": 2500}, "gia": {"VDK-01": 60000, "TU-10": 300, "BM-02": 25000},
      "don_hang": [{"ma": "Bo điều khiển", "ke_hoach": 1200, "dinh_muc": {"VDK-01": 1, "TU-10": 4, "BM-02": 1}}, {"ma": "Bo nguồn", "ke_hoach": 1000, "dinh_muc": {"TU-10": 3, "BM-02": 1}}]})
def du_bo(d):
    """PT 08. Mức đủ bộ, cấp tuần tự theo thứ tự ưu tiên đơn; mã chặn và giá trị linh kiện nằm chờ. Tồn khả dụng gồm hàng về đã xác nhận."""
    ton, gia, out = dict(d["ton_kha_dung"]), d.get("gia", {}), []
    for o in d["don_hang"]:
        kh, bom = o["ke_hoach"], o["dinh_muc"]
        need(kh > 0 and all(v > 0 for v in bom.values()), f"{o['ma']}: kế hoạch và định mức phải lớn hơn 0")
        co = {k: math.floor(ton.get(k, 0) / v + 1e-9) for k, v in bom.items()}
        bo = min(kh, min(co.values()))
        chan = sorted(k for k in bom if co[k] < kh)
        cho = sum((min(ton.get(k, 0), kh * v) - bo * v) * gia.get(k, 0) for k, v in bom.items())
        for k, v in bom.items():
            ton[k] = ton.get(k, 0) - bo * v
        out.append({"ma": o["ma"], "bo_lap_duoc": bo, "muc_du_bo": pct(bo, kh, 1), "ma_thieu": {k: kh * bom[k] - co[k] * bom[k] for k in chan}, "gia_tri_nam_cho": r(cho, 0)})
    return {"don_hang": out, "ghi_chu": "Đổi thứ tự đơn rồi chạy lại để so: linh kiện dùng chung cấp cho đơn trước thì không còn cho đơn sau."}


@cmd({"linh_kien": {"DDR4": {"ton": 80000, "nhu_cau_thang": 10000, "don_gia": 118750}, "Chip nguồn cũ": {"ton": 28000, "nhu_cau_thang": 2000, "don_gia": 221430}, "Vi điều khiển": {"ton": 25000, "nhu_cau_thang": 10000, "don_gia": 312000}}, "so_thang_giu": 6})
def ton_du(d):
    """PT 09. Số tháng tồn theo nhu cầu phía trước, giá trị dư thừa vượt số tháng giữ, xếp theo tiền dư."""
    m, out = d.get("so_thang_giu", 6), []
    for k, v in d["linh_kien"].items():
        n = v["nhu_cau_thang"]
        need(n >= 0 and v["ton"] >= 0, f"{k}: tồn và nhu cầu không được âm")
        du = max(0, v["ton"] - n * m) * v["don_gia"]
        out.append({"ma": k, "gia_tri_ton": r(v["ton"] * v["don_gia"], 0), "so_thang": r(v["ton"] / n, 1) if n else None, "gia_tri_du": r(du, 0),
                    "ghi_chu": "" if n else "Nhu cầu bằng 0: kiểm tra đã nhập dự báo chưa trước khi gọi là lỗi thời"})
    return {"xep_theo_tien_du": sorted(out, key=lambda x: -x["gia_tri_du"])}


@cmd({"nhu_cau_san_xuat": 42000, "nhu_cau_bao_hanh": 3000, "ton": 28000, "du_phong_phan_tram": 5})
def mua_cuoi(d):
    """PT 09. Lượng mua cuối khi linh kiện ngừng sản xuất."""
    can = (d["nhu_cau_san_xuat"] + d["nhu_cau_bao_hanh"]) * (1 + d.get("du_phong_phan_tram", 0) / 100)
    return {"tong_can": r(can, 0), "luong_mua_cuoi": r(max(0, can - d["ton"]), 0)}


@cmd({"dong": [["2026-11-02", "2026-11-05", "2026-11-05", 100, 100], ["2026-11-03", "2026-11-03", "2026-11-07", 200, 200], ["2026-11-10", "2026-11-12", "2026-11-12", 150, 120]]})
def giao_dung_han(d):
    """PT 10. Đúng hạn theo ngày khách yêu cầu và theo cam kết đầu tiên. Mỗi dòng: [yêu cầu, cam kết đầu tiên, giao đủ, đặt, đã giao]."""
    L = d["dong"]
    need(L, "Cần ít nhất một dòng")
    D = date.fromisoformat
    yc = ck = du = 0
    tre = []
    for a, b, c, q, g in L:
        full = g >= q
        du += full
        yc += full and D(c) <= D(a)
        ck += full and D(c) <= D(b)
        if D(c) > D(b):
            tre.append((D(c) - D(b)).days)
    n = len(L)
    return {"so_dong": n, "dung_han_theo_yeu_cau": pct(yc, n, 1), "dung_han_theo_cam_ket": pct(ck, n, 1), "giao_du": pct(du, n, 1), "tre_binh_quan_ngay": r(sum(tre) / len(tre), 1) if tre else 0,
            "ghi_chu": "Hai tỷ lệ cách nhau xa: lời hứa chậm hơn nhu cầu. Cả hai cùng thấp: không giữ được lời hứa."}


# ---------------- C. Sản xuất, công suất ----------------
@cmd({"gio_ke_hoach": 22, "hong_may": 2.1, "doi_ma": 2.3, "cham_va_dung_ngan": 2.6, "hang_loi": 0.6})
def oee(d):
    """PT 11. OEE từ giờ mất, hoặc từ số bo: thay hai trường cuối bằng so_bo, bo_dat_lan_dau, giay_chuan."""
    kh = d["gio_ke_hoach"]
    chay = kh - d.get("hong_may", 0) - d.get("doi_ma", 0)
    need(kh > 0 and chay > 0, "Giờ dừng vượt giờ kế hoạch")
    if "so_bo" in d:
        net = d["so_bo"] * d["giay_chuan"] / 3600
        need(d["bo_dat_lan_dau"] <= d["so_bo"], "Số bo đạt lần đầu lớn hơn số bo làm ra")
        tot = net * d["bo_dat_lan_dau"] / d["so_bo"]
    else:
        net = chay - d["cham_va_dung_ngan"]
        tot = net - d["hang_loi"]
    need(tot >= 0, "Tổng giờ mất vượt giờ kế hoạch")
    need(net <= chay * 1.0001, "Tốc độ vượt 100%: thời gian chuẩn đang đặt quá dễ hoặc thiếu giờ chạy")
    mat = {"hong_may": d.get("hong_may", 0), "doi_ma": d.get("doi_ma", 0), "cham_va_dung_ngan": chay - net, "hang_loi": net - tot}
    return {"muc_san_sang": pct(chay, kh, 1), "toc_do": pct(net, chay, 1), "chat_luong": pct(tot, net, 1), "oee": pct(tot, kh, 1), "gio_hieu_dung": r(tot), "mat_lon_nhat": max(mat, key=mat.get), "gio_mat": {k: r(v) for k, v in mat.items()}}


@cmd({"tram": {"In kem hàn": [8.571, 1], "Gắn linh kiện": [11.613, 1], "Hàn lò": [9.474, 1], "Kiểm tra quang học": [10, 1], "Đo mạch": [10.588, 1], "Kiểm tra chức năng": [54.34, 4]}, "nhu_cau_moi_gio": 300})
def diem_nghen(d):
    """PT 12. Sản lượng giờ từng trạm, điểm nghẽn, cân bằng chuyền, mức cần cải thiện. Mỗi trạm: [chu kỳ giây đo thực tế, số máy song song, tỷ lệ đo lại % nếu có]."""
    ct = {}
    for k, v in d["tram"].items():
        need(v[0] > 0 and v[1] >= 1, f"{k}: chu kỳ phải lớn hơn 0, ít nhất một máy")
        ct[k] = v[0] / v[1] * (1 + (v[2] if len(v) > 2 else 0) / 100)
    u = {k: 3600 / v for k, v in ct.items()}
    x = sorted(u, key=u.get)
    out = {"san_luong_gio": {k: r(v, 0) for k, v in u.items()}, "tram_nghen": x[0], "can_bang_chuyen": pct(sum(ct.values()), len(ct) * max(ct.values()), 1)}
    if "nhu_cau_moi_gio" in d:
        nc = d["nhu_cau_moi_gio"]
        out.update(nhip_can_giay=r(3600 / nc), tram_duoi_nhu_cau=[k for k in x if u[k] < nc], cat_thoi_gian_tram_nghen_phan_tram=r(max(0, 1 - u[x[0]] / nc) * 100, 1))
    if len(x) > 1:
        out["nghen_ke_tiep"] = {"tram": x[1], "san_luong_gio": r(u[x[1]], 0)}
    return out


@cmd({"phut_doi_truoc": 70, "phut_doi_sau": 32, "so_lan_moi_ngay": 6, "giay_chuan_moi_bo": 12, "ty_le_doi_ma_chap_nhan": 10})
def doi_ma(d):
    """PT 13. Giờ lấy lại mỗi ngày và cỡ lô tối thiểu trước, sau khi rút ngắn thời gian đổi mã."""
    lo = lambda p: math.ceil(p * 60 / (d["ty_le_doi_ma_chap_nhan"] / 100 * d["giay_chuan_moi_bo"]) - 1e-9)
    a, b, n = d["phut_doi_truoc"], d["phut_doi_sau"], d["so_lan_moi_ngay"]
    return {"gio_mat_truoc": r(a * n / 60, 1), "gio_mat_sau": r(b * n / 60, 1), "gio_lay_lai": r((a - b) * n / 60, 1), "co_lo_toi_thieu_truoc": lo(a), "co_lo_toi_thieu_sau": lo(b),
            "ghi_chu": "Chỉ có giá trị khi giờ lấy lại được dùng để chạy hoặc để giảm cỡ lô."}


@cmd({"san_luong_ngay": 18000, "thoi_gian_chu_ky_ngay": 7.5, "gio_cho_ngay": 5.6, "hang_dang_lam_thuc_dem": 135000})
def hang_dang_lam(d):
    """PT 14. Định luật Little: hàng đang làm = sản lượng ngày × thời gian chu kỳ; kiểm tra với số đếm và tỷ trọng chờ."""
    w = d["san_luong_ngay"] * d["thoi_gian_chu_ky_ngay"]
    out = {"hang_dang_lam_tinh": r(w, 0)}
    if "gio_cho_ngay" in d:
        out["ty_trong_cho"] = pct(d["gio_cho_ngay"], d["thoi_gian_chu_ky_ngay"], 0)
    if "hang_dang_lam_thuc_dem" in d:
        l = pct(d["hang_dang_lam_thuc_dem"] - w, w, 1)
        out.update(lech_voi_so_dem=l, ket_luan="khớp" if abs(l) <= 5 else "lệch trên 5%: có lô ngoài hệ thống hoặc sai mốc thời gian")
    return out


@cmd({"gio_cong_suat": 10000, "gio_chuan_da_san_xuat": 7400, "loi_nhuan_dong_gop_moi_gio": 5.0, "chi_phi_co_dinh": 36000})
def cong_suat(d):
    """PT 15. Mức sử dụng công suất, điểm hòa vốn và lãi hoạt động. Cùng đơn vị tiền."""
    n, g, dg, f = d["gio_cong_suat"], d["gio_chuan_da_san_xuat"], d["loi_nhuan_dong_gop_moi_gio"], d["chi_phi_co_dinh"]
    need(n > 0 and dg > 0, "Giờ công suất và lợi nhuận đóng góp phải lớn hơn 0")
    m, hv = g / n * 100, f / (dg * n) * 100
    return {"muc_su_dung": r(m, 1), "hoa_von": r(hv, 1), "khoang_an_toan_diem": r(m - hv, 1), "lai_hoat_dong": r(g * dg - f), "moi_diem_cong_suat": r(n * .01 * dg),
            "canh_bao": "Trên 100%: xem lại mẫu số, công suất đang là danh định" if m > 100 else "Dưới hòa vốn" if m < hv else ""}


@cmd({"gio_chay": 2160, "su_co": {"Kẹt bộ cấp": [30, 46], "Đồ gá kiểm tra": [7, 31], "Lò hàn": [5, 14], "Máy in kem hàn": [5, 11], "Khác": [7, 18]}, "gio_sua": 82})
def do_tin_cay(d):
    """PT 16. MTBF, thời gian dừng mỗi lần, MTTR nếu có giờ sửa. Mỗi sự cố: [số lần, giờ dừng]."""
    n, h = sum(v[0] for v in d["su_co"].values()), sum(v[1] for v in d["su_co"].values())
    need(n > 0 and d["gio_chay"] > 0, "Cần ít nhất một lần hỏng và giờ chạy lớn hơn 0")
    mb = d["gio_chay"] / n
    out = {"so_lan": n, "gio_dung": h, "mtbf_gio": r(mb, 1), "gio_dung_moi_lan": r(h / n, 1), "san_sang_tinh_ca_cho": pct(mb, mb + h / n, 1),
           "xep_hang": [{"nguyen_nhan": k, "gio": v[1], "ty_trong": pct(v[1], h, 0), "gio_moi_lan": r(v[1] / v[0], 1) if v[0] else None} for k, v in sorted(d["su_co"].items(), key=lambda x: -x[1][1])]}
    if "gio_sua" in d:
        need(d["gio_sua"] <= h, "Giờ sửa lớn hơn giờ dừng")
        out.update(mttr_gio=r(d["gio_sua"] / n, 1), gio_cho=r(h - d["gio_sua"], 1), san_sang_theo_mttr=pct(mb, mb + d["gio_sua"] / n, 1))
    return out


# ---------------- D. Chất lượng, tỷ lệ đạt ----------------
@cmd({"tram": {"In kem hàn": [1000, 992], "Gắn linh kiện": [1000, 988], "Hàn lò": [1000, 981], "Đo mạch": [1000, 986], "Kiểm tra chức năng": [1000, 973]}, "bo_dua_vao": 1000, "bo_dat_sau_sua": 994})
def ty_le_dat(d):
    """PT 17. Tỷ lệ đạt lần đầu từng trạm và tỷ lệ đạt suốt chuỗi (RTY). Mỗi trạm: [bo vào, đạt ngay lần đầu]."""
    f = {}
    for k, (a, b) in d["tram"].items():
        need(a > 0 and 0 <= b <= a, f"{k}: số đạt phải nằm giữa 0 và số vào")
        f[k] = b / a
    rty = math.prod(f.values())
    out = {"dat_lan_dau": {k: pct(v, 1) for k, v in f.items()}, "suot_chuoi_rty": pct(rty, 1), "tram_thap_nhat": min(f, key=f.get)}
    if "bo_dat_sau_sua" in d:
        c = d["bo_dat_sau_sua"] / d["bo_dua_vao"]
        need(c <= 1, "Số bo đạt sau sửa chữa lớn hơn số bo đưa vào")
        out.update(dat_cuoi_sau_sua=pct(c, 1), diem_che_boi_sua_chua=r((c - rty) * 100))
    return out


@cmd({"so_bo": 52500, "co_hoi_moi_bo": 2000, "loi": {"Cầu thiếc": 412, "Thiếu thiếc": 268, "Lệch vị trí": 151, "Dựng linh kiện": 96, "Khác": 123}})
def dpmo(d):
    """PT 18. Số lỗi trên một triệu cơ hội và Pareto loại lỗi. Dùng lỗi đã được xác nhận."""
    n = d["so_bo"] * d["co_hoi_moi_bo"]
    need(n > 0, "Số bo và số cơ hội phải lớn hơn 0")
    t = sum(d["loi"].values())
    return {"tong_loi": t, "dpmo": r(t / n * 1e6), "loi_moi_bo": r(t / d["so_bo"], 4), "pareto": pareto({"nguyen_nhan": d["loi"]})["xep_hang"] if t else []}


@cmd({"so_do": [121, 119, 122, 120, 123, 125, 126, 128, 129, 131, 133, 134], "duoi": 90, "tren": 150, "do_lech_chuan": 5, "trung_tam": 120})
def cpk(d):
    """PT 19. Độ ổn định (vượt giới hạn, bảy điểm cùng hướng, trôi) rồi mới tới Cpk. Thiếu độ lệch chuẩn thì ước từ khoảng dao động liền kề."""
    x, lo, hi = d["so_do"], d["duoi"], d["tren"]
    need(len(x) >= 2 and hi > lo, "Cần ít nhất hai số đo và giới hạn trên lớn hơn giới hạn dưới")
    s = d.get("do_lech_chuan") or sum(abs(b - a) for a, b in zip(x, x[1:])) / (len(x) - 1) / 1.128
    need(s > 0, "Độ lệch chuẩn bằng 0: thiết bị đo có thể đang bị kẹt số")
    tb = sum(x) / len(x)
    tam = d.get("trung_tam", tb)
    ck = lambda v: min(hi - v, v - lo) / (3 * s)
    run = best = 1
    for i in range(1, len(x)):
        same = i > 1 and (x[i] - x[i - 1]) * (x[i - 1] - x[i - 2]) > 0
        run = run + 1 if same else (2 if x[i] != x[i - 1] else 1)
        best = max(best, run)
    vuot = [i + 1 for i, v in enumerate(x) if abs(v - tam) > 3 * s]
    k = max(2, len(x) // 3)
    a, b = sum(x[:k]) / k, sum(x[-k:]) / k
    troi = abs(b - a) > 2 * s / math.sqrt(k) * math.sqrt(2)
    on = not vuot and best < 7 and not troi
    return {"do_lech_chuan": r(s, 3), "gioi_han_kiem_soat": [r(tam - 3 * s), r(tam + 3 * s)], "mau_vuot_gioi_han": vuot, "chuoi_cung_huong_dai_nhat": best, "on_dinh": on, "cpk_ca_chuoi": r(ck(tb)),
            "cpk_nhom_dau": r(ck(a)), "cpk_nhom_cuoi": r(ck(b)), "ket_luan": "Ổn định, dùng được Cpk cả chuỗi" if on else "Quá trình đang trôi hoặc mất kiểm soát: Cpk cả chuỗi không có ý nghĩa, tìm nguyên nhân trước"}


@cmd({"ky": [["T7", 21, 100000], ["T8", 26, 100000], ["T9", 7, 30000]], "muc_tieu": 150})
def dppm(d):
    """PT 20. Lỗi trên một triệu sản phẩm đã giao, kèm khoảng tin cậy 95% để biết biến động thật hay do ít mẫu. Mỗi kỳ: [tên, số lỗi, số giao]."""
    out = []
    for k, c, n in d["ky"]:
        need(n > 0 and 0 <= c <= n, f"{k}: số lỗi phải nằm giữa 0 và số giao")
        # xấp xỉ Byar cho khoảng Poisson
        lo = 0 if c == 0 else c * (1 - 1 / (9 * c) - 1.96 / (3 * math.sqrt(c))) ** 3
        hi = (c + 1) * (1 - 1 / (9 * (c + 1)) + 1.96 / (3 * math.sqrt(c + 1))) ** 3
        e = {"ky": k, "dppm": r(c / n * 1e6, 0), "khoang_95": [r(lo / n * 1e6, 0), r(hi / n * 1e6, 0)]}
        if "muc_tieu" in d:
            e["so_voi_muc_tieu"] = "cao hơn rõ" if lo / n * 1e6 > d["muc_tieu"] else "thấp hơn rõ" if hi / n * 1e6 < d["muc_tieu"] else "chưa phân biệt được"
        out.append(e)
    return {"ky": out, "ghi_chu": "Gán lỗi về tháng sản xuất. Kỳ gần nhất luôn thấp hơn thực tế vì khiếu nại đến trễ."}


@cmd({"khoan": {"Phế phẩm": 1.9, "Sửa chữa": 1.6, "Hàng trả về": 1.2, "Kiểm tra lại": 0.5, "Khác": 0.6}, "doanh_thu": 200, "bien_rong_phan_tram": 5, "giam_phan_tram": 33.3})
def chi_phi_chat_luong(d):
    """PT 21. Chi phí chất lượng kém trên doanh thu, so với lợi nhuận và doanh thu tương đương nếu giảm được."""
    t, dt = sum(d["khoan"].values()), d["doanh_thu"]
    need(dt > 0, "Doanh thu phải lớn hơn 0")
    out = {"tong": r(t), "tren_doanh_thu": pct(t, dt, 1), "xep_hang": pareto({"nguyen_nhan": d["khoan"]})["xep_hang"]}
    if d.get("bien_rong_phan_tram"):
        ln = dt * d["bien_rong_phan_tram"] / 100
        g = t * d.get("giam_phan_tram", 0) / 100
        out.update(so_voi_loi_nhuan_rong=pct(t, ln, 0), tiet_kiem=r(g), tuong_duong_tang_doanh_thu=pct(g, ln, 0))
    return out


@cmd({"may": {"Quang học 1": {"kiem": 100000, "bao_gia": 2400, "lot": 4, "cho_qua": 97500, "do_phu": 97, "giay_xac_nhan": 5}, "Quang học 3": {"kiem": 100000, "bao_gia": 2100, "lot": 12, "cho_qua": 97800, "do_phu": 88, "giay_xac_nhan": 5}}})
def luoi_kiem_tra(d):
    """PT 22. Báo giả, lỗi lọt, giờ xác nhận từng máy; đánh dấu máy ít báo giả nhưng lọt lỗi nhiều."""
    out = {}
    for k, v in d["may"].items():
        need(v["kiem"] > 0 and v["cho_qua"] > 0, f"{k}: số kiểm và số cho qua phải lớn hơn 0")
        out[k] = {"bao_gia": pct(v["bao_gia"], v["kiem"]), "loi_lot_phan_trieu": r(v["lot"] / v["cho_qua"] * 1e6, 0), "do_phu": v.get("do_phu"), "gio_xac_nhan": r(v["bao_gia"] * v.get("giay_xac_nhan", 0) / 3600, 1)}
    if len(out) > 1:
        a, b = min(out, key=lambda k: out[k]["bao_gia"]), max(out, key=lambda k: out[k]["loi_lot_phan_trieu"])
        if a == b:
            return {"may": out, "canh_bao": f"{a} báo giả ít nhất nhưng lọt lỗi nhiều nhất: kiểm tra độ phủ và chạy bo mẫu có lỗi biết trước"}
    return {"may": out}


# ---------------- E. Thiết kế, đóng gói, kiểm thử chip ----------------
@cmd({"dien_tich_mm2": 110, "mat_do_loi_cm2": 0.2, "duong_kinh_mm": 300, "ty_le_dat_thuc_te": 72, "gia_wafer_usd": 3000})
def wafer(d):
    """PT 23. Số die mỗi wafer, tỷ lệ đạt dự tính theo Poisson, so với thực tế, chi phí mỗi die đạt."""
    A, D = d["dien_tich_mm2"], d.get("duong_kinh_mm", 300)
    need(0 < A < math.pi * D * D / 4 and d["mat_do_loi_cm2"] >= 0, "Diện tích die hoặc mật độ lỗi không hợp lệ")
    n = math.floor(math.pi * D * D / 4 / A - math.pi * D / math.sqrt(2 * A))
    y = math.exp(-A / 100 * d["mat_do_loi_cm2"]) * 100
    out = {"die_moi_wafer": n, "dat_du_tinh": r(y, 1)}
    t = d.get("ty_le_dat_thuc_te")
    if t is not None:
        need(0 < t <= 100, "Tỷ lệ đạt thực tế phải trong khoảng 0-100%")
        out.update(chenh_diem=r(t - y, 1), mat_do_loi_suy_nguoc=r(-math.log(t / 100) / (A / 100), 3),
                   cach_doc="Thấp hơn dự tính: tìm lỗi hệ thống, xem bản đồ wafer" if t - y < -3 else "Gần mức dự tính: lỗi ngẫu nhiên, muốn tăng phải giảm mật độ lỗi")
    if "gia_wafer_usd" in d:
        out["usd_moi_die_dat"] = r(d["gia_wafer_usd"] / (n * (t if t is not None else y) / 100), 3)
    return out


@cmd({"truoc": {"chi_phi_moi_chip_vao": 0.2375, "ty_le_dat": 95}, "sau": {"chi_phi_moi_chip_vao": 0.2430, "ty_le_dat": 90}})
def chip_dat(d):
    """Cây nhóm E. Chi phí mỗi chip đạt và tách mức tăng thành phần do tỷ lệ đạt và phần do chi phí đầu vào."""
    a, b = d["truoc"], d["sau"]
    need(0 < a["ty_le_dat"] <= 100 and 0 < b["ty_le_dat"] <= 100, "Tỷ lệ đạt phải trong khoảng 0-100%")
    c0, c1 = a["chi_phi_moi_chip_vao"] / a["ty_le_dat"] * 100, b["chi_phi_moi_chip_vao"] / b["ty_le_dat"] * 100
    yld = a["chi_phi_moi_chip_vao"] / b["ty_le_dat"] * 100 - c0
    return {"truoc": r(c0, 4), "sau": r(c1, 4), "tang_phan_tram": pct(c1 - c0, c0, 1), "do_ty_le_dat": r(yld, 4), "do_chi_phi_dau_vao": r(c1 - c0 - yld, 4)}


@cmd({"lo": {"101": {"Loại 1": 8400, "Loại 2": 900, "Không đạt": 700}, "102": {"Loại 1": 8300, "Loại 2": 1000, "Không đạt": 700}, "103": {"Loại 1": 7100, "Loại 2": 1200, "Không đạt": 1700}}, "loai_hong": ["Không đạt"], "gia": {"Loại 1": 0.5, "Loại 2": 0.3}, "lo_nen": ["101", "102"]})
def lo_chip(d):
    """PT 24. Tỷ lệ đạt sau đóng gói, giá trị lô, cảnh báo lô vượt giới hạn thống kê của các lô nền dù vẫn qua ngưỡng chung."""
    H = set(d["loai_hong"])
    f = lambda v: sum(x for k, x in v.items() if k in H)
    nen = [d["lo"][k] for k in d.get("lo_nen", d["lo"])]
    n0 = sum(sum(v.values()) for v in nen)
    need(n0 > 0, "Lô nền không có dữ liệu")
    p = sum(f(v) for v in nen) / n0
    out = {}
    for k, v in d["lo"].items():
        n = sum(v.values())
        need(n > 0, f"Lô {k} không có chip")
        gh = p + 3 * math.sqrt(p * (1 - p) / n)
        out[k] = {"ty_le_dat": pct(n - f(v), n, 1), "khong_dat": pct(f(v), n, 1), "gioi_han_khong_dat": r(gh * 100, 1), "giu_lo": f(v) / n > gh, "gia_tri": r(sum(x * d.get("gia", {}).get(q, 0) for q, x in v.items()), 0)}
    return {"nen_khong_dat": r(p * 100, 1), "lo": out, "ghi_chu": "Giới hạn chỉ tính biến động do lấy mẫu; các lô thật dao động nhiều hơn thì ước từ lịch sử nhiều lô."}


@cmd({"usd_moi_gio_may": 60, "giay_moi_luot": 6.0, "chip_song_song": 4, "muc_su_dung": 85, "ty_le_dat": 95, "giay_moi_luot_truoc": 8.4, "chip_moi_nam": 50000000})
def kiem_thu(d):
    """PT 25. Chi phí kiểm thử mỗi chip, mỗi chip đạt, tiết kiệm mỗi năm và năng lực tăng thêm khi rút thời gian."""
    need(0 < d["muc_su_dung"] <= 100 and d["chip_song_song"] >= 1, "Mức sử dụng 0-100%, ít nhất một chip song song")
    c = lambda s: d["usd_moi_gio_may"] * s / (3600 * d["chip_song_song"] * d["muc_su_dung"] / 100)
    a = c(d["giay_moi_luot"])
    out = {"usd_moi_chip": r(a, 4)}
    if "ty_le_dat" in d:
        out["usd_moi_chip_dat"] = r(a / d["ty_le_dat"] * 100, 4)
    if "giay_moi_luot_truoc" in d:
        t = d["giay_moi_luot_truoc"]
        out.update(usd_moi_chip_truoc=r(c(t), 4), giam_thoi_gian=pct(t - d["giay_moi_luot"], t, 0), nang_luc_tang_them=pct(t - d["giay_moi_luot"], d["giay_moi_luot"], 0))
        if "chip_moi_nam" in d:
            out["tiet_kiem_usd_moi_nam"] = r((c(t) - a) * d["chip_moi_nam"], 0)
    return out


@cmd({"giay_1_chip": 5.0, "giay_n_chip": 6.5, "n": 4})
def song_song(d):
    """PT 25. Hiệu suất song song khi kiểm nhiều chip một lượt."""
    need(d["n"] >= 2 and d["giay_1_chip"] > 0, "Cần ít nhất hai chip song song")
    e = 1 - (d["giay_n_chip"] - d["giay_1_chip"]) / ((d["n"] - 1) * d["giay_1_chip"])
    return {"hieu_suat_song_song": r(e * 100, 1), "giay_moi_chip": r(d["giay_n_chip"] / d["n"], 3)}


@cmd({"thuc_te": [42, 51, 58, 63, 66, 68, 69, 72, 78, 82, 84, 85], "ke_hoach": [45, 55, 63, 70, 75, 79, 82, 84, 86, 87, 88, 89], "muc_tieu": 85, "luong_vao_moi_tuan": 10000, "gia_tri_moi_san_pham": 12})
def tang_ty_le_dat(d):
    """PT 26. Tuần đạt mục tiêu so với kế hoạch, đoạn chững (dưới 3 điểm mỗi tuần, khi còn dưới mục tiêu) và thiệt hại do chậm."""
    a, k, m = d["thuc_te"], d["ke_hoach"], d["muc_tieu"]
    need(len(a) <= len(k), "Kế hoạch phải dài ít nhất bằng thực tế")
    t = lambda s: next((i + 1 for i, v in enumerate(s) if v >= m), None)
    ta, tk = t(a), t(k)
    out = {"tuan_dat_thuc_te": ta, "tuan_dat_ke_hoach": tk, "cham_tuan": ta - tk if ta and tk else None, "tuan_tang_duoi_3_diem": [i + 1 for i in range(1, len(a)) if a[i] - a[i - 1] < 3 and a[i] < m]}
    if "luong_vao_moi_tuan" in d:
        out["thiet_hai"] = r(sum((y - x) / 100 for x, y in zip(a, k)) * d["luong_vao_moi_tuan"] * d.get("gia_tri_moi_san_pham", 0), 0)
    return out


@cmd({"khau": {"Thiết kế logic": [14, 16], "Kiểm chứng": [18, 27], "Bố trí mạch": [12, 13], "Chế tạo mẫu": [14, 14], "Đo kiểm mẫu": [8, 11]}})
def tien_do(d):
    """PT 27. Mức chậm từng khâu và khâu gây chậm nhiều nhất. Mỗi khâu: [tuần kế hoạch, tuần thực tế]."""
    c = {k: b - a for k, (a, b) in d["khau"].items()}
    duong = sum(v for v in c.values() if v > 0)
    return {"tong_ke_hoach": sum(v[0] for v in d["khau"].values()), "tong_thuc_te": sum(v[1] for v in d["khau"].values()), "cham": c, "ty_trong_muc_cham": {k: pct(v, duong, 0) for k, v in c.items() if v > 0},
            "ghi_chu": "Các khâu chạy song song nên tổng này không phải thời gian dự án."}


# ---------------- F. Chuỗi cung ứng, xuất xứ, thuế ----------------
@cmd({"linh_kien": {"VDK-01": {"so_hang_duyet": 1, "ton_va_dang_ve": 12000, "nhu_cau_ngay": 600, "ngay_khoi_phuc": 120, "doanh_thu_ngay_lien_quan": 1.2, "gia_tri_mua": 40}, "TU-10": {"so_hang_duyet": 3, "ton_va_dang_ve": 90000, "nhu_cau_ngay": 3000, "ngay_khoi_phuc": 20, "doanh_thu_ngay_lien_quan": 2.0, "gia_tri_mua": 5}}})
def nguon_linh_kien(d):
    """PT 28. Tỷ trọng nguồn duy nhất, số ngày chịu được và doanh thu chịu rủi ro nếu nguồn đứt."""
    L, out = d["linh_kien"], []
    for k, v in L.items():
        need(v["nhu_cau_ngay"] > 0, f"{k}: nhu cầu ngày phải lớn hơn 0")
        s = v["ton_va_dang_ve"] / v["nhu_cau_ngay"]
        out.append({"ma": k, "nguon_duy_nhat": v["so_hang_duyet"] <= 1, "ngay_chiu_duoc": r(s, 0), "ngay_thieu": r(max(0, v["ngay_khoi_phuc"] - s), 0), "doanh_thu_rui_ro": r(max(0, v["ngay_khoi_phuc"] - s) * v["doanh_thu_ngay_lien_quan"], 1)})
    t = sum(v["gia_tri_mua"] for v in L.values())
    return {"ty_trong_nguon_duy_nhat": pct(sum(v["gia_tri_mua"] for v in L.values() if v["so_hang_duyet"] <= 1), t, 0), "xep_theo_rui_ro": sorted(out, key=lambda x: -x["doanh_thu_rui_ro"]),
            "ghi_chu": "Không cộng doanh thu rủi ro giữa các mã: nhiều linh kiện có thể cùng nằm trong một sản phẩm."}


@cmd({"nha_cung_cap": {"NCC 1": {"gia_mua": 1000, "kiem_tra_sua": 8, "dung_chuyen": 2}, "NCC 3": {"gia_mua": 960, "kiem_tra_sua": 38, "dung_chuyen": 42}}})
def chi_phi_that(d):
    """PT 29. Chi phí thật của từng nhà cung cấp cho cùng một lượng hàng, so với nhà cung cấp có đơn giá thấp nhất."""
    t = {k: v["gia_mua"] + sum(x for q, x in v.items() if q != "gia_mua") for k, v in d["nha_cung_cap"].items()}
    m = min(t, key=t.get)
    g = min(d["nha_cung_cap"], key=lambda k: d["nha_cung_cap"][k]["gia_mua"])
    return {"chi_phi_that": t, "re_nhat_theo_don_gia": g, "re_nhat_thuc_su": m, "chenh_so_voi_re_nhat": {k: pct(v - t[m], t[m], 1) for k, v in t.items()}}


@cmd({"tri_gia_xuat": 50, "linh_kien_khong_xuat_xu": 31, "nguong": 40})
def xuat_xu(d):
    """PT 30. Hàm lượng giá trị khu vực, phần thiếu và trị giá linh kiện cần chuyển sang nguồn có xuất xứ."""
    x, n, g = d["tri_gia_xuat"], d["linh_kien_khong_xuat_xu"], d.get("nguong", 40)
    need(x > 0 and 0 <= n <= x, "Trị giá linh kiện không xuất xứ phải nằm giữa 0 và trị giá xuất")
    v = (x - n) / x * 100
    return {"ham_luong_khu_vuc": r(v, 1), "phan_thieu_diem": r(max(0, g - v), 1), "tri_gia_can_chuyen": r(max(0, n - x * (1 - g / 100))),
            "ghi_chu": "Công thức gián tiếp của nhiều hiệp định thương mại. Hoa Kỳ xét chuyển đổi đáng kể, không dùng công thức này. Kết luận xuất xứ cần chuyên môn hải quan."}


@cmd({"ma_hang": {"Loa thông minh": {"bien_gop": 16, "mien_tru": False}, "Bo nguồn": {"bien_gop": 13, "mien_tru": False}, "Máy tính bảng": {"bien_gop": 8, "mien_tru": True}}, "nha_may_chiu": 30, "muc_thue": [12.5, 20, 35], "tri_gia_thue_tren_gia_ban": 100})
def thue_quan(d):
    """PT 31. Biên gộp sau thuế theo từng mức thuế, mức thuế hòa vốn. Phải tra miễn trừ theo mã hàng trước; mức đề xuất chưa phải mức đang thu."""
    s, b = d["nha_may_chiu"] / 100, d.get("tri_gia_thue_tren_gia_ban", 100) / 100
    need(0 <= s <= 1, "Phần nhà máy chịu phải trong khoảng 0-100%")
    out = {}
    for k, v in d["ma_hang"].items():
        out[k] = {"mien_tru": True, "bien_giu_nguyen": v["bien_gop"]} if v.get("mien_tru") else {"bien_sau_thue": {str(t): r(v["bien_gop"] - t * b * s, 1) for t in d["muc_thue"]}, "muc_thue_hoa_von": r(v["bien_gop"] / (s * b), 1) if s else None}
    return {"ma_hang": out, "ghi_chu": "Giả định giá bán và lượng bán không đổi. Ghi rõ mức nào đang áp dụng, mức nào là đề xuất và ngày tra."}


# ---------------- G. Chi phí, lợi nhuận, vốn ----------------
@cmd({"linh_kien": {"Bộ nhớ": {"luong": 10000, "gia_chuan": 10.0, "gia_thuc": 13.1, "gia_thi_truong_truoc": 10.0, "gia_thi_truong_nay": 14.0}, "Vi điều khiển": {"luong": 10000, "gia_chuan": 5.0, "gia_thuc": 5.9, "gia_thi_truong_truoc": 5.0, "gia_thi_truong_nay": 5.4}}})
def gia_mua(d):
    """PT 32. Chênh lệch giá mua, tách phần do thị trường và phần do mua hàng (đàm phán, mua gấp, tỷ giá)."""
    out, T = {}, [0, 0]
    for k, v in d["linh_kien"].items():
        c, m = (v["gia_thuc"] - v["gia_chuan"]) * v["luong"], (v["gia_thi_truong_nay"] - v["gia_thi_truong_truoc"]) * v["luong"]
        T[0] += c; T[1] += m
        out[k] = {"chenh_lech": r(c, 0), "do_thi_truong": r(m, 0), "do_mua_hang": r(c - m, 0)}
    return {"linh_kien": out, "tong": {"chenh_lech": r(T[0], 0), "do_thi_truong": r(T[1], 0), "do_mua_hang": r(T[0] - T[1], 0)}, "ghi_chu": "Phần do mua hàng âm là mua tốt hơn thị trường. Đúng nhất khi giá chuẩn lấy cùng thời điểm với giá thị trường kỳ trước."}


@cmd({"linh_kien": 46.4, "nhan_cong": 2.9, "nang_luong": 0.5, "chat_luong_kem": 1.7, "khau_hao": 2.6, "chi_phi_chung": 1.9, "muc_su_dung_thuc_te": 74, "muc_su_dung_binh_thuong": 85})
def gia_thanh(d):
    """PT 33. Giá thành ở mức công suất thực tế và mức bình thường; phần chênh là chi phí thiếu việc, không phải lỗi của mã hàng."""
    cd = d["khau_hao"] + d["chi_phi_chung"]
    bd = d["nhan_cong"] + d["nang_luong"] + d["chat_luong_kem"]
    t = d["linh_kien"] + bd + cd
    out = {"chi_phi_chuyen_doi": r(bd + cd), "gia_thanh": r(t), "chuyen_doi_tren_gia_thanh": pct(bd + cd, t, 1)}
    if "muc_su_dung_binh_thuong" in d:
        need(d["muc_su_dung_binh_thuong"] > 0, "Mức sử dụng bình thường phải lớn hơn 0")
        b = cd * d["muc_su_dung_thuc_te"] / d["muc_su_dung_binh_thuong"]
        out.update(gia_thanh_o_cong_suat_binh_thuong=r(t - cd + b), chi_phi_thieu_viec_moi_san_pham=r(cd - b))
    return out


@cmd({"khach": {"A": {"doanh_thu": 82, "bien_gop": 6.5, "phuc_vu": 0.9, "gio_nghen": 260}, "B": {"doanh_thu": 44, "bien_gop": 4.1, "phuc_vu": 1.1, "gio_nghen": 150}, "C": {"doanh_thu": 30, "bien_gop": 12.5, "phuc_vu": 0.3, "gio_nghen": 90}, "D": {"doanh_thu": 24, "bien_gop": 9.8, "phuc_vu": 0.3, "gio_nghen": 60}, "E": {"doanh_thu": 20, "bien_gop": 14.2, "phuc_vu": 0.2, "gio_nghen": 95}}})
def bien_khach(d):
    """PT 34. Biên gộp, lợi nhuận đóng góp và lợi nhuận mỗi giờ trạm nghẽn theo khách; hai cách xếp hạng."""
    K = {}
    G = sum(v["doanh_thu"] * v["bien_gop"] / 100 for v in d["khach"].values())
    for k, v in d["khach"].items():
        g = v["doanh_thu"] * v["bien_gop"] / 100
        dg = g - v.get("phuc_vu", 0)
        K[k] = {"loi_nhuan_gop": r(g), "ty_trong_loi_nhuan_gop": pct(g, G, 0), "dong_gop": r(dg), "bien_dong_gop": pct(dg, v["doanh_thu"], 1), "dong_gop_moi_gio_nghen": r(dg / v["gio_nghen"], 4) if v.get("gio_nghen") else None}
    s = lambda f: sorted(K, key=lambda k: -(K[k][f] or -9e9))
    return {"khach": K, "xep_theo_bien_phan_tram": s("bien_dong_gop"), "xep_theo_gio_nghen": s("dong_gop_moi_gio_nghen"), "ghi_chu": "Nhà máy kín việc thì xếp theo giờ nghẽn; còn trống thì mọi đơn có đóng góp dương đều đáng nhận."}


@cmd({"truoc": {"ton": 78, "phai_thu": 52, "phai_tra": 61}, "nay": {"ton": 92, "phai_thu": 63, "phai_tra": 56}, "doanh_thu_thang": 216, "gia_von_thang": 190, "lai_suat_nam": 7})
def chu_ky_tien(d):
    """PT 35. Chu kỳ tiền mặt, thành phần gây tăng, vốn phải vay thêm và lãi. Thiếu giá vốn thì quy hết theo doanh thu (cao hơn thực tế)."""
    c = lambda v: v["ton"] + v["phai_thu"] - v["phai_tra"]
    a, b = d["truoc"], d["nay"]
    dt, gv = d["doanh_thu_thang"] / 30, d.get("gia_von_thang", d["doanh_thu_thang"]) / 30
    t = {"ton": b["ton"] - a["ton"], "phai_thu": b["phai_thu"] - a["phai_thu"], "phai_tra": a["phai_tra"] - b["phai_tra"]}
    v = t["phai_thu"] * dt + (t["ton"] + t["phai_tra"]) * gv
    out = {"truoc": c(a), "nay": c(b), "tang_ngay": c(b) - c(a), "do_thanh_phan": t, "von_them": r(v, 0)}
    if "lai_suat_nam" in d:
        out["lai_vay_moi_nam"] = r(v * d["lai_suat_nam"] / 100, 1)
    return out


@cmd({"von_dau_tu": 18, "dong_tien": [11, 11.5, 11.5, 10, 8], "chiet_khau": 12, "tram_nghen": True})
def dau_tu(d):
    """PT 36. NPV và thời gian hoàn vốn trên dòng tiền tăng thêm. Máy không đặt ở trạm nghẽn thì không cộng doanh thu tăng thêm."""
    I, k = d["von_dau_tu"], d["chiet_khau"] / 100
    need(I > 0 and k > -1, "Vốn đầu tư phải lớn hơn 0")
    acc, hv = -I, None
    for i, c in enumerate(d["dong_tien"]):
        if hv is None and acc + c >= 0 and c > 0:
            hv = i - acc / c
        acc += c
    out = {"npv": r(sum(c / (1 + k) ** (i + 1) for i, c in enumerate(d["dong_tien"])) - I, 1), "hoan_von_nam": r(hv, 1), "dong_tien_luy_ke": r(acc, 1)}
    if d.get("tram_nghen") is False:
        out["canh_bao"] = "Máy không ở trạm nghẽn: sản lượng nhà máy không tăng, dòng tiền chỉ được gồm chi phí tiết kiệm"
    return out


# ---------------- H. Con người, năng lượng, tuân thủ ----------------
@cmd({"thang": [2.8, 6.5, 5.9, 3.4, 2.9, 2.7, 3.8, 4.6, 3.9, 3.1, 2.9, 3.0], "lao_dong": 3000, "chi_phi_thay_mot_nguoi_trieu": 9})
def nghi_viec(d):
    """PT 37. Cộng cả năm từ tỷ lệ tháng, tháng cao nhất, số lượt nghỉ và chi phí thay người."""
    m = d["thang"]
    need(all(0 <= x <= 100 for x in m), "Tỷ lệ tháng phải trong khoảng 0-100%")
    out = {"cong_cac_thang": r(sum(m), 1), "binh_quan_thang": r(sum(m) / len(m), 1), "thang_cao_nhat": m.index(max(m)) + 1}
    if "lao_dong" in d:
        n = sum(m) / 100 * d["lao_dong"]
        out.update(luot_nghi=r(n, 0), chi_phi_ty=r(n * d.get("chi_phi_thay_mot_nguoi_trieu", 0) / 1000, 1))
    return out


@cmd({"chuyen": {"1": {"dat": 9240, "nguoi": 44, "gio": 10, "gio_chuan_sp": 0.045, "gio_lam_them": 40}, "3": {"dat": 6160, "nguoi": 44, "gio": 10, "gio_chuan_sp": 0.05, "gio_lam_them": 79}}})
def nang_suat(d):
    """PT 38. UPPH, hiệu suất theo giờ chuẩn và tỷ lệ làm thêm. Người gồm cả gián tiếp; giờ lam_them là tổng giờ công làm thêm."""
    out = {}
    for k, v in d["chuyen"].items():
        h = v["nguoi"] * v["gio"]
        need(h > 0 and v.get("gio_lam_them", 0) <= h, f"Chuyền {k}: giờ công không hợp lệ")
        out[k] = {"upph": r(v["dat"] / h, 1), "hieu_suat_lao_dong": pct(v["dat"] * v["gio_chuan_sp"], h, 0) if "gio_chuan_sp" in v else None, "ty_le_lam_them": pct(v.get("gio_lam_them", 0), h, 0)}
    return {"chuyen": out, "ghi_chu": "Chuyền làm mã khác nhau thì so hiệu suất theo giờ chuẩn, không so UPPH thô."}


@cmd({"diem": [[10, 50.1], [12, 53.3], [14, 56.5], [16, 59.9], [18, 62.9]]})
def dien_nen(d):
    """PT 39. Điện nền và điện theo sản lượng bằng hồi quy tuyến tính. Mỗi ngày: [sản lượng nghìn sản phẩm, MWh]."""
    p, n = d["diem"], len(d["diem"])
    need(n >= 5, "Cần ít nhất năm ngày có sản lượng khác nhau")
    mx, my = sum(x for x, _ in p) / n, sum(y for _, y in p) / n
    sxx = sum((x - mx) ** 2 for x, _ in p)
    need(sxx > 0, "Sản lượng các ngày bằng nhau, không tách được điện nền")
    b = sum((x - mx) * (y - my) for x, y in p) / sxx
    a = my - b * mx
    sst = sum((y - my) ** 2 for _, y in p)
    r2 = 1 - sum((y - a - b * x) ** 2 for x, y in p) / sst if sst else 0
    return {"dien_nen_mwh_ngay": r(a, 1), "kwh_moi_san_pham": r(b, 3), "ty_trong_nen": pct(a, my, 0), "r2": r(r2, 3), "canh_bao": "" if r2 > .6 and a > 0 and b > 0 else "Quan hệ yếu hoặc hệ số âm: tách theo nhiệt độ ngoài trời hoặc loại sản phẩm trước khi dùng"}


@cmd({"nhien_lieu": {"Dầu DO": [100000, 2.7]}, "dien_mwh": 13000, "he_so_dien": 0.66, "san_luong": 5000000})
def phat_thai(d):
    """PT 40. Phát thải phạm vi 1 và 2 (tấn CO2 tương đương). Nhiên liệu: [lượng, kg CO2e mỗi đơn vị]. Hệ số điện là số nhập vào: tra mức công bố mới nhất."""
    p1 = sum(a * b for a, b in d["nhien_lieu"].values()) / 1000
    p2 = d["dien_mwh"] * d["he_so_dien"]
    out = {"pham_vi_1": r(p1, 0), "pham_vi_2": r(p2, 0), "ty_trong_pham_vi_2": pct(p2, p1 + p2, 0)}
    if d.get("san_luong"):
        out["kg_moi_san_pham"] = r((p1 + p2) * 1000 / d["san_luong"], 3)
    return out


# ---------------- lệnh dùng chung ----------------
@cmd({"nguyen_nhan": {"Kẹt bộ cấp": 46, "Đồ gá kiểm tra": 31, "Lò hàn": 14, "Máy in kem hàn": 11, "Khác": 18}})
def pareto(d):
    """Xếp hạng nguyên nhân và tỷ trọng lũy kế; đánh dấu nhóm tạo ra 80%."""
    items = sorted(d["nguyen_nhan"].items(), key=lambda x: -x[1])
    tot = sum(v for _, v in items)
    need(tot > 0, "Tổng phải lớn hơn 0")
    acc, out = 0, []
    for k, v in items:
        acc += v
        out.append({"nguyen_nhan": k, "gia_tri": v, "ty_trong": pct(v, tot, 1), "luy_ke": pct(acc, tot, 1), "nhom_80": pct(acc - v, tot) < 80})
    return {"tong": r(tot), "xep_hang": out}


@cmd({"buoc": [["Yêu cầu báo giá", 120], ["Báo giá đã gửi", 96], ["Vào vòng làm mẫu", 40], ["Thắng", 22]]})
def pheu(d):
    """PT 05. Tỷ lệ chuyển qua từng bước, bước rơi nhiều nhất."""
    b = d["buoc"]
    need(len(b) >= 2 and b[0][1] > 0, "Cần ít nhất hai bước, bước đầu lớn hơn 0")
    out = []
    for i, (k, v) in enumerate(b):
        if i:
            need(v <= b[i - 1][1], f"Bước '{k}' lớn hơn bước trước: hai bước đang đếm khác đơn vị hoặc khác kỳ")
        out.append({"buoc": k, "so_luong": v, "tren_buoc_truoc": pct(v, b[i - 1][1], 1) if i else None, "tren_buoc_dau": pct(v, b[0][1], 1)})
    return {"cac_buoc": out, "roi_nhieu_nhat_o": b[max(range(1, len(b)), key=lambda i: b[i - 1][1] - b[i][1])][0]}


@cmd({"truoc": 94.1, "sau": 96.4, "nhom_doi_chung_truoc": 95.0, "nhom_doi_chung_sau": 95.8})
def doi_chung(d):
    """Hiệu quả của một thay đổi so với dây chuyền đối chứng: chênh lệch của chênh lệch."""
    a, b = d["sau"] - d["truoc"], d["nhom_doi_chung_sau"] - d["nhom_doi_chung_truoc"]
    return {"thay_doi_nhom_ap_dung": r(a), "thay_doi_doi_chung": r(b), "hieu_qua_rieng": r(a - b), "ghi_chu": "Hai nhóm phải chạy cùng mã hàng, cùng thời gian."}


@cmd({"loi_qua_may": 72, "tong_loi": 100, "san_luong_qua_may": 33.3, "tong_san_luong": 100})
def ty_so_rui_ro(d):
    """PT 18, 20, 24. Lỗi có tập trung bất thường ở một máy, ca, lô không: tỷ lệ lỗi qua máy đó so với phần còn lại."""
    a, A, n, N = d["loi_qua_may"], d["tong_loi"], d["san_luong_qua_may"], d["tong_san_luong"]
    need(0 <= a <= A and 0 < n < N, "Số qua máy phải nhỏ hơn tổng")
    k = (a / n) / ((A - a) / (N - n)) if A > a else None
    return {"ty_trong_loi": pct(a, A, 0), "ty_trong_san_luong": pct(n, N, 0), "gap_may_lan_phan_con_lai": r(k, 1), "ghi_chu": "Đây là chỗ cần điều tra trước, chưa phải kết luận: kiểm lại trên cùng mã hàng và chạy bo mẫu có lỗi biết trước."}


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
    except (OSError, ValueError) as e:
        raise InputError(f"Không đọc được đầu vào: {e}")
    try:
        print(json.dumps(f(d), ensure_ascii=False, indent=2))
    except (TypeError, ZeroDivisionError, AttributeError, IndexError) as e:
        raise InputError(f"Đầu vào sai dạng hoặc chia cho 0 ({e}); ví dụ đầu vào: {json.dumps(ex, ensure_ascii=False)}")
    except KeyError as e:
        raise InputError(f"Thiếu trường {e}; ví dụ đầu vào: {json.dumps(ex, ensure_ascii=False)}")


if __name__ == "__main__":
    try:
        main()
    except InputError as e:
        print(json.dumps({"loi": str(e)}, ensure_ascii=False))
        sys.exit(2)
