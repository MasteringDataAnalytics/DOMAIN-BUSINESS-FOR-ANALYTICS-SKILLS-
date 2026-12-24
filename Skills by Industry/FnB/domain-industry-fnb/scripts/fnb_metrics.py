#!/usr/bin/env python3
"""Công cụ tính chỉ số phân tích dữ liệu chuỗi nhà hàng, cà phê (skill domain-industry-fnb).

Cách dùng:
  python3 scripts/fnb_metrics.py list                 # liệt kê lệnh kèm ví dụ đầu vào
  python3 scripts/fnb_metrics.py <lệnh> '<json>'      # chạy một lệnh, đầu vào JSON
  python3 scripts/fnb_metrics.py <lệnh> @file.json    # đầu vào từ file
  python3 scripts/fnb_metrics.py <lệnh>               # chạy với ví dụ có sẵn (số giả định)

Tiền dùng đơn vị nào cũng được, miễn cùng đơn vị trong một lệnh. Tỷ lệ nhập theo phần trăm (32 nghĩa là 32%).
Kết quả in ra JSON. Đầu vào vô lý thì báo lỗi kèm lý do: đó là tín hiệu về dữ liệu,
hãy tìm nguyên nhân thay vì sửa số cho chạy được.
"""
import json
import math
import sys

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


# ---------------- A. doanh thu cửa hàng ----------------
@cmd({"nguong_thang": 13, "cua_hang": [
    {"ma": "CH01", "tuoi_thang": 40, "truoc": 600, "nay": 618},
    {"ma": "CH02", "tuoi_thang": 26, "truoc": 500, "nay": 525},
    {"ma": "CH03", "tuoi_thang": 5, "truoc": 0, "nay": 160},
    {"ma": "CH04", "tuoi_thang": 50, "truoc": 20, "nay": 0}]})
def sssg(d):
    """Tăng trưởng cùng cửa hàng và đóng góp (điểm) của cửa hàng cũ, mới, đã đóng vào tăng trưởng tổng."""
    ng = d.get("nguong_thang", 13)
    need(ng >= 13, "Ngưỡng dưới 13 tháng thì cửa hàng chưa có đủ doanh thu cùng kỳ năm trước để so")
    cu, moi, dong, dang_do = [], [], [], []
    for c in d["cua_hang"]:
        need(c["truoc"] >= 0 and c["nay"] >= 0, f"Doanh thu âm ở {c['ma']}")
        if c["nay"] == 0:
            dong.append(c)
        elif c["tuoi_thang"] >= ng and c["truoc"] > 0:
            cu.append(c)
        elif c["truoc"] == 0:
            moi.append(c)
        else:
            dang_do.append(c)
    t0 = sum(c["truoc"] for c in d["cua_hang"])
    need(t0 > 0, "Tổng doanh thu kỳ trước phải lớn hơn 0")
    t1 = sum(c["nay"] for c in d["cua_hang"])
    s0, s1 = sum(c["truoc"] for c in cu), sum(c["nay"] for c in cu)
    g = lambda x: pct(sum(c["nay"] - c["truoc"] for c in x), t0)
    return {"tang_truong_tong": pct(t1 - t0, t0), "sssg": pct(s1 - s0, s0), "so_cua_hang_cu": len(cu),
            "dong_gop_diem": {"cua_hang_cu": g(cu), "cua_hang_moi": g(moi), "chua_du_thang": g(dang_do), "da_dong": g(dong)},
            "cua_hang_cu_dang_giam": [c["ma"] for c in cu if c["nay"] < c["truoc"]],
            "ghi_chu": "Cộng doanh thu rồi mới chia, không lấy trung bình các tỷ lệ. Loại ngày sửa chữa ở cả hai kỳ trước khi nhập số."}


