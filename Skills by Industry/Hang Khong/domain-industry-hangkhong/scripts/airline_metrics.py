"""Công cụ tính chỉ số hãng hàng không (domain-industry-hangkhong).

Cách gọi: python3 scripts/airline_metrics.py <lệnh> '<json>'   ·   python3 scripts/airline_metrics.py list
Tỷ lệ nhập dạng số phần trăm. Khoảng cách theo km. Tiền tệ tùy người dùng, giữ nhất quán.
"""

import json
import math
import sys

CMDS = {}


def cmd(example):
    """Đăng ký một lệnh. `example` là đầu vào mẫu, chạy được ngay."""
    def deco(f):
        CMDS[f.__name__] = (f, example)
        return f
    return deco


class InputError(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise InputError(msg)


def r(x, n=4):
    if isinstance(x, float):
        if math.isnan(x) or math.isinf(x):
            return None
        return round(x, n)
    return x


def rr(d, n=4):
    if isinstance(d, dict):
        return {k: rr(v, n) for k, v in d.items()}
    if isinstance(d, list):
        return [rr(v, n) for v in d]
    return r(d, n)


def pct(a, b):
    return None if not b else a / b * 100


def npv(rate, flows, t0=0):
    """Giá trị hiện tại ròng; flows[0] ở kỳ t0 (mặc định kỳ 0, không chiết khấu)."""
    return sum(cf / (1 + rate) ** (i + t0) for i, cf in enumerate(flows))


def irr(flows, lo=-0.99, hi=10.0):
    """IRR theo kỳ của dòng tiền (chia đôi khoảng). None nếu không đổi dấu."""
    if not (any(f < 0 for f in flows) and any(f > 0 for f in flows)):
        return None
    f = lambda x: npv(x, flows)
    a, b = lo, hi
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        return None
    for _ in range(200):
        m = (a + b) / 2
        fm = f(m)
        if abs(fm) < 1e-9:
            break
        if fa * fm < 0:
            b, fb = m, fm
        else:
            a, fa = m, fm
    return (a + b) / 2


def annuity(principal, annual_rate_pct, months):
    """Khoản trả góp đều hằng tháng (gốc + lãi)."""
    i = annual_rate_pct / 100 / 12
    if i == 0:
        return principal / months
    return principal * i / (1 - (1 + i) ** -months)


def payback(flows):
    """Số kỳ hoàn vốn (nội suy tuyến tính); None nếu không hoàn vốn."""
    cum = 0
    for i, cf in enumerate(flows):
        prev = cum
        cum += cf
        if i > 0 and prev < 0 <= cum:
            return i - 1 + (-prev / cf if cf else 0)
    return None


@cmd({"ky_truoc": [{"ten": "A", "luong": 100, "gia": 10}, {"ten": "B", "luong": 50, "gia": 20}],
      "ky_nay": [{"ten": "A", "luong": 90, "gia": 10.5}, {"ten": "B", "luong": 70, "gia": 19}]})
def gia_luong_co_cau(d):
    """Tách thay đổi doanh thu (hoặc lợi nhuận, nếu 'gia' là biên mỗi đơn vị) thành phần giá, sản lượng tổng và cơ cấu."""
    a = {x["ten"]: x for x in d["ky_truoc"]}
    b = {x["ten"]: x for x in d["ky_nay"]}
    names = sorted(set(a) | set(b))
    q0 = sum(a[n]["luong"] for n in a)
    q1 = sum(b[n]["luong"] for n in b)
    need(q0 > 0, "Kỳ trước không có sản lượng")
    rev0 = sum(x["luong"] * x["gia"] for x in a.values())
    rev1 = sum(x["luong"] * x["gia"] for x in b.values())
    p0avg = rev0 / q0
    vol = (q1 - q0) * p0avg
    mix = sum((b.get(n, {"luong": 0})["luong"] / q1 - a.get(n, {"luong": 0})["luong"] / q0) * q1
              * a.get(n, b.get(n))["gia"] for n in names) if q1 else 0
    price = sum(b[n]["luong"] * (b[n]["gia"] - a.get(n, b[n])["gia"]) for n in b)
    return {"ky_truoc": rev0, "ky_nay": rev1, "thay_doi": rev1 - rev0, "phan_san_luong": vol,
            "phan_co_cau": mix, "phan_gia": price, "kiem_tra_tong": vol + mix + price - (rev1 - rev0),
            "ghi_chu": "Sản phẩm mới chỉ có ở kỳ này được tính theo giá của chính nó (không có phần giá)."}


@cmd({"gia_tri": {"Khách 1": 420, "Khách 2": 260, "Khách 3": 150, "Khác": 170}})
def tap_trung(d):
    """Mức tập trung: tỷ trọng lớn nhất, top 3, top 5 và chỉ số HHI (thang 0-10.000)."""
    v = sorted(d["gia_tri"].items(), key=lambda x: -x[1])
    tot = sum(x[1] for x in v)
    need(tot > 0, "Tổng giá trị bằng 0")
    sh = [(k, x / tot * 100) for k, x in v]
    hhi = sum(s ** 2 for _, s in sh)
    muc = "thấp" if hhi < 1500 else "vừa" if hhi < 2500 else "cao"
    return {"lon_nhat": sh[0], "top3_pct": sum(s for _, s in sh[:3]), "top5_pct": sum(s for _, s in sh[:5]),
            "hhi": hhi, "muc_tap_trung": muc, "ty_trong": dict(sh)}


@cmd({"nguyen_nhan": {"Lỗi A": 120, "Lỗi B": 45, "Lỗi C": 30, "Lỗi D": 5}})
def pareto(d):
    """Xếp hạng nguyên nhân, tỷ trọng lũy kế và nhóm tạo ra 80%."""
    v = sorted(d["nguyen_nhan"].items(), key=lambda x: -x[1])
    tot = sum(x[1] for x in v)
    need(tot > 0, "Tổng bằng 0")
    cum, out, top = 0, [], []
    for k, x in v:
        before = cum
        cum += x
        out.append({"ten": k, "gia_tri": x, "ty_trong": x / tot * 100, "luy_ke": cum / tot * 100})
        if before / tot < 0.8:
            top.append(k)
    return {"xep_hang": out, "nhom_80pct": top}


@cmd({"thang": [80, 85, 95, 100, 110, 120, 125, 120, 105, 95, 90, 150, 82, 88, 97, 103, 112, 124, 130, 122, 108, 97, 93, 156]})
def chi_so_mua_vu(d):
    """Chỉ số mùa vụ theo tháng = bình quân tháng đó / bình quân chung (cần ít nhất 12 tháng, bắt đầu từ tháng 1)."""
    x = d["thang"]
    need(len(x) >= 12, "Cần ít nhất 12 tháng")
    avg = sum(x) / len(x)
    idx = []
    for m in range(12):
        vals = x[m::12]
        idx.append(sum(vals) / len(vals) / avg * 100)
    return {"chi_so_theo_thang": idx, "thang_cao_nhat": idx.index(max(idx)) + 1, "thang_thap_nhat": idx.index(min(idx)) + 1}


@cmd({"thuc_te": [100, 120, 90, 110], "du_bao": [95, 130, 100, 105]})
def sai_so_du_bao(d):
    """Độ chính xác dự báo: MAPE, WAPE và độ lệch (dương là dự báo cao hơn thực tế)."""
    a, f = d["thuc_te"], d["du_bao"]
    need(len(a) == len(f) and a, "Hai chuỗi phải cùng độ dài")
    mape = sum(abs(fi - ai) / ai for ai, fi in zip(a, f) if ai) / len([ai for ai in a if ai]) * 100
    wape = sum(abs(fi - ai) for ai, fi in zip(a, f)) / sum(a) * 100
    bias = (sum(f) - sum(a)) / sum(a) * 100
    return {"mape_pct": mape, "wape_pct": wape, "lech_pct": bias}


@cmd({"buoc": [["Tiếp cận", 10000], ["Quan tâm", 1800], ["Dùng thử", 600], ["Mua", 150]]})
def pheu(d):
    """Tỷ lệ chuyển đổi từng bước và từ đầu phễu; chỉ ra bước rơi rụng lớn nhất."""
    s = d["buoc"]
    need(len(s) >= 2, "Cần ít nhất hai bước")
    out = []
    for i, (n, v) in enumerate(s):
        need(i == 0 or v <= s[i - 1][1], f"Bước '{n}' lớn hơn bước trước: kiểm tra định nghĩa hoặc trùng dữ liệu")
        out.append({"buoc": n, "so_luong": v, "tu_buoc_truoc_pct": None if i == 0 else pct(v, s[i - 1][1]),
                    "tu_dau_pheu_pct": pct(v, s[0][1])})
    worst = min(out[1:], key=lambda x: x["tu_buoc_truoc_pct"])
    return {"pheu": out, "buoc_roi_nhieu_nhat": worst["buoc"]}


@cmd({"dong_tien": [-1000, 200, 300, 400, 500], "lai_suat_chiet_khau_pct": 10})
def dau_tu(d):
    """NPV, IRR và thời gian hoàn vốn của một dòng tiền theo kỳ (kỳ 0 là vốn đầu tư)."""
    f = d["dong_tien"]
    rate = d.get("lai_suat_chiet_khau_pct", 10) / 100
    return {"npv": npv(rate, f), "irr_pct": None if irr(f) is None else irr(f) * 100,
            "hoan_von_ky": payback(f), "tong_dong_tien": sum(f)}


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("list", "-h", "--help"):
        print(__doc__.strip() if __doc__ else "")
        print()
        for name, (f, ex) in CMDS.items():
            print(f"{name}: {(f.__doc__ or '').strip()}")
            print(f"   ví dụ: python3 {sys.argv[0]} {name} '{json.dumps(ex, ensure_ascii=False)}'")
        return
    name = sys.argv[1]
    if name not in CMDS:
        print(json.dumps({"loi": f"Không có lệnh '{name}'. Chạy 'list' để xem các lệnh."}, ensure_ascii=False))
        sys.exit(2)
    f, ex = CMDS[name]
    try:
        d = json.loads(sys.argv[2]) if len(sys.argv) > 2 else ex
        res = f(d)
    except InputError as e:
        print(json.dumps({"loi": str(e)}, ensure_ascii=False))
        sys.exit(1)
    except (KeyError, TypeError, ValueError) as e:
        print(json.dumps({"loi": f"Đầu vào thiếu hoặc sai kiểu: {e}", "vi_du": ex}, ensure_ascii=False))
        sys.exit(1)
    print(json.dumps(rr(res), ensure_ascii=False, indent=1))



@cmd({"chuyen": [{"chang": "SGN-HAN", "km": 1160, "ghe": 186, "khach": 165, "so_chuyen": 300},
                 {"chang": "SGN-PQC", "km": 300, "ghe": 186, "khach": 150, "so_chuyen": 200}]})
def ask_rpk(d):
    """ASK, RPK và hệ số sử dụng ghế (LF) theo chặng và toàn mạng; LF toàn mạng phải tính bằng RPK/ASK, không lấy bình quân các chặng."""
    rows, A, R = [], 0, 0
    for c in d["chuyen"]:
        need(c["khach"] <= c["ghe"], f"Chặng {c['chang']}: khách nhiều hơn ghế")
        n = c.get("so_chuyen", 1)
        ask = c["ghe"] * c["km"] * n
        rpk = c["khach"] * c["km"] * n
        A += ask; R += rpk
        rows.append({"chang": c["chang"], "ask": ask, "rpk": rpk, "lf_pct": rpk / ask * 100})
    simple = sum(x["lf_pct"] for x in rows) / len(rows)
    return {"theo_chang": rows, "ask": A, "rpk": R, "lf_toan_mang_pct": R / A * 100, "lf_binh_quan_don_gian_pct": simple}


@cmd({"doanh_thu": 4200, "doanh_thu_hanh_khach": 3600, "chi_phi": 4050, "chi_phi_nhien_lieu": 1500, "ask": 60000, "rpk": 52000})
def rask_cask(d):
    """RASK, PRASK, CASK, CASK trừ nhiên liệu, yield và hệ số ghế hòa vốn = CASK / Yield."""
    A = d["ask"]
    need(A > 0 and d["rpk"] > 0, "ASK và RPK phải dương")
    y = d["doanh_thu_hanh_khach"] / d["rpk"]
    cask = d["chi_phi"] / A
    return {"rask": d["doanh_thu"] / A, "prask": d["doanh_thu_hanh_khach"] / A, "cask": cask,
            "cask_tru_nhien_lieu": (d["chi_phi"] - d.get("chi_phi_nhien_lieu", 0)) / A, "yield": y,
            "lf_thuc_te_pct": d["rpk"] / A * 100, "lf_hoa_von_pct": cask / y * 100 if y else None,
            "ty_trong_nhien_lieu_pct": pct(d.get("chi_phi_nhien_lieu", 0), d["chi_phi"])}


@cmd({"tieu_hao_kg_gio_bay": 2500, "gio_bay": 3000, "gia_usd_tan": 900, "ty_gia": 26000, "ask": 1.5e9,
      "phong_ngua_pct": 30, "gia_phong_ngua_usd_tan": 820, "kich_ban_gia_usd_tan": [700, 1100]})
def nhien_lieu(d):
    """Chi phí nhiên liệu, chi phí trên ASK và lãi lỗ phòng ngừa giá theo kịch bản giá dầu."""
    tons = d["tieu_hao_kg_gio_bay"] * d["gio_bay"] / 1000
    fx = d.get("ty_gia", 1)
    hed = d.get("phong_ngua_pct", 0) / 100
    def cost(px):
        return (tons * (1 - hed) * px + tons * hed * d.get("gia_phong_ngua_usd_tan", px)) * fx
    base = cost(d["gia_usd_tan"])
    sc = [{"gia_usd_tan": p, "chi_phi": cost(p), "khong_phong_ngua": tons * p * fx,
           "lai_lo_phong_ngua": tons * p * fx - cost(p)} for p in d.get("kich_ban_gia_usd_tan", [])]
    return {"tan_nhien_lieu": tons, "chi_phi": base, "chi_phi_tren_ask": base / d["ask"] if d.get("ask") else None, "kich_ban": sc}


@cmd({"nhien_lieu_mang_them_tan": 3, "dot_them_pct": 3.5, "gia_noi_di_tan": 800, "gia_noi_den_tan": 950})
def tankering(d):
    """Có nên chở thêm nhiên liệu từ nơi rẻ: phần chênh giá tiết kiệm được trừ nhiên liệu đốt thêm vì máy bay nặng hơn."""
    t, burn = d["nhien_lieu_mang_them_tan"], d["dot_them_pct"] / 100
    save = t * (1 - burn) * (d["gia_noi_den_tan"] - d["gia_noi_di_tan"])
    extra = t * burn * d["gia_noi_di_tan"]
    be = d["gia_noi_di_tan"] / (1 - burn)
    return {"tiet_kiem_rong": save - extra, "nen_lam": save - extra > 0, "gia_noi_den_hoa_von_tan": be,
            "ghi_chu": "Cộng thêm chi phí phát thải CO2 nếu chặng thuộc cơ chế tính phí carbon."}


@cmd({"tong_chuyen": 1200, "dung_gio_15_phut": 960, "huy": 12, "cham_theo_nguyen_nhan": {"Tàu bay về muộn": 120, "Kỹ thuật": 35, "Thời tiết": 30, "Sân bay, điều hành bay": 45}})
def otp(d):
    """Tỷ lệ đúng giờ (khởi hành trong 15 phút), tỷ lệ hủy, cơ cấu nguyên nhân chậm."""
    t = d["tong_chuyen"]
    need(t > 0, "Không có chuyến")
    out = {"otp_pct": d["dung_gio_15_phut"] / (t - d.get("huy", 0)) * 100, "huy_pct": d.get("huy", 0) / t * 100}
    if d.get("cham_theo_nguyen_nhan"):
        out["nguyen_nhan"] = pareto({"nguyen_nhan": d["cham_theo_nguyen_nhan"]})["xep_hang"]
    out["ghi_chu"] = "Đúng giờ tính trên chuyến đã khai thác; nêu rõ khởi hành hay hạ cánh, ngưỡng 15 phút."
    return out


@cmd({"gio_block": 10500, "so_tau": 3, "so_ngay": 365, "gio_bay": 9200, "so_lan_cat_ha_canh": 4100})
def khai_thac_tau(d):
    """Giờ khai thác bình quân mỗi tàu mỗi ngày (giờ block), tỷ lệ giờ bay trên giờ block, giờ mỗi chặng."""
    u = d["gio_block"] / d["so_tau"] / d["so_ngay"]
    return {"gio_block_moi_tau_ngay": u, "gio_bay_tren_block_pct": pct(d.get("gio_bay", 0), d["gio_block"]),
            "gio_block_moi_chang": d["gio_block"] / d["so_lan_cat_ha_canh"] if d.get("so_lan_cat_ha_canh") else None}


@cmd({"chi_phi_mro": 900, "gio_bay": 9200, "so_chu_ky": 4100, "ngay_nam_dat_ngoai_ke_hoach": 18, "so_tau": 3, "so_ngay": 365})
def mro(d):
    """Chi phí bảo dưỡng trên giờ bay và trên chu kỳ cất hạ cánh; tỷ lệ ngày tàu nằm đất ngoài kế hoạch."""
    return {"tren_gio_bay": d["chi_phi_mro"] / d["gio_bay"], "tren_chu_ky": d["chi_phi_mro"] / d["so_chu_ky"],
            "nam_dat_ngoai_ke_hoach_pct": d.get("ngay_nam_dat_ngoai_ke_hoach", 0) / (d["so_tau"] * d["so_ngay"]) * 100}


@cmd({"doanh_thu_ve": 30, "phu_tro": 4, "hang_hoa": 2, "chi_phi_bien": 22, "chi_phi_co_dinh_phan_bo": 11})
def loi_nhuan_chang(d):
    """Lợi nhuận chặng hai tầng: đóng góp sau chi phí biến đổi (quyết định giữ hay bỏ ngắn hạn) và sau chi phí cố định phân bổ."""
    rev = d["doanh_thu_ve"] + d.get("phu_tro", 0) + d.get("hang_hoa", 0)
    c1 = rev - d["chi_phi_bien"]
    c2 = c1 - d.get("chi_phi_co_dinh_phan_bo", 0)
    return {"doanh_thu": rev, "dong_gop_sau_bien_phi": c1, "loi_nhuan_sau_phan_bo": c2,
            "ket_luan": "giữ" if c2 >= 0 else ("giữ ngắn hạn, xem lại tần suất hoặc tàu" if c1 > 0 else "cân nhắc dừng hoặc tái cấu trúc")}


@cmd({"diem_phat_hanh": 1_000_000, "diem_doi": 620_000, "diem_het_han": 250_000, "gia_tri_diem": 0.0012, "ty_le_khong_dung_uoc_pct": 25})
def diem_thuong(d):
    """Chương trình khách hàng thân thiết: tỷ lệ đổi, tỷ lệ điểm không sử dụng (breakage) và nghĩa vụ điểm còn lại theo giá trị."""
    iss = d["diem_phat_hanh"]
    out_ = iss - d["diem_doi"] - d.get("diem_het_han", 0)
    need(out_ >= 0, "Điểm đổi và hết hạn vượt điểm phát hành")
    br = d.get("ty_le_khong_dung_uoc_pct", 0) / 100
    return {"ty_le_doi_pct": d["diem_doi"] / iss * 100, "ty_le_het_han_pct": d.get("diem_het_han", 0) / iss * 100,
            "diem_con_lai": out_, "nghia_vu_sau_breakage": out_ * (1 - br) * d["gia_tri_diem"]}


@cmd({"gia_mua": 100, "gia_tri_con_lai_cuoi": 40, "chi_phi_von_pct": 8, "so_nam": 12, "tien_thue_nam": 11.5})
def mua_hay_thue(d):
    """So hiện giá chi phí mua tàu (trừ hiện giá giá trị còn lại) với hiện giá tiền thuê khô theo năm."""
    r_ = d["chi_phi_von_pct"] / 100
    n = d["so_nam"]
    buy = d["gia_mua"] - d.get("gia_tri_con_lai_cuoi", 0) / (1 + r_) ** n
    lease = sum(d["tien_thue_nam"] / (1 + r_) ** t for t in range(1, n + 1))
    return {"hien_gia_mua": buy, "hien_gia_thue": lease, "re_hon": "mua" if buy < lease else "thuê",
            "ghi_chu": "Chưa gồm bảo dưỡng dự trữ, thuế, linh hoạt đội bay; giá trị còn lại là giả định lớn nhất."}


@cmd({"khach": 165, "doanh_thu_phu_tro": 1_150_000, "theo_loai": {"Hành lý": 700000, "Chọn chỗ": 250000, "Suất ăn": 200000}})
def phu_tro(d):
    """Doanh thu phụ trợ trên mỗi khách và cơ cấu theo loại dịch vụ."""
    need(d["khach"] > 0, "Số khách phải dương")
    out = {"tren_moi_khach": d["doanh_thu_phu_tro"] / d["khach"]}
    if d.get("theo_loai"):
        t = sum(d["theo_loai"].values())
        out["co_cau_pct"] = {k: v / t * 100 for k, v in d["theo_loai"].items()}
    return out


if __name__ == "__main__":
    main()
