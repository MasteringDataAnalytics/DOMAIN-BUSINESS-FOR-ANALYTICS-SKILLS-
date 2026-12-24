#!/usr/bin/env python3
"""Công cụ tính chỉ số ngành Tài chính tiêu dùng, Fintech và Ví điện tử (skill domain-industry-taichinhtieudung).

Cách dùng:
  python3 scripts/consumer_fintech_metrics.py list               # liệt kê lệnh kèm ví dụ đầu vào
  python3 scripts/consumer_fintech_metrics.py <lệnh> '<json>'    # chạy một lệnh, đầu vào JSON
  python3 scripts/consumer_fintech_metrics.py <lệnh> @file.json  # đầu vào từ file
  python3 scripts/consumer_fintech_metrics.py tu_kiem            # tính lại các ví dụ của 30 phân tích

Kết quả in ra JSON. Tỷ lệ nhập và trả theo phần trăm (12 nghĩa là 12%). Đầu vào vô lý thì báo lỗi kèm lý do:
đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được.
Ví dụ dùng số giả định. Công cụ phục vụ phân tích danh mục, không dùng để duyệt hay từ chối vay một người thật.
"""
import json, sys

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
    return None if x is None else round(x, d)


# ---------------- khách hàng (nhóm A, B) ----------------
@cmd({"buoc": [["Bắt đầu đăng ký", 100000], ["Chụp xong giấy tờ", 82000], ["Qua đối chiếu khuôn mặt", 67000], ["Mở được ví", 61000], ["Liên kết ngân hàng", 43000]], "buoc_ket_qua": 3})
def pheu(d):
    """Phễu mở ví hoặc phễu vay: tỷ lệ qua từng bước, bước mất nhiều người nhất. buoc_ket_qua: thứ tự bước (từ 0) lấy làm tỷ lệ hoàn tất, mặc định bước cuối (PT 01, 15)."""
    b = d["buoc"]
    need(len(b) >= 2 and all(x[1] >= 0 for x in b) and b[0][1] > 0, "Cần ít nhất hai bước, số không âm, bước đầu lớn hơn 0")
    for a, c in zip(b, b[1:]):
        need(c[1] <= a[1], f"Bước '{c[0]}' nhiều hơn bước '{a[0]}': đang đếm lượt thử thay vì người, hoặc khác cửa sổ thời gian")
    k = d.get("buoc_ket_qua", len(b) - 1)
    need(0 < k < len(b), "buoc_ket_qua phải là một bước sau bước đầu")
    out = [{"tu": a[0], "den": c[0], "qua_buoc_phan_tram": pct(c[1], a[1]), "mat": a[1] - c[1]} for a, c in zip(b, b[1:])]
    m = max(x["mat"] for x in out)
    return {"cac_buoc": out, "mat_nhieu_nhat": [x["den"] for x in out if x["mat"] == m], "ty_le_hoan_tat_phan_tram": pct(b[k][1], b[0][1]), "tinh_toi_buoc": b[k][0]}


@cmd({"kenh": {"Giới thiệu bạn bè": {"cac": 62000, "bien_thang": 12000}, "Quảng cáo số": {"chi_phi": 1850000000, "khach_kich_hoat": 10000, "bien_thang": 12000}}, "hoan_von_muc_tieu_thang": 12})
def hoan_von(d):
    """CAC trên khách kích hoạt, số tháng hoàn vốn, CAC tối đa theo mục tiêu (PT 02). Mỗi kênh nhập cac, hoặc chi_phi (gồm khuyến mại khách mới, hoa hồng) và khach_kich_hoat."""
    out = {}
    t = d["hoan_von_muc_tieu_thang"]
    for k, x in d["kenh"].items():
        if "cac" in x:
            c = x["cac"]
        else:
            need(x["khach_kich_hoat"] > 0, f"{k}: khách kích hoạt phải lớn hơn 0; không dùng số ví mở hay lượt cài đặt")
            c = x["chi_phi"] / x["khach_kich_hoat"]
        need(x["bien_thang"] > 0, f"{k}: biên đóng góp không dương thì không bao giờ hoàn vốn; xem PT 12 trước")
        out[k] = {"cac": r(c, 0), "hoan_von_thang": r(c / x["bien_thang"], 1), "cac_toi_da": r(x["bien_thang"] * t, 0), "vuot_nguong": c > x["bien_thang"] * t}
    return out


@cmd({"kenh": {"Giới thiệu bạn bè": {"bien_thang": 12000, "roi_bo_thang": 4.166667, "cac": 62000}, "Quảng cáo số": {"bien_thang": 12000, "roi_bo_thang": 5.882353, "cac": 185000}}, "tran_thang": 36})
def ltv_cac(d):
    """Giá trị vòng đời theo biên đóng góp, chia CAC (PT 09). Số tháng gắn bó = 1 / tỷ lệ rời bỏ tháng, có trần. ton_that_tin_dung: tổn thất dự kiến mỗi khách nếu là khách vay."""
    tran, out = d.get("tran_thang", 36), {}
    for k, x in d["kenh"].items():
        need(0 < x["roi_bo_thang"] <= 100, f"{k}: tỷ lệ rời bỏ tháng phải trong khoảng 0 tới 100%")
        need(x["cac"] > 0, f"{k}: CAC phải lớn hơn 0")
        n0 = 100 / x["roi_bo_thang"]
        n = min(n0, tran)
        ltv = x["bien_thang"] * n - x.get("ton_that_tin_dung", 0)
        out[k] = {"thang_gan_bo": r(n, 1), "bi_chan_tran": n0 > tran, "ltv": r(ltv, 0), "ltv_tren_cac": r(ltv / x["cac"])}
    return {"kenh": out, "ghi_chu": "Ngưỡng 3 lần là ngưỡng nội bộ minh họa, không phải chuẩn ngành. Dùng biên đóng góp, không dùng doanh thu."}


