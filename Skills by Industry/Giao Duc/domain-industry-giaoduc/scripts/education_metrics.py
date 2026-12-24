#!/usr/bin/env python3
"""Công cụ tính chỉ số phân tích dữ liệu ngành Giáo dục (skill domain-industry-giaoduc).

Cách dùng:
  python3 scripts/education_metrics.py list                 # liệt kê lệnh kèm ví dụ đầu vào
  python3 scripts/education_metrics.py <lệnh> '<json>'      # chạy một lệnh, đầu vào JSON
  python3 scripts/education_metrics.py <lệnh> @file.json    # đầu vào từ file

Kết quả in ra JSON. Đầu vào vô lý thì báo lỗi kèm lý do: đó là tín hiệu về dữ liệu,
hãy tìm nguyên nhân thay vì sửa số cho chạy được. Số trong ví dụ là số giả định.
Chỉ đưa số tổng hợp hoặc mã học sinh vào đây, không đưa tên học sinh.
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


def pct(a, b, d=1):
    return None if not b else round(a / b * 100, d)


def r(x, d=2):
    return None if x is None else round(x, d)


def mean(v):
    return sum(v) / len(v)


def sd(v):
    m = mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))


def median(v):
    v = sorted(v)
    n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


# ---------------- tuyển sinh, giữ chân ----------------
@cmd({"buoc": [["Quan tâm", 1500], ["Tham quan", 640], ["Nộp hồ sơ", 340], ["Dự kiểm tra", 300], ["Giữ chỗ", 156], ["Nhập học", 120]]})
def pheu(d):
    """Tỷ lệ từng bước, tỷ lệ toàn phễu, hao hụt tuyệt đối và bước mất nhiều nhất. Dùng cho mọi chuỗi bước nối tiếp. (PT 01, 53, 59)"""
    b = d["buoc"]
    need(len(b) >= 2 and b[0][1] > 0, "Cần ít nhất hai bước, bước đầu lớn hơn 0")
    out = []
    for (n0, a), (n1, c) in zip(b, b[1:]):
        need(0 <= c <= a, f"{n1} ({c}) lớn hơn {n0} ({a}): kiểm tra trùng lặp hoặc người vào thẳng bước sau")
        out.append({"buoc": f"{n0} → {n1}", "ty_le": pct(c, a), "hao_hut": a - c})
    return {"tung_buoc": out, "toan_pheu": pct(b[-1][1], b[0][1]), "mat_nhieu_nhat": max(out, key=lambda x: x["hao_hut"])["buoc"],
            "ty_le_thap_nhat": min(out, key=lambda x: x["ty_le"])["buoc"]}


@cmd({"khoi": {"Lớp 6 lên 7": [240, 226], "Lớp 10 lên 11": [260, 217], "Lớp 11 lên 12": [255, 236]}, "muc_tieu": 94, "mau_nho": 60})
def giu_chan(d):
    """Tỷ lệ ở lại theo nhóm [đủ điều kiện, còn học], số em thiếu so với mục tiêu, nhóm quá nhỏ. (PT 02, 03, 46)"""
    out, a, b = {}, 0, 0
    mt = d.get("muc_tieu")
    for k, (dk, con) in d["khoi"].items():
        need(dk > 0 and 0 <= con <= dk, f"{k}: số còn học phải từ 0 tới số đủ điều kiện; học sinh mới chuyển đến không tính vào tử số")
        a += dk
        b += con
        x = {"ty_le": pct(con, dk), "so_em_mat": dk - con, "mau_nho": dk < d.get("mau_nho", 60)}
        if mt is not None:
            x["thieu_so_voi_muc_tieu"] = max(0, math.ceil(dk * mt / 100 - 1e-9) - con)
        out[k] = x
    return {"theo_nhom": out, "chung": pct(b, a), "ghi_chu": "Lớp cuối cấp là chuyển cấp (PT 03), không trộn với tái ghi danh (PT 02). Nhóm nhỏ thì gộp hai, ba khóa."}


@cmd({"truoc": {"Ở lại": 1480, "Chuyển cấp": 560, "Tuyển mới": 430}, "nay": {"Ở lại": 1458, "Chuyển cấp": 534, "Tuyển mới": 418}})
def si_so(d):
    """Tách thay đổi sĩ số thành ở lại, chuyển cấp nội bộ, tuyển mới. (cây nhóm A)"""
    a, b = d["truoc"], d["nay"]
    need(set(a) == set(b), "Hai kỳ phải có cùng các nguồn sĩ số")
    t = sum(b.values()) - sum(a.values())
    return {"truoc": sum(a.values()), "nay": sum(b.values()), "thay_doi": t,
            "theo_nguon": {k: {"thay_doi": b[k] - a[k], "ty_trong_muc_thay_doi": pct(b[k] - a[k], t)} for k in a}}


@cmd({"kenh": {"Giới thiệu": {"chi_phi": 330, "nhap_hoc": 26, "chi_phi_them": 60, "nhap_hoc_them": 4}, "Quảng cáo số": {"chi_phi": 2075, "nhap_hoc": 45, "chi_phi_them": 411, "nhap_hoc_them": 7}}, "ltv": 171, "ty_so_toi_thieu": 3})
def cac(d):
    """Chi phí để có một học sinh theo kênh, CAC biên, so với trần suy từ LTV. Chi phí và LTV cùng đơn vị. (PT 05)"""
    tran = d["ltv"] / d.get("ty_so_toi_thieu", 3)
    out = {}
    for k, x in d["kenh"].items():
        need(x["nhap_hoc"] > 0, f"{k}: chưa có học sinh nhập học, không tính được CAC")
        c = x["chi_phi"] / x["nhap_hoc"]
        o = {"cac": r(c, 1), "vuot_tran": c > tran}
        if x.get("nhap_hoc_them"):
            m = x["chi_phi_them"] / x["nhap_hoc_them"]
            o.update(cac_bien=r(m, 1), bien_vuot_tran=m > tran)
        out[k] = o
    return {"tran_cac": r(tran, 1), "theo_kenh": out, "ghi_chu": "CAC bình quân dưới trần mà CAC biên vượt trần nghĩa là kênh đã bão hòa. Mốc 3 lần là quy ước, không phải chuẩn ngành giáo dục."}


@cmd({"dong_gop_nam": [70, 72, 74], "xac_suat_con_hoc": [1.0, 0.84, 0.78], "lai_suat": 10, "cac": 40})
def ltv_truong(d):
    """Giá trị vòng đời học sinh theo năm, chiết khấu từ năm thứ nhất, tỷ số LTV/CAC, số tháng thu hồi CAC. (PT 06)"""
    g, p, i = d["dong_gop_nam"], d["xac_suat_con_hoc"], d["lai_suat"] / 100
    need(len(g) == len(p) and all(0 <= x <= 1 for x in p), "Mỗi năm cần một xác suất từ 0 tới 1")
    need(all(b <= a + 1e-9 for a, b in zip(p, p[1:])), "Xác suất còn học lũy kế không thể tăng theo năm; có thể đang nhập tỷ lệ từng năm")
    v = sum(a * b / (1 + i) ** t for t, (a, b) in enumerate(zip(g, p), 1))
    out = {"ltv": r(v, 1)}
    if d.get("cac"):
        out.update(ltv_tren_cac=r(v / d["cac"], 1), thang_thu_hoi_cac=r(d["cac"] / (g[0] / 12), 1))
    return out


@cmd({"doanh_thu_moi_khach_thang": 120, "bien_gop": 70, "roi_bo_thang": 9, "cac": 300, "kich_ban_roi_bo": [9, 12, 15]})
def ltv_thue_bao(d):
    """LTV của ứng dụng, dịch vụ thuê bao và độ nhạy với tỷ lệ rời bỏ. (PT 59)"""
    need(d["roi_bo_thang"] > 0, "Tỷ lệ rời bỏ bằng 0 thì công thức không dùng được")
    f = lambda c: d["doanh_thu_moi_khach_thang"] * d["bien_gop"] / 100 / (c / 100)
    v = f(d["roi_bo_thang"])
    return {"ltv": r(v, 0), "ltv_tren_cac": r(v / d["cac"], 1),
            "kich_ban": [{"roi_bo": c, "ltv": r(f(c), 0), "ltv_tren_cac": r(f(c) / d["cac"], 1)} for c in d.get("kich_ban_roi_bo", [])]}


# ---------------- lớp học, tài chính ----------------
@cmd({"lop": {"Trung học phổ thông": {"si_so": 21.7, "thiet_ke": 30, "co_dinh": 1890, "doanh_thu_hs": 121.3, "bien_doi_hs": 30.0}}})
def hoa_von_lop(d):
    """Sĩ số hòa vốn (làm tròn lên học sinh nguyên), khoảng cách an toàn, tỷ lệ lấp đầy. (PT 07, 41)"""
    out = {}
    for k, x in d["lop"].items():
        b = x["doanh_thu_hs"] - x["bien_doi_hs"]
        need(b > 0, f"{k}: doanh thu mỗi học sinh không bù nổi chi phí biến đổi, thêm học sinh càng lỗ")
        hv = math.ceil(x["co_dinh"] / b - 1e-9)
        out[k] = {"hoa_von": hv, "khoang_cach": r(x["si_so"] - hv, 1), "lap_day": pct(x["si_so"], x["thiet_ke"]),
                  "canh_bao": "dưới hòa vốn" if x["si_so"] < hv else ("mất một học sinh là dưới hòa vốn" if x["si_so"] - hv < 1 else "ổn")}
    return out


@cmd({"tiet_kiem": 812, "so_em_anh_huong": 28, "ltv": 171, "kich_ban_roi_truong": [2, 4, 5, 8]})
def ghep_lop(d):
    """Ghép, đóng lớp: phần tiết kiệm so với giá trị vòng đời mất nếu có em rời trường. (PT 41)"""
    need(max(d["kich_ban_roi_truong"]) <= d["so_em_anh_huong"], "Số em rời trường không thể vượt số em bị ảnh hưởng")
    return {"so_em_roi_hoa_von": r(d["tiet_kiem"] / d["ltv"], 1),
            "kich_ban": [{"so_em": n, "mat": r(n * d["ltv"], 0), "loi_rong": r(d["tiet_kiem"] - n * d["ltv"], 0)} for n in d["kich_ban_roi_truong"]]}


@cmd({"niem_yet": 100, "giam_tru": {"Học bổng": 5.1, "Anh chị em": 3.2, "Thỏa thuận riêng": 2.8, "Đóng sớm": 2.4, "Nhân viên": 0.2}})
def thuc_thu(d):
    """Tỷ lệ thực thu và tỷ trọng từng loại giảm trừ trên học phí niêm yết. (PT 39)"""
    n = d["niem_yet"]
    g = d["giam_tru"]
    con = n - sum(g.values())
    need(n > 0 and all(v >= 0 for v in g.values()) and con >= 0, "Tổng giảm trừ không được vượt học phí niêm yết")
    return {"ty_le_thuc_thu": pct(con, n), "tong_giam": pct(n - con, n), "theo_loai": {k: pct(v, n) for k, v in sorted(g.items(), key=lambda x: -x[1])}}


@cmd({"dong_tien_thang": [3.5, -0.4, 2.1, -0.6, -0.8, -2.6, -3.9, -2.9, 12.5, 1.8, 0.9, 0.4], "du_phong": 1.0})
def dong_tien(d):
    """Chuỗi tháng âm liên tiếp dài nhất về giá trị và nhu cầu vốn mùa thấp. (PT 42)"""
    v = d["dong_tien_thang"]
    best, cur, st = (0, None, None), 0, 0
    for i, x in enumerate(v):
        if x < 0:
            if cur == 0:
                st = i
            cur += x
            if cur < best[0]:
                best = (cur, st + 1, i + 1)
        else:
            cur = 0
    return {"thieu_hut": r(-best[0], 2), "tu_thang": best[1], "den_thang": best[2], "nhu_cau_von": r(-best[0] + d.get("du_phong", 0), 2), "ca_nam": r(sum(v), 2)}


@cmd({"goi": [{"da_thu": 12, "buoi_con": 30, "tong_buoi": 48}, {"da_thu": 20, "buoi_con": 10, "tong_buoi": 40}], "tien_con_giu": 7})
def bao_phu(d):
    """Học phí đã thu cho phần chưa dạy và tỷ lệ tiền còn giữ bao phủ phần đó. (PT 57)"""
    for g in d["goi"]:
        need(0 <= g["buoi_con"] <= g["tong_buoi"], "Số buổi còn lại phải từ 0 tới tổng số buổi")
    c = sum(g["da_thu"] * g["buoi_con"] / g["tong_buoi"] for g in d["goi"])
    p = pct(d["tien_con_giu"], c)
    return {"hoc_phi_chua_thuc_hien": r(c), "ty_le_bao_phu": p, "thieu": r(max(0, c - d["tien_con_giu"])),
            "ghi_chu": "Dưới 100% nghĩa là đang tiêu trước tiền của các buổi chưa dạy. Mức sàn do từng đơn vị tự đặt."}


@cmd({"von": 200, "dong_tien_nam": [8, 20, 32, 40, 46, 50, 53, 55, 57, 58], "lai_suat": 10, "cham": 20})
def dau_tu(d):
    """NPV, năm hoàn vốn của cơ sở mới và kịch bản dòng tiền thấp hơn một tỷ lệ cho trước. (PT 43)"""
    i = d["lai_suat"] / 100

    def f(cf):
        acc, y = -d["von"], None
        for t, x in enumerate(cf, 1):
            if y is None and acc + x >= 0 and x > 0:
                y = t - 1 + (-acc) / x
            acc += x
        return {"npv": r(-d["von"] + sum(x / (1 + i) ** t for t, x in enumerate(cf, 1)), 1), "nam_hoan_von": r(y, 1) if y else "chưa hoàn vốn trong kỳ"}
    return {"co_so": f(d["dong_tien_nam"]), f"thap_hon_{d['cham']}_phan_tram": f([x * (1 - d["cham"] / 100) for x in d["dong_tien_nam"]])}


# ---------------- học thuật ----------------
@cmd({"mon": {"Toán": {"truong": 6.1, "toan_quoc": 5.65, "truong_nam_truoc": 5.4, "toan_quoc_nam_truoc": 4.78, "hoc_ba": 7.7}, "Vật lí": {"truong": 5.7, "toan_quoc": 5.56, "truong_nam_truoc": 6.7, "toan_quoc_nam_truoc": 6.99, "hoc_ba": 7.4}}})
def doi_sanh_thi(d):
    """Điểm môn so với toàn quốc cùng năm, thay đổi vị trí sau khi loại độ khó đề, độ lệch học bạ. (PT 17)"""
    out = {}
    for k, x in d["mon"].items():
        need(all(0 <= v <= 10 for v in x.values()), f"{k}: điểm phải trên thang 10")
        o = {"so_voi_toan_quoc": r(x["truong"] - x["toan_quoc"])}
        if "truong_nam_truoc" in x:
            o["thay_doi_diem"] = r(x["truong"] - x["truong_nam_truoc"])
            o["thay_doi_vi_tri"] = r(x["truong"] - x["toan_quoc"] - x["truong_nam_truoc"] + x["toan_quoc_nam_truoc"])
        if "hoc_ba" in x:
            o["do_lech_hoc_ba"] = r(x["hoc_ba"] - x["truong"])
        out[k] = o
    return {"theo_mon": out, "ghi_chu": "Kết luận tiến bộ hay thụt lùi dựa vào thay_doi_vi_tri, không dựa vào thay_doi_diem."}


@cmd({"thuc_te": [6.2, 7.1, 5.8, 8.0, 6.9, 7.4], "ky_vong": [6.0, 6.7, 6.1, 7.5, 6.5, 7.2], "do_lech_chuan": 1.4})
def gia_tri_gia_tang(d):
    """Giá trị gia tăng bình quân theo độ lệch chuẩn, kèm khoảng tin cậy 95% gần đúng. (PT 10)"""
    a, b = d["thuc_te"], d["ky_vong"]
    need(len(a) == len(b) and len(a) >= 3, "Cần cùng số học sinh ở hai cột, ít nhất 3 em")
    v = [(x - y) / d["do_lech_chuan"] for x, y in zip(a, b)]
    se = sd(v) / math.sqrt(len(v))
    m = mean(v)
    return {"gia_tri_gia_tang": r(m), "khoang_95": [r(m - 1.96 * se), r(m + 1.96 * se)], "so_em": len(v),
            "ket_luan": "dưới 30 em, chưa kết luận được" if len(v) < 30 else ("khác 0 rõ ràng" if abs(m) > 1.96 * se else "chưa khác 0 rõ ràng"),
            "ghi_chu": "Không dùng kết quả một năm để xếp hạng giáo viên."}


@cmd({"lop": {"10A": [6.1, 7.2, 5.5, 6.8], "10B": [7.4, 8.1, 7.0, 7.7], "10C": [5.2, 6.0, 4.9, 6.3]}})
def chenh_lech_lop(d):
    """Tỷ trọng khác biệt điểm nằm giữa các lớp so với trong từng lớp (tổng bình phương). (PT 11)"""
    g = d["lop"]
    need(len(g) >= 2 and all(len(v) >= 2 for v in g.values()), "Cần ít nhất hai lớp, mỗi lớp hai em")
    al = [x for v in g.values() for x in v]
    m = mean(al)
    bet = sum(len(v) * (mean(v) - m) ** 2 for v in g.values())
    tot = sum((x - m) ** 2 for x in al)
    need(tot > 0, "Mọi điểm bằng nhau, không có khác biệt để tách")
    return {"ty_trong_giua_cac_lop": pct(bet, tot), "trung_binh_lop": {k: r(mean(v)) for k, v in g.items()},
            "ghi_chu": "Ước lượng đơn giản, lớp nhỏ làm con số này cao hơn thực tế. Lớp xếp theo học lực thì phải trừ đầu vào trước."}


@cmd({"hoc_sinh": {"HS01": [170, 175], "HS02": [150, 175], "HS03": [160, 175], "HS04": [174, 175]}, "nguong_vang": 10})
def chuyen_can(d):
    """Chuyên cần bình quân và tỷ lệ học sinh vắng kéo dài. Mỗi mã: [buổi có mặt, buổi phải học]. (PT 12)"""
    h = d["hoc_sinh"]
    ng = d.get("nguong_vang", 10)
    for k, (a, b) in h.items():
        need(b > 0 and 0 <= a <= b, f"{k}: số buổi có mặt phải từ 0 tới số buổi phải học")
    vang = [k for k, (a, b) in h.items() if (b - a) / b * 100 >= ng - 1e-9]
    return {"chuyen_can": pct(sum(a for a, _ in h.values()), sum(b for _, b in h.values())), "vang_keo_dai": pct(len(vang), len(h)), "ma_can_xem": vang}


@cmd({"dung_nguy_co": 62, "bo_sot": 18, "bao_dong_sai": 240, "dung_an_toan": 1262})
def canh_bao(d):
    """Độ nhạy, độ đặc hiệu và tỷ lệ cảnh báo đúng của mô hình cảnh báo sớm. (PT 13)"""
    a, b, c, e = d["dung_nguy_co"], d["bo_sot"], d["bao_dong_sai"], d["dung_an_toan"]
    need(min(a, b, c, e) >= 0 and a + b > 0 and c + e > 0, "Cần cả nhóm nguy cơ thật và nhóm an toàn thật")
    return {"do_nhay": pct(a, a + b), "do_dac_hieu": pct(e, c + e), "canh_bao_dung": pct(a, a + c), "so_em_phai_gap": a + c,
            "ghi_chu": "canh_bao_dung thấp là bình thường khi nguy cơ hiếm; so số em phải gặp với sức của tổ tư vấn trước khi chọn ngưỡng."}


@cmd({"tang_ho_tro": 0.52, "tang_doi_chung": 0.18, "chi_phi": 14.28})
def hieu_qua_rong(d):
    """Hiệu quả ròng so với đối chứng, chi phí mỗi 0,1 độ lệch chuẩn. Mức tăng tính theo độ lệch chuẩn. (PT 14, 36, 60)"""
    n = d["tang_ho_tro"] - d["tang_doi_chung"]
    out = {"hieu_qua_rong": r(n), "phan_co_san_o_doi_chung": pct(d["tang_doi_chung"], d["tang_ho_tro"])}
    if "chi_phi" in d:
        out["chi_phi_moi_0_1"] = r(d["chi_phi"] / (n * 10), 2) if n > 0 else "không có hiệu quả ròng, chi phí mỗi đơn vị không có nghĩa"
    return out


@cmd({"diem_thi_du_kien": 4.6, "hoc_ba": 6.4, "uu_tien": 0, "nguong": 5.0, "de_kho_hon": 0.5})
def tot_nghiep(d):
    """Điểm xét dự kiến (50% thi, 50% học bạ), biên an toàn và khi đề khó hơn. Kiểm tra lại quy chế năm hiện hành. (PT 18)"""
    f = lambda t: .5 * t + .5 * d["hoc_ba"] + d.get("uu_tien", 0)
    a = f(d["diem_thi_du_kien"])
    b = f(d["diem_thi_du_kien"] - d.get("de_kho_hon", 0))
    n = d.get("nguong", 5)
    return {"diem_xet": r(a), "bien_an_toan": r(a - n), "bien_khi_de_kho": r(b - n),
            "nhom": "rủi ro cao" if a < n else ("an toàn mỏng" if b < n or a - n < .5 else "an toàn"), "ghi_chu": "Chưa kiểm tra điều kiện điểm liệt."}


@cmd({"diem": {"Toán": 7.8, "Ngữ văn": 6.5, "Tiếng Anh": 8.2, "Vật lí": 7.0}, "to_hop": {"A00": ["Toán", "Vật lí", "Hóa học"], "A01": ["Toán", "Vật lí", "Tiếng Anh"], "D01": ["Toán", "Ngữ văn", "Tiếng Anh"]}, "da_dung": "D01"})
def to_hop(d):
    """Điểm từng tổ hợp, tổ hợp cao nhất và điểm bỏ lỡ so với tổ hợp đã dùng. (PT 19)"""
    s = d["diem"]
    t = {k: r(sum(s[m] for m in v)) for k, v in d["to_hop"].items() if all(m in s for m in v)}
    need(t, "Không tổ hợp nào đủ ba môn")
    best = max(t, key=t.get)
    out = {"diem_to_hop": t, "cao_nhat": best, "thieu_mon": [k for k in d["to_hop"] if k not in t],
           "ghi_chu": "Tổ hợp cao điểm nhất chưa chắc có lợi nhất: so với điểm chuẩn của từng tổ hợp ở ngành muốn vào."}
    if d.get("da_dung"):
        need(d["da_dung"] in t, "Tổ hợp đã dùng không đủ điểm môn")
        out["diem_bo_lo"] = r(t[best] - t[d["da_dung"]])
    return out


@cmd({"phuong_thuc": {"Điểm thi": [238, 104], "Kết hợp chứng chỉ": [112, 70], "Đánh giá năng lực": [87, 41], "Học bạ": [196, 29]}})
def phuong_thuc(d):
    """Tỷ lệ thành công theo phương thức [số em dùng, số em trúng nhờ phương thức]. (PT 26)"""
    out = {}
    for k, (a, b) in d["phuong_thuc"].items():
        need(a > 0 and 0 <= b <= a, f"{k}: số trúng tuyển vượt số em dùng")
        out[k] = {"thanh_cong": pct(b, a), "dong_gop": pct(b, sum(x[1] for x in d["phuong_thuc"].values()))}
    return {"theo_phuong_thuc": out, "ghi_chu": "Một em dùng nhiều phương thức nên tổng số lượt dùng lớn hơn số học sinh; số trúng tuyển thì mỗi em tính một lần."}


# ---------------- khảo sát, giáo viên ----------------
@cmd({"cham_9_10": 260, "cham_7_8": 130, "cham_0_6": 75, "gui_khao_sat": 900})
def nps(d):
    """NPS, tỷ lệ trả lời và sai số gần đúng. (PT 29, 33)"""
    a, b, c = d["cham_9_10"], d["cham_7_8"], d["cham_0_6"]
    n = a + b + c
    need(n > 0, "Chưa có câu trả lời")
    p, q = a / n, c / n
    out = {"nps": r((p - q) * 100, 0), "sai_so_95": r(196 * math.sqrt((p + q - (p - q) ** 2) / n), 0), "so_tra_loi": n}
    if d.get("gui_khao_sat"):
        need(n <= d["gui_khao_sat"], "Số trả lời vượt số gửi")
        out["ty_le_tra_loi"] = pct(n, d["gui_khao_sat"])
        out["do_tin_cay"] = "chỉ nên đọc như gợi ý" if n / d["gui_khao_sat"] < .3 else "dùng được, vẫn nên so người trả lời với người không trả lời"
    return out


@cmd({"tu_khai_an_danh": 234, "so_tra_loi": 1582, "bao_cao_chinh_thuc": 18, "nhom_nho_nhat": 10})
def khoang_cach_bao_cao(d):
    """Tỷ lệ tự khai và khoảng cách với số vụ báo cáo; chặn khi nhóm quá nhỏ có thể lộ danh tính. (PT 31)"""
    need(d["so_tra_loi"] >= d.get("nhom_nho_nhat", 10), "Nhóm quá nhỏ: báo cáo ở mức này có thể lộ danh tính học sinh, hãy gộp nhóm")
    need(d["tu_khai_an_danh"] <= d["so_tra_loi"], "Số tự khai vượt số trả lời")
    bc = d["bao_cao_chinh_thuc"]
    return {"ty_le_tu_khai": pct(d["tu_khai_an_danh"], d["so_tra_loi"]), "khoang_cach_lan": r(d["tu_khai_an_danh"] / bc, 1) if bc else "không có báo cáo nào, bản thân điều này là tín hiệu",
            "ghi_chu": "Một vụ có thể có nhiều em liên quan, nên đây là chỉ báo về kênh báo cáo, không phải số vụ thật."}


@cmd({"giao_vien": {"GV01": [18, 17], "GV02": [12, 17], "GV03": [21, 17], "GV04": [17, 17]}, "thap": 80, "cao": 115})
def tai_giao_vien(d):
    """Tỷ lệ sử dụng định mức từng người [tiết dạy, định mức], đếm số người ở hai đầu. (PT 34)"""
    t = {k: pct(a, b) for k, (a, b) in d["giao_vien"].items()}
    need(all(v is not None for v in t.values()), "Định mức phải lớn hơn 0; người được miễn giảm thì dùng định mức sau giảm")
    lo, hi = d.get("thap", 80), d.get("cao", 115)
    return {"binh_quan": r(mean(list(t.values())), 1), "duoi_dinh_muc": {k: v for k, v in t.items() if v < lo}, "qua_tai": {k: v for k, v in t.items() if v > hi},
            "ghi_chu": "Bình quân quanh 100% có thể che hai đầu bù cho nhau."}


# ---------------- đại học, trung tâm, ứng dụng ----------------
@cmd({"phuong_thuc": {"Điểm thi": [1900, 1520], "Kết hợp": [600, 450], "Đánh giá năng lực": [300, 210], "Học bạ": [1200, 720]}, "chi_tieu": 3200})
def nhap_hoc(d):
    """Nhập học trên trúng tuyển theo phương thức [trúng tuyển, nhập học] và nhập học trên chỉ tiêu. (PT 45)"""
    out, a, b = {}, 0, 0
    for k, (t, n) in d["phuong_thuc"].items():
        need(0 <= n <= t and t > 0, f"{k}: nhập học vượt trúng tuyển")
        out[k] = pct(n, t)
        a += t
        b += n
    return {"theo_phuong_thuc": out, "nhap_hoc_tren_trung_tuyen": pct(b, a), "nhap_hoc_tren_chi_tieu": pct(b, d["chi_tieu"]) if d.get("chi_tieu") else None}


@cmd({"hoc_phan": {"Giải tích 1": {"dang_ky": 1200, "D": 160, "F": 150, "rut": 62, "tin_chi": 4}, "Tiếng Anh 1": {"dang_ky": 2000, "D": 90, "F": 60, "rut": 30, "tin_chi": 3}}})
def dfw(d):
    """Tỷ lệ D, F, rút học phần và số tín chỉ bị chậm (F và rút). (PT 47)"""
    out = {}
    for k, x in d["hoc_phan"].items():
        s = x["D"] + x["F"] + x["rut"]
        need(x["dang_ky"] > 0 and s <= x["dang_ky"], f"{k}: D + F + rút vượt số đăng ký")
        out[k] = {"dfw": pct(s, x["dang_ky"]), "tin_chi_bi_cham": (x["F"] + x["rut"]) * x["tin_chi"]}
    return dict(sorted(out.items(), key=lambda i: -i[1]["tin_chi_bi_cham"]))


@cmd({"nhap_hoc": 2500, "dung_han": 1150, "con_hoc": 950, "thoi_hoc": 400, "thieu_ngoai_ngu": 380})
def tot_nghiep_dai_hoc(d):
    """Tỷ lệ đúng hạn, còn học, thôi học trên số nhập học của khóa; mức tăng tối đa nếu gỡ chuẩn ngoại ngữ. (PT 48)"""
    n = d["nhap_hoc"]
    tre = d.get("tot_nghiep_tre", 0)
    need(d["dung_han"] + tre + d["con_hoc"] + d["thoi_hoc"] == n, "Đúng hạn + trễ + còn học + thôi học phải bằng số nhập học của khóa; kiểm tra chuyển ngành, bảo lưu")
    out = {"dung_han": pct(d["dung_han"], n), "con_hoc": pct(d["con_hoc"], n), "thoi_hoc": pct(d["thoi_hoc"], n)}
    if "thieu_ngoai_ngu" in d:
        need(d["thieu_ngoai_ngu"] <= d["con_hoc"], "Nhóm thiếu ngoại ngữ phải nằm trong nhóm còn học")
        out["dung_han_toi_da_neu_go_ngoai_ngu"] = pct(d["dung_han"] + d["thieu_ngoai_ngu"], n)
    return out


@cmd({"nganh": {"Kinh tế": {"tot_nghiep": 500, "tra_loi": 240, "co_viec": 221}, "Kỹ thuật": {"tot_nghiep": 300, "tra_loi": 243, "co_viec": 228}}})
def viec_lam(d):
    """Tỷ lệ có việc trong nhóm trả lời, tỷ lệ trả lời, tỷ lệ xác nhận được trên toàn bộ người tốt nghiệp. (PT 50)"""
    out = {}
    for k, x in d["nganh"].items():
        need(0 <= x["co_viec"] <= x["tra_loi"] <= x["tot_nghiep"] and x["tra_loi"] > 0, f"{k}: cần có việc ≤ trả lời ≤ tốt nghiệp")
        out[k] = {"trong_nhom_tra_loi": pct(x["co_viec"], x["tra_loi"], 0), "ty_le_tra_loi": pct(x["tra_loi"], x["tot_nghiep"], 0), "xac_nhan_duoc": pct(x["co_viec"], x["tot_nghiep"], 0)}
    return out


@cmd({"hoc_vien": [{"vao": 4.0, "ra": 5.1, "gio": 150}, {"vao": 4.5, "ra": 5.5, "gio": 140}, {"vao": 6.0, "ra": 6.5, "gio": 145}, {"vao": 6.5, "ra": 6.5, "gio": 160}], "moc_trinh_do": 5.5})
def muc_tang_diem(d):
    """Mức tăng trung vị và mức tăng mỗi 100 giờ, tách theo trình độ đầu vào. (PT 21, 56)"""
    g = {"dau_vao_thap": [], "dau_vao_cao": []}
    for x in d["hoc_vien"]:
        need(x["gio"] > 0, "Số giờ có mặt phải lớn hơn 0")
        g["dau_vao_cao" if x["vao"] >= d["moc_trinh_do"] else "dau_vao_thap"].append(x)
    f = lambda v: {"so_nguoi": len(v), "tang_trung_vi": r(median([x["ra"] - x["vao"] for x in v])), "tang_moi_100_gio": r(sum(x["ra"] - x["vao"] for x in v) / sum(x["gio"] for x in v) * 100),
                   "so_nguoi_khong_tang": sum(x["ra"] <= x["vao"] for x in v)}
    return {k: f(v) for k, v in g.items() if v} | {"ghi_chu": "Người bỏ dở không có điểm ra; phải nêu số này, nếu không mức tăng bị đẹp lên."}


@cmd({"nhom": {"Xong bài đầu": {"bat_dau": 4000, "N1": 2320, "N7": 1440, "N30": 880}, "Chưa xong": {"bat_dau": 6000, "N1": 1860, "N7": 840, "N30": 480}}})
def giu_chan_ngay(d):
    """Giữ chân ngày N theo nhóm bắt đầu; cột đặt tên N1, N7, N30... (PT 58)"""
    out = {}
    for k, x in d["nhom"].items():
        n = x["bat_dau"]
        need(n > 0 and all(0 <= v <= n for v in x.values()), f"{k}: số quay lại vượt số bắt đầu")
        out[k] = {m: pct(v, n) for m, v in x.items() if m != "bat_dau"}
    return out


@cmd({"nguyen_nhan": {"Học phí": 14, "Chuyển nơi ở": 11, "Không hợp tổ hợp môn": 9, "Kết quả học tập": 7, "Khác": 6}})
def pareto(d):
    """Xếp hạng nguyên nhân và tỷ trọng lũy kế. (PT 20, 22)"""
    items = sorted(d["nguyen_nhan"].items(), key=lambda x: -x[1])
    tot = sum(v for _, v in items)
    need(tot > 0 and items[-1][1] >= 0, "Giá trị không được âm và tổng phải lớn hơn 0")
    acc, out = 0, []
    for k, v in items:
        acc += v
        out.append({"nguyen_nhan": k, "gia_tri": v, "ty_trong": pct(v, tot), "luy_ke": pct(acc, tot)})
    return {"tong": tot, "xep_hang": out}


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
