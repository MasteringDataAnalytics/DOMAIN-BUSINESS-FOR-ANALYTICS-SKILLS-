"""Công cụ tính chỉ số ngân hàng bán lẻ (domain-industry-nganhangbanle).

Cách gọi: python3 scripts/bank_metrics.py <lệnh> '<json>'   ·   python3 scripts/bank_metrics.py list
Tỷ lệ phần trăm nhập dạng số phần trăm (8 nghĩa là 8%). Tiền tệ tùy người dùng, giữ nhất quán.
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



@cmd({"thu_nhap_lai": 1200, "chi_phi_lai": 700, "tai_san_sinh_lai_dau_ky": 9500, "tai_san_sinh_lai_cuoi_ky": 10500, "so_thang": 12})
def nim(d):
    """NIM = Thu nhập lãi thuần / Tài sản sinh lãi bình quân, quy về năm."""
    nii = d["thu_nhap_lai"] - d["chi_phi_lai"]
    avg = (d["tai_san_sinh_lai_dau_ky"] + d["tai_san_sinh_lai_cuoi_ky"]) / 2
    need(avg > 0, "Tài sản sinh lãi bình quân phải dương")
    k = 12 / d.get("so_thang", 12)
    return {"nii": nii, "tai_san_sinh_lai_binh_quan": avg, "nim_pct_nam": nii * k / avg * 100,
            "ghi_chu": "Dùng bình quân đầu và cuối kỳ; có số dư bình quân ngày thì thay vào để chính xác hơn."}


@cmd({"nii": 500, "thu_nhap_ngoai_lai": 150, "chi_phi_hoat_dong": 210, "chi_phi_du_phong": 120,
      "thue_suat_pct": 20, "tong_tai_san_binh_quan": 12000, "von_chu_so_huu_binh_quan": 1100})
def roe_tree(d):
    """Chẻ ROE: TOI, CIR, chi phí dự phòng, ROA, đòn bẩy; ROE = ROA × Tài sản / Vốn chủ sở hữu."""
    toi = d["nii"] + d["thu_nhap_ngoai_lai"]
    need(toi > 0, "Tổng thu nhập hoạt động phải dương")
    pbt = toi - d["chi_phi_hoat_dong"] - d["chi_phi_du_phong"]
    pat = pbt * (1 - d.get("thue_suat_pct", 20) / 100)
    roa = pat / d["tong_tai_san_binh_quan"] * 100
    lev = d["tong_tai_san_binh_quan"] / d["von_chu_so_huu_binh_quan"]
    return {"toi": toi, "ty_trong_ngoai_lai_pct": pct(d["thu_nhap_ngoai_lai"], toi),
            "cir_pct": pct(d["chi_phi_hoat_dong"], toi), "du_phong_tren_toi_pct": pct(d["chi_phi_du_phong"], toi),
            "loi_nhuan_truoc_thue": pbt, "loi_nhuan_sau_thue": pat, "roa_pct": roa, "don_bay_lan": lev, "roe_pct": roa * lev}


@cmd({"du_no": {"1": 9000, "2": 400, "3": 120, "4": 80, "5": 150}, "tai_san_bao_dam_khau_tru": {"3": 40, "4": 20, "5": 50},
      "du_phong_hien_co": 260})
def du_phong(d):
    """Dự phòng theo 5 nhóm nợ: cụ thể 0/5/20/50/100% trên dư nợ sau khấu trừ tài sản bảo đảm, chung 0,75% dư nợ nhóm 1-4 (Thông tư 31/2024). NPL, tỷ lệ bao phủ."""
    rate = {"1": 0, "2": 5, "3": 20, "4": 50, "5": 100}
    dn = {k: float(v) for k, v in d["du_no"].items()}
    tsbd = {k: float(v) for k, v in d.get("tai_san_bao_dam_khau_tru", {}).items()}
    cu_the = {}
    for k, v in dn.items():
        need(k in rate, f"Nhóm nợ '{k}' không hợp lệ (1-5)")
        base = max(0.0, v - tsbd.get(k, 0))
        cu_the[k] = base * rate[k] / 100
    chung = 0.0075 * sum(dn.get(k, 0) for k in "1234")
    tong = sum(dn.values())
    npl = sum(dn.get(k, 0) for k in "345")
    out = {"du_phong_cu_the": cu_the, "du_phong_chung": chung, "tong_du_phong_yeu_cau": sum(cu_the.values()) + chung,
           "npl_pct": pct(npl, tong), "nhom2_pct": pct(dn.get("2", 0), tong)}
    if "du_phong_hien_co" in d:
        out["ty_le_bao_phu_no_xau_pct"] = pct(d["du_phong_hien_co"], npl)
        out["thieu_hut_du_phong"] = out["tong_du_phong_yeu_cau"] - d["du_phong_hien_co"]
    out["ghi_chu"] = "Tỷ lệ khấu trừ tài sản bảo đảm theo từng loại tài sản; kiểm lại văn bản hiện hành trước khi dùng cho báo cáo."
    return out


@cmd({"khoan_vay": 2400, "gia_tri_tai_san": 3500, "thu_nhap_thang": 60, "no_khac_tra_thang": 5,
      "lai_suat_pct": 8.5, "ky_han_thang": 300, "kich_ban_lai_suat_pct": [10.5, 12.5]})
def ltv_dti(d):
    """LTV, khoản trả góp tháng, DTI (tổng nghĩa vụ / thu nhập) và DTI khi lãi suất thả nổi tăng."""
    need(d["gia_tri_tai_san"] > 0 and d["thu_nhap_thang"] > 0, "Giá trị tài sản và thu nhập phải dương")
    pay = annuity(d["khoan_vay"], d["lai_suat_pct"], d["ky_han_thang"])
    oth = d.get("no_khac_tra_thang", 0)
    sc = [{"lai_suat_pct": x, "tra_thang": annuity(d["khoan_vay"], x, d["ky_han_thang"]),
           "dti_pct": (annuity(d["khoan_vay"], x, d["ky_han_thang"]) + oth) / d["thu_nhap_thang"] * 100}
          for x in d.get("kich_ban_lai_suat_pct", [])]
    return {"ltv_pct": d["khoan_vay"] / d["gia_tri_tai_san"] * 100, "tra_gop_thang": pay,
            "dti_pct": (pay + oth) / d["thu_nhap_thang"] * 100, "kich_ban": sc}


@cmd({"bien_loi_nhuan_nam": 3.0, "ty_le_giu_chan_pct": 85, "lai_suat_chiet_khau_pct": 12, "so_nam": 10, "cac": 4.0})
def clv_cac(d):
    """CLV = tổng lợi nhuận kỳ vọng chiết khấu theo xác suất giữ chân; tỷ lệ CLV/CAC và số năm hoàn vốn CAC."""
    m, ret, dr, n = d["bien_loi_nhuan_nam"], d["ty_le_giu_chan_pct"] / 100, d["lai_suat_chiet_khau_pct"] / 100, d.get("so_nam", 10)
    need(0 <= ret < 1, "Tỷ lệ giữ chân phải trong khoảng 0-100% (không bằng 100%)")
    clv = sum(m * ret ** t / (1 + dr) ** t for t in range(n))
    cum, pb = 0, None
    for t in range(n):
        cum += m * ret ** t / (1 + dr) ** t
        if pb is None and cum >= d["cac"]:
            pb = t + 1
    return {"clv": clv, "clv_tren_cac": clv / d["cac"] if d["cac"] else None, "hoan_von_cac_nam": pb,
            "ghi_chu": "Ngưỡng tham khảo quốc tế thường nêu CLV/CAC từ 3 lần; so trong cùng phân khúc, cùng kênh."}


@cmd({"ung_ho": 420, "trung_lap": 330, "phan_doi": 250})
def nps(d):
    """NPS = % ủng hộ (9-10) − % phản đối (0-6), kèm khoảng sai số 95%."""
    p, n_, q = d["ung_ho"], d["trung_lap"], d["phan_doi"]
    t = p + n_ + q
    need(t > 0, "Không có người trả lời")
    pp, qq = p / t, q / t
    v = (pp + qq - (pp - qq) ** 2) / t
    return {"nps": (pp - qq) * 100, "so_tra_loi": t, "sai_so_95": 1.96 * math.sqrt(v) * 100}


@cmd({"ma_tran": {"0": {"0": 9400, "1-30": 450, "31-90": 0}, "1-30": {"0": 300, "1-30": 250, "31-90": 150},
                  "31-90": {"0": 20, "1-30": 30, "31-90": 80, "91+": 70}}})
def roll_rate(d):
    """Tỷ lệ chuyển nhóm quá hạn (roll rate) từ ma trận số dư đầu kỳ (dòng) sang cuối kỳ (cột)."""
    out = {}
    for a, row in d["ma_tran"].items():
        tot = sum(row.values())
        need(tot > 0, f"Nhóm {a} không có số dư")
        out[a] = {b: v / tot * 100 for b, v in row.items()}
    return {"roll_rate_pct": out, "ghi_chu": "Đọc theo dòng: số dư ở nhóm đầu kỳ đi đâu ở cuối kỳ. Theo dõi riêng tỷ lệ từ 1-30 ngày sang 31-90 ngày."}


@cmd({"khung": [{"ky": "≤3 tháng", "tai_san": 3000, "no": 4200}, {"ky": "3-12 tháng", "tai_san": 2500, "no": 2600},
                {"ky": "1-5 năm", "tai_san": 3000, "no": 1500}, {"ky": ">5 năm", "tai_san": 1500, "no": 200}],
      "thay_doi_lai_suat_pct": 1.0, "thoi_gian_con_lai_nam": [0.875, 0.625, 0, 0]})
def repricing_gap(d):
    """Chênh lệch định giá lại theo khung kỳ hạn và tác động ước tính lên NII trong 12 tháng khi lãi suất đổi."""
    dr = d["thay_doi_lai_suat_pct"] / 100
    w = d.get("thoi_gian_con_lai_nam", [0.875, 0.625] + [0] * 10)
    rows, cum, dnii = [], 0, 0
    for i, k in enumerate(d["khung"]):
        gap = k["tai_san"] - k["no"]
        cum += gap
        eff = gap * dr * (w[i] if i < len(w) else 0)
        dnii += eff
        rows.append({"ky": k["ky"], "chenh_lech": gap, "luy_ke": cum, "tac_dong_nii": eff})
    return {"khung": rows, "tac_dong_nii_12_thang": dnii,
            "ghi_chu": "Trọng số mặc định là thời gian còn lại trong năm tính từ giữa khung; tiền gửi không kỳ hạn cần giả định hành vi riêng."}


@cmd({"cet1": 80, "von_cap_1_bo_sung": 10, "von_cap_2": 30, "rwa": 950, "bo_dem_bao_toan_pct": 1.25})
def car(d):
    """CET1, vốn cấp 1, CAR so với mức tối thiểu 4,5%, 6%, 8% (Thông tư 14/2025) cộng bộ đệm bảo toàn đang áp dụng."""
    need(d["rwa"] > 0, "Tài sản có rủi ro (RWA) phải dương")
    buf = d.get("bo_dem_bao_toan_pct", 0)
    c1 = d["cet1"] / d["rwa"] * 100
    t1 = (d["cet1"] + d.get("von_cap_1_bo_sung", 0)) / d["rwa"] * 100
    ca = (d["cet1"] + d.get("von_cap_1_bo_sung", 0) + d.get("von_cap_2", 0)) / d["rwa"] * 100
    return {"cet1_pct": c1, "von_cap1_pct": t1, "car_pct": ca,
            "dat_cet1": c1 >= 4.5 + buf, "dat_cap1": t1 >= 6 + buf, "dat_car": ca >= 8 + buf,
            "du_dia_car_diem": ca - 8 - buf, "ghi_chu": "Bộ đệm bảo toàn tăng dần theo lộ trình; nhập mức của năm đang xét."}


@cmd({"bao_dung": 180, "bao_nham": 820, "bo_sot": 45, "giao_dich_hop_le_khong_bao": 98955, "gia_tri_gian_lan_chan": 3.2, "gia_tri_gian_lan_lot": 0.8})
def gian_lan(d):
    """Hiệu quả phát hiện gian lận: độ chính xác cảnh báo, tỷ lệ phát hiện, tỷ lệ báo nhầm trên giao dịch hợp lệ, tỷ lệ chặn theo giá trị."""
    tp, fp, fn, tn = d["bao_dung"], d["bao_nham"], d["bo_sot"], d.get("giao_dich_hop_le_khong_bao", 0)
    out = {"do_chinh_xac_canh_bao_pct": pct(tp, tp + fp), "ty_le_phat_hien_pct": pct(tp, tp + fn),
           "ty_le_bao_nham_pct": pct(fp, fp + tn) if tn else None, "so_bao_nham_moi_ca_dung": fp / tp if tp else None}
    if "gia_tri_gian_lan_chan" in d:
        out["ty_le_chan_theo_gia_tri_pct"] = pct(d["gia_tri_gian_lan_chan"], d["gia_tri_gian_lan_chan"] + d.get("gia_tri_gian_lan_lot", 0))
    return out


@cmd({"khong_ky_han": 260, "co_ky_han": 740, "chi_phi_von_khong_ky_han_pct": 0.5, "chi_phi_von_co_ky_han_pct": 5.2})
def casa(d):
    """Tỷ lệ CASA và chi phí vốn huy động bình quân; mỗi điểm CASA tăng thêm giảm chi phí vốn bao nhiêu."""
    t = d["khong_ky_han"] + d["co_ky_han"]
    need(t > 0, "Tổng tiền gửi bằng 0")
    a, b = d.get("chi_phi_von_khong_ky_han_pct", 0.5), d.get("chi_phi_von_co_ky_han_pct", 5)
    cof = (d["khong_ky_han"] * a + d["co_ky_han"] * b) / t
    return {"casa_pct": d["khong_ky_han"] / t * 100, "chi_phi_von_binh_quan_pct": cof,
            "giam_chi_phi_von_moi_diem_casa_pct": (b - a) / 100}


@cmd({"so_du_dau_ky": 1000, "tra_truoc_han": 18, "tra_theo_lich": 25, "so_thang": 1})
def tra_truoc_han(d):
    """SMM và CPR: tỷ lệ trả trước hạn tháng và quy năm của danh mục cho vay."""
    base = d["so_du_dau_ky"] - d.get("tra_theo_lich", 0)
    need(base > 0, "Số dư sau trả theo lịch phải dương")
    smm = d["tra_truoc_han"] / base / d.get("so_thang", 1)
    return {"smm_pct": smm * 100, "cpr_pct": (1 - (1 - smm) ** 12) * 100}


@cmd({"so_khach": 2_000_000, "khach_hoat_dong_90_ngay": 1_300_000, "so_san_pham": 4_400_000, "khach_so_huu_tu_3_sp": 520_000})
def tham_nhap(d):
    """Tỷ lệ khách hoạt động, số sản phẩm trên khách và tỷ lệ khách sở hữu từ 3 sản phẩm."""
    n = d["so_khach"]
    need(n > 0, "Số khách phải dương")
    return {"ty_le_hoat_dong_pct": pct(d["khach_hoat_dong_90_ngay"], n), "san_pham_moi_khach": d["so_san_pham"] / n,
            "san_pham_moi_khach_hoat_dong": d["so_san_pham"] / d["khach_hoat_dong_90_ngay"] if d.get("khach_hoat_dong_90_ngay") else None,
            "ty_le_tu_3_sp_pct": pct(d.get("khach_so_huu_tu_3_sp", 0), n)}


if __name__ == "__main__":
    main()
