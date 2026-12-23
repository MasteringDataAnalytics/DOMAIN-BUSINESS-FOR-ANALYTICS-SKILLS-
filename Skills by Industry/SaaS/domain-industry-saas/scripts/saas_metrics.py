"""Công cụ tính chỉ số SaaS (domain-industry-saas).

Cách gọi: python3 scripts/saas_metrics.py <lệnh> '<json>'   ·   python3 scripts/saas_metrics.py list
Tỷ lệ nhập dạng số phần trăm (3 nghĩa là 3%). Tiền tệ tùy người dùng, giữ nhất quán. Mặc định theo tháng.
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



@cmd({"mrr_dau_ky": 1000, "moi": 80, "mo_rong": 40, "thu_hep": 15, "roi_bo": 35, "kich_hoat_lai": 5})
def mrr_bridge(d):
    """Cầu MRR: đầu kỳ + mới + mở rộng + kích hoạt lại − thu hẹp − rời bỏ = cuối kỳ; tăng trưởng ròng, Quick Ratio."""
    s = d["mrr_dau_ky"]
    need(s > 0, "MRR đầu kỳ phải dương")
    up = d["moi"] + d["mo_rong"] + d.get("kich_hoat_lai", 0)
    down = d["thu_hep"] + d["roi_bo"]
    e = s + up - down
    return {"mrr_cuoi_ky": e, "tang_truong_rong_pct": (e - s) / s * 100, "quick_ratio": up / down if down else None,
            "ghi_chu": "Quick Ratio từ 4 thường được coi là tăng trưởng hiệu quả ở giai đoạn đầu; so trong cùng quy mô."}


@cmd({"mrr_dau_ky_cua_nhom": 1000, "mo_rong": 60, "thu_hep": 20, "roi_bo": 50, "so_thang": 12})
def nrr_grr(d):
    """NRR và GRR của một nhóm khách hàng đầu kỳ (không tính khách mới)."""
    s = d["mrr_dau_ky_cua_nhom"]
    need(s > 0, "MRR đầu kỳ phải dương")
    need(d["roi_bo"] + d["thu_hep"] <= s, "Phần mất lớn hơn MRR đầu kỳ: kiểm tra dữ liệu")
    nrr = (s + d["mo_rong"] - d["thu_hep"] - d["roi_bo"]) / s * 100
    grr = (s - d["thu_hep"] - d["roi_bo"]) / s * 100
    return {"nrr_pct": nrr, "grr_pct": grr, "ky_thang": d.get("so_thang", 12)}


@cmd({"khach_dau_ky": 800, "khach_roi_bo": 24, "mrr_dau_ky": 1000, "mrr_roi_bo": 28})
def churn(d):
    """Tỷ lệ rời bỏ theo khách hàng và theo doanh thu; đổi tháng sang năm theo lãi kép."""
    lc = d["khach_roi_bo"] / d["khach_dau_ky"]
    out = {"logo_churn_thang_pct": lc * 100, "logo_churn_nam_pct": (1 - (1 - lc) ** 12) * 100}
    if "mrr_dau_ky" in d:
        rc = d["mrr_roi_bo"] / d["mrr_dau_ky"]
        out.update({"revenue_churn_thang_pct": rc * 100, "revenue_churn_nam_pct": (1 - (1 - rc) ** 12) * 100})
    out["ghi_chu"] = "Không nhân tỷ lệ tháng với 12. Khách trả trước theo năm chỉ có thể rời ở kỳ gia hạn: đo theo nhóm đến hạn."
    return out


@cmd({"arpa_thang": 0.5, "bien_gop_pct": 75, "churn_thang_pct": 2.5, "cac": 6})
def ltv(d):
    """LTV = ARPA × Biên gộp / Churn; tỷ lệ LTV/CAC; giới hạn 5 năm để tránh LTV vô lý khi churn rất thấp."""
    c = d["churn_thang_pct"] / 100
    need(c > 0, "Churn phải lớn hơn 0")
    gm = d["arpa_thang"] * d["bien_gop_pct"] / 100
    raw = gm / c
    capped = sum(gm * (1 - c) ** t for t in range(60))
    return {"ltv": raw, "ltv_gioi_han_5_nam": capped, "ltv_tren_cac": raw / d["cac"] if d.get("cac") else None,
            "ltv5_tren_cac": capped / d["cac"] if d.get("cac") else None, "tuoi_tho_binh_quan_thang": 1 / c}


@cmd({"cac": 6, "arpa_thang": 0.5, "bien_gop_pct": 75})
def cac_payback(d):
    """Thời gian hoàn vốn CAC (tháng) = CAC / (ARPA × Biên gộp)."""
    m = d["arpa_thang"] * d["bien_gop_pct"] / 100
    need(m > 0, "Biên gộp mỗi tháng phải dương")
    return {"hoan_von_thang": d["cac"] / m}


@cmd({"arr_moi_rong_quy": 120, "chi_phi_ban_hang_marketing_quy_truoc": 150})
def magic_number(d):
    """Magic Number = ARR ròng tăng thêm trong quý / Chi phí bán hàng và marketing quý trước (nếu nhập MRR quý thì nhân 12)."""
    need(d["chi_phi_ban_hang_marketing_quy_truoc"] > 0, "Chi phí S&M phải dương")
    m = d["arr_moi_rong_quy"] / d["chi_phi_ban_hang_marketing_quy_truoc"]
    return {"magic_number": m, "doc": "trên 0,75: có thể tăng chi; 0,5-0,75: tối ưu kênh; dưới 0,5: xem lại mô hình bán hàng (ngưỡng quốc tế tham khảo)"}


@cmd({"hop_dong": [{"ten": "HĐ1", "gia_tri": 120, "thang_bat_dau": 1, "so_thang": 12}, {"ten": "HĐ2", "gia_tri": 36, "thang_bat_dau": 4, "so_thang": 12}],
      "thang_bao_cao": 6})
def doanh_thu_chua_thuc_hien(d):
    """Tiền thu trước theo hợp đồng: doanh thu ghi nhận lũy kế, số dư doanh thu chưa thực hiện (tài khoản 3387) và RPO tại tháng báo cáo."""
    m = d["thang_bao_cao"]
    rec, bal, rows = 0, 0, []
    for h in d["hop_dong"]:
        months_done = max(0, min(h["so_thang"], m - h["thang_bat_dau"] + 1))
        rv = h["gia_tri"] / h["so_thang"] * months_done
        rec += rv
        bal += h["gia_tri"] - rv
        rows.append({"hop_dong": h["ten"], "da_ghi_nhan": rv, "chua_thuc_hien": h["gia_tri"] - rv})
    return {"theo_hop_dong": rows, "doanh_thu_ghi_nhan_luy_ke": rec, "so_du_chua_thuc_hien": bal,
            "ghi_chu": "Giả định đã thu đủ tiền khi ký. Phần đã ký nhưng chưa thu tiền nằm trong RPO, không nằm trong 3387."}


@cmd({"tang_truong_doanh_thu_pct": 28, "bien_ebitda_pct": 8})
def rule_of_40(d):
    """Rule of 40 = Tăng trưởng doanh thu % + Biên EBITDA (hoặc biên dòng tiền tự do) %."""
    s = d["tang_truong_doanh_thu_pct"] + d["bien_ebitda_pct"]
    return {"diem": s, "dat": s >= 40}


@cmd({"nhom": {"2025-01": [100, 92, 88, 85, 83], "2025-02": [120, 108, 101, 97], "2025-03": [90, 84, 80]}})
def cohort(d):
    """Bảng giữ chân theo nhóm khách bắt đầu cùng tháng (đầu vào là số khách hoặc MRR theo tháng tuổi)."""
    out = {}
    for k, v in d["nhom"].items():
        need(v and v[0] > 0, f"Nhóm {k} phải có giá trị tháng 0 dương")
        out[k] = [x / v[0] * 100 for x in v]
    L = max(len(v) for v in out.values())
    avg = [sum(v[i] for v in out.values() if len(v) > i) / len([v for v in out.values() if len(v) > i]) for i in range(L)]
    return {"giu_chan_pct": out, "binh_quan_theo_thang_tuoi": avg}


@cmd({"gia_niem_yet": 1000, "gia_thuc_te": 780, "so_hop_dong": 50, "ty_le_gia_han_co_ck_pct": 70, "ty_le_gia_han_khong_ck_pct": 80})
def chiet_khau(d):
    """Mức chiết khấu thực tế, doanh thu mất do chiết khấu và so sánh giá trị gia hạn kỳ sau."""
    lp, ap = d["gia_niem_yet"], d["gia_thuc_te"]
    need(lp > 0, "Giá niêm yết phải dương")
    n = d.get("so_hop_dong", 1)
    out = {"chiet_khau_pct": (lp - ap) / lp * 100, "doanh_thu_mat": (lp - ap) * n}
    if "ty_le_gia_han_co_ck_pct" in d:
        out["gia_tri_ky_sau_co_ck"] = ap * n * d["ty_le_gia_han_co_ck_pct"] / 100
        out["gia_tri_ky_sau_khong_ck"] = lp * n * d["ty_le_gia_han_khong_ck_pct"] / 100
    return out


@cmd({"doanh_thu_nam": 120, "so_nhan_vien_binh_quan": 300})
def doanh_thu_moi_nhan_vien(d):
    """Doanh thu (hoặc ARR) trên mỗi nhân viên toàn thời gian bình quân."""
    need(d["so_nhan_vien_binh_quan"] > 0, "Số nhân viên phải dương")
    return {"doanh_thu_moi_nhan_vien": d["doanh_thu_nam"] / d["so_nhan_vien_binh_quan"]}


if __name__ == "__main__":
    main()