@cmd({"nhom": {"Quý IV/2024": [54, None, None, 28], "Quý III/2025": [44, None, None, 17]}, "ky": ["1 tháng", "3 tháng", "6 tháng", "12 tháng"]})
def giu_chan(d):
    """So các nhóm khách vào cùng kỳ ở cùng độ tuổi (PT 06). Nhập phần trăm; mốc chưa đủ tuổi để null."""
    ky, nh = d["ky"], d["nhom"]
    for k, v in nh.items():
        need(len(v) == len(ky), f"Nhóm '{k}' phải có {len(ky)} mốc")
        s = [x for x in v if x is not None]
        need(all(0 <= x <= 100 for x in s), f"Nhóm '{k}': tỷ lệ phải trong khoảng 0 tới 100%")
        need(all(b <= a for a, b in zip(s, s[1:])), f"Nhóm '{k}' có tỷ lệ tăng lại: khách quay lại đang bị trộn vào, hoặc định nghĩa đổi giữa chừng")
    ten = list(nh)
    goc = nh[ten[0]]
    return {"nhom_goc": ten[0], "chenh_diem_so_voi_nhom_goc": {k: {ky[i]: r(v[i] - goc[i]) for i in range(len(ky)) if v[i] is not None and goc[i] is not None} for k, v in nh.items() if k != ten[0]}}


@cmd({"dau_ky": 1600, "moi": 210, "quay_lai": 60, "ngu_dong": 250, "giam_ngu_dong_phan_tram": 25})
def khach_hoat_dong(d):
    """Biến động khách hoạt động: mới, quay lại, ngủ đông; phần khách thêm vào chỉ để bù khách mất (PT 07)."""
    a, m, q, n = d["dau_ky"], d["moi"], d["quay_lai"], d["ngu_dong"]
    need(a > 0 and min(m, q, n) >= 0 and n <= a, "Khách ngủ đông không thể nhiều hơn khách đầu kỳ")
    o = {"cuoi_ky": a + m + q - n, "tang_rong": m + q - n, "ty_le_ngu_dong_phan_tram": pct(n, a), "phan_bu_khach_mat_phan_tram": min(pct(n, m + q), 100.0) if m + q else None}
    g = d.get("giam_ngu_dong_phan_tram")
    if g is not None:
        o["tang_rong_neu_giam_ngu_dong"] = r(m + q - n * (1 - g / 100), 1)
    return o


@cmd({"truoc": {"mau": 1450000, "gan_ket": 18.0}, "sau": {"mau": 1600000, "gan_ket": 14.8}})
def gan_ket(d):
    """Đọc MAU cùng mức gắn kết để ra số người dùng trong ngày (PT 05). gan_ket = DAU bình quân / MAU."""
    o = {}
    for k in ("truoc", "sau"):
        need(0 < d[k]["gan_ket"] <= 100, "Mức gắn kết phải trong khoảng 0 tới 100%")
        o[k] = r(d[k]["mau"] * d[k]["gan_ket"] / 100, 0)
    return {"dau_binh_quan": o, "thay_doi_mau_phan_tram": pct(d["sau"]["mau"] - d["truoc"]["mau"], d["truoc"]["mau"]), "thay_doi_dau_phan_tram": pct(o["sau"] - o["truoc"], o["truoc"])}


# ---------------- thanh toán (nhóm C) ----------------
@cmd({"truoc": {"khach": 1.60, "tan_suat": 12.4, "gia_tri": 200}, "sau": {"khach": 1.62, "tan_suat": 11.8, "gia_tri": 210}})
def tach_nhan_to(d):
    """Tách thay đổi của một tích thành từng nhân tố, thay lần lượt theo thứ tự nhập (PT 10; dùng được cho dư nợ × tỷ lệ tổn thất, khách × biên). Giữ nguyên thứ tự giữa các kỳ."""
    a, b = d["truoc"], d["sau"]
    need(list(a) == list(b), "Hai kỳ phải có cùng nhân tố, cùng thứ tự")
    def tich(x):
        p = 1
        for v in x.values():
            p *= v
        return p
    cur, out, t0 = dict(a), {}, tich(a)
    truoc = t0
    for k in a:
        cur[k] = b[k]
        t = tich(cur)
        out[k] = r(t - truoc, 4)
        truoc = t
    return {"truoc": r(t0, 4), "sau": r(truoc, 4), "thay_doi": r(truoc - t0, 4), "thay_doi_phan_tram": pct(truoc - t0, t0), "tac_dong": out}