@cmd({"truoc": {"luot_khach": 10000, "doanh_thu": 800}, "nay": {"luot_khach": 9850, "doanh_thu": 832.128}, "tang_gia_phan_tram": 4.1})
def luot_khach_hoa_don(d):
    """Tách tăng doanh thu thành lượt khách, giá bán và cơ cấu món (nhân dồn, không cộng)."""
    a, b = d["truoc"], d["nay"]
    need(a["luot_khach"] > 0 and b["luot_khach"] > 0 and a["doanh_thu"] > 0, "Lượt khách và doanh thu phải lớn hơn 0")
    k = b["luot_khach"] / a["luot_khach"] - 1
    h0, h1 = a["doanh_thu"] / a["luot_khach"], b["doanh_thu"] / b["luot_khach"]
    h = h1 / h0 - 1
    out = {"tang_doanh_thu": r((b["doanh_thu"] / a["doanh_thu"] - 1) * 100), "tang_luot_khach": r(k * 100), "tang_hoa_don_binh_quan": r(h * 100)}
    if d.get("tang_gia_phan_tram") is not None:
        p = d["tang_gia_phan_tram"] / 100
        out["trong_do_gia_ban"] = r(p * 100)
        out["trong_do_co_cau_mon"] = r(((1 + h) / (1 + p) - 1) * 100)
        out["tang_luong_ban_thuc"] = r(((1 + k) * (1 + h) / (1 + p) - 1) * 100)
    return out


@cmd({"cua_hang": [{"ma": "Kiosk", "doanh_thu_ngay": 8, "dien_tich": 25}, {"ma": "Khu dân cư", "doanh_thu_ngay": 16, "dien_tich": 150}], "muc_san": 5})
def doanh_thu_m2(d):
    """Doanh thu trên m² mỗi tháng (30 ngày), xếp hạng và so với mức sàn."""
    out = []
    for c in d["cua_hang"]:
        need(c["dien_tich"] > 0, f"Diện tích của {c['ma']} phải lớn hơn 0")
        v = c["doanh_thu_ngay"] * 30 / c["dien_tich"]
        out.append({"ma": c["ma"], "doanh_thu_m2_thang": r(v), "duoi_san": v < d["muc_san"] if "muc_san" in d else None})
    return {"xep_hang": sorted(out, key=lambda x: -x["doanh_thu_m2_thang"]), "ghi_chu": "Chỉ so cửa hàng cùng mô hình khi đánh giá quản lý."}


# ---------------- B. thực đơn và giá ----------------
@cmd({"mon": [{"ten": "Cà phê sữa đá", "so_luong": 2100, "gia": 39000, "gia_von": 12000},
              {"ten": "Trà đào", "so_luong": 1300, "gia": 55000, "gia_von": 19000},
              {"ten": "Cà phê ủ lạnh", "so_luong": 250, "gia": 60000, "gia_von": 18000},
              {"ten": "Nước ép", "so_luong": 350, "gia": 45000, "gia_von": 25000}]})
def ma_tran_thuc_don(d):
    """Xếp món cùng nhóm vào bốn ô: ngưỡng bán chạy 70% mức chia đều, ngưỡng lãi là góp bình quân có trọng số."""
    m = d["mon"]
    need(len(m) >= 3, "Cần ít nhất 3 món cùng nhóm")
    q = sum(x["so_luong"] for x in m)
    need(q > 0, "Tổng số món bán phải lớn hơn 0")
    for x in m:
        x["gop"] = x["gia"] - x["gia_von"] - x.get("bao_bi", 0)
        need(x["gia"] > 0, f"Giá của {x['ten']} phải lớn hơn 0")
    n_ban = 0.7 * q / len(m)
    n_lai = sum(x["gop"] * x["so_luong"] for x in m) / q
    viec = {(1, 1): "giữ và bảo vệ", (0, 1): "tăng giá nhẹ hoặc giảm giá vốn", (1, 0): "đẩy bán", (0, 0): "cân nhắc bỏ, kiểm tra hóa đơn trước"}
    out = [{"ten": x["ten"], "gop_moi_mon": x["gop"], "tong_gop": x["gop"] * x["so_luong"],
            "o": ("lãi cao" if x["gop"] >= n_lai else "lãi thấp") + ", " + ("bán chạy" if x["so_luong"] >= n_ban else "bán ít"),
            "huong_xu_ly": viec[(int(x["gop"] >= n_lai), int(x["so_luong"] >= n_ban))]} for x in m]
    return {"nguong_ban_chay": r(n_ban), "nguong_lai": r(n_lai, 0), "mon": sorted(out, key=lambda x: -x["tong_gop"])}


