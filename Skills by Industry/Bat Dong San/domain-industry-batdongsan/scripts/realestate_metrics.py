"""Công cụ tính chỉ số bất động sản (domain-industry-batdongsan).

Cách gọi: python3 scripts/realestate_metrics.py <lệnh> '<json>'   ·   python3 scripts/realestate_metrics.py list
Tỷ lệ nhập dạng số phần trăm. Tiền tệ tùy người dùng (thường tỷ đồng), giữ nhất quán.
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



@cmd({"gdv": 5000, "chi_phi_dat": 1300, "chi_phi_xay_dung": 1900, "chi_phi_ban_hang_quan_ly": 400, "chi_phi_von": 350,
      "dong_tien_nam": [-1500, -900, 400, 1600, 1900, 800]})
def hieu_qua_du_an(d):
    """Lợi nhuận dự án, biên trên GDV, biên trên chi phí và IRR, NPV từ dòng tiền theo năm."""
    cost = d["chi_phi_dat"] + d["chi_phi_xay_dung"] + d.get("chi_phi_ban_hang_quan_ly", 0) + d.get("chi_phi_von", 0)
    prof = d["gdv"] - cost
    out = {"tong_chi_phi": cost, "loi_nhuan": prof, "bien_tren_gdv_pct": pct(prof, d["gdv"]), "bien_tren_chi_phi_pct": pct(prof, cost)}
    if d.get("dong_tien_nam"):
        f = d["dong_tien_nam"]
        i = irr(f)
        out.update({"irr_pct": None if i is None else i * 100, "npv_12pct": npv(0.12, f), "dinh_von_am": min(sum(f[:k + 1]) for k in range(len(f)))})
    return out


@cmd({"gdv": 5000, "chi_phi_xay_dung": 1900, "chi_phi_khac": 750, "loi_nhuan_muc_tieu_pct_gdv": 18})
def gia_dat_toi_da(d):
    """Giá đất tối đa có thể trả (phương pháp thặng dư) = GDV − Chi phí phát triển − Lợi nhuận mục tiêu."""
    t = d["gdv"] * d["loi_nhuan_muc_tieu_pct_gdv"] / 100
    m = d["gdv"] - d["chi_phi_xay_dung"] - d.get("chi_phi_khac", 0) - t
    return {"gia_dat_toi_da": m, "loi_nhuan_muc_tieu": t,
            "ghi_chu": "Dùng làm trần trước phiên đấu giá hoặc khi mua lại dự án; chi phí vốn của thời gian pháp lý thuộc chi_phi_khac."}


@cmd({"gdv": 5000, "chi_phi": 3950, "kich_ban": {"giá -10%": {"gdv_pct": -10}, "xây dựng +8%": {"chi_phi_pct": 8}, "cả hai": {"gdv_pct": -10, "chi_phi_pct": 8}}})
def do_nhay(d):
    """Độ nhạy lợi nhuận và biên dự án theo kịch bản giá bán và chi phí."""
    base = d["gdv"] - d["chi_phi"]
    rows = {"cơ sở": {"loi_nhuan": base, "bien_pct": pct(base, d["gdv"])}}
    for k, v in d["kich_ban"].items():
        g = d["gdv"] * (1 + v.get("gdv_pct", 0) / 100)
        c = d["chi_phi"] * (1 + v.get("chi_phi_pct", 0) / 100)
        rows[k] = {"loi_nhuan": g - c, "bien_pct": pct(g - c, g), "thay_doi_so_co_so_pct": pct(g - c - base, abs(base))}
    return {"kich_ban": rows}


@cmd({"can_mo_ban": 600, "can_ban_duoc": 210, "so_thang": 3, "ton_dau_ky": 900, "ban_trong_ky": 210})
def hap_thu(d):
    """Tỷ lệ hấp thụ trên số mở bán, tốc độ bán mỗi tháng và số tháng tồn kho ở tốc độ hiện tại (tồn đầu kỳ đã gồm hàng mở bán trong kỳ)."""
    need(d["can_ban_duoc"] <= d["can_mo_ban"], "Số căn bán vượt số mở bán: kiểm tra phạm vi")
    sp = d["can_ban_duoc"] / d.get("so_thang", 1)
    out = {"ty_le_hap_thu_pct": d["can_ban_duoc"] / d["can_mo_ban"] * 100, "ban_moi_thang": sp}
    if "ton_dau_ky" in d:
        left = d["ton_dau_ky"] - d["ban_trong_ky"]
        out.update({"ton_cuoi_ky": left, "so_thang_ton_kho": left / sp if sp else None})
    return out


@cmd({"gia_niem_yet": 5.0, "chiet_khau_pct": [5, 2], "qua_tang": 0.05, "ho_tro_lai_suat": 0.12, "lich_thanh_toan": [[0, 0.3], [12, 0.3], [24, 0.4]], "lai_chiet_khau_pct": 10})
def gia_thuc_thu(d):
    """Giá thực thu một căn: niêm yết trừ chiết khấu lũy tiến, quà, hỗ trợ lãi suất, rồi quy về hiện giá theo lịch thanh toán (tháng, tỷ lệ)."""
    p = d["gia_niem_yet"]
    for c in d.get("chiet_khau_pct", []):
        p *= 1 - c / 100
    p -= d.get("qua_tang", 0) + d.get("ho_tro_lai_suat", 0)
    sch = d.get("lich_thanh_toan", [[0, 1]])
    need(abs(sum(x[1] for x in sch) - 1) < 1e-6, "Lịch thanh toán phải cộng đủ 100%")
    m = d.get("lai_chiet_khau_pct", 10) / 100 / 12
    pv = sum(p * w / (1 + m) ** t for t, w in sch)
    return {"gia_sau_uu_dai": p, "hien_gia_thuc_thu": pv, "giam_so_niem_yet_pct": (1 - pv / d["gia_niem_yet"]) * 100}


@cmd({"can": [{"ma": "A-1203", "thang_tuoi": 4}, {"ma": "B-0805", "thang_tuoi": 14}, {"ma": "C-1501", "thang_tuoi": 27}, {"ma": "A-0302", "thang_tuoi": 9}],
      "nguong_thang": [6, 12, 24]})
def tuoi_ton_kho(d):
    """Phân bố tồn kho theo tuổi (tháng kể từ khi đủ điều kiện bán)."""
    th = d.get("nguong_thang", [6, 12, 24])
    lab = [f"≤{th[0]}"] + [f"{th[i]}-{th[i+1]}" for i in range(len(th) - 1)] + [f">{th[-1]}"]
    cnt = dict.fromkeys(lab, 0)
    for c in d["can"]:
        a = c["thang_tuoi"]
        idx = next((i for i, t in enumerate(th) if a <= t), len(th))
        cnt[lab[idx]] += 1
    n = len(d["can"])
    return {"so_can": cnt, "ty_trong_pct": {k: v / n * 100 for k, v in cnt.items()}, "tuoi_binh_quan": sum(c["thang_tuoi"] for c in d["can"]) / n}


@cmd({"den_han": 820, "da_thu": 690, "qua_han_theo_tuoi": {"1-30": 70, "31-90": 40, ">90": 20}})
def thu_tien(d):
    """Tỷ lệ thu đúng hạn và cơ cấu công nợ quá hạn của khách mua theo tuổi."""
    need(d["den_han"] > 0, "Tiền đến hạn phải dương")
    od = d.get("qua_han_theo_tuoi", {})
    t = sum(od.values())
    return {"ty_le_thu_pct": d["da_thu"] / d["den_han"] * 100, "qua_han": t,
            "co_cau_qua_han_pct": {k: v / t * 100 for k, v in od.items()} if t else {},
            "kiem_tra": d["den_han"] - d["da_thu"] - t}


@cmd({"khoan_vay": 3.0, "gia_tri_tai_san": 4.5, "thu_nhap_thang": 0.075, "lai_suat_uu_dai_pct": 6.5, "thang_uu_dai": 24,
      "lai_suat_tha_noi_pct": 11.5, "ky_han_thang": 300})
def kha_nang_tra(d):
    """LTV và DSR của người mua trong giai đoạn ưu đãi và sau khi lãi suất thả nổi (sốc khi hết ưu đãi)."""
    a1 = annuity(d["khoan_vay"], d["lai_suat_uu_dai_pct"], d["ky_han_thang"])
    i = d["lai_suat_uu_dai_pct"] / 100 / 12
    bal = d["khoan_vay"] * (1 + i) ** d["thang_uu_dai"] - a1 * (((1 + i) ** d["thang_uu_dai"] - 1) / i if i else d["thang_uu_dai"])
    a2 = annuity(bal, d["lai_suat_tha_noi_pct"], d["ky_han_thang"] - d["thang_uu_dai"])
    return {"ltv_pct": d["khoan_vay"] / d["gia_tri_tai_san"] * 100, "tra_thang_uu_dai": a1, "dsr_uu_dai_pct": a1 / d["thu_nhap_thang"] * 100,
            "du_no_khi_het_uu_dai": bal, "tra_thang_tha_noi": a2, "dsr_tha_noi_pct": a2 / d["thu_nhap_thang"] * 100, "tang_tra_thang_pct": (a2 / a1 - 1) * 100}


@cmd({"tien_thue_tiem_nang": 120, "ty_le_trong_pct": 12, "thu_khac": 6, "chi_phi_van_hanh": 30, "ty_suat_von_hoa_pct": 7.5})
def noi_cap_rate(d):
    """NOI = Doanh thu thuê thực tế + thu khác − chi phí vận hành; giá trị tài sản = NOI / tỷ suất vốn hóa; độ nhạy ±0,5 điểm."""
    egi = d["tien_thue_tiem_nang"] * (1 - d["ty_le_trong_pct"] / 100) + d.get("thu_khac", 0)
    noi = egi - d["chi_phi_van_hanh"]
    c = d["ty_suat_von_hoa_pct"] / 100
    return {"doanh_thu_hieu_dung": egi, "noi": noi, "bien_noi_pct": pct(noi, egi), "gia_tri": noi / c,
            "gia_tri_cap_rate_tang_0_5": noi / (c + 0.005), "gia_tri_cap_rate_giam_0_5": noi / (c - 0.005)}


@cmd({"hop_dong": [{"khach": "K1", "tien_thue_nam": 30, "nam_con_lai": 1.5}, {"khach": "K2", "tien_thue_nam": 50, "nam_con_lai": 4},
                   {"khach": "K3", "tien_thue_nam": 20, "nam_con_lai": 0.6}]})
def wale(d):
    """WALE theo tiền thuê, tỷ trọng tiền thuê đáo hạn trong 12 và 24 tháng, khách thuê lớn nhất."""
    t = sum(h["tien_thue_nam"] for h in d["hop_dong"])
    need(t > 0, "Tổng tiền thuê bằng 0")
    w = sum(h["tien_thue_nam"] * h["nam_con_lai"] for h in d["hop_dong"]) / t
    big = max(d["hop_dong"], key=lambda h: h["tien_thue_nam"])
    return {"wale_nam": w, "dao_han_12_thang_pct": sum(h["tien_thue_nam"] for h in d["hop_dong"] if h["nam_con_lai"] <= 1) / t * 100,
            "dao_han_24_thang_pct": sum(h["tien_thue_nam"] for h in d["hop_dong"] if h["nam_con_lai"] <= 2) / t * 100,
            "khach_lon_nhat": big["khach"], "ty_trong_khach_lon_nhat_pct": big["tien_thue_nam"] / t * 100}


@cmd({"so_phong": 300, "so_dem": 30, "dem_phong_da_ban": 6300, "doanh_thu_phong": 9.45, "cam_ket_chi_tra_nguoi_mua": 2.2, "loi_nhuan_hoat_dong_gop": 1.9})
def khach_san(d):
    """Công suất phòng, ADR, RevPAR và hệ số phủ cam kết lợi nhuận với người mua căn hộ khách sạn (GOP / cam kết)."""
    avail = d["so_phong"] * d["so_dem"]
    need(d["dem_phong_da_ban"] <= avail, "Đêm phòng bán vượt đêm phòng sẵn có")
    out = {"cong_suat_pct": d["dem_phong_da_ban"] / avail * 100, "adr": d["doanh_thu_phong"] / d["dem_phong_da_ban"], "revpar": d["doanh_thu_phong"] / avail}
    if d.get("cam_ket_chi_tra_nguoi_mua"):
        out["he_so_phu_cam_ket"] = d.get("loi_nhuan_hoat_dong_gop", 0) / d["cam_ket_chi_tra_nguoi_mua"]
    return out


@cmd({"dao_han_theo_quy": {"Q1/27": 1200, "Q2/27": 800, "Q3/27": 2100, "Q4/27": 600}, "tien_va_tuong_duong": 900,
      "dong_tien_hoat_dong_quy": 350, "han_muc_chua_dung": 500})
def dao_han_no(d):
    """Hệ số phủ đáo hạn lũy kế theo quý = (tiền + dòng tiền hoạt động lũy kế + hạn mức) / nợ đến hạn lũy kế; quý đầu tiên thiếu hụt."""
    cash = d["tien_va_tuong_duong"] + d.get("han_muc_chua_dung", 0)
    rows, due, first = [], 0, None
    for i, (q, v) in enumerate(d["dao_han_theo_quy"].items(), 1):
        due += v
        avail = cash + d.get("dong_tien_hoat_dong_quy", 0) * i
        cov = avail / due if due else None
        rows.append({"quy": q, "den_han_luy_ke": due, "nguon_luy_ke": avail, "he_so_phu": cov})
        if first is None and cov is not None and cov < 1:
            first = q
    return {"theo_quy": rows, "quy_thieu_hut_dau_tien": first}


@cmd({"von_da_dau_tu": 2000, "lai_suat_pct": 10, "so_thang_cham": 14})
def cham_phap_ly(d):
    """Chi phí vốn của thời gian chậm pháp lý = Vốn đã đầu tư × Lãi suất × Số tháng chậm / 12."""
    return {"chi_phi_cham": d["von_da_dau_tu"] * d["lai_suat_pct"] / 100 * d["so_thang_cham"] / 12}


@cmd({"gia_ban": 5.0, "tien_coc": 0.4})
def kiem_tra_dat_coc(d):
    """Kiểm tra tiền đặt cọc nhà ở hình thành trong tương lai không quá 5% giá bán (Luật Kinh doanh bất động sản 2023)."""
    r_ = d["tien_coc"] / d["gia_ban"] * 100
    return {"ty_le_coc_pct": r_, "dat": r_ <= 5, "ghi_chu": "Thông tin tham khảo; xác nhận tại văn bản gốc và điều kiện dự án."}


if __name__ == "__main__":
    main()