@cmd({"truoc": {"Chuyển tiền": [60, 0.03], "Thanh toán tại điểm bán": [25, 0.5], "Hóa đơn, nạp điện thoại": [9, 1.3], "Dịch vụ tài chính": [6, 3.0]}, "sau": {"Chuyển tiền": [64, 0.03], "Thanh toán tại điểm bán": [23, 0.48], "Hóa đơn, nạp điện thoại": [8, 1.3], "Dịch vụ tài chính": [5, 3.0]}})
def ty_le_thu_phi(d):
    """Tỷ lệ thu phí chung, tách tác động cơ cấu và tác động giá (PT 11). Mỗi dịch vụ nhập [giá trị giao dịch, tỷ lệ thu phí %]."""
    def tong(x):
        s = sum(v[0] for v in x.values())
        need(s > 0, "Tổng giá trị giao dịch phải lớn hơn 0")
        return {k: v[0] / s for k, v in x.items()}, sum(v[0] * v[1] for v in x.values()) / s
    a, b = d["truoc"], d["sau"]
    need(set(a) == set(b), "Hai kỳ phải có cùng danh sách dịch vụ; dịch vụ mới nhập giá trị 0 ở kỳ trước")
    w0, t0 = tong(a)
    w1, t1 = tong(b)
    cc = sum((w1[k] - w0[k]) * a[k][1] for k in a)
    gia = sum(w1[k] * (b[k][1] - a[k][1]) for k in a)
    dt = sum(v[0] * v[1] for v in b.values())
    return {"truoc_phan_tram": r(t0, 4), "sau_phan_tram": r(t1, 4), "thay_doi_diem": r(t1 - t0, 4), "do_co_cau": r(cc, 4), "do_gia": r(gia, 4),
            "ty_trong_doanh_thu_ky_sau": {k: pct(v[0] * v[1], dt, 1) for k, v in b.items()}}


@cmd({"gia_tri": 182000, "doanh_thu": 900, "chi_phi": {"Phí hạ tầng": 320, "Khuyến mại": 280, "Gian lận, bồi hoàn": 40, "Chăm sóc khách hàng": 90}, "chi_phi_co_dinh_moi_giao_dich": ["Phí hạ tầng", "Chăm sóc khách hàng"], "giam_mot_khoan": {"Khuyến mại": 50}})
def bien_giao_dich(d):
    """Biên đóng góp mỗi giao dịch, giá trị giao dịch hòa vốn (PT 12). chi_phi_co_dinh_moi_giao_dich: khoản tính theo lượt, phần còn lại coi như tỷ lệ theo giá trị."""
    g, t, c = d["gia_tri"], d["doanh_thu"], d["chi_phi"]
    need(g > 0 and t > 0, "Giá trị giao dịch và doanh thu phải lớn hơn 0")
    b = t - sum(c.values())
    o = {"bien_dong_gop": r(b), "bien_tren_doanh_thu_phan_tram": pct(b, t, 1), "bien_truoc_khuyen_mai": r(b + c.get("Khuyến mại", 0)), "ty_le_thu_phi_phan_tram": pct(t, g, 3)}
    cd = d.get("chi_phi_co_dinh_moi_giao_dich")
    if cd is not None:
        need(set(cd) <= set(c), "Tên khoản theo lượt phải có trong chi_phi")
        f = sum(c[k] for k in cd)
        ty = (t - sum(v for k, v in c.items() if k not in cd)) / g
        o["gia_tri_hoa_von"] = r(f / ty, 0) if ty > 0 else None
        if ty <= 0:
            o["canh_bao"] = "Chi phí theo phần trăm đã vượt tỷ lệ thu phí: giao dịch lớn hơn không cứu được biên."
    if "giam_mot_khoan" in d:
        o["bien_neu_giam"] = r(b + sum(c[k] * p / 100 for k, p in d["giam_mot_khoan"].items()))
    return o


@cmd({"giao_dich_nhan": 7.2, "giao_dich_doi_chung": 6.0, "chi_moi_giao_dich": 1500, "bien_truoc_khuyen_mai": 450, "sau_ket_thuc": [6.0, 5.9]})
def khuyen_mai(d):
    """Hiệu quả khuyến mại so với nhóm đối chứng chia ngẫu nhiên (PT 13). Số tính trên mỗi khách."""
    a, b = d["giao_dich_nhan"], d["giao_dich_doi_chung"]
    need(b > 0, "Thiếu nhóm đối chứng thì không tính được phần tăng thêm")
    them, chi = a - b, a * d["chi_moi_giao_dich"]
    o = {"giao_dich_tang_them": r(them), "tang_phan_tram": pct(them, b, 1), "chi_moi_khach": r(chi, 0), "chi_tren_giao_dich_tang_them": r(chi / them, 0) if them > 0 else None,
         "loi_nhuan_tang_them_moi_khach": r(them * d["bien_truoc_khuyen_mai"] - chi, 0)}
    if "sau_ket_thuc" in d:
        o["con_lai_sau_ket_thuc"] = r(d["sau_ket_thuc"][0] - d["sau_ket_thuc"][1])
    return o