@cmd({"gia_cu": 39000, "gia_moi": 42000, "gop_cu": 27000, "luong_cu": 2100, "luong_moi": 2016})
def tang_gia(d):
    """Độ nhạy với giá, thay đổi lợi nhuận góp và mức giảm lượng tối đa chấp nhận được. Giá trước thuế."""
    need(d["gia_cu"] > 0 and d["gia_moi"] > 0 and d["gia_cu"] != d["gia_moi"], "Giá cũ và giá mới phải dương và khác nhau")
    need(0 < d["gop_cu"] < d["gia_cu"], "Lợi nhuận góp cũ phải nằm giữa 0 và giá bán")
    g1 = d["gop_cu"] + d["gia_moi"] - d["gia_cu"]
    need(g1 > 0, "Góp mới không dương: giá mới thấp hơn giá vốn")
    out = {"tang_gia": r((d["gia_moi"] / d["gia_cu"] - 1) * 100), "gop_moi": g1, "giam_luong_toi_da_chap_nhan": r((1 - d["gop_cu"] / g1) * 100)}
    if d.get("luong_cu") and d.get("luong_moi") is not None:
        q = d["luong_moi"] / d["luong_cu"] - 1
        out.update({"thay_doi_luong": r(q * 100), "do_nhay": r(q / (d["gia_moi"] / d["gia_cu"] - 1)), "thay_doi_loi_nhuan_gop": r(((1 + q) * g1 / d["gop_cu"] - 1) * 100)})
    out["ghi_chu"] = "Lượng mới phải so với nhóm cửa hàng không đổi giá, theo dõi ít nhất tám tuần."
    return out


@cmd({"gop_don_tang_them": 120, "gop_goi_them": 28, "giam_gia_khach_san_co": 74, "gop_mat_do_doi_mon": 22, "chi_phi_chuong_trinh": 25})
def khuyen_mai(d):
    """Lợi nhuận thực của khuyến mại sau khi trừ giảm giá cho khách vốn đã mua."""
    vao = d["gop_don_tang_them"] + d.get("gop_goi_them", 0)
    ra = d.get("giam_gia_khach_san_co", 0) + d.get("gop_mat_do_doi_mon", 0) + d.get("chi_phi_chuong_trinh", 0)
    return {"loi_nhuan_tao_them": r(vao), "chi_phi_va_phan_mat": r(ra), "loi_nhuan_thuc": r(vao - ra),
            "ty_le_mat_cho_khach_san_co": pct(d.get("giam_gia_khach_san_co", 0), vao),
            "ghi_chu": "Đơn tăng thêm phải trừ đơn dự kiến lấy từ cửa hàng không chạy chương trình; đo thêm 2 đến 4 tuần sau."}


# ---------------- C. giá vốn và nguyên liệu ----------------
@cmd({"doanh_thu": 600, "ton_dau": 60, "nhap": 200, "ton_cuoi": 56.6, "gia_von_ly_thuyet": 178.8, "huy_co_ghi_nhan": 9})
def gia_von(d):
    """Giá vốn thực tế so với lý thuyết, phần chênh tính bằng điểm phần trăm doanh thu và bằng tiền."""
    need(d["doanh_thu"] > 0, "Doanh thu phải lớn hơn 0")
    tt = d["ton_dau"] + d["nhap"] - d["ton_cuoi"]
    need(tt > 0, "Giá vốn thực tế không dương: kiểm tra số kiểm kê và phiếu nhập")
    ch = tt - d["gia_von_ly_thuyet"]
    out = {"gia_von_thuc_te": r(tt), "ty_le_thuc_te": pct(tt, d["doanh_thu"]), "ty_le_ly_thuyet": pct(d["gia_von_ly_thuyet"], d["doanh_thu"]),
           "chenh_diem": pct(ch, d["doanh_thu"]), "chenh_tien": r(ch)}
    if "huy_co_ghi_nhan" in d:
        out["giai_thich_boi_hang_huy"] = r(d["huy_co_ghi_nhan"])
        out["chua_giai_thich"] = r(ch - d["huy_co_ghi_nhan"])
    if ch < 0:
        out["canh_bao"] = "Chênh âm: có thể bớt định lượng của khách, kiểm kê sai hoặc công thức cũ."
    return out


@cmd({"nguyen_nhan": {"Chuẩn bị dư": 46, "Hết hạn dùng": 31, "Làm sai món": 18, "Bảo quản sai": 8, "Khách trả": 6, "Khác": 5}})
def pareto(d):
    """Xếp hạng nguyên nhân (hủy hàng, phàn nàn, lỗi kiểm tra) và tỷ trọng lũy kế."""
    items = sorted(d["nguyen_nhan"].items(), key=lambda x: -x[1])
    tot = sum(v for _, v in items)
    need(tot > 0, "Tổng phải lớn hơn 0")
    acc, out = 0, []
    for k, v in items:
        acc += v
        out.append({"nguyen_nhan": k, "gia_tri": v, "ty_trong": pct(v, tot), "luy_ke": pct(acc, tot)})
    return {"tong": tot, "xep_hang": out}


