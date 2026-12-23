#!/usr/bin/env python3
"""Công cụ tính chỉ số phân tích dữ liệu ngành Chứng khoán và Quản lý quỹ (skill domain-industry-chungkhoan).

Cách dùng:
  python3 scripts/securities_metrics.py list                 # liệt kê lệnh kèm ví dụ đầu vào
  python3 scripts/securities_metrics.py <lệnh> '<json>'      # chạy một lệnh, đầu vào JSON
  python3 scripts/securities_metrics.py <lệnh> @file.json    # đầu vào từ file

Kết quả in ra JSON. Tỷ lệ nhập và trả theo phần trăm (12 nghĩa là 12%). Đầu vào vô lý thì báo lỗi
kèm lý do: đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được.
Công cụ phục vụ phân tích hoạt động doanh nghiệp, không đưa khuyến nghị mua bán chứng khoán hay chứng chỉ quỹ.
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
    return None if x is None else round(x, d)


def mean(v):
    return sum(v) / len(v)


def stdev(v):
    m = mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))


# ---------------- khách hàng (nhóm A) ----------------
@cmd({"buoc": [["Bắt đầu đăng ký", 40000], ["Mở thành công", 26000], ["Nộp tiền", 9100], ["Giao dịch trong 30 ngày", 6500]], "mau_so_kich_hoat": 1})
def pheu(d):
    """Phễu nhiều bước: tỷ lệ qua từng bước, bước rơi nhiều nhất. mau_so_kich_hoat: thứ tự bước (đếm từ 0) làm mẫu số cho tỷ lệ cuối (PT 01, 28)."""
    b = d["buoc"]
    need(len(b) >= 2 and all(x[1] >= 0 for x in b), "Cần ít nhất hai bước, số không âm")
    for a, c in zip(b, b[1:]):
        need(c[1] <= a[1], f"Bước '{c[0]}' nhiều hơn bước '{a[0]}': kiểm tra định nghĩa hoặc nhóm chưa đủ thời gian theo dõi")
    k = d.get("mau_so_kich_hoat", 0)
    need(0 <= k < len(b) - 1, "mau_so_kich_hoat phải là một bước đứng trước bước cuối")
    out = [{"tu": a[0], "den": c[0], "qua_buoc_phan_tram": pct(c[1], a[1]), "roi_rung": a[1] - c[1]} for a, c in zip(b, b[1:])]
    return {"cac_buoc": out, "roi_nhieu_nhat_theo_ty_le": min(out, key=lambda x: x["qua_buoc_phan_tram"] or 0)["den"],
            "ty_le_cuoi_phan_tram": pct(b[-1][1], b[k][1]), "mau_so": b[k][0]}


@cmd({"tong": 600000, "giao_dich_90_ngay": 108000, "khong_giao_dich_nhung_co_tai_san": 132000})
def trang_thai_tai_khoan(d):
    """Chia tài khoản thành ba nhóm loại trừ nhau: hoạt động, giữ tài sản, ngủ (PT 02)."""
    t, a, h = d["tong"], d["giao_dich_90_ngay"], d["khong_giao_dich_nhung_co_tai_san"]
    need(t > 0 and a >= 0 and h >= 0 and a + h <= t, "Hai nhóm cộng lại vượt tổng tài khoản: các nhóm đang chồng nhau")
    return {"hoat_dong_phan_tram": pct(a, t), "giu_tai_san_phan_tram": pct(h, t), "ngu": t - a - h, "ngu_phan_tram": pct(t - a - h, t),
            "khach_that": a + h, "ghi_chu": "Ghi rõ ngưỡng ngày và mức tài sản tối thiểu đã dùng."}


@cmd({"chi_phi_kenh": 7200, "khach_kich_hoat": 4000, "dong_gop_nam_moi_khach": 1.62, "giu_chan": 70, "chiet_khau": 12})
def clv_cac(d):
    """CAC theo khách kích hoạt, CLV theo lợi nhuận đóng góp, tỷ lệ CLV/CAC, tháng hoàn vốn (PT 03). Cùng đơn vị tiền."""
    need(d["khach_kich_hoat"] > 0, "Số khách kích hoạt phải lớn hơn 0; không dùng số tài khoản mở mới")
    g, i = d["giu_chan"] / 100, d["chiet_khau"] / 100
    need(0 < g < 1, "Tỷ lệ giữ chân phải nằm giữa 0 và 100%")
    cac = d["chi_phi_kenh"] / d["khach_kich_hoat"]
    clv = d["dong_gop_nam_moi_khach"] * g / (1 + i - g)
    return {"cac": r(cac, 3), "clv": r(clv, 3), "clv_tren_cac": r(clv / cac) if cac else None,
            "hoan_von_thang": r(cac / (d["dong_gop_nam_moi_khach"] / 12), 1) if d["dong_gop_nam_moi_khach"] > 0 else None,
            "ghi_chu": "Ngưỡng 3 lần là quy ước quản trị, không phải chuẩn ngành. Lấy đóng góp bình quân của cả năm tốt và năm xấu."}


@cmd({"nhom": {"Trích tự động": [100, 93, 86, 77, 70, 65], "Chuyển tay": [100, 74, 56, 38, 29, 23]}, "ky": ["Tháng 1", "Tháng 3", "Tháng 6", "Tháng 12", "Tháng 18", "Tháng 24"]})
def duy_tri(d):
    """Đường duy trì theo nhóm (khách, nhà đầu tư định kỳ) và khoảng rơi mạnh nhất (PT 04, 18). Nhập số người hoặc phần trăm."""
    out = {}
    for k, v in d["nhom"].items():
        need(len(v) >= 2 and v[0] > 0, f"Nhóm {k} cần ít nhất hai kỳ và kỳ đầu lớn hơn 0")
        need(all(0 <= x <= v[0] for x in v), f"Nhóm {k} có kỳ lớn hơn số người ban đầu: người mới đang lẫn vào nhóm")
        s = [x / v[0] * 100 for x in v]
        drop = [a - b for a, b in zip(s, s[1:])]
        i = drop.index(max(drop)); ky = d.get("ky") or list(range(len(v)))
        out[k] = {"duy_tri_phan_tram": [r(x, 1) for x in s], "roi_manh_nhat": f"{ky[i]} đến {ky[i + 1]}", "diem_mat": r(drop[i], 1)}
        if min(drop) < 0:
            out[k]["canh_bao"] = "Có kỳ tăng trở lại: kiểm tra cách tính người tạm dừng rồi quay lại"
    return {"ket_qua": out, "ghi_chu": "Hai nhóm tự chọn khác nhau từ đầu; muốn nói 'nhờ' một cách làm thì cần chia ngẫu nhiên hoặc so cùng mức tài sản. Các kỳ dài ngắn khác nhau thì chia điểm mất cho số tháng trước khi so."}


# ---------------- môi giới (nhóm B) ----------------
@cmd({"gtgd_khach_hai_chieu": 270000, "gia_tri_khop_thi_truong_mot_chieu": 5000000, "gtgd_tu_doanh_lan_trong_so_khach": 0})
def thi_phan(d):
    """Thị phần môi giới = giao dịch mua và bán của khách / (2 × giá trị khớp thị trường), đã loại tự doanh (PT 06)."""
    m = d["gia_tri_khop_thi_truong_mot_chieu"]
    k = d["gtgd_khach_hai_chieu"] - d.get("gtgd_tu_doanh_lan_trong_so_khach", 0)
    need(m > 0 and k >= 0, "Giá trị thị trường phải lớn hơn 0")
    tp = k / (2 * m) * 100
    need(tp <= 100, "Thị phần vượt 100%: kiểm tra đơn vị hoặc phạm vi sàn")
    return {"thi_phan_phan_tram": r(tp, 3), "neu_quen_nhan_doi_mau_so": r(tp * 2, 3),
            "ghi_chu": "Cùng sàn, cùng kỳ, cùng phạm vi khớp lệnh hoặc thỏa thuận cho tử số và mẫu số."}


@cmd({"truoc": {"thi_truong_hai_chieu": 14000000, "khach_hai_chieu": 448000, "doanh_thu_phi": 700},
      "nay": {"thi_truong_hai_chieu": 10000000, "khach_hai_chieu": 270000, "doanh_thu_phi": 380}})
def doanh_thu_moi_gioi(d):
    """Tách thay đổi doanh thu môi giới thành thị trường, thị phần và mức phí, cộng lại đúng bằng tổng (PT 06, 07)."""
    a, b = d["truoc"], d["nay"]
    for x in (a, b):
        need(x["thi_truong_hai_chieu"] > 0 and x["khach_hai_chieu"] > 0, "Giá trị giao dịch phải lớn hơn 0")
        need(x["khach_hai_chieu"] <= x["thi_truong_hai_chieu"], "Khách giao dịch nhiều hơn cả thị trường: kiểm tra một chiều hay hai chiều")
    M0, M1 = a["thi_truong_hai_chieu"], b["thi_truong_hai_chieu"]
    s0, s1 = a["khach_hai_chieu"] / M0, b["khach_hai_chieu"] / M1
    f0, f1 = a["doanh_thu_phi"] / a["khach_hai_chieu"], b["doanh_thu_phi"] / b["khach_hai_chieu"]
    tt, tp, ph = (M1 - M0) * s0 * f0, M1 * (s1 - s0) * f0, M1 * s1 * (f1 - f0)
    return {"thay_doi_doanh_thu": r(b["doanh_thu_phi"] - a["doanh_thu_phi"]), "do_thi_truong": r(tt), "do_thi_phan": r(tp), "do_muc_phi": r(ph),
            "phan_cong_ty_tac_dong_duoc": r(tp + ph), "thi_phan_phan_tram": [r(s0 * 100, 3), r(s1 * 100, 3)], "ty_suat_phi_phan_tram": [r(f0 * 100, 4), r(f1 * 100, 4)],
            "do_khoi_luong": r(tt + tp), "ghi_chu": "Khối lượng = thị trường + thị phần. Thứ tự tách: thị trường, thị phần, mức phí."}


@cmd({"phan_khuc": {"Đại chúng": [18500, 5.0], "Khá giả": [26500, 3.5], "Ưu tiên": [45000, 1.9]}})
def vong_quay(d):
    """Vòng quay tài sản khách hàng chung từ từng phân khúc: [tài sản bình quân, vòng quay năm] (PT 08)."""
    p = d["phan_khuc"]; t = sum(v[0] for v in p.values())
    need(t > 0 and all(v[0] >= 0 and v[1] >= 0 for v in p.values()), "Tài sản phải dương")
    return {"tai_san": r(t), "gtgd_hai_chieu": r(sum(v[0] * v[1] for v in p.values())), "vong_quay_chung": r(sum(v[0] * v[1] for v in p.values()) / t),
            "ty_trong_giao_dich_phan_tram": {k: pct(v[0] * v[1], sum(x[0] * x[1] for x in p.values())) for k, v in p.items()}}


# ---------------- margin và an toàn vốn (nhóm C) ----------------
@cmd({"du_no": 9600, "von_chu_so_huu": 6200, "han_muc_noi_bo": 170, "tran_phap_ly": 200})
def du_dia_margin(d):
    """Tỷ lệ margin trên vốn chủ sở hữu và dư địa theo hạn mức nội bộ, theo trần pháp lý (PT 10)."""
    e = d["von_chu_so_huu"]; need(e > 0, "Vốn chủ sở hữu phải lớn hơn 0")
    tran, nb = d.get("tran_phap_ly", 200), d.get("han_muc_noi_bo")
    o = {"margin_tren_von_phan_tram": pct(d["du_no"], e), "du_dia_theo_tran": r(tran / 100 * e - d["du_no"])}
    if nb is not None:
        need(nb <= tran, "Hạn mức nội bộ không được cao hơn trần pháp lý")
        o["du_dia_theo_noi_bo"] = r(nb / 100 * e - d["du_no"])
    o["ghi_chu"] = "Trần 200% là tổng dư nợ; còn giới hạn theo từng khách và từng mã. Kiểm tra lại quy định hiện hành."
    return o


@cmd({"du_no_thi_truong": 457500, "gtgd_binh_quan_phien": 14800})
def margin_tren_thanh_khoan(d):
    """Số phiên giao dịch tương đương dư nợ margin (PT 10, 13)."""
    need(d["gtgd_binh_quan_phien"] > 0, "Giá trị giao dịch phải lớn hơn 0")
    return {"so_phien": r(d["du_no_thi_truong"] / d["gtgd_binh_quan_phien"], 1),
            "ghi_chu": "Ghi rõ thanh khoản tính một hay ba sàn, có gồm thỏa thuận không; đổi phạm vi là đổi kết quả."}


@cmd({"lai_thu": 900, "du_no_binh_quan": 9000, "vay_tai_tro": 5625, "lai_vay": 8, "du_phong": 27, "soc_lai_vay_diem": 1})
def bien_lai_margin(d):
    """Lợi suất cho vay, chi phí vốn trên dư nợ, biên lãi thuần, biên sau dự phòng và độ nhạy khi lãi vay tăng (PT 11)."""
    D = d["du_no_binh_quan"]; need(D > 0, "Dư nợ bình quân phải lớn hơn 0")
    cp = d["vay_tai_tro"] * d["lai_vay"] / 100
    ls, cv = d["lai_thu"] / D * 100, cp / D * 100
    dp = d.get("du_phong", 0) / D * 100; s = d.get("soc_lai_vay_diem", 1)
    return {"loi_suat": r(ls), "chi_phi_von_tren_du_no": r(cv), "bien_lai_thuan": r(ls - cv), "bien_sau_du_phong": r(ls - cv - dp),
            "neu_lai_vay_tang": {"diem": s, "chi_phi_tang_them": r(d["vay_tai_tro"] * s / 100), "bien_lai_giam_diem": r(d["vay_tai_tro"] * s / D)},
            "ghi_chu": "Công ty nhiều vốn tự có có biên lãi cao hơn mà chưa chắc hiệu quả hơn; so kèm tỷ lệ vay tài trợ."}


@cmd({"tai_khoan": [{"ma": "K1", "gia_tri": 200, "du_no": 100, "beta": 1.0}, {"ma": "K2", "gia_tri": 500, "du_no": 300, "beta": 1.3},
                     {"ma": "K3", "gia_tri": 900, "du_no": 300, "beta": 0.9}], "ty_le_duy_tri": 35, "kich_ban_giam": [5, 10, 15, 20], "ty_le_nop_bo_sung": 0})
def goi_ky_quy(d):
    """Mức giảm giá tới ngưỡng của từng tài khoản và tỷ lệ dư nợ bị gọi ký quỹ theo kịch bản thị trường (PT 13)."""
    m = d["ty_le_duy_tri"] / 100; need(0 < m < 1, "Tỷ lệ duy trì phải nằm giữa 0 và 100%")
    nop = d.get("ty_le_nop_bo_sung", 0) / 100; need(0 <= nop <= 1, "Tỷ lệ nộp bổ sung từ 0 tới 100%")
    tk = d["tai_khoan"]; D = sum(x["du_no"] for x in tk); need(D > 0, "Tổng dư nợ phải lớn hơn 0")
    ct = []
    for x in tk:
        need(x["gia_tri"] > 0 and x["du_no"] >= 0, f"Tài khoản {x['ma']}: giá trị chứng khoán phải lớn hơn 0")
        ct.append({"ma": x["ma"], "ky_quy_phan_tram": pct(x["gia_tri"] - x["du_no"], x["gia_tri"]),
                   "giam_toi_nguong_phan_tram": r((1 - x["du_no"] / (1 - m) / x["gia_tri"]) * 100, 1)})
    kb = []
    for s in d["kich_ban_giam"]:
        goi = ban = am = 0
        for x in tk:
            v = x["gia_tri"] * max(0, 1 - s / 100 * x.get("beta", 1))
            if x["du_no"] > 0 and (v <= 0 or (v - x["du_no"]) / v < m):
                goi += x["du_no"]
                # bán lượng B rồi trả nợ B để (V-D)/(V-B) = m  =>  B = V - (V-D)/m
                ban += min(v, max(0, v - (v - x["du_no"]) / m)) * (1 - nop)
                am += max(0, x["du_no"] - v)
        kb.append({"thi_truong_giam": s, "du_no_bi_goi_phan_tram": pct(goi, D), "can_ban_uoc_tinh": r(ban), "du_no_vuot_tai_san": r(am)})
    return {"tai_khoan": ct, "kich_ban": kb,
            "ghi_chu": "Tính một vòng nên lạc quan: bán ép làm giá giảm tiếp và nhiều phiên giảm sàn không bán được. Số cần bán là lượng đưa tài khoản về đúng ngưỡng duy trì."}


@cmd({"khoi_luong_cam_co": 8400000, "khop_binh_quan_phien": 4000000, "ty_le_tham_gia": 15})
def so_phien_ban(d):
    """Số phiên cần để bán hết một mã đang cầm cố, kèm kịch bản thanh khoản giảm một nửa (PT 12)."""
    p = d["ty_le_tham_gia"] / 100; need(d["khop_binh_quan_phien"] > 0 and 0 < p <= 1, "Khối lượng khớp phải dương, tỷ lệ tham gia từ 0 tới 100%")
    n = d["khoi_luong_cam_co"] / (d["khop_binh_quan_phien"] * p)
    return {"so_phien": r(n, 1), "neu_thanh_khoan_giam_nua": r(n * 2, 1)}


@cmd({"von_kha_dung": 4340, "rui_ro_thi_truong": 980, "rui_ro_thanh_toan": 520, "rui_ro_hoat_dong": 250, "nguong_noi_bo": 220, "nguong_phap_ly": 180})
def an_toan_von(d):
    """Tỷ lệ vốn khả dụng, cơ cấu rủi ro và giá trị rủi ro còn tăng thêm được trước khi chạm ngưỡng (PT 14)."""
    rr = {k: d[k] for k in ("rui_ro_thi_truong", "rui_ro_thanh_toan", "rui_ro_hoat_dong")}
    T = sum(rr.values()); need(T > 0, "Tổng giá trị rủi ro phải lớn hơn 0")
    v = d["von_kha_dung"]; o = {"ty_le_von_kha_dung": pct(v, T), "co_cau_rui_ro_phan_tram": {k: pct(x, T) for k, x in rr.items()}}
    for k, ten in (("nguong_noi_bo", "con_tang_duoc_toi_nguong_noi_bo"), ("nguong_phap_ly", "con_tang_duoc_toi_nguong_phap_ly")):
        if d.get(k): o[ten] = r(v / (d[k] / 100) - T)
    o["ghi_chu"] = "Hệ số rủi ro đổi từ 15/12/2025 (Thông tư 102/2025/TT-BTC); quý trước và sau mốc này không so trực tiếp."
    return o


# ---------------- quỹ: dòng tiền (nhóm D) ----------------
@cmd({"dau_ky": 10000, "tien_vao": 2600, "tien_ra": 3400, "cuoi_ky": 8600, "chuyen_doi_noi_bo": 0})
def phan_ra_aum(d):
    """Tách thay đổi AUM thành dòng tiền ròng và biến động thị trường; tăng trưởng hữu cơ (PT 15)."""
    a = d["dau_ky"]; need(a > 0, "AUM đầu kỳ phải lớn hơn 0")
    need(d["tien_vao"] >= 0 and d["tien_ra"] >= 0, "Nhập tiền vào, tiền ra là số dương")
    c = d.get("chuyen_doi_noi_bo", 0); need(c <= min(d["tien_vao"], d["tien_ra"]) or c == 0, "Chuyển đổi nội bộ lớn hơn tiền vào hoặc tiền ra")
    rong = d["tien_vao"] - d["tien_ra"]; tt = d["cuoi_ky"] - a - rong
    return {"thay_doi": r(d["cuoi_ky"] - a), "dong_tien_rong": r(rong), "bien_dong_thi_truong": r(tt), "tang_truong_huu_co_phan_tram": pct(rong, a),
            "tien_vao_thuc": r(d["tien_vao"] - c), "tien_ra_thuc": r(d["tien_ra"] - c), "ty_le_rut_phan_tram": pct(d["tien_ra"] - c, a),
            "ghi_chu": "Biến động thị trường là phần còn lại, đã gồm phí quỹ và lợi tức chia bằng tiền."}


@cmd({"quy": {"Tiền tệ": [900, 200], "Cổ phiếu": [640, 200], "Trái phiếu doanh nghiệp": [240, 300]}})
def thanh_khoan_quy(d):
    """Tỷ lệ đáp ứng thanh khoản từng quỹ: [tài sản bán được 7 ngày, nhu cầu rút 7 ngày khi căng thẳng] (PT 17)."""
    o = {}
    for k, (a, b) in d["quy"].items():
        need(a >= 0 and b > 0, f"Quỹ {k}: nhu cầu rút phải lớn hơn 0")
        o[k] = {"dap_ung_lan": r(a / b), "thieu": r(max(0, b - a)), "du_khi_cang_thang": a >= b}
    return {"quy": o, "ghi_chu": "Dưới 1 lần là quỹ phải bán gấp hoặc dùng cơ chế giới hạn mua lại. Thời gian bán dựa trên giao dịch thật, không dựa trên giá định kỳ."}


# ---------------- quỹ: hiệu suất (nhóm E) ----------------
@cmd({"ky_con": [{"nav_dau": 1000, "dong_tien_dau_ky": 0, "nav_cuoi": 1050}, {"nav_dau": 1050, "dong_tien_dau_ky": 500, "nav_cuoi": 1488.25}], "chi_so_phan_tram": [4, -2], "so_nam": 1})
def twr(d):
    """Lợi nhuận theo thời gian (loại ảnh hưởng nộp, rút), quy năm và so với chỉ số tham chiếu (PT 19)."""
    g = 1.0
    for i, k in enumerate(d["ky_con"]):
        goc = k["nav_dau"] + k.get("dong_tien_dau_ky", 0)
        need(goc > 0, f"Kỳ con {i + 1}: giá trị sau dòng tiền phải lớn hơn 0"); g *= k["nav_cuoi"] / goc
    y = d.get("so_nam", 1); need(y > 0, "Số năm phải lớn hơn 0")
    o = {"twr_phan_tram": r((g - 1) * 100), "binh_quan_nam_phan_tram": r((g ** (1 / y) - 1) * 100) if y >= 1 else None}
    if d.get("chi_so_phan_tram"):
        need(len(d["chi_so_phan_tram"]) == len(d["ky_con"]), "Số kỳ của chỉ số phải bằng số kỳ con của quỹ")
        b = 1.0
        for x in d["chi_so_phan_tram"]: b *= 1 + x / 100
        o.update({"chi_so_phan_tram": r((b - 1) * 100), "vuot_troi_diem": r((g - b) * 100)})
        if y >= 1: o["vuot_troi_binh_quan_nam_diem"] = r((g ** (1 / y) - b ** (1 / y)) * 100)
    o["ghi_chu"] = "So với chỉ số có tính cổ tức. Dưới một năm thì không quy năm. Kết quả quá khứ không báo trước tương lai."
    return o


@cmd({"nganh": {"Ngân hàng": {"tt_quy": 25, "tt_chi_so": 35, "ln_quy": 12, "ln_chi_so": 10}, "Bất động sản": {"tt_quy": 5, "tt_chi_so": 20, "ln_quy": 15, "ln_chi_so": 25},
                 "Khác": {"tt_quy": 60, "tt_chi_so": 45, "ln_quy": 4, "ln_chi_so": 2}, "Tiền mặt": {"tt_quy": 10, "tt_chi_so": 0, "ln_quy": 3, "ln_chi_so": 3}}, "phi_va_chi_phi": 0.9})
def phan_ra_hieu_suat(d):
    """Phân rã phần hơn, thua chỉ số: phân bổ ngành, chọn cổ phiếu, tiền mặt, phí (PT 20). Đơn vị %; ngành tên 'Tiền mặt' tách riêng."""
    n = d["nganh"]
    for k in ("tt_quy", "tt_chi_so"):
        t = sum(x[k] for x in n.values()); need(abs(t - 100) < 0.51, f"Tổng tỷ trọng {k} là {round(t, 2)}, phải bằng 100")
    R = sum(x["tt_chi_so"] * x["ln_chi_so"] for x in n.values()) / 100
    P = sum(x["tt_quy"] * x["ln_quy"] for x in n.values()) / 100
    pb = cc = tm = 0; ct = {}
    for k, x in n.items():
        a = (x["tt_quy"] - x["tt_chi_so"]) / 100 * (x["ln_chi_so"] - R); s = x["tt_quy"] / 100 * (x["ln_quy"] - x["ln_chi_so"])
        if k.strip().lower() == "tiền mặt": tm += a + s
        else: pb += a; cc += s
        ct[k] = {"phan_bo": r(a), "chon_co_phieu": r(s)}
    f = d.get("phi_va_chi_phi", 0)
    return {"ln_quy_truoc_phi": r(P), "ln_chi_so": r(R), "chenh_sau_phi_diem": r(P - f - R), "phan_bo_nganh": r(pb), "chon_co_phieu": r(cc), "tien_mat": r(tm), "phi_va_chi_phi": r(-f),
            "theo_nganh": ct, "ghi_chu": "Bốn phần cộng lại đúng bằng chênh lệch của một kỳ. Nhiều kỳ thì tính theo ngày hoặc tháng rồi nối, và ghi rõ phần dư."}


@cmd({"loi_nhuan_ky": [2.1, -3.0, 4.2, 1.0, -6.5, 3.3, 2.0, -1.1, 5.0, 0.4, -2.2, 3.1], "chi_so_ky": [1.8, -3.5, 4.8, 0.6, -7.2, 3.9, 1.5, -1.6, 5.6, 0.2, -2.9, 3.0], "so_ky_moi_nam": 12, "phi_rui_ro_nam": 4.5})
def rui_ro_quy(d):
    """Biến động năm, tỷ số Sharpe, mức sụt giảm lớn nhất, beta từ chuỗi lợi nhuận kỳ (PT 21)."""
    v, k = d["loi_nhuan_ky"], d["so_ky_moi_nam"]
    need(len(v) >= 6, "Cần ít nhất 6 kỳ; nên có tối thiểu 36 tháng trước khi kết luận")
    g = peak = 1.0; mdd = 0
    for x in v:
        g *= 1 + x / 100; peak = max(peak, g); mdd = min(mdd, g / peak - 1)
    nam = (g ** (k / len(v)) - 1) * 100; bd = stdev(v) * math.sqrt(k)
    o = {"so_ky": len(v), "loi_nhuan_nam": r(nam), "bien_dong_nam": r(bd), "sharpe": r((nam - d["phi_rui_ro_nam"]) / bd) if bd else None, "sut_giam_lon_nhat": r(mdd * 100)}
    c = d.get("chi_so_ky")
    if c:
        need(len(c) == len(v), "Chuỗi chỉ số phải cùng số kỳ với quỹ"); mv, mc = mean(v), mean(c)
        var = sum((y - mc) ** 2 for y in c); o["beta"] = r(sum((x - mv) * (y - mc) for x, y in zip(v, c)) / var) if var else None
    canh = []
    if len(v) < 3 * k: canh.append("Chuỗi ngắn hơn ba năm, kết quả chỉ để tham khảo")
    if o["sharpe"] is not None and o["sharpe"] < 0: canh.append("Sharpe âm không dùng để xếp hạng; dùng mức sụt giảm và thời gian phục hồi")
    o["canh_bao"] = canh
    return o


@cmd({"quy_ngay": [0.50, -0.31, 0.12, 0.81, -1.02, 0.33], "chi_so_ngay": [0.52, -0.30, 0.15, 0.80, -1.00, 0.36], "so_phien_nam": 250, "gia": 20150, "nav": 20100})
def bam_chi_so(d):
    """ETF: chênh lệch bám chỉ số, sai số bám chỉ số quy năm, chênh lệch giá và NAV (PT 22)."""
    a, b = d["quy_ngay"], d["chi_so_ngay"]; need(len(a) == len(b) and len(a) >= 3, "Hai chuỗi phải cùng số ngày, ít nhất 3")
    ga = gb = 1.0
    for x, y in zip(a, b): ga *= 1 + x / 100; gb *= 1 + y / 100
    o = {"chenh_lech_ca_ky_diem": r((ga - gb) * 100, 3), "sai_so_bam_nam_phan_tram": r(stdev([x - y for x, y in zip(a, b)]) * math.sqrt(d.get("so_phien_nam", 250)), 3)}
    if d.get("nav"): o["chenh_gia_nav_phan_tram"] = pct(d["gia"] - d["nav"], d["nav"], 3)
    if len(a) < 60: o["canh_bao"] = "Dưới 60 phiên, sai số quy năm chưa ổn định"
    return o


# ---------------- doanh thu, chi phí, vốn (nhóm F) ----------------
@cmd({"chi_phi_quy_nam": 20, "nav_binh_quan": 1000, "doanh_thu_phi_cong_ty": 15, "hoa_hong_dai_ly": 6, "so_tien": 100, "ln_truoc_phi": 10, "so_nam": 10})
def phi_quy(d):
    """TER, doanh thu trên AUM, phí thuần sau phân phối và phần tiền phí lấy đi sau nhiều năm (PT 24)."""
    n = d["nav_binh_quan"]; need(n > 0, "NAV bình quân phải lớn hơn 0")
    ter = d["chi_phi_quy_nam"] / n * 100
    o = {"ter_phan_tram": r(ter), "doanh_thu_tren_aum": pct(d.get("doanh_thu_phi_cong_ty", 0), n), "phi_thuan_sau_phan_phoi": pct(d.get("doanh_thu_phi_cong_ty", 0) - d.get("hoa_hong_dai_ly", 0), n)}
    if d.get("so_tien"):
        a = d["so_tien"] * (1 + d["ln_truoc_phi"] / 100) ** d["so_nam"]; b = d["so_tien"] * (1 + (d["ln_truoc_phi"] - ter) / 100) ** d["so_nam"]
        o["minh_hoa_nhieu_nam"] = {"khong_phi": r(a, 1), "sau_phi": r(b, 1), "phi_lay_di": r(a - b, 1)}
    o["ghi_chu"] = "Lợi nhuận trước phí là giả định để so mức phí, không phải dự báo. Phí mua, phí bán lại không nằm trong TER."
    return o


@cmd({"truoc": {"thu_nhap_thuan": 1370, "chi_phi": 480}, "nay": {"thu_nhap_thuan": 1300, "chi_phi": 520}})
def cir(d):
    """CIR hai kỳ và đòn bẩy hoạt động (PT 25)."""
    a, b = d["truoc"], d["nay"]; need(a["thu_nhap_thuan"] > 0 and b["thu_nhap_thuan"] > 0 and a["chi_phi"] > 0, "Thu nhập thuần và chi phí phải lớn hơn 0")
    gi, gc = b["thu_nhap_thuan"] / a["thu_nhap_thuan"] - 1, b["chi_phi"] / a["chi_phi"] - 1
    return {"cir_phan_tram": [pct(a["chi_phi"], a["thu_nhap_thuan"], 1), pct(b["chi_phi"], b["thu_nhap_thuan"], 1)], "thu_nhap_tang": r(gi * 100, 1), "chi_phi_tang": r(gc * 100, 1), "don_bay_hoat_dong_diem": r((gi - gc) * 100, 1),
            "ghi_chu": "Thu nhập thuần đã trừ lãi vay và chi phí trực tiếp. Tính thêm bản loại lãi tự doanh."}


@cmd({"truoc": {"ln_sau_thue": 712, "doanh_thu": 2000, "tai_san_bq": 11000, "von_bq": 5000}, "nay": {"ln_sau_thue": 624, "doanh_thu": 2000, "tai_san_bq": 15000, "von_bq": 6000}})
def roe_dupont(d):
    """Tách ROE thành biên lợi nhuận, vòng quay tài sản, đòn bẩy và đóng góp của từng phần vào thay đổi (PT 26)."""
    def f(x):
        need(x["doanh_thu"] > 0 and x["tai_san_bq"] > 0 and x["von_bq"] > 0, "Doanh thu, tài sản, vốn phải lớn hơn 0")
        need(x["tai_san_bq"] >= x["von_bq"], "Vốn chủ lớn hơn tổng tài sản: kiểm tra số liệu")
        return x["ln_sau_thue"] / x["doanh_thu"], x["doanh_thu"] / x["tai_san_bq"], x["tai_san_bq"] / x["von_bq"]
    a, b = f(d["truoc"]), f(d["nay"]); R0, R1 = a[0] * a[1] * a[2], b[0] * b[1] * b[2]
    o = {"bien_loi_nhuan": [r(a[0] * 100, 1), r(b[0] * 100, 1)], "vong_quay_tai_san": [r(a[1], 3), r(b[1], 3)], "don_bay": [r(a[2]), r(b[2])], "roe_phan_tram": [r(R0 * 100, 1), r(R1 * 100, 1)],
         "roe_nay_neu_don_bay_nhu_truoc": r(b[0] * b[1] * a[2] * 100, 1)}
    if R0 > 0 and R1 > 0 and abs(R1 - R0) > 1e-9:
        L = (R1 - R0) / math.log(R1 / R0)
        o["dong_gop_diem"] = {k: r(L * math.log(y / x) * 100, 1) for k, x, y in zip(("bien_loi_nhuan", "vong_quay", "don_bay"), a, b)}
    return o


# ---------------- rủi ro, vận hành (nhóm G) ----------------
@cmd({"lai_lo_mo_phong": [3, -2, 5, -8, 1, 4, -12, 2, 6, -1, 0, -5, 7, -3, 2, -15, 4, 1, -6, 3], "do_tin_cay": 95, "gioi_han": 20, "lai_lo_thuc_te": [2, -4, -16, 3], "var_du_bao": [12, 12, 12, 13]})
def var_lich_su(d):
    """VaR lịch sử một ngày, lỗ bình quân phần đuôi, mức dùng giới hạn và số lần vượt (PT 27)."""
    v = sorted(d["lai_lo_mo_phong"]); q = d.get("do_tin_cay", 99) / 100; need(0.5 < q < 1, "Độ tin cậy phải nằm giữa 50% và 100%")
    can = math.ceil(1 / (1 - q) - 1e-9); need(len(v) >= can, f"Cần ít nhất {can} phiên để ước lượng mức {round(q * 100, 1)}%; nên dùng khoảng 500 phiên")
    k = max(1, math.floor(len(v) * (1 - q) + 1e-9)); duoi = v[:k]; var = max(0, -v[k - 1])
    o = {"so_phien": len(v), "var": r(var), "lo_binh_quan_phan_duoi": r(-mean(duoi))}
    if d.get("gioi_han"): o["dung_gioi_han_phan_tram"] = pct(var, d["gioi_han"])
    t, f = d.get("lai_lo_thuc_te"), d.get("var_du_bao")
    if t and f:
        need(len(t) == len(f), "Mỗi phiên thực tế cần một VaR dự báo của hôm trước")
        o.update({"so_lan_vuot": sum(1 for x, y in zip(t, f) if -x > y), "so_lan_ky_vong": r(len(t) * (1 - q), 1)})
    o["ghi_chu"] = "VaR không phải mức lỗ tối đa. Biên độ giá và trái phiếu ít giao dịch làm VaR một ngày thấp hơn rủi ro thật."
    return o


@cmd({"so_phien": 250, "phut_moi_phien": 255, "phut_gian_doan": {"Quá tải đầu phiên": 96, "Kết nối sở giao dịch": 54, "Cập nhật phiên bản": 38, "Dữ liệu giá": 22, "Khác": 15}})
def do_san_sang(d):
    """Độ sẵn sàng hệ thống theo phút trong phiên và xếp hạng nguyên nhân (PT 29)."""
    T = d["so_phien"] * d.get("phut_moi_phien", 255); g = sum(d["phut_gian_doan"].values()); need(T > 0 and 0 <= g <= T, "Số phút gián đoạn vượt số phút giao dịch")
    o = {"phut_giao_dich": T, "phut_gian_doan": g, "do_san_sang_phan_tram": pct(T - g, T, 3)}
    if g: o["nguyen_nhan"] = pareto({"nguyen_nhan": d["phut_gian_doan"]})["xep_hang"]
    o["ghi_chu"] = "255 phút là khớp lệnh trên HOSE. Không tính theo 24 giờ. Tách lỗi từ phía sở giao dịch."
    return o


# ---------------- lệnh dùng chung ----------------
@cmd({"nguyen_nhan": {"Giá trái phiếu nhập tay": 42, "Sự kiện doanh nghiệp": 25, "Phí": 18, "Khác": 9}})
def pareto(d):
    """Xếp hạng nguyên nhân và tỷ trọng lũy kế; đánh dấu nhóm tạo ra 80% (PT 28, 29, 30)."""
    items = sorted(d["nguyen_nhan"].items(), key=lambda x: -x[1])
    tot = sum(v for _, v in items)
    need(tot > 0, "Tổng phải lớn hơn 0")
    acc, out = 0, []
    for k, v in items:
        acc += v
        out.append({"nguyen_nhan": k, "gia_tri": v, "ty_trong": pct(v, tot), "luy_ke": pct(acc, tot), "nhom_80": pct(acc - v, tot) < 80})
    return {"tong": tot, "xep_hang": out}


@cmd({"du_no": {"Mã A": 18, "Mã B": 12, "Mã C": 7, "Mã D": 5, "Mã E": 4, "Các mã khác": 54}, "han_muc": 10, "gop_nhieu_ma": ["Các mã khác"]})
def tap_trung(d):
    """Mức tập trung theo mã, khách hoặc nhà đầu tư: tỷ trọng, năm lớn nhất, HHI thang 0-1, mục vượt hạn mức (PT 12, 17)."""
    gop = set(d.get("gop_nhieu_ma", [])); v = d["du_no"]; tot = sum(v.values()); need(tot > 0, "Tổng phải lớn hơn 0")
    s = {k: x / tot for k, x in v.items() if k not in gop}; top = sorted(s.items(), key=lambda x: -x[1])
    o = {"lon_nhat": [top[0][0], r(top[0][1] * 100)], "nam_lon_nhat_phan_tram": r(sum(x for _, x in top[:5]) * 100), "hhi_toi_thieu": r(sum(x * x for x in s.values()), 4)}
    if d.get("han_muc") is not None: o["vuot_han_muc"] = [k for k, x in top if x * 100 > d["han_muc"]]
    o["ghi_chu"] = "Gộp khách liên quan và mã cùng nhóm doanh nghiệp trước khi tính. Phần gộp nhiều mã không đưa vào HHI nên đây là mức tối thiểu."
    return o


@cmd({"truoc": 25, "sau": 34, "nhom_doi_chung_truoc": 26, "nhom_doi_chung_sau": 29})
def doi_chung(d):
    """Hiệu quả của một thay đổi so với nhóm đối chứng (chênh lệch của chênh lệch)."""
    a = d["sau"] - d["truoc"]
    b = d["nhom_doi_chung_sau"] - d["nhom_doi_chung_truoc"]
    return {"thay_doi_nhom_ap_dung": r(a), "thay_doi_doi_chung": r(b), "hieu_qua_rieng": r(a - b),
            "hieu_qua_phan_tram": pct(a - b, d["truoc"]),
            "ghi_chu": "Không có nhóm đối chứng thì phần thay đổi chung của thị trường bị gán nhầm cho thay đổi."}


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
    except json.JSONDecodeError as e:
        raise InputError(f"Đầu vào không phải JSON hợp lệ: {e}")
    try:
        kq = f(d)
    except KeyError as e:
        raise InputError(f"Thiếu trường {e}; xem ví dụ bằng lệnh 'list'")
    print(json.dumps(kq, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except InputError as e:
        print(json.dumps({"loi": str(e)}, ensure_ascii=False))
        sys.exit(2)