# ---------------- cho vay (nhóm D) ----------------
@cmd({"nhom": {"A": [20000, 2.5], "B": [30000, 6], "C": [25000, 13], "D": [15000, 23], "E": [10000, 38]}})
def cham_diem(d):
    """Khả năng phân biệt của điểm tín dụng: KS, AUC, Gini, thứ tự nhóm (PT 16). Mỗi nhóm nhập [số khoản đã giải ngân, tỷ lệ xấu %], xếp từ tốt tới xấu."""
    v = list(d["nhom"].items())
    need(len(v) >= 3, "Cần ít nhất ba nhóm điểm")
    need(all(x[0] > 0 and 0 <= x[1] <= 100 for _, x in v), "Số khoản phải dương, tỷ lệ xấu từ 0 tới 100%")
    xau = [x[0] * x[1] / 100 for _, x in v]
    tot = [x[0] - y for (_, x), y in zip(v, xau)]
    B, G = sum(xau), sum(tot)
    need(B > 0 and G > 0, "Phải có cả khoản tốt và khoản xấu")
    cg = cb = ks = auc = 0
    for g, b in zip(tot, xau):
        auc += b / B * (cg + g / G / 2)
        cg += g / G
        cb += b / B
        ks = max(ks, abs(cg - cb))
    tl = [x[1] for _, x in v]
    return {"ty_le_xau_chung": pct(B, B + G), "ks_phan_tram": r(ks * 100, 1), "auc": r(auc, 3), "gini_phan_tram": r((2 * auc - 1) * 100, 1),
            "xep_dung_thu_tu": all(b > a for a, b in zip(tl, tl[1:])), "nhom_cuoi_gap_nhom_dau_lan": r(tl[-1] / tl[0], 1) if tl[0] else None,
            "ghi_chu": "Tính trên khoản đã giải ngân nên thiếu nhóm bị từ chối; KS và Gini theo nhóm thấp hơn tính theo từng khoản."}


@cmd({"buoc": [["Đúng hạn sang 1-30 ngày", 9], ["1-30 sang 31-60 ngày", 34], ["31-60 sang 61-90 ngày", 58], ["61-90 sang trên 90 ngày", 72]], "du_no_dung_han": 10000})
def truot_nhom(d):
    """Nhân các tỷ lệ trượt nhóm nợ để ước tỷ lệ thành nợ xấu nếu các tỷ lệ giữ nguyên (PT 17)."""
    p, luy = 1, []
    for t, v in d["buoc"]:
        need(0 <= v <= 100, f"'{t}': tỷ lệ phải trong khoảng 0 tới 100%")
        p *= v / 100
        luy.append({"buoc": t, "luy_ke_phan_tram": r(p * 100, 3)})
    o = {"luy_ke": luy, "toi_no_xau_phan_tram": r(p * 100, 3), "so_thang": len(luy)}
    if "du_no_dung_han" in d:
        o["du_no_se_thanh_no_xau"] = r(d["du_no_dung_han"] * p, 1)
    return o


@cmd({"dot": {"Quý I/2025": [None, None, 6.1], "Quý III/2025": [None, None, 7.6], "Quý I/2026": [None, None, 9.5]}, "tuoi": ["Tháng 2", "Tháng 4", "Tháng 6"]})
def dot_giai_ngan(d):
    """So tỷ lệ xấu lũy kế giữa các đợt giải ngân ở cùng tháng tuổi; đợt đầu là gốc (PT 18). Mẫu số là số tiền giải ngân ban đầu. Tháng chưa đủ tuổi để null."""
    tu, dt = d["tuoi"], d["dot"]
    for k, v in dt.items():
        need(len(v) == len(tu), f"Đợt '{k}' phải có {len(tu)} mốc")
        s = [x for x in v if x is not None]
        need(all(b >= a for a, b in zip(s, s[1:])), f"Đợt '{k}' giảm theo tuổi: tỷ lệ lũy kế không thể giảm, có thể đang dùng dư nợ còn lại hoặc nợ đã xóa bị loại")
    ten = list(dt)
    goc = dt[ten[0]]
    chung = [i for i in range(len(tu)) if all(v[i] is not None for v in dt.values())]
    need(chung, "Không có tháng tuổi nào mà mọi đợt đều có dữ liệu; chưa so được")
    i = chung[-1]
    need(goc[i] > 0, "Đợt gốc bằng 0 ở mốc so sánh")
    return {"so_o": tu[i], "dot_goc": ten[0], "he_so": {k: r(v[i] / goc[i]) for k, v in dt.items()}, "cao_hon_goc_phan_tram": {k: pct(v[i] - goc[i], goc[i], 1) for k, v in dt.items() if k != ten[0]}}


@cmd({"nhom": {"1-30 ngày": {"du_no": 1000, "truot": 340, "thu": 500, "chi_phi": 3}, "31-60 ngày": {"du_no": 300, "truot": 174, "thu": 90, "chi_phi": 2.16}}})
def thu_hoi(d):
    """Tỷ lệ kiểm soát và chi phí trên 100 đồng thu được theo nhóm quá hạn (PT 19)."""
    o = {}
    for k, x in d["nhom"].items():
        need(0 <= x["truot"] <= x["du_no"], f"{k}: dư nợ trượt không thể lớn hơn dư nợ đầu tháng")
        o[k] = {"kiem_soat_phan_tram": pct(x["du_no"] - x["truot"], x["du_no"], 1), "chi_phi_tren_100_dong": r(x["chi_phi"] / x["thu"] * 100) if x["thu"] else None}
    return o