@cmd({"nguyen_lieu": [{"ten": "Cà phê hạt", "ty_trong": 30, "thay_doi_gia": -20}, {"ten": "Sữa", "ty_trong": 35, "thay_doi_gia": 7}]})
def gia_nguyen_lieu(d):
    """Tác động của thay đổi giá mua lên giá vốn một món, theo tỷ trọng từng nguyên liệu trong giá vốn món."""
    need(sum(x["ty_trong"] for x in d["nguyen_lieu"]) <= 100.01, "Tổng tỷ trọng vượt 100%")
    p = {x["ten"]: r(x["ty_trong"] * x["thay_doi_gia"] / 100) for x in d["nguyen_lieu"]}
    return {"tac_dong_tung_loai": p, "thay_doi_gia_von_mon": r(sum(p.values()))}


# ---------------- D. vận hành và nhân sự ----------------
@cmd({"phut_moi_mon": 2.4, "vi_tri_co_dinh": 1, "gio": {"7": {"so_mon": 60, "xep": 3}, "8": {"so_mon": 105, "xep": 4}, "14": {"so_mon": 30, "xep": 5}}})
def xep_ca(d):
    """Số người cần mỗi giờ, giờ dư và giờ thiếu (không bù trừ cho nhau)."""
    out, du, thieu, xep = {}, 0, 0, 0
    for h, x in d["gio"].items():
        can = math.ceil(round(x["so_mon"] * d["phut_moi_mon"] / 60, 6)) + d.get("vi_tri_co_dinh", 0)
        lech = x["xep"] - can
        du += max(lech, 0)
        thieu += max(-lech, 0)
        xep += x["xep"]
        out[h] = {"can": can, "xep": x["xep"], "lech": lech}
    return {"theo_gio": out, "tong_gio_cong_xep": xep, "gio_du": du, "gio_thieu": thieu, "gio_lech": du + thieu}


@cmd({"doanh_thu": 47.2, "so_ghe": 100, "so_gio": 4, "luot_ban": 96, "so_ban": 25, "so_khach": 280})
def ghe(d):
    """RevPASH (doanh thu trên mỗi ghế mỗi giờ), vòng quay bàn, chi tiêu mỗi khách."""
    need(d["so_ghe"] > 0 and d["so_gio"] > 0, "Số ghế và số giờ phải lớn hơn 0")
    out = {"revpash": r(d["doanh_thu"] / (d["so_ghe"] * d["so_gio"]), 4)}
    if d.get("luot_ban") and d.get("so_ban"):
        out["vong_quay_ban"] = r(d["luot_ban"] / d["so_ban"])
    if d.get("so_khach"):
        out["chi_tieu_moi_khach"] = r(d["doanh_thu"] / d["so_khach"], 4)
        out["khach_moi_ghe"] = r(d["so_khach"] / d["so_ghe"])
    return out


@cmd({"phut": [2.1, 2.8, 3.0, 3.4, 4.0, 4.2, 4.4, 5.1, 6.3, 9.6, 11.0], "nguong_qua_nhanh": 0.3})
def thoi_gian_phuc_vu(d):
    """Trung vị và mức 90% của thời gian phục vụ; đếm đơn nhanh bất thường (bấm xong hàng loạt)."""
    ng = d.get("nguong_qua_nhanh", 0.3)
    need(all(x >= 0 for x in d["phut"]), "Có thời gian âm: lệch đồng hồ giữa máy bán hàng và màn hình bếp")
    v = sorted(x for x in d["phut"] if x >= ng)
    need(len(v) >= 5, "Cần ít nhất 5 đơn hợp lệ")
    n = len(v)
    tv = v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2
    return {"so_don_hop_le": n, "so_don_loai": len(d["phut"]) - n, "trung_vi": r(tv), "muc_90": r(v[math.ceil(0.9 * n) - 1]), "binh_quan": r(sum(v) / n)}


