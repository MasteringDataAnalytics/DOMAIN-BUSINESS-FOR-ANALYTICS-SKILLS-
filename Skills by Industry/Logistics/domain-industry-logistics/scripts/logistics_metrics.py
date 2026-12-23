#!/usr/bin/env python3
"""Công cụ tính chỉ số phân tích dữ liệu ngành Logistics, vận tải, cảng biển (skill domain-industry-logistics).

Cách dùng:
  python3 scripts/logistics_metrics.py list                 # liệt kê lệnh kèm ví dụ đầu vào
  python3 scripts/logistics_metrics.py <lệnh> '<json>'      # chạy một lệnh, đầu vào JSON
  python3 scripts/logistics_metrics.py <lệnh> @file.json    # đầu vào từ file

Kết quả in ra JSON. Đầu vào vô lý thì báo lỗi kèm lý do: đó là tín hiệu về dữ liệu,
hãy tìm nguyên nhân thay vì sửa số cho chạy được. Số trong ví dụ là số giả định.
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


def pct(a, b):
    return None if not b else round(a / b * 100, 2)


def r(x, d=2):
    return None if x is None else round(x, d)


def quantile(v, q):
    v = sorted(v)
    k = (len(v) - 1) * q
    lo, hi = math.floor(k), math.ceil(k)
    return v[lo] + (v[hi] - v[lo]) * (k - lo)


# ---------------- lệnh dùng chung ----------------
@cmd({"ky_truoc": {"Khách A": [100, 50], "Khách B": [200, 30]}, "ky_nay": {"Khách A": [110, 48], "Khách B": [180, 33]}})
def gia_luong_co_cau(d):
    """Tách thay đổi doanh thu thành phần do giá, do tổng lượng, do cơ cấu. Mỗi nhóm: [lượng, giá]. (PT 21, 45)"""
    p0, p1 = d["ky_truoc"], d["ky_nay"]
    keys = sorted(set(p0) | set(p1))
    need(all(x[0] >= 0 for x in list(p0.values()) + list(p1.values())), "Lượng không được âm")
    q0t = sum(x[0] for x in p0.values())
    q1t = sum(x[0] for x in p1.values())
    need(q0t > 0, "Tổng lượng kỳ trước phải lớn hơn 0")
    rev0 = sum(q * p for q, p in p0.values())
    rev1 = sum(q * p for q, p in p1.values())
    gia = sum(p1[k][0] * (p1[k][1] - p0[k][1]) for k in keys if k in p0 and k in p1)
    luong = (q1t - q0t) * (rev0 / q0t)
    return {"doanh_thu_truoc": r(rev0), "doanh_thu_nay": r(rev1), "chenh_lech": r(rev1 - rev0),
            "do_gia": r(gia), "do_tong_luong": r(luong), "do_co_cau": r(rev1 - rev0 - gia - luong),
            "ghi_chu": "Khách hoặc tuyến mới không có giá kỳ trước được tính vào cơ cấu."}


@cmd({"nguyen_nhan": {"Chờ tại cổng nhà máy": 34, "Kẹt xe": 27, "Nhà cung cấp xếp trễ": 19, "Thiếu chứng từ": 9, "Xe hỏng": 5, "Khác": 6}})
def pareto(d):
    """Xếp hạng nguyên nhân và tỷ trọng lũy kế; đánh dấu nhóm tạo ra 80%. (PT 28, 38)"""
    items = sorted(d["nguyen_nhan"].items(), key=lambda x: -x[1])
    tot = sum(v for _, v in items)
    need(tot > 0 and items[-1][1] >= 0, "Giá trị không được âm và tổng phải lớn hơn 0")
    acc, out = 0, []
    for k, v in items:
        acc += v
        out.append({"nguyen_nhan": k, "gia_tri": v, "ty_trong": pct(v, tot), "luy_ke": pct(acc, tot), "nhom_80": (acc - v) / tot < 0.8})
    return {"tong": r(tot), "xep_hang": out}


@cmd({"truoc": 21.5, "sau": 19.8, "nhom_doi_chung_truoc": 21.2, "nhom_doi_chung_sau": 20.6})
def doi_chung(d):
    """Hiệu quả của một thay đổi so với nhóm đối chứng (chênh lệch của chênh lệch). (PT 20, 40)"""
    a = d["sau"] - d["truoc"]
    b = d["nhom_doi_chung_sau"] - d["nhom_doi_chung_truoc"]
    return {"thay_doi_nhom_ap_dung": r(a), "thay_doi_doi_chung": r(b), "hieu_qua_rieng": r(a - b),
            "hieu_qua_phan_tram": pct(a - b, d["truoc"]),
            "ghi_chu": "Không có nhóm đối chứng thì phần do giá dầu, mùa vụ bị gán nhầm cho thay đổi."}


@cmd({"von": 3.2, "loi_ich_rong": [0.1, 0.3, 0.5, 0.7, 0.8, 0.9, 0.9, 0.9]})
def hoan_von(d):
    """Dòng tiền lũy kế, kỳ hoàn vốn và ROI của khoản đầu tư công nghệ, thiết bị; có lai_suat_ky thì thêm NPV. (PT 20)"""
    v, cf = d["von"], d["loi_ich_rong"]
    need(v > 0 and cf, "Cần vốn đầu tư lớn hơn 0 và lợi ích ròng từng kỳ")
    acc, luy_ke, ky = -v, [], None
    for i, x in enumerate(cf, 1):
        acc += x
        luy_ke.append(r(acc, 3))
        if ky is None and acc >= -1e-9:
            ky = i
    out = {"luy_ke": luy_ke, "ky_hoan_von": ky, "roi_phan_tram": pct(sum(cf) - v, v)}
    if "lai_suat_ky" in d:
        i = d["lai_suat_ky"] / 100
        out["npv"] = r(-v + sum(x / (1 + i) ** t for t, x in enumerate(cf, 1)), 3)
    return out


# ---------------- vận tải ----------------
@cmd({"diem": [{"ten": "Kho Hưng Yên", "nang_luc_thiet_ke": 25000, "he_so_khai_thac": 0.85, "da_dung_theo_ngay": [18500, 19800, 20900], "chi_phi": 2400},
               {"ten": "Kho Đà Nẵng", "nang_luc_thiet_ke": 12000, "he_so_khai_thac": 0.85, "da_dung_theo_ngay": [5800, 5900, 6000], "chi_phi": 900}],
      "nguong_cao": 95, "nguong_thap": 65})
def cong_suat(d):
    """Mức sử dụng năng lực từng điểm theo năng lực khai thác được: bình quân, ngày cao nhất, cảnh báo. (PT 01)"""
    cao, thap = d.get("nguong_cao", 95), d.get("nguong_thap", 65)
    out, tu, mau = [], 0, 0
    for x in d["diem"]:
        hs = x.get("he_so_khai_thac", 1)
        need(0 < hs <= 1, f"{x['ten']}: hệ số khai thác phải trong khoảng 0 tới 1")
        nl = x["nang_luc_thiet_ke"] * hs
        v = x["da_dung_theo_ngay"]
        need(nl > 0 and v and min(v) >= 0, f"{x['ten']}: thiếu năng lực hoặc dữ liệu sử dụng")
        need(max(v) <= x["nang_luc_thiet_ke"] * 1.1, f"{x['ten']}: có ngày vượt năng lực thiết kế trên 10%, kiểm tra đơn vị hoặc hàng để ngoài kho")
        tb = sum(v) / len(v)
        a, b = pct(tb, nl), pct(max(v), nl)
        tu += tb
        mau += nl
        o = {"ten": x["ten"], "binh_quan": a, "ngay_cao_nhat": b,
             "tin_hieu": "gần kín, cần thêm chỗ" if a > cao else ("có ngày vượt ngưỡng" if b > cao else ("trống nhiều" if a < thap else "bình thường"))}
        if "chi_phi" in x:
            o["chi_phi_moi_don_vi_dang_dung"] = r(x["chi_phi"] / tb, 4) if tb else None
        out.append(o)
    return {"theo_diem": out, "ca_mang_luoi": pct(tu, mau), "ghi_chu": "Bình quân cả mạng lưới che mất điểm kín và điểm trống."}


@cmd({"nha_van_tai": [{"ten": "C", "chi_so_gia": 91, "moi": 700, "nhan": 497, "dung_gio": 437, "chi_phi_them": 14},
                      {"ten": "D", "chi_so_gia": 99, "moi": 600, "nhan": 576, "dung_gio": 553, "chi_phi_them": 2}], "mau_toi_thieu": 30})
def nha_van_tai(d):
    """So nhà vận tải theo chi phí thật (giá + phạt trễ, hư hỏng, thay xe), tỷ lệ nhận chuyến, đúng giờ. (PT 02)"""
    out = []
    for x in d["nha_van_tai"]:
        need(x["dung_gio"] <= x["nhan"] <= x["moi"], f"{x['ten']}: cần đúng giờ ≤ nhận ≤ mời")
        need(x["nhan"] > 0, f"{x['ten']}: chưa nhận chuyến nào")
        nhan = pct(x["nhan"], x["moi"])
        out.append({"ten": x["ten"], "chi_phi_that": r(x["chi_so_gia"] + x["chi_phi_them"]), "ty_le_nhan": nhan,
                    "ty_le_dung_gio": pct(x["dung_gio"], x["nhan"]), "canh_bao_nhan_chuyen": nhan < 80,
                    "mau_nho": x["nhan"] < d.get("mau_toi_thieu", 30)})
    return {"xep_theo_chi_phi_that": sorted(out, key=lambda x: x["chi_phi_that"]),
            "ghi_chu": "Chỉ so trên cùng tuyến, cùng loại xe. Mẫu nhỏ thì không xếp hạng."}


@cmd({"khu_vuc": {"Nội thành": {"di_giao": 10000, "lan_dau": 8800, "hoan": 400, "chi_phi": 139200000},
                  "Xa trung tâm": {"di_giao": 2000, "lan_dau": 1420, "hoan": 260, "chi_phi": 53940000}}})
def chang_cuoi(d):
    """Giao thành công lần đầu, giao được ở lần sau, hoàn, chi phí mỗi đơn thành công theo khu vực. (PT 03)"""
    out = {}
    for k, x in d["khu_vuc"].items():
        sau = x["di_giao"] - x["lan_dau"] - x["hoan"] - x.get("dang_giao", 0)
        need(sau >= 0, f"{k}: giao lần đầu cộng hoàn vượt số đơn đi giao")
        tc = x["lan_dau"] + sau
        need(tc > 0, f"{k}: không có đơn thành công")
        out[k] = {"thanh_cong_lan_dau": pct(x["lan_dau"], x["di_giao"]), "giao_duoc_lan_sau": pct(sau, x["di_giao"]),
                  "hoan": pct(x["hoan"], x["di_giao"]), "chi_phi_moi_don_thanh_cong": r(x["chi_phi"] / tc, 0)}
    return out


@cmd({"tuyen": {"Thành phố Hồ Chí Minh - Hà Nội": {"tai_trong": 15, "the_tich": 60, "di": [11.0, 52.8], "ve": [9.15, 30]}}})
def chat_tai(d):
    """Hệ số chất tải từng chiều, lấy số lớn hơn giữa tấn và m³, và độ lệch hai chiều. Mỗi chiều: [tấn, m³]. (PT 06)"""
    out = {}
    for k, x in d["tuyen"].items():
        def hs(c):
            v = max(c[0] / x["tai_trong"], c[1] / x["the_tich"]) * 100
            need(0 <= v <= 110, f"{k}: chất tải {v:.0f}%, kiểm tra đơn vị hoặc xe quá tải")
            return v
        a, b = hs(x["di"]), hs(x["ve"])
        out[k] = {"chieu_di": r(a), "chieu_ve": r(b), "do_lech": r(a - b), "can_xu_ly": abs(a - b) > 20}
    return out


@cmd({"chang": [{"km": 210, "co_hang": True}, {"km": 95, "co_hang": False}, {"km": 60, "co_hang": False, "vo_rong": True}, {"km": 180, "co_hang": True}],
      "tong_chi_phi": 9800, "chieu_ve": {"doanh_thu": 3200, "chi_phi_tang_them": 900}})
def km_rong(d):
    """Tỷ lệ km rỗng (tách km kéo vỏ container rỗng), chi phí mỗi km có hàng, lợi ích nhận hàng chiều về. (PT 10, 40)"""
    c = d["chang"]
    need(c and all(x["km"] >= 0 for x in c), "Cần danh sách chặng với km không âm")
    need(not any(x["co_hang"] and x.get("vo_rong") for x in c), "Một chặng không thể vừa có hàng vừa kéo vỏ rỗng")
    tong = sum(x["km"] for x in c)
    hang = sum(x["km"] for x in c if x["co_hang"])
    vo = sum(x["km"] for x in c if x.get("vo_rong"))
    need(tong > 0, "Tổng km phải lớn hơn 0")
    out = {"tong_km": tong, "km_co_hang": hang, "ty_le_km_rong": pct(tong - hang, tong), "trong_do_keo_vo_rong": pct(vo, tong)}
    if "tong_chi_phi" in d:
        out["chi_phi_moi_km_chay"] = r(d["tong_chi_phi"] / tong)
        out["chi_phi_moi_km_co_hang"] = r(d["tong_chi_phi"] / hang) if hang else None
    if "chieu_ve" in d:
        out["loi_ich_chieu_ve"] = r(d["chieu_ve"]["doanh_thu"] - d["chieu_ve"]["chi_phi_tang_them"])
    return out


@cmd({"giao_rieng": 3.9, "chang_gom": 0, "bot_giao_cuoi": 1.6, "xu_ly": 0.4, "luu_cho": 0.4, "don_du_dung_han": 91, "tong_don": 100})
def gom_hang(d):
    """Tiết kiệm nhờ gom hàng so với giao riêng và tỷ lệ gom đủ đúng hạn. (PT 08)"""
    gom = d["giao_rieng"] - d["bot_giao_cuoi"] + d.get("chang_gom", 0) + d["xu_ly"] + d["luu_cho"]
    need(d["giao_rieng"] > 0 and gom >= 0, "Chi phí giao riêng phải lớn hơn 0 và phần bớt không vượt chi phí giao riêng")
    out = {"chi_phi_khi_gom": r(gom), "tiet_kiem_phan_tram": pct(d["giao_rieng"] - gom, d["giao_rieng"])}
    if d.get("tong_don"):
        need(d["don_du_dung_han"] <= d["tong_don"], "Số đơn đủ đúng hạn vượt tổng đơn")
        out["ty_le_gom_du_dung_han"] = pct(d["don_du_dung_han"], d["tong_don"])
    return out


@cmd({"chuyen": [[0, 0, 12], [0, 90, 80], [0, 0, 25], [0, 0, -45], [0, 120, 150]], "khung_phut": 30})
def dung_han(d):
    """Tỷ lệ đúng hạn theo giờ hẹn đầu và theo giờ hẹn đã dời. Mỗi chuyến (phút): [hẹn đầu, hẹn cuối, đến thực tế]. (PT 02, 11, 28)"""
    w, c = d.get("khung_phut", 30), d["chuyen"]
    need(c, "Cần ít nhất một chuyến")
    dau = sum(abs(x[2] - x[0]) <= w for x in c)
    cuoi = sum(abs(x[2] - x[1]) <= w for x in c)
    return {"so_chuyen": len(c), "khung_phut": w, "theo_gio_hen_dau": pct(dau, len(c)), "theo_gio_hen_da_doi": pct(cuoi, len(c)),
            "ty_le_chuyen_bi_doi_gio": pct(sum(x[0] != x[1] for x in c), len(c)), "den_som_qua_khung": sum(x[2] - x[0] < -w for x in c),
            "ghi_chu": "Hai tỷ lệ cách xa nhau nghĩa là báo cáo đẹp nhờ dời giờ hẹn."}


@cmd({"thoi_gian": [27, 28, 29, 29, 30, 31, 33, 38, 47, 60], "du_kien": [28, 28, 28, 28, 28, 28, 28, 28, 28, 28]})
def do_on_dinh(d):
    """Trung vị, phân vị 90 và độ ổn định (phân vị 90 / trung vị); có du_kien thì thêm sai số tuyệt đối bình quân. (PT 09, 17, 35)"""
    v = d["thoi_gian"]
    need(len(v) >= 5 and min(v) > 0, "Cần ít nhất 5 giá trị dương")
    m, p90 = quantile(v, 0.5), quantile(v, 0.9)
    out = {"so_mau": len(v), "binh_quan": r(sum(v) / len(v)), "trung_vi": r(m), "phan_vi_90": r(p90), "do_on_dinh": r(p90 / m)}
    if "du_kien" in d:
        need(len(d["du_kien"]) == len(v), "Số giá trị dự kiến và thực tế phải bằng nhau")
        out["sai_so_tuyet_doi_binh_quan"] = r(sum(abs(a - b) for a, b in zip(v, d["du_kien"])) / len(v))
    out["ghi_chu"] = "Càng gần 1 càng ổn định. Dưới 30 mẫu thì phân vị 90 chỉ để tham khảo."
    return out


@cmd({"binh_thuong": {"Ngoài cổng": 10, "Qua cổng": 5, "Chờ cẩu bãi": 16, "Nâng hạ": 8, "Ra cổng": 4},
      "cao_diem": {"Ngoài cổng": 22, "Qua cổng": 6, "Chờ cẩu bãi": 31, "Nâng hạ": 8, "Ra cổng": 5}, "buoc_co_ich": ["Nâng hạ"]})
def thoi_gian_buoc(d):
    """So thời gian từng bước giữa giờ thường và giờ cao điểm, chỉ ra bước tạo ra phần tăng. (PT 11, 35, 42, 43)"""
    a, b = d["binh_thuong"], d["cao_diem"]
    need(set(a) == set(b), "Hai kỳ phải có cùng danh sách bước")
    need(min(list(a.values()) + list(b.values())) >= 0, "Thời gian không được âm")
    ta, tb = sum(a.values()), sum(b.values())
    need(ta > 0 and tb > 0, "Tổng thời gian phải lớn hơn 0")
    ci = d.get("buoc_co_ich", [])
    need(set(ci) <= set(a), "buoc_co_ich có bước không nằm trong danh sách")
    rows = sorted(({"buoc": k, "truoc": a[k], "sau": b[k], "tang": r(b[k] - a[k]), "ty_trong_phan_tang": pct(b[k] - a[k], tb - ta)} for k in a), key=lambda x: -x["tang"])
    return {"tong_truoc": r(ta), "tong_sau": r(tb), "tang": r(tb - ta), "theo_buoc": rows,
            "ty_trong_co_ich": [pct(sum(a[k] for k in ci), ta), pct(sum(b[k] for k in ci), tb)] if ci else None}


@cmd({"phuong_thuc": {"Đường bộ": {"chi_phi": 1450000, "ngay": 2.5}, "Đường biển ven bờ": {"chi_phi": 620000, "ngay": 7}},
      "gia_tri_hang": 40000000, "lai_suat_nam": 9, "ngay_du_truoc_han": 8, "chi_phi_ton_dem_moi_ngay": 0})
def phuong_thuc(d):
    """So phương thức mỗi tấn: chi phí cửa tới cửa + chi phí vốn hàng trên đường + tồn kho đệm; loại phương thức trễ hạn. (PT 05, 37)"""
    out = []
    nhanh = min(x["ngay"] for x in d["phuong_thuc"].values())
    for k, x in d["phuong_thuc"].items():
        von = d["gia_tri_hang"] * d["lai_suat_nam"] / 100 * x["ngay"] / 365
        dem = d.get("chi_phi_ton_dem_moi_ngay", 0) * (x["ngay"] - nhanh)
        out.append({"phuong_thuc": k, "van_chuyen": x["chi_phi"], "von_tren_duong": r(von, 0), "ton_dem_tang_them": r(dem, 0),
                    "tong_so_sanh": r(x["chi_phi"] + von + dem, 0), "kip_han": x["ngay"] <= d.get("ngay_du_truoc_han", float("inf"))})
    out.sort(key=lambda x: (not x["kip_han"], x["tong_so_sanh"]))
    return {"xep_hang": out, "ghi_chu": "Chi phí phải tính cửa tới cửa, gồm kéo hai đầu và nâng hạ."}


@cmd({"hoa_don": [{"ma": "HD1", "tinh": 5200, "dung": 5000}, {"ma": "HD2", "tinh": 4100, "dung": 4100}, {"ma": "HD3", "tinh": 2900, "dung": 3000}, {"ma": "HD2", "tinh": 4100, "dung": 4100}],
      "dung_sai_phan_tram": 0.5, "da_thu_hoi": 150})
def hoa_don_cuoc(d):
    """Đối chiếu hóa đơn cước với số đúng theo hợp đồng: tính thừa, tính thiếu, trùng mã, tỷ lệ sai lệch và thu hồi. (PT 38)"""
    ds = d.get("dung_sai_phan_tram", 0.5) / 100
    seen, trung, thua, thieu, sai = set(), 0, 0, 0, []
    tong = sum(x["tinh"] for x in d["hoa_don"])
    need(tong > 0, "Tổng giá trị hóa đơn phải lớn hơn 0")
    for x in d["hoa_don"]:
        if x["ma"] in seen:
            trung += x["tinh"]
            sai.append({"ma": x["ma"], "loai": "trùng", "lech": x["tinh"]})
            continue
        seen.add(x["ma"])
        lech = x["tinh"] - x["dung"]
        if abs(lech) > ds * abs(x["dung"]):
            thua += max(lech, 0)
            thieu += max(-lech, 0)
            sai.append({"ma": x["ma"], "loai": "tính thừa" if lech > 0 else "tính thiếu", "lech": r(lech)})
    out = {"tong_hoa_don": r(tong), "tinh_thua": r(thua), "trung": r(trung), "tinh_thieu": r(thieu),
           "ty_le_sai_lech": pct(thua + thieu + trung, tong), "chi_tiet": sai,
           "ghi_chu": "Phần tính thiếu cũng phải ghi nhận: nhà vận tải sẽ đòi lại sau."}
    if "da_thu_hoi" in d:
        out["ty_le_thu_hoi"] = pct(d["da_thu_hoi"], thua + trung)
    return out


@cmd({"khoan": {"Lưu container": [410, 300], "Lưu bãi": [260, 190], "Chờ giờ xe": [180, 40], "Nâng hạ lần hai": [120, 90], "Vệ sinh, sửa chữa": [70, 20]},
      "ngay": {"do_hang": 1, "lay_hang": 8, "tra_rong": 16, "mien_phi_luu_bai": 5, "mien_phi_luu_container": 5}})
def phu_phi(d):
    """Tỷ lệ thu lại từng loại phụ phí ([đã trả, thu lại]) và số ngày vượt miễn phí của lưu bãi, lưu container. (PT 39)"""
    rows = []
    for k, (tra, thu) in d["khoan"].items():
        need(tra >= 0 and thu >= 0, f"{k}: số tiền không được âm")
        rows.append({"khoan": k, "da_tra": tra, "thu_lai": thu, "ty_le_thu_lai": pct(thu, tra), "phan_chiu": r(tra - thu)})
    t, s = sum(x["da_tra"] for x in rows), sum(x["thu_lai"] for x in rows)
    out = {"tong_da_tra": r(t), "tong_thu_lai": r(s), "ty_le_thu_lai": pct(s, t), "theo_khoan": sorted(rows, key=lambda x: -x["phan_chiu"])}
    if "ngay" in d:
        n = d["ngay"]
        need(n["do_hang"] <= n["lay_hang"] <= n["tra_rong"], "Thứ tự ngày phải là dỡ hàng, lấy hàng, trả rỗng")
        out["ngay_vuot_luu_bai"] = max(0, n["lay_hang"] - n["do_hang"] - n["mien_phi_luu_bai"])
        out["ngay_vuot_luu_container"] = max(0, n["tra_rong"] - n["lay_hang"] - n["mien_phi_luu_container"])
        out["ghi_chu"] = "Có hợp đồng tính cả ngày đầu và ngày cuối; khi đó cộng thêm một ngày mỗi khoản."
    return out


@cmd({"hang": {"Nệm, hàng xốp": {"kg": 180, "dai": 200, "rong": 155, "cao": 100}, "Linh kiện kim loại": {"kg": 510, "dai": 140, "rong": 100, "cao": 100}}, "he_so_quy_doi": 5000})
def khoi_luong_tinh_cuoc(d):
    """Khối lượng quy đổi, khối lượng tính cước, tỷ lệ quy đổi trên thực. Kích thước cm, hệ số theo hợp đồng. (PT 33)"""
    hs = d["he_so_quy_doi"]
    need(hs > 0, "Hệ số quy đổi phải lấy từ hợp đồng và lớn hơn 0")
    out = {}
    for k, x in d["hang"].items():
        need(x["kg"] > 0, f"{k}: cân nặng phải lớn hơn 0")
        qd = x["dai"] * x["rong"] * x["cao"] / hs * x.get("so_kien", 1)
        out[k] = {"quy_doi_kg": r(qd), "tinh_cuoc_kg": r(max(qd, x["kg"])), "ty_le_quy_doi_tren_thuc": r(qd / x["kg"]),
                  "nen_xem_lai_dong_goi": qd > x["kg"]}
    return out


@cmd({"nhom": {"Dưới 6 tháng": {"nghi": 7, "binh_quan": 60}, "6-12 tháng": {"nghi": 4, "binh_quan": 57}, "Trên 1 năm": {"nghi": 8, "binh_quan": 280}},
      "so_thang": 3, "chi_phi_thay_mot_nguoi": 28, "so_xe": 420, "xe_co_to_lai": 341})
def nghi_viec(d):
    """Tỷ lệ nghỉ việc quy năm theo thâm niên, chi phí thay thế, tỷ lệ xe có tổ lái. (PT 36)"""
    m = d["so_thang"]
    need(0 < m <= 12, "Số tháng phải từ 1 tới 12")
    out, n, b = {}, 0, 0
    for k, x in d["nhom"].items():
        need(x["binh_quan"] > 0, f"{k}: số người bình quân phải lớn hơn 0")
        out[k] = pct(x["nghi"] * 12 / m, x["binh_quan"])
        n += x["nghi"]
        b += x["binh_quan"]
    res = {"theo_tham_nien_quy_nam": out, "toan_doi_quy_nam": pct(n * 12 / m, b)}
    if "chi_phi_thay_mot_nguoi" in d:
        res["chi_phi_thay_the_trong_ky"] = r(n * d["chi_phi_thay_mot_nguoi"])
    if d.get("so_xe"):
        need(d["xe_co_to_lai"] <= d["so_xe"], "Số xe có tổ lái vượt tổng số xe")
        res["ty_le_xe_co_lai"] = pct(d["xe_co_to_lai"], d["so_xe"])
    return res


# ---------------- hợp đồng ----------------
@cmd({"doanh_thu": 100, "chi_phi": 90, "ty_trong_nhien_lieu": 35, "ty_le_thu_hoi": 80, "kich_ban_gia_dau": [0, 15, 30, 33.3333]})
def bien_hop_dong(d):
    """Biên đóng góp của hợp đồng theo kịch bản giá dầu, giá cố định so với có điều khoản nhiên liệu. (PT 21)"""
    dt, cp = d["doanh_thu"], d["chi_phi"]
    t, th = d["ty_trong_nhien_lieu"] / 100, d["ty_le_thu_hoi"] / 100
    need(dt > 0 and 0 <= t <= 1 and 0 <= th <= 1, "Tỷ trọng và tỷ lệ thu hồi phải từ 0 tới 100, doanh thu lớn hơn 0")
    rows = []
    for g in d["kich_ban_gia_dau"]:
        them = cp * t * g / 100
        rows.append({"gia_dau_tang": r(g), "chi_phi_tang": r(them), "bien_gia_co_dinh": pct(dt - cp - them, dt),
                     "bien_co_dieu_khoan": pct(dt + them * th - cp - them, dt + them * th)})
    return {"kich_ban": rows, "gia_dau_tang_toi_da_truoc_khi_lo_gia_co_dinh": pct(dt - cp, cp * t) if t else None}


@cmd({"co_dinh": 420000000, "bien_doi_rieng": 45000, "don_gia_chung": 165000, "san_luong_thang": [2000, 3500, 4500, 5000, 5000, 4000]})
def rieng_hay_chung(d):
    """Sản lượng hòa vốn giữa dịch vụ riêng và dùng chung; kiểm cả tháng thấp điểm và độ biến động. (PT 22)"""
    ch = d["don_gia_chung"] - d["bien_doi_rieng"]
    need(ch > 0, "Đơn giá dùng chung phải cao hơn chi phí biến đổi khi dùng riêng, nếu không thì không có điểm hòa vốn")
    v = d["san_luong_thang"]
    need(v and min(v) > 0, "Cần sản lượng tháng lớn hơn 0")
    hv, tb = d["co_dinh"] / ch, sum(v) / len(v)
    rieng, chung = sum(d["co_dinh"] + q * d["bien_doi_rieng"] for q in v), sum(q * d["don_gia_chung"] for q in v)
    sd = math.sqrt(sum((q - tb) ** 2 for q in v) / len(v))
    return {"san_luong_hoa_von": r(hv, 0), "binh_quan_thang": r(tb, 0), "so_thang_duoi_hoa_von": sum(q < hv for q in v),
            "do_bien_dong": pct(sd, tb), "chi_phi_moi_don_vi_thang_thap": r(d["co_dinh"] / min(v) + d["bien_doi_rieng"], 0),
            "tong_rieng": r(rieng, 0), "tong_chung": r(chung, 0), "re_hon_ca_ky": "riêng" if rieng < chung else "chung"}


@cmd({"so_chuyen": 1200, "lai_gop_noi_bo": 900000, "co_dinh_noi_bo": 420000000, "lai_gop_thue_ngoai": 480000, "quan_ly_thue_ngoai": 90000})
def moi_gioi(d):
    """Lãi ròng mỗi chuyến môi giới khi tự làm và thuê ngoài, số chuyến hòa vốn. (PT 24)"""
    n = d["so_chuyen"]
    need(n > 0, "Số chuyến phải lớn hơn 0")
    ngoai = d["lai_gop_thue_ngoai"] - d["quan_ly_thue_ngoai"]
    noi = d["lai_gop_noi_bo"] - d["co_dinh_noi_bo"] / n
    ch = d["lai_gop_noi_bo"] - ngoai
    return {"lai_rong_noi_bo": r(noi, 0), "lai_rong_thue_ngoai": r(ngoai, 0), "so_chuyen_hoa_von": math.ceil(d["co_dinh_noi_bo"] / ch) if ch > 0 else None,
            "loi_hon": "tự làm" if noi > ngoai else "thuê ngoài"}


@cmd({"don_gia_goc": 50, "san_luong_thuc": 1000, "ty_trong_nhien_lieu": 0, "gia_dau_thay_doi": 0, "chi_phi_thuc": 46800, "ty_le_logistics": 40, "dat_muc_dich_vu": True})
def chia_loi_ich(d):
    """Đường cơ sở điều chỉnh theo sản lượng và giá dầu, tiết kiệm được xác nhận và phần chia. (PT 23)"""
    goc = d["don_gia_goc"] * d["san_luong_thuc"] * (1 + d.get("ty_trong_nhien_lieu", 0) / 100 * d.get("gia_dau_thay_doi", 0) / 100)
    need(goc > 0 and 0 <= d["ty_le_logistics"] <= 100, "Đường cơ sở phải lớn hơn 0, tỷ lệ chia từ 0 tới 100")
    tk = goc - d["chi_phi_thuc"]
    chia = max(tk, 0) * d["ty_le_logistics"] / 100 if d.get("dat_muc_dich_vu", True) else 0
    return {"chi_phi_goc_dieu_chinh": r(goc), "tiet_kiem": r(tk), "tiet_kiem_phan_tram": pct(tk, goc),
            "phan_logistics": r(chia), "phan_khach": r(tk - chia) if tk > 0 else 0,
            "ghi_chu": "Không đạt mức dịch vụ thì không chia. Không điều chỉnh sản lượng thì khách bán ít đi cũng bị tính là tiết kiệm."}


# ---------------- kho, thương mại điện tử, chống chịu ----------------
@cmd({"don_moi": [38, 34, 24, 22, 21], "nang_luc": [26, 28, 28, 27, 26], "ton_dau": 0})
def ton_dong(d):
    """Mô phỏng đơn tồn đọng cuối ngày theo năng lực của khâu chậm nhất, ngày đỉnh và ngày giải tỏa. (PT 26)"""
    a, b = d["don_moi"], d["nang_luc"]
    need(len(a) == len(b) and a, "Số ngày của đơn mới và năng lực phải bằng nhau")
    need(min(a + b) >= 0, "Số đơn và năng lực không được âm")
    t, out = d.get("ton_dau", 0), []
    for x, y in zip(a, b):
        t = max(0, t + x - y)
        out.append(r(t))
    dinh = out.index(max(out))
    het = next((i + 1 for i in range(dinh, len(out)) if out[i] == 0), None)
    return {"ton_cuoi_ngay": out, "dinh": out[dinh], "ngay_dinh": dinh + 1, "ngay_giai_toa": het,
            "ghi_chu": None if het else "Chưa giải tỏa trong số ngày đã nhập: kéo dài thêm ngày hoặc tăng năng lực."}


@cmd({"khach": {"Hàng Tết": [2000, 3000, 6000, 2500], "Điều hòa, quạt": [5000, 4200, 1500, 3000], "Hàng tiêu dùng": [2600, 2800, 3000, 2900]}, "suc_chua": 12000})
def gop_dinh(d):
    """Tiết kiệm sức chứa khi nhiều khách dùng chung kho: tổng đỉnh riêng so với đỉnh gộp. Dữ liệu cùng kỳ cho mọi khách. (PT 27)"""
    v = list(d["khach"].values())
    need(v and len({len(x) for x in v}) == 1, "Mọi khách phải có cùng số ngày dữ liệu")
    rieng, gop = sum(max(x) for x in v), max(sum(x) for x in zip(*v))
    out = {"tong_dinh_rieng": rieng, "dinh_gop": gop, "tiet_kiem": rieng - gop, "tiet_kiem_phan_tram": pct(rieng - gop, rieng), "so_ky": len(v[0])}
    if "suc_chua" in d:
        out["du_phong"] = d["suc_chua"] - gop
    out["ghi_chu"] = "Dùng dữ liệu ngày của ít nhất 12 tháng; ít hơn thì chưa thấy đủ mùa vụ."
    return out


@cmd({"kich_ban": [{"ten": "Bão tại Hải Phòng", "khoi_phuc": 3, "chiu_duoc": 4, "xac_suat": 60, "mat_moi_ngay": 400},
                   {"ten": "Tàu bỏ chuyến", "khoi_phuc": 14, "chiu_duoc": 7, "xac_suat": 50, "mat_moi_ngay": 150},
                   {"ten": "Cháy kho lớn", "khoi_phuc": 30, "chiu_duoc": 10, "xac_suat": 1, "mat_moi_ngay": 900}]})
def chong_chiu(d):
    """Khoảng cách chống chịu và tổn thất kỳ vọng từng kịch bản gián đoạn (xác suất %/năm). (PT 34)"""
    out = []
    for x in d["kich_ban"]:
        need(0 <= x["xac_suat"] <= 100, f"{x['ten']}: xác suất phải từ 0 tới 100")
        mat = x["mat_moi_ngay"] * x["khoi_phuc"]
        out.append({"ten": x["ten"], "khoang_cach_ngay": x["khoi_phuc"] - x["chiu_duoc"], "can_phuong_an": x["khoi_phuc"] > x["chiu_duoc"],
                    "mat_neu_xay_ra": r(mat), "ton_that_ky_vong": r(mat * x["xac_suat"] / 100)})
    return {"kich_ban": sorted(out, key=lambda x: -x["ton_that_ky_vong"]),
            "ghi_chu": "Xem cả cột mất nếu xảy ra: rủi ro hiếm có tổn thất kỳ vọng nhỏ nhưng có thể làm dừng doanh nghiệp."}


# ---------------- cảng và tàu ----------------
@cmd({"tau": [{"dai": 172, "gio_nam_cau": 20, "gio_cho": 2.5}, {"dai": 210, "gio_nam_cau": 26, "gio_cho": 4}, {"dai": 148, "gio_nam_cau": 15, "gio_cho": 1}],
      "khoang_an_toan": 20, "dai_cau": 400, "gio_khai_thac": 48})
def cau_ben(d):
    """Tỷ lệ chiếm dụng cầu bến theo mét × giờ, thời gian chờ và tỷ lệ chờ trên phục vụ. (PT 41)"""
    s, t = d.get("khoang_an_toan", 0), d["tau"]
    need(t and d["dai_cau"] > 0 and d["gio_khai_thac"] > 0, "Cần danh sách tàu, chiều dài cầu và giờ khai thác")
    need(all(x["dai"] + s <= d["dai_cau"] for x in t), "Có tàu dài hơn cầu bến: kiểm tra đơn vị hoặc tàu nằm phao")
    cd = sum((x["dai"] + s) * x["gio_nam_cau"] for x in t)
    tl = pct(cd, d["dai_cau"] * d["gio_khai_thac"])
    need(tl <= 100, f"Tỷ lệ chiếm dụng {tl}% vượt 100%: kiểm tra tàu cập mạn hoặc giờ nằm cầu bị trùng")
    cho = sum(x["gio_cho"] for x in t) / len(t)
    pv = sum(x["gio_nam_cau"] for x in t) / len(t)
    return {"ty_le_chiem_dung": tl, "cho_binh_quan_gio": r(cho), "nam_cau_binh_quan_gio": r(pv), "cho_tren_phuc_vu": pct(cho, pv)}


@cmd({"luot": 1150, "so_cau": 3, "buoc": {"Chờ cầu": 2.5, "Cập, buộc dây": 1.5, "Chờ bắt đầu": 0.8, "Làm hàng": 14, "Chờ rời cầu": 1.2}, "buoc_lam_hang": "Làm hàng", "cat_gio_cho": 2})
def nang_suat_cau(d):
    """Lượt mỗi giờ cẩu, lượt mỗi giờ tàu, tỷ trọng giờ làm hàng, và mức tăng năng suất cẩu tương đương khi cắt giờ chờ. (PT 42)"""
    b = d["buoc"]
    need(d["buoc_lam_hang"] in b and b[d["buoc_lam_hang"]] > 0 and d["so_cau"] > 0, "Cần giờ làm hàng và số cẩu lớn hơn 0")
    lh, tong = b[d["buoc_lam_hang"]], sum(b.values())
    out = {"luot_moi_gio_cau": r(d["luot"] / (lh * d["so_cau"]), 1), "luot_moi_gio_tau_khi_lam_hang": r(d["luot"] / lh, 1),
           "luot_moi_gio_tau_o_cang": r(d["luot"] / tong, 1), "tong_gio": r(tong), "ty_trong_lam_hang": pct(lh, tong), "gio_khong_lam_hang": r(tong - lh)}
    c = d.get("cat_gio_cho")
    if c:
        need(c <= tong - lh and c < lh, "Giờ cắt vượt phần không làm hàng")
        out["tuong_duong_tang_nang_suat_cau"] = pct(c, lh - c)
    return out


@cmd({"suc_cho": 1000, "teu_cho": 780, "doanh_thu_moi_teu": 3600, "chi_phi_moi_teu": {"Nhiên liệu": 1150, "Phí cảng": 640, "Thuê, khấu hao": 820, "Container": 260, "Quản lý": 180},
      "khoan_bien_doi": ["Container"], "nhien_lieu": "Nhiên liệu", "nhien_lieu_tang": 30})
def tau_hoa_von(d):
    """Lợi nhuận mỗi TEU và mức lấp đầy hòa vốn của chuyến tàu, thử khi nhiên liệu tăng. (PT 44)"""
    cp, bd = d["chi_phi_moi_teu"], d["khoan_bien_doi"]
    n, sc, dt = d["teu_cho"], d["suc_cho"], d["doanh_thu_moi_teu"]
    need(0 < n <= sc, "Số TEU chở phải lớn hơn 0 và không vượt sức chở khai thác")
    need(set(bd) <= set(cp), "khoan_bien_doi có khoản không nằm trong chi phí")
    v = sum(cp[k] for k in bd)
    need(dt > v, "Doanh thu mỗi TEU phải cao hơn chi phí biến đổi mỗi TEU")
    cd = (sum(cp.values()) - v) * n
    ln = dt - sum(cp.values())
    out = {"loi_nhuan_moi_teu": r(ln), "bien_phan_tram": pct(ln, dt), "muc_lap_day": pct(n, sc), "hoa_von": pct(cd, (dt - v) * sc)}
    if d.get("nhien_lieu_tang"):
        need(d.get("nhien_lieu") in cp and d["nhien_lieu"] not in bd, "Chỉ rõ khoản nhiên liệu và để nó ở nhóm cố định theo chuyến")
        out["hoa_von_khi_nhien_lieu_tang"] = pct(cd + cp[d["nhien_lieu"]] * n * d["nhien_lieu_tang"] / 100, (dt - v) * sc)
    return out


@cmd({"cu": {"Xuất nhập khẩu": [60, 1.65], "Trung chuyển": [15, 0.90], "Nội địa": [25, 0.60]}, "moi": {"Xuất nhập khẩu": [50, 1.65], "Trung chuyển": [28, 0.90], "Nội địa": [22, 0.60]}})
def co_cau_teu(d):
    """Tách thay đổi doanh thu mỗi TEU thành tác động cơ cấu và tác động giá. Mỗi loại: [sản lượng hoặc tỷ trọng, giá]. (PT 45)"""
    a, b = d["cu"], d["moi"]
    need(set(a) == set(b), "Hai kỳ phải có cùng danh sách loại hàng (loại mới ghi sản lượng 0 ở kỳ cũ, kèm giá tham chiếu)")
    qa, qb = sum(x[0] for x in a.values()), sum(x[0] for x in b.values())
    need(qa > 0 and qb > 0, "Tổng sản lượng phải lớn hơn 0")
    ra = sum(q * p for q, p in a.values()) / qa
    rb = sum(q * p for q, p in b.values()) / qb
    cc = sum((b[k][0] / qb - a[k][0] / qa) * a[k][1] for k in a)
    g = sum(b[k][0] / qb * (b[k][1] - a[k][1]) for k in a)
    return {"doanh_thu_moi_teu_cu": r(ra, 4), "doanh_thu_moi_teu_moi": r(rb, 4), "thay_doi": r(rb - ra, 4), "thay_doi_phan_tram": pct(rb - ra, ra),
            "do_co_cau": r(cc, 4), "do_gia": r(g, 4)}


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