@cmd({"du_no_binh_quan": 10000, "du_phong_trong_ky": 600, "so_thang": 6, "tong_du_phong": 920, "no_xau": 1000, "pd": 15, "lgd": 80, "ead": 10000})
def du_phong(d):
    """Bao phủ nợ xấu, chi phí tín dụng quy năm, tổn thất dự kiến = PD × LGD × EAD (PT 20)."""
    need(d["du_no_binh_quan"] > 0 and 0 < d["so_thang"] <= 12, "Dư nợ bình quân phải dương, số tháng từ 1 tới 12")
    o = {"chi_phi_tin_dung_quy_nam_phan_tram": pct(d["du_phong_trong_ky"] * 12 / d["so_thang"], d["du_no_binh_quan"])}
    if "no_xau" in d:
        o["bao_phu_no_xau_phan_tram"] = pct(d["tong_du_phong"], d["no_xau"], 1)
    if "pd" in d:
        need(0 <= d["pd"] <= 100 and 0 <= d["lgd"] <= 100, "PD và LGD phải trong khoảng 0 tới 100%")
        o["ton_that_du_kien"] = r(d["pd"] * d["lgd"] * d["ead"] / 1e4)
    return o


# ---------------- sinh lời, vốn (nhóm E) ----------------
@cmd({"truoc": {"loi_suat": 32.0, "chi_phi_von": 8.5, "chi_phi_tin_dung": 12.0, "chi_phi_hoat_dong": 7.5}, "sau": {"loi_suat": 31.8, "chi_phi_von": 9.1, "chi_phi_tin_dung": 12.8, "chi_phi_hoat_dong": 7.3}})
def bien_sau_rui_ro(d):
    """Biên lãi thuần, biên sau rủi ro, biên lợi nhuận trên cùng mẫu số dư nợ bình quân; đóng góp từng lớp khi có hai kỳ (PT 21). Một kỳ thì chỉ nhập sau."""
    def tinh(x):
        nim = x["loi_suat"] - x["chi_phi_von"]
        return {"bien_lai_thuan": r(nim), "bien_sau_rui_ro": r(nim - x["chi_phi_tin_dung"]), "bien_loi_nhuan": r(nim - x["chi_phi_tin_dung"] - x["chi_phi_hoat_dong"])}
    b = d["sau"]
    o = {"sau": tinh(b)}
    bl = o["sau"]["bien_loi_nhuan"]
    o["chi_phi_tin_dung_hoa_von"] = r(b["chi_phi_tin_dung"] + bl)
    if "truoc" in d:
        a = d["truoc"]
        o["truoc"] = tinh(a)
        o["dong_gop_diem"] = {k: r((b[k] - a[k]) * (1 if k == "loi_suat" else -1)) for k in ("loi_suat", "chi_phi_von", "chi_phi_tin_dung", "chi_phi_hoat_dong")}
        o["thay_doi_diem"] = r(bl - o["truoc"]["bien_loi_nhuan"])
    return o


@cmd({"chi_phi_chung": 19, "nhom": {"A": [24, 2], "B": [28, 5], "C": [33, 11], "D": [38, 19.5], "E": [39, 32.5]}})
def dinh_gia(d):
    """Chênh lệch giữa lợi suất thực thu và lợi suất tối thiểu theo nhóm rủi ro (PT 22). chi_phi_chung = vốn + hoạt động + biên mục tiêu; mỗi nhóm nhập [lợi suất thực thu, tổn thất dự kiến]."""
    o = {k: {"loi_suat_toi_thieu": r(d["chi_phi_chung"] + v[1]), "chenh_lech": r(v[0] - d["chi_phi_chung"] - v[1])} for k, v in d["nhom"].items()}
    return {"nhom": o, "duoi_muc_toi_thieu": [k for k, v in o.items() if v["chenh_lech"] < 0],
            "ghi_chu": "Tăng lãi suất làm tổn thất tăng theo. Kiểm tra trần pháp lý và khả năng trả nợ trước khi đề xuất tăng giá."}


@cmd({"nguon": {"Liên ngân hàng": [4500, 7.5], "Trái phiếu, chứng chỉ tiền gửi": [3300, 9.0], "Tiền gửi khách hàng": [800, 6.0]}, "tien_dau_ky": 600, "dong_vao": [900, 850, 800], "dong_ra": [1000, 1100, 900], "han_muc_khong_gia_han": [150, 150, 150], "tai_san_thanh_khoan": 1300, "von_ban_buon": 7800})
def thanh_khoan(d):
    """Chi phí vốn bình quân, khe hở kỳ hạn lũy kế và tháng thiếu tiền khi hạn mức không được gia hạn (PT 23)."""
    s = sum(v[0] for v in d["nguon"].values())
    need(s > 0, "Tổng nguồn vốn phải lớn hơn 0")
    need(len(d["dong_vao"]) == len(d["dong_ra"]), "Dòng vào và dòng ra phải cùng số tháng")
    st = d.get("han_muc_khong_gia_han", [0] * len(d["dong_vao"]))
    need(len(st) == len(d["dong_vao"]), "Kịch bản hạn mức phải cùng số tháng")
    a = b = d["tien_dau_ky"]
    kq, thieu = [], None
    for i, (v, x, m) in enumerate(zip(d["dong_vao"], d["dong_ra"], st), 1):
        a += v - x
        b += v - x - m
        kq.append({"thang": i, "khe_ho": r(v - x), "tien_cuoi_thang": r(a), "tien_cuoi_thang_khi_cang": r(b)})
        if b < 0 and thieu is None:
            thieu = i
    o = {"chi_phi_von_binh_quan_phan_tram": r(sum(v[0] * v[1] for v in d["nguon"].values()) / s), "ty_trong_nguon": {k: pct(v[0], s, 1) for k, v in d["nguon"].items()}, "theo_thang": kq, "thang_thieu_tien_khi_cang": thieu}
    if "von_ban_buon" in d:
        o["ty_le_thanh_khoan_phan_tram"] = pct(d["tai_san_thanh_khoan"], d["von_ban_buon"], 1)
    return o