# ---------------- E. lợi nhuận cửa hàng ----------------
@cmd({"doanh_thu": 600, "nguyen_lieu": 192, "nhan_cong": 114, "tien_thue": 108, "phi_kenh": 36, "dien_nuoc": 30, "marketing": 18, "khac": 18})
def lai_lo_cua_hang(d):
    """Lãi lỗ cấp cửa hàng, biên và chi phí gốc (nguyên liệu cộng nhân công) trên doanh thu thuần."""
    dt = d["doanh_thu"]
    need(dt > 0, "Doanh thu phải lớn hơn 0")
    ks = ["nguyen_lieu", "nhan_cong", "tien_thue", "phi_kenh", "dien_nuoc", "marketing", "khac"]
    thieu = [k for k in ks[:3] if k not in d]
    need(not thieu, "Thiếu khoản: " + ", ".join(thieu))
    ln = dt - sum(d.get(k, 0) for k in ks)
    return {"loi_nhuan_cua_hang": r(ln), "bien_phan_tram": pct(ln, dt), "ty_trong": {k: pct(d.get(k, 0), dt) for k in ks},
            "chi_phi_goc_phan_tram": pct(d["nguyen_lieu"] + d["nhan_cong"], dt),
            "ghi_chu": "Chưa gồm chi phí văn phòng, khấu hao, lãi vay và chi phí trước khai trương."}


@cmd({"chi_phi_co_dinh": 288, "bien_doi_phan_tram": 38, "doanh_thu_hien_tai": 600, "hoa_don_binh_quan": 0.08})
def hoa_von(d):
    """Doanh thu hòa vốn tháng và số hóa đơn hòa vốn mỗi ngày. Hóa đơn bình quân cùng đơn vị với doanh thu."""
    m = 1 - d["bien_doi_phan_tram"] / 100
    need(0 < m <= 1, "Chi phí biến đổi phải từ 0% đến dưới 100%")
    hv = d["chi_phi_co_dinh"] / m
    out = {"doanh_thu_hoa_von_thang": r(hv), "doanh_thu_hoa_von_ngay": r(hv / 30)}
    if d.get("hoa_don_binh_quan"):
        out["hoa_don_hoa_von_moi_ngay"] = r(hv / 30 / d["hoa_don_binh_quan"], 0)
    if d.get("doanh_thu_hien_tai"):
        dt = d["doanh_thu_hien_tai"]
        out["loi_nhuan_hien_tai"] = r(dt * m - d["chi_phi_co_dinh"])
        out["du_dia_giam_doanh_thu_phan_tram"] = pct(dt - hv, dt)
    return out


@cmd({"doanh_thu": 600, "loi_nhuan": 84, "luong_theo_gio": 78, "tang_luong": 7.3, "thue_suat_cu": 8, "thue_suat_moi": 10,
      "tien_thue": 108, "tang_tien_thue": 5, "tang_gia_ban": 3, "mat_khach": 0, "bien_doi_phan_tram": 38})
def kich_ban_chi_phi(d):
    """Lợi nhuận sau khi lương, thuế giá trị gia tăng, tiền thuê thay đổi, rồi bù bằng tăng giá niêm yết."""
    dt = d["doanh_thu"]
    luong = d.get("luong_theo_gio", 0) * d.get("tang_luong", 0) / 100
    dt_moi = dt * (1 + d.get("thue_suat_cu", 8) / 100) / (1 + d.get("thue_suat_moi", 8) / 100)
    thue_nha = d.get("tien_thue", 0) * d.get("tang_tien_thue", 0) / 100
    ln1 = d["loi_nhuan"] - luong - (dt - dt_moi) - thue_nha
    bu = dt_moi * d.get("tang_gia_ban", 0) / 100
    dt_g = dt_moi + bu
    bd = dt * d["bien_doi_phan_tram"] / 100
    gop_moi_diem = (dt_g - bd) / 100
    ln2 = ln1 + bu - gop_moi_diem * d.get("mat_khach", 0)
    return {"mat_do_luong": r(luong), "mat_do_thue_gtgt_giu_gia": r(dt - dt_moi), "mat_do_tien_thue": r(thue_nha),
            "loi_nhuan_truoc_khi_tang_gia": r(ln1), "bu_tu_tang_gia": r(bu), "loi_nhuan_sau_cung": r(ln2),
            "mat_khach_lam_het_phan_bu_phan_tram": r(bu / gop_moi_diem) if bu else None,
            "ghi_chu": "Chưa tính phần phí kênh đổi theo doanh thu. Thuế suất nhập theo văn bản đang hiệu lực, hãy tra lại."}


