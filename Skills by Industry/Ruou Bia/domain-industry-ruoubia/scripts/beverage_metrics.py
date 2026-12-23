"""Công cụ tính chỉ số ngành rượu bia (domain-industry-ruoubia).

Cách gọi: python3 scripts/beverage_metrics.py <lệnh> '<json>'   ·   python3 scripts/beverage_metrics.py list
Tỷ lệ nhập dạng số phần trăm (65 nghĩa là 65%). Tiền tệ tùy người dùng, giữ nhất quán.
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


TTDB = {2026: 65, 2027: 70, 2028: 75, 2029: 80, 2030: 85, 2031: 90}


@cmd({"gia_tinh_thue_ttdb": 10000, "nam": 2027, "vat_pct": 10, "bien_phan_phoi_pct": [8, 15]})
def gia_ban_thue(d):
    """Giá đến tay người mua qua các lớp thuế: thuế tiêu thụ đặc biệt (bia, rượu từ 20 độ theo lộ trình Luật 66/2025: 65% năm 2026, +5 điểm mỗi năm, 90% năm 2031), VAT, biên các tầng phân phối."""
    base = d["gia_tinh_thue_ttdb"]
    rate = d.get("thue_ttdb_pct", TTDB.get(d.get("nam", 2026)))
    need(rate is not None, "Năm ngoài lộ trình 2026-2031: nhập thue_ttdb_pct")
    ttdb = base * rate / 100
    p = base + ttdb
    vat = p * d.get("vat_pct", 10) / 100
    retail = p + vat
    steps = []
    for m in d.get("bien_phan_phoi_pct", []):
        retail *= 1 + m / 100
        steps.append(retail)
    return {"thue_ttdb_pct": rate, "thue_ttdb": ttdb, "gia_sau_ttdb": p, "vat": vat, "gia_co_vat": p + vat,
            "gia_qua_tung_tang": steps, "ty_trong_thue_trong_gia_cuoi_pct": pct(ttdb + vat, steps[-1] if steps else p + vat),
            "ghi_chu": "Cách xác định giá tính thuế tiêu thụ đặc biệt theo văn bản hiện hành; số ở đây chỉ để ước lượng."}


@cmd({"gia_tinh_thue_2026": 10000, "co_dan_gia": -0.6, "san_luong_2026": 100, "nam_den": 2031, "doanh_nghiep_hap_thu_pct": 30})
def lo_trinh_ttdb(d):
    """Tác động lộ trình thuế tiêu thụ đặc biệt tới giá bán lẻ và sản lượng theo năm, với độ co giãn giá và phần thuế doanh nghiệp tự hấp thụ."""
    b, e, q0 = d["gia_tinh_thue_2026"], d["co_dan_gia"], d["san_luong_2026"]
    absorb = d.get("doanh_nghiep_hap_thu_pct", 0) / 100
    p0 = b * (1 + TTDB[2026] / 100) * 1.1
    rows = []
    for y in range(2026, d.get("nam_den", 2031) + 1):
        p = b * (1 + TTDB[y] / 100) * 1.1
        pass_through = p0 + (p - p0) * (1 - absorb)
        q = q0 * (pass_through / p0) ** e
        rows.append({"nam": y, "thue_pct": TTDB[y], "gia_ban_le": pass_through, "tang_gia_pct": (pass_through / p0 - 1) * 100, "san_luong_uoc": q})
    return {"theo_nam": rows, "ghi_chu": "Độ co giãn là giả định của người dùng; số quốc tế không thay được số đo tại thị trường Việt Nam."}


@cmd({"the_tich_ml": 330, "nong_do_pct": 5, "so_don_vi": 24})
def don_vi_con(d):
    """Quy đổi sang gam ethanol, đơn vị cồn chuẩn (10 g) và lít cồn nguyên chất; dùng khi so bia với rượu mạnh."""
    g = d["the_tich_ml"] * d["nong_do_pct"] / 100 * 0.789
    n = d.get("so_don_vi", 1)
    return {"gam_ethanol_moi_don_vi": g, "don_vi_con_chuan_moi_don_vi": g / 10, "tong_don_vi_con": g / 10 * n,
            "lit_con_nguyen_chat": d["the_tich_ml"] * d["nong_do_pct"] / 100 / 1000 * n,
            "hectolit_san_pham": d["the_tich_ml"] * n / 100000}


@cmd({"the_tich_ban_dau_l": 1000, "hao_hut_nam_pct": 2.5, "so_nam": 6, "chi_phi_luu_kho_nam": 50, "lai_suat_von_pct": 9, "gia_tri_ban_dau": 8000})
def u_thung(d):
    """Ủ trong thùng: thể tích còn lại sau hao hụt bay hơi, chi phí lưu kho và chi phí vốn tính trên mỗi lít còn lại."""
    v, h, n = d["the_tich_ban_dau_l"], d["hao_hut_nam_pct"] / 100, d["so_nam"]
    left = v * (1 - h) ** n
    storage = d.get("chi_phi_luu_kho_nam", 0) * n
    capital = d.get("gia_tri_ban_dau", 0) * ((1 + d.get("lai_suat_von_pct", 0) / 100) ** n - 1)
    tot = d.get("gia_tri_ban_dau", 0) + storage + capital
    return {"the_tich_con_lai_l": left, "hao_hut_luy_ke_pct": (1 - left / v) * 100, "chi_phi_luu_kho": storage,
            "chi_phi_von": capital, "gia_von_moi_lit_con_lai": tot / left if left else None}


@cmd({"gio_ke_hoach": 160, "gio_dung": 22, "toc_do_thiet_ke_chai_gio": 30000, "san_luong_thuc_te": 3600000, "chai_loi": 54000})
def oee(d):
    """OEE dây chuyền chiết rót = Khả dụng × Hiệu suất × Chất lượng."""
    run = d["gio_ke_hoach"] - d["gio_dung"]
    need(run > 0, "Giờ chạy phải dương")
    a = run / d["gio_ke_hoach"]
    p = d["san_luong_thuc_te"] / (run * d["toc_do_thiet_ke_chai_gio"])
    need(p <= 1.05, "Hiệu suất vượt 100%: kiểm tra tốc độ thiết kế hoặc sản lượng")
    q = (d["san_luong_thuc_te"] - d["chai_loi"]) / d["san_luong_thuc_te"]
    return {"kha_dung_pct": a * 100, "hieu_suat_pct": p * 100, "chat_luong_pct": q * 100, "oee_pct": a * p * q * 100}


@cmd({"bao_bi": {"nhôm": 1200, "thủy tinh": 3000}, "ty_le_tai_che_pct": {"nhôm": 22, "thủy tinh": 15}, "don_gia_dong_gop": {"nhôm": 0, "thủy tinh": 0}})
def epr(d):
    """Nghĩa vụ tái chế theo trách nhiệm mở rộng của nhà sản xuất (Nghị định 05/2025): khối lượng phải tái chế theo loại bao bì và số tiền nếu chọn đóng góp."""
    out = {}
    for k, v in d["bao_bi"].items():
        rate = d.get("ty_le_tai_che_pct", {}).get(k)
        need(rate is not None, f"Thiếu tỷ lệ tái chế cho '{k}'")
        must = v * rate / 100
        out[k] = {"phai_tai_che": must, "tien_dong_gop_neu_chon": must * d.get("don_gia_dong_gop", {}).get(k, 0)}
    return {"theo_bao_bi": out, "ghi_chu": "Đơn giá đóng góp do cơ quan có thẩm quyền công bố; nhập mức hiện hành."}


@cmd({"kenh": [{"ten": "Nhà hàng, quán", "doanh_thu": 600, "gia_von": 330, "chi_phi_kenh": 140},
               {"ten": "Siêu thị, cửa hàng", "doanh_thu": 350, "gia_von": 210, "chi_phi_kenh": 45},
               {"ten": "Thương mại điện tử", "doanh_thu": 50, "gia_von": 30, "chi_phi_kenh": 12}]})
def bien_kenh(d):
    """Biên đóng góp theo kênh sau giá vốn và chi phí kênh (chiết khấu, trưng bày, hỗ trợ điểm bán, vận chuyển)."""
    rows = []
    for k in d["kenh"]:
        c = k["doanh_thu"] - k["gia_von"] - k.get("chi_phi_kenh", 0)
        rows.append({"kenh": k["ten"], "dong_gop": c, "bien_dong_gop_pct": pct(c, k["doanh_thu"])})
    tot = sum(k["doanh_thu"] for k in d["kenh"])
    for x, k in zip(rows, d["kenh"]):
        x["ty_trong_doanh_thu_pct"] = pct(k["doanh_thu"], tot)
    return {"theo_kenh": sorted(rows, key=lambda x: -x["bien_dong_gop_pct"])}


@cmd({"chi_phi": 500, "doanh_thu_tang_them": 2200, "bien_gop_pct": 35})
def roi_marketing(d):
    """ROI marketing theo lợi nhuận gộp tăng thêm (không theo doanh thu)."""
    g = d["doanh_thu_tang_them"] * d["bien_gop_pct"] / 100
    return {"loi_nhuan_gop_tang_them": g, "roi_pct": (g - d["chi_phi"]) / d["chi_phi"] * 100, "doanh_thu_tren_chi_phi": d["doanh_thu_tang_them"] / d["chi_phi"]}


@cmd({"gia_truoc": 20000, "gia_sau": 22000, "luong_truoc": 1000, "luong_sau": 930})
def co_dan_gia(d):
    """Độ co giãn của cầu theo giá (công thức điểm giữa) từ hai quan sát."""
    dq = (d["luong_sau"] - d["luong_truoc"]) / ((d["luong_sau"] + d["luong_truoc"]) / 2)
    dp = (d["gia_sau"] - d["gia_truoc"]) / ((d["gia_sau"] + d["gia_truoc"]) / 2)
    need(dp != 0, "Giá không đổi")
    return {"co_dan": dq / dp, "ghi_chu": "Hai điểm dữ liệu dễ lẫn yếu tố mùa vụ, khuyến mãi: so cùng kỳ, cùng kênh."}


if __name__ == "__main__":
    main()