@cmd({"san_pham": {"Trả góp hàng tiêu dùng": 310, "Thẻ tín dụng": 150, "Dịch vụ tài chính trên ví": 60, "Vay tiền mặt": -60, "Thanh toán ví": -150}, "nhom_cho_vay": ["Trả góp hàng tiêu dùng", "Thẻ tín dụng", "Vay tiền mặt"], "du_no_binh_quan": 10000})
def loi_nhuan_san_pham(d):
    """Sản phẩm nào lãi, sản phẩm nào được nuôi; đối chiếu biên của mảng cho vay với PT 21 (PT 24)."""
    s = d["san_pham"]
    o = {"tong": r(sum(s.values())), "lai": {k: v for k, v in s.items() if v > 0}, "lo": {k: v for k, v in s.items() if v < 0}}
    if "nhom_cho_vay" in d:
        need(set(d["nhom_cho_vay"]) <= set(s), "nhom_cho_vay phải là tên sản phẩm đã nhập")
        c = sum(s[k] for k in d["nhom_cho_vay"])
        o["cho_vay"] = r(c)
        o["bien_cho_vay_tren_du_no_phan_tram"] = pct(c, d["du_no_binh_quan"])
    return o


# ---------------- rủi ro vận hành (nhóm F) ----------------
@cmd({"gia_tri_giao_dich": 5000000000000, "ton_that": 750000000, "gian_lan_bi_chan": 1750000000, "canh_bao": 4000, "canh_bao_dung": 600})
def gian_lan(d):
    """Tổn thất gian lận theo điểm cơ bản, tỷ lệ phát hiện, tỷ lệ cảnh báo đúng (PT 25)."""
    need(d["gia_tri_giao_dich"] > 0, "Giá trị giao dịch phải lớn hơn 0")
    need(d["canh_bao_dung"] <= d["canh_bao"], "Cảnh báo đúng không thể nhiều hơn tổng cảnh báo")
    return {"ton_that_diem_co_ban": r(d["ton_that"] / d["gia_tri_giao_dich"] * 1e4), "phat_hien_phan_tram": pct(d["gian_lan_bi_chan"], d["gian_lan_bi_chan"] + d["ton_that"], 1),
            "canh_bao_dung_phan_tram": pct(d["canh_bao_dung"], d["canh_bao"], 1), "canh_bao_nham": d["canh_bao"] - d["canh_bao_dung"],
            "ghi_chu": "Tháng gần nhất luôn thấp hơn thực tế vì khách báo muộn."}


@cmd({"nguyen_nhan": {"Giao dịch treo": 38, "Hoàn tiền chậm": 29, "Cách nhắc nợ": 17, "Phí không rõ": 11, "Khóa tài khoản": 8, "Lý do khác": 5}, "quy_mo": 10000, "don_vi": "khiếu nại trên 10.000 khách hoạt động"})
def pareto(d):
    """Xếp hạng nguyên nhân giao dịch lỗi, khiếu nại, từ chối và tỷ trọng lũy kế (PT 15, 27, 30). quy_mo (tùy chọn): mẫu số để ra tỷ lệ trên 10.000."""
    it = sorted(d["nguyen_nhan"].items(), key=lambda x: -x[1])
    t = sum(v for _, v in it)
    need(t > 0 and all(v >= 0 for _, v in it), "Tổng phải lớn hơn 0, không có số âm")
    acc, out = 0, []
    for k, v in it:
        acc += v
        out.append({"nguyen_nhan": k, "so_vu": v, "ty_trong": pct(v, t, 1), "luy_ke": pct(acc, t, 1)})
    o = {"tong": t, "xep_hang": out}
    if "quy_mo" in d:
        o["tren_10000"] = r(t / d["quy_mo"] * 1e4)
    khac = sum(v for k, v in it if "khác" in k.lower())
    if khac / t > 0.15:
        o["canh_bao"] = "Mục 'khác' trên 15%: nhãn nguyên nhân chưa đủ tốt để kết luận."
    return o


@cmd({"doi_tac": {"Ngân hàng liên kết": [140, 38], "Nhà cung cấp hóa đơn": [210, 96], "Đơn vị chuyển mạch": [85, 22], "Đơn vị chấp nhận": [60, 25]}})
def doi_soat(d):
    """So số lệch trên một triệu giao dịch trước và sau cải tiến theo đối tác (PT 28). Nhập [trước, sau]."""
    o = {k: {"truoc": v[0], "sau": v[1], "giam_phan_tram": pct(v[0] - v[1], v[0], 1)} for k, v in d["doi_tac"].items()}
    return {"doi_tac": o, "con_lech_nhieu_nhat": max(o, key=lambda k: o[k]["sau"])}