@cmd({"doanh_thu_ngay": 14, "tien_thue_thang": 130.2, "muc_tieu": 20})
def tien_thue(d):
    """Tiền thuê (gồm phí dịch vụ) trên doanh thu, doanh thu cần có mỗi ngày để về mục tiêu."""
    dt = d["doanh_thu_ngay"] * 30
    need(dt > 0 and d["muc_tieu"] > 0, "Doanh thu và mục tiêu phải lớn hơn 0")
    can = d["tien_thue_thang"] / (d["muc_tieu"] / 100) / 30
    return {"ty_le_thue": pct(d["tien_thue_thang"], dt), "doanh_thu_ngay_can_co": r(can), "phai_tang_phan_tram": r((can / d["doanh_thu_ngay"] - 1) * 100),
            "tien_thue_chap_nhan_o_doanh_thu_hien_tai": r(dt * d["muc_tieu"] / 100)}


# ---------------- F. kênh bán ----------------
@cmd({"kenh": {"Tại chỗ": {"gia_niem_yet": 80000, "nguyen_lieu_bao_bi": 24000, "hoa_hong": 0, "giam_gia": 2000, "phi_thanh_toan": 1000},
               "Mang đi": {"gia_niem_yet": 70000, "nguyen_lieu_bao_bi": 24000, "hoa_hong": 0, "giam_gia": 2000, "phi_thanh_toan": 1000},
               "Giao hàng": {"gia_niem_yet": 100000, "nguyen_lieu_bao_bi": 36000, "hoa_hong": 25000, "giam_gia": 14000, "phi_thanh_toan": 0}}})
def kenh(d):
    """Lợi nhuận góp mỗi đơn theo kênh. Giảm giá chỉ tính phần cửa hàng chịu."""
    out = {}
    for k, x in d["kenh"].items():
        need(x["gia_niem_yet"] > 0, f"Giá niêm yết của {k} phải lớn hơn 0")
        g = x["gia_niem_yet"] - sum(x.get(i, 0) for i in ("nguyen_lieu_bao_bi", "hoa_hong", "giam_gia", "phi_thanh_toan"))
        out[k] = {"gop_moi_don": g, "ty_le_gop": pct(g, x["gia_niem_yet"]), "gop_neu_bo_giam_gia": g + x.get("giam_gia", 0)}
    return out


@cmd({"doanh_thu_giao_hang": 120, "ty_le_gop_giao_hang": 25, "ty_le_thay_the": 30, "ty_le_gop_kenh_bi_thay": 66.25, "chi_phi_tang_them": 3})
def thay_the_kenh(d):
    """Lãi tăng thật của kênh giao hàng sau khi trừ phần khách chuyển từ kênh khác, và tỷ lệ thay thế hòa vốn."""
    q, t = d["doanh_thu_giao_hang"], d["ty_le_thay_the"] / 100
    need(0 <= t <= 1, "Tỷ lệ thay thế phải từ 0 đến 100%")
    gop = q * d["ty_le_gop_giao_hang"] / 100
    mat = q * t * d["ty_le_gop_kenh_bi_thay"] / 100
    c = d.get("chi_phi_tang_them", 0)
    return {"gop_tu_giao_hang": r(gop), "gop_mat_o_kenh_khac": r(mat), "lai_tang_that": r(gop - mat - c),
            "ty_le_thay_the_hoa_von": pct(gop - c, q * d["ty_le_gop_kenh_bi_thay"] / 100)}


# ---------------- G. khách hàng ----------------
@cmd({"nguon": {"Ứng dụng hội viên": {"gop_moi_don": 50000, "don_moi_nam": 14, "so_nam": 1.8, "cac": 60000},
                "Voucher người mới": {"gop_moi_don": 45000, "don_moi_nam": 4, "so_nam": 0.8, "cac": 90000}}})
def vong_doi(d):
    """Giá trị vòng đời khách theo lợi nhuận góp, so với chi phí có một khách, theo từng nguồn."""
    out = {}
    for k, x in d["nguon"].items():
        nam = x["gop_moi_don"] * x["don_moi_nam"]
        need(nam > 0, f"{k}: lợi nhuận góp mỗi năm phải dương")
        clv = nam * x["so_nam"]
        out[k] = {"clv": r(clv, 0), "con_lai_sau_cac": r(clv - x["cac"], 0), "clv_tren_cac": r(clv / x["cac"]) if x["cac"] else None,
                  "so_don_de_bu_cac": math.ceil(x["cac"] / x["gop_moi_don"]), "thu_hoi_thang": r(x["cac"] / (nam / 12), 1)}
    return out


@cmd({"dot": {"T1": {"tuoi_thang": 6, "so_vao": 1000, "con_mua": [480, 350, 290, 265, 250, 240]}, "T5": {"tuoi_thang": 2, "so_vao": 800, "con_mua": [420, 330]}}})
def giu_chan(d):
    """Tỷ lệ quay lại theo đợt gia nhập, chỉ so các đợt ở cùng tuổi."""
    out, tuoi = {}, min(len(x["con_mua"]) for x in d["dot"].values())
    for k, x in d["dot"].items():
        need(x["so_vao"] > 0 and max(x["con_mua"]) <= x["so_vao"], f"{k}: số còn mua lớn hơn số gia nhập")
        need(len(x["con_mua"]) <= x["tuoi_thang"], f"{k}: có số liệu cho tháng chưa tới")
        out[k] = [pct(v, x["so_vao"]) for v in x["con_mua"]]
    return {"ty_le_quay_lai": out, "so_sanh_o_thang": tuoi, "cung_tuoi": {k: v[tuoi - 1] for k, v in out.items()}}


# ---------------- H. mạng lưới ----------------
@cmd({"dia_diem": {"Địa điểm 1": {"luot_nguoi_qua": 9600, "ty_le_ghe": 3.0, "hoa_don_binh_quan": 0.08, "tien_thue_thang": 186},
                   "Địa điểm 2": {"luot_nguoi_qua": 7500, "ty_le_ghe": 3.5, "hoa_don_binh_quan": 0.08, "tien_thue_thang": 107}}, "tran_tien_thue": 18})
def mat_bang(d):
    """Doanh thu dự báo và tiền thuê trên doanh thu của từng địa điểm; vượt trần thì loại dù điểm khác tốt."""
    out, tran = {}, d["tran_tien_thue"]
    for k, x in d["dia_diem"].items():
        dt = x["luot_nguoi_qua"] * x["ty_le_ghe"] / 100 * x["hoa_don_binh_quan"]
        need(dt > 0, f"{k}: doanh thu dự báo phải lớn hơn 0")
        t = x["tien_thue_thang"] / (dt * 30) * 100
        out[k] = {"doanh_thu_ngay": r(dt), "tien_thue_tren_doanh_thu": r(t), "dat_tran": t <= tran, "can_giam_tien_thue_phan_tram": r(max(0, (1 - tran / t) * 100))}
    return out


@cmd({"von_dau_tu": 2400, "loi_nhuan_thang": [-40, -10, 20, 40, 60, 70, 84], "thang_con_lai_hop_dong": 60})
def hoan_von(d):
    """Tháng hoàn vốn theo lợi nhuận cộng dồn; giá trị cuối của chuỗi được giữ cho các tháng sau."""
    lo, von = d["loi_nhuan_thang"], d["von_dau_tu"]
    need(von > 0 and lo, "Cần vốn đầu tư và lợi nhuận tháng")
    acc, t = 0, None
    for i in range(1, 361):
        acc += lo[min(i, len(lo)) - 1]
        if acc >= von:
            t = i
            break
    h = d.get("thang_con_lai_hop_dong")
    return {"hoan_von_thang": t, "trong_han_thue": (t is not None and t <= h) if h else None, "loi_nhuan_on_dinh": lo[-1],
            "ghi_chu": None if t else "Không hoàn vốn trong 30 năm ở mức lợi nhuận này"}


@cmd({"doanh_thu_cua_hang_moi": 480, "loi_nhuan_cua_hang_moi": 9.6, "bien_doi_phan_tram": 38,
      "cua_hang_cu": {"Cách 400 m": {"du_kien": 600, "thuc_te": 528}, "Cách 900 m": {"du_kien": 560, "thuc_te": 520}}})
def an_mon(d):
    """Tỷ lệ ăn mòn và lợi nhuận tăng thật của cả khu vực. Dự kiến lấy theo nhóm đối chứng."""
    mat = {k: r(x["du_kien"] - x["thuc_te"]) for k, x in d["cua_hang_cu"].items()}
    tong, moi = sum(mat.values()), d["doanh_thu_cua_hang_moi"]
    need(moi > 0, "Doanh thu cửa hàng mới phải lớn hơn 0")
    ln_mat = tong * (1 - d["bien_doi_phan_tram"] / 100)
    return {"doanh_thu_bi_lay": mat, "ty_le_an_mon": pct(tong, moi), "doanh_thu_tang_that": r(moi - tong),
            "loi_nhuan_cua_hang_cu_mat": r(ln_mat), "loi_nhuan_ca_khu_vuc_thay_doi": r(d["loi_nhuan_cua_hang_moi"] - ln_mat)}