@cmd({"nhom_khach": {"Chỉ dùng ứng dụng": {"Công nghệ": 1600, "Chăm sóc khách hàng": 500, "Vận hành": 400}, "Hay gọi tổng đài": {"Công nghệ": 1600, "Chăm sóc khách hàng": 5200, "Vận hành": 1100}}, "chi_phi_hoat_dong": 750, "thu_nhap_hoat_dong": 2380})
def chi_phi_phuc_vu(d):
    """Chi phí phục vụ mỗi khách theo nhóm và CIR (PT 29)."""
    o = {k: {"tong": sum(v.values()), "khoan_lon_nhat": max(v, key=v.get)} for k, v in d["nhom_khach"].items()}
    lo = min(x["tong"] for x in o.values())
    need(lo > 0, "Chi phí phục vụ phải lớn hơn 0")
    for x in o.values():
        x["gap_nhom_re_nhat_lan"] = r(x["tong"] / lo, 1)
    kq = {"nhom_khach": o}
    if d.get("thu_nhap_hoat_dong"):
        kq["cir_phan_tram"] = pct(d["chi_phi_hoat_dong"], d["thu_nhap_hoat_dong"], 1)
    return kq


@cmd({"truoc": {"gian_lan": 30, "ty_le_loi": 2.0, "chi_phi_moi_lan_xu_ly": 2000, "phuc_vu": 80}, "sau": {"gian_lan": 35, "ty_le_loi": 3.4, "chi_phi_moi_lan_xu_ly": 2000, "phuc_vu": 87}})
def chi_phi_moi_giao_dich(d):
    """Cây nhóm F: chi phí rủi ro và vận hành mỗi giao dịch = gian lận + tỷ lệ lỗi × chi phí xử lý + phục vụ; phần nào làm tăng."""
    def t(x):
        need(0 <= x["ty_le_loi"] <= 100, "Tỷ lệ lỗi phải trong khoảng 0 tới 100%")
        return {"gian_lan": x["gian_lan"], "xu_ly_loi": r(x["ty_le_loi"] * x["chi_phi_moi_lan_xu_ly"] / 100), "phuc_vu": x["phuc_vu"]}
    a, b = t(d["truoc"]), t(d["sau"])
    return {"truoc": r(sum(a.values())), "sau": r(sum(b.values())), "dong_gop": {k: r(b[k] - a[k]) for k in a}}


@cmd({"truoc": 25, "sau": 34, "doi_chung_truoc": 26, "doi_chung_sau": 29})
def doi_chung(d):
    """Hiệu quả của một thay đổi so với nhóm đối chứng: chênh lệch của chênh lệch (PT 03, 07, 13, 19)."""
    a, b = d["sau"] - d["truoc"], d["doi_chung_sau"] - d["doi_chung_truoc"]
    return {"thay_doi_nhom_ap_dung": r(a), "thay_doi_doi_chung": r(b), "hieu_qua_rieng": r(a - b)}


def tu_kiem():
    """Tính lại các ví dụ minh họa của 30 phân tích và so với số in trong tài liệu."""
    ex = {k: f(e) for k, (f, e) in CMDS.items()}
    B = CMDS
    def run(k, d):
        return B[k][0](d)
    vay = run("pheu", {"buoc": [["Gửi", 100000], ["Kiểm tra sơ bộ", 72000], ["Duyệt", 34000], ["Giải ngân", 26500]], "buoc_ket_qua": 2})
    ltv = run("ltv_cac", {"kenh": {k: {"bien_thang": 12000, "roi_bo_thang": 100 * 12000 / l, "cac": c} for k, l, c in (("gt", 288000, 62000), ("db", 300000, 95000), ("dt", 264000, 120000), ("qc", 204000, 185000))}})["kenh"]
    hv = run("hoan_von", {"kenh": {str(c): {"cac": c, "bien_thang": 12000} for c in (62000, 95000, 120000, 185000)}, "hoan_von_muc_tieu_thang": 12})
    ctd = run("tach_nhan_to", {"truoc": {"du_no": 10000, "ty_le": .12}, "sau": {"du_no": 10600, "ty_le": .1353}})
    cac = [4.88e9 / (160000 * .61 * .5), 5.53e9 / (170000 * .52 * .5)]
    ck = [
        ("PT01 hoàn tất 61%", ex["pheu"]["ty_le_hoan_tat_phan_tram"], 61), ("PT01 mất 18.000", max(x["mat"] for x in ex["pheu"]["cac_buoc"]), 18000),
        ("PT02 hoàn vốn 15 tháng", round(hv["185000"]["hoan_von_thang"]), 15), ("PT02 CAC tối đa", hv["62000"]["cac_toi_da"], 144000),
        ("PT05 DAU trước", ex["gan_ket"]["dau_binh_quan"]["truoc"], 261000), ("PT05 DAU sau", ex["gan_ket"]["dau_binh_quan"]["sau"], 236800),
        ("PT07 cuối kỳ", ex["khach_hoat_dong"]["cuoi_ky"], 1620), ("PT07 bù 93%", round(ex["khach_hoat_dong"]["phan_bu_khach_mat_phan_tram"]), 93), ("PT07 tăng ròng 82", ex["khach_hoat_dong"]["tang_rong_neu_giam_ngu_dong"], 82.5),
        ("PT09 giới thiệu 4,6", round(ltv["gt"]["ltv"] / 62000, 1), 4.6), ("PT09 quảng cáo 1,1", round(ltv["qc"]["ltv_tren_cac"], 1), 1.1),
        ("PT12 biên 170", ex["bien_giao_dich"]["bien_dong_gop"], 170), ("PT12 biên 310", ex["bien_giao_dich"]["bien_neu_giam"], 310), ("PT12 trước khuyến mại 450", ex["bien_giao_dich"]["bien_truoc_khuyen_mai"], 450),
        ("PT13 chi mỗi khách", ex["khuyen_mai"]["chi_moi_khach"], 10800), ("PT13 9.000 đồng", ex["khuyen_mai"]["chi_tren_giao_dich_tang_them"], 9000),
        ("PT15 phê duyệt 34%", vay["ty_le_hoan_tat_phan_tram"], 34), ("PT15 mất 7.500", vay["cac_buoc"][2]["mat"], 7500), ("PT16 gấp 15 lần", round(ex["cham_diem"]["nhom_cuoi_gap_nhom_dau_lan"]), 15),
        ("PT17 1,3%", round(ex["truot_nhom"]["toi_no_xau_phan_tram"], 1), 1.3), ("PT18 cao hơn 56%", round(ex["dot_giai_ngan"]["cao_hon_goc_phan_tram"]["Quý I/2026"]), 56),
        ("PT19 kiểm soát 66%", ex["thu_hoi"]["1-30 ngày"]["kiem_soat_phan_tram"], 66), ("PT19 chi phí 2,4", ex["thu_hoi"]["31-60 ngày"]["chi_phi_tren_100_dong"], 2.4),
        ("PT21 biên 4,0", ex["bien_sau_rui_ro"]["truoc"]["bien_loi_nhuan"], 4.0), ("PT21 biên 2,6", ex["bien_sau_rui_ro"]["sau"]["bien_loi_nhuan"], 2.6),
        ("PT22 D thiếu 0,5", ex["dinh_gia"]["nhom"]["D"]["chenh_lech"], -0.5), ("PT22 E thiếu 12,5", ex["dinh_gia"]["nhom"]["E"]["chenh_lech"], -12.5),
        ("PT24 tổng 310", ex["loi_nhuan_san_pham"]["tong"], 310), ("PT24 cho vay 4%", ex["loi_nhuan_san_pham"]["bien_cho_vay_tren_du_no_phan_tram"], 4), ("PT28 hóa đơn", ex["doi_soat"]["con_lech_nhieu_nhat"], "Nhà cung cấp hóa đơn"),
        ("PT29 hơn ba lần", ex["chi_phi_phuc_vu"]["nhom_khach"]["Hay gọi tổng đài"]["gap_nhom_re_nhat_lan"], 3.2), ("PT30 tổng 108", ex["pareto"]["tong"], 108), ("PT30 62%", round(ex["pareto"]["xep_hang"][1]["luy_ke"]), 62),
        ("Cây A 100.000", round(cac[0], -3), 100000), ("Cây A 125.000", round(cac[1], -3), 125000),
        ("Cây D 1.434", round(ctd["sau"]), 1434), ("Cây D do dư nợ 72", round(ctd["tac_dong"]["du_no"]), 72), ("Cây D do tỷ lệ 162", round(ctd["tac_dong"]["ty_le"]), 162),
        ("Cây F 150", ex["chi_phi_moi_giao_dich"]["truoc"], 150), ("Cây F 190", ex["chi_phi_moi_giao_dich"]["sau"], 190),
    ]
    sai = [{"muc": a, "tinh_duoc": b, "tai_lieu": c} for a, b, c in ck if b != c]
    return {"so_phep_kiem": len(ck), "sai": sai}


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help", "list"):
        print(__doc__)
        for k, (f, ex) in CMDS.items():
            print(f"{k}: {(f.__doc__ or '').strip()}")
            print(f"    ví dụ: {json.dumps(ex, ensure_ascii=False)}")
        return
    name = sys.argv[1]
    if name == "tu_kiem":
        kq = tu_kiem()
        print(json.dumps(kq, ensure_ascii=False, indent=2))
        sys.exit(1 if kq["sai"] else 0)
    need(name in CMDS, f"Không có lệnh {name}; chạy 'list' để xem danh sách")
    f, ex = CMDS[name]
    raw = sys.argv[2] if len(sys.argv) > 2 else json.dumps(ex)
    try:
        if raw.startswith("@"):
            with open(raw[1:], encoding="utf-8") as fh:
                d = json.load(fh)
        else:
            d = json.loads(raw)
    except json.JSONDecodeError as e:
        raise InputError(f"Đầu vào không phải JSON hợp lệ: {e}")
    except OSError as e:
        raise InputError(f"Không đọc được file: {e}")
    try:
        kq = f(d)
    except KeyError as e:
        raise InputError(f"Thiếu trường {e}; xem ví dụ bằng lệnh 'list'")
    except (TypeError, IndexError) as e:
        raise InputError(f"Sai kiểu hoặc sai cấu trúc đầu vào ({e}); xem ví dụ bằng lệnh 'list'")
    print(json.dumps(kq, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except InputError as e:
        print(json.dumps({"loi": str(e)}, ensure_ascii=False))
        sys.exit(2)