@cmd({"tu_van_hanh": {"loi_nhuan_thang": 84, "von": 2400}, "nhuong_quyen": {"loi_nhuan_thang": 36, "von": 150}})
def nhuong_quyen(d):
    """So lợi nhuận về công ty và lợi nhuận trên vốn mỗi năm của hai mô hình."""
    out = {k: {"loi_nhuan_nam": x["loi_nhuan_thang"] * 12, "loi_nhuan_tren_von": pct(x["loi_nhuan_thang"] * 12, x["von"])} for k, x in d.items()}
    out["ghi_chu"] = "Tỷ lệ cao trên vốn nhỏ chưa phải lợi nhuận lớn; nhân với số cửa hàng thực sự mở được."
    return out


@cmd({"lo_moi_thang": 20, "so_thang_con_lai": 14, "phat_hop_dong": 100, "mat_coc": 60, "tro_cap": 30, "thao_do": 25, "thiet_bi_dung_lai": 40, "loi_nhuan_khach_chuyen_sang": 45})
def dong_cua_hang(d):
    """So lợi ích đóng cửa hàng với chi phí đóng. Lỗ tính tại cửa hàng, không gồm chi phí văn phòng phân bổ."""
    loi = d["lo_moi_thang"] * d["so_thang_con_lai"] + d.get("loi_nhuan_khach_chuyen_sang", 0)
    phi = d.get("phat_hop_dong", 0) + d.get("mat_coc", 0) + d.get("tro_cap", 0) + d.get("thao_do", 0) - d.get("thiet_bi_dung_lai", 0)
    return {"loi_ich_dong": r(loi), "chi_phi_dong": r(phi), "chenh_lech": r(loi - phi), "nghieng_ve": "đóng" if loi > phi else "giữ tới hết hạn thuê",
            "ghi_chu": "Kết quả chỉ xét tiền. Kiểm tra cửa hàng đã đủ 12 tháng số liệu và đã thử cách sửa nào."}


# ---------------- dùng chung ----------------
@cmd({"truoc": 120, "sau": 132, "doi_chung_truoc": 118, "doi_chung_sau": 122})
def doi_chung(d):
    """Hiệu quả riêng của một thay đổi so với nhóm cửa hàng đối chứng (theo phần trăm)."""
    need(d["truoc"] > 0 and d["doi_chung_truoc"] > 0, "Số trước thay đổi phải lớn hơn 0")
    a, b = d["sau"] / d["truoc"] - 1, d["doi_chung_sau"] / d["doi_chung_truoc"] - 1
    du_kien = d["truoc"] * (1 + b)
    return {"thay_doi_nhom_thu": r(a * 100), "thay_doi_doi_chung": r(b * 100), "muc_du_kien_neu_khong_lam": r(du_kien),
            "tang_them_that": r(d["sau"] - du_kien), "tang_them_phan_tram": pct(d["sau"] - du_kien, du_kien)}


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("list", "-h", "--help"):
        for k, (f, ex) in CMDS.items():
            print(f"{k}: {f.__doc__}\n  ví dụ: {json.dumps(ex, ensure_ascii=False)}")
        return
    name = sys.argv[1]
    need(name in CMDS, f"Không có lệnh {name}. Chạy 'list' để xem các lệnh.")
    f, ex = CMDS[name]
    vi_du = len(sys.argv) < 3
    if vi_du:
        data = json.loads(json.dumps(ex))
    else:
        raw = sys.argv[2]
        try:
            data = json.loads(open(raw[1:], encoding="utf-8").read() if raw.startswith("@") else raw)
        except json.JSONDecodeError as e:
            raise InputError(f"JSON sai cú pháp: {e}")
        except OSError as e:
            raise InputError(f"Không đọc được file: {e}")
    try:
        out = f(data)
    except KeyError as e:
        raise InputError(f"Thiếu trường {e}. Ví dụ đầu vào: {json.dumps(ex, ensure_ascii=False)}")
    if vi_du:
        out = {"dau_vao": "ví dụ có sẵn, số giả định", "ket_qua": out}
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except InputError as e:
        print(json.dumps({"loi": str(e)}, ensure_ascii=False))
        sys.exit(2)
