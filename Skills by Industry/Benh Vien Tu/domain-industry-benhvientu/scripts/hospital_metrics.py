"""Công cụ tính chỉ số bệnh viện tư, chuỗi phòng khám (domain-industry-benhvientu).

Cách gọi: python3 scripts/hospital_metrics.py <lệnh> '<json>'   ·   python3 scripts/hospital_metrics.py list
Tỷ lệ nhập dạng số phần trăm. Tiền tệ tùy người dùng (thường triệu hoặc tỷ đồng), giữ nhất quán trong một lần gọi.
Ví dụ mẫu là số giả định của Hệ thống Bệnh viện Minh Họa, không phải số bệnh viện thật.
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


def payback(flows):
    """Số kỳ hoàn vốn (nội suy tuyến tính); None nếu không hoàn vốn."""
    cum = 0
    for i, cf in enumerate(flows):
        prev = cum
        cum += cf
        if i > 0 and prev < 0 <= cum:
            return i - 1 + (-prev / cf if cf else 0)
    return None


@cmd({"ky_truoc": [{"ten": "Mổ lớn", "luong": 400, "gia": 42}, {"ten": "Nội khoa", "luong": 1400, "gia": 12.7}],
      "ky_nay": [{"ten": "Mổ lớn", "luong": 360, "gia": 44}, {"ten": "Nội khoa", "luong": 1440, "gia": 14}]})
def gia_luong_co_cau(d):
    """Tách thay đổi doanh thu nội trú thành phần số ca, cơ cấu ca bệnh và doanh thu mỗi ca trong từng nhóm bệnh ('luong' là số ca, 'gia' là doanh thu mỗi ca)."""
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
            "doanh_thu_moi_ca_truoc": p0avg, "doanh_thu_moi_ca_nay": pct(rev1, q1) / 100 if q1 else None,
            "ghi_chu": "Phần giá gồm cả đổi giá và đổi số dịch vụ mỗi ca; muốn tách tiếp thì cần giá từng dịch vụ. Nhóm bệnh mới ở kỳ này không có phần giá."}


@cmd({"gia_tri": {"Tiền túi": 40.5, "BHYT": 22.5, "Bảo hiểm tư nhân": 18, "Doanh nghiệp": 9}})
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


@cmd({"nguyen_nhan": {"Sai điều kiện thuốc, vật tư": 240, "Trùng, vượt định mức": 170, "Thiếu chữ ký, chỉ định": 120, "Sai mã bệnh": 90, "Ngày giường": 50, "Khác": 30}})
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


@cmd({"buoc": [["Có chỉ định nhập viện", 2640], ["Được tư vấn chi phí", 2350], ["Đồng ý điều trị", 1980], ["Nhập viện", 1800]]})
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


@cmd({"dong_tien": [-45, 9, 13, 16, 17, 17], "lai_suat_chiet_khau_pct": 12})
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


def wilson(x, n, z=1.96):
    """Khoảng tin cậy 95% của một tỷ lệ (Wilson), dùng được khi số ca nhỏ."""
    p = x / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h) * 100, min(1.0, c + h) * 100


@cmd({"ky_truoc": {"Nhi": 11000, "Sản phụ khoa": 11740, "Nội": 20000}, "ky_nay": {"Nhi": 12320, "Sản phụ khoa": 10800, "Nội": 20800}})
def luot_kham(d):
    """Tăng trưởng lượt khám và đóng góp (điểm %) của từng chuyên khoa; tách tổng tăng và tổng giảm. PT 01."""
    a, b = d["ky_truoc"], d["ky_nay"]
    t0, t1 = sum(a.values()), sum(b.values())
    need(t0 > 0, "Kỳ trước không có lượt khám")
    ks = sorted(set(a) | set(b), key=lambda k: b.get(k, 0) - a.get(k, 0))
    ct = [{"chuyen_khoa": k, "thay_doi": b.get(k, 0) - a.get(k, 0), "tang_truong_pct": None if not a.get(k) else (b.get(k, 0) / a[k] - 1) * 100,
           "dong_gop_diem_pct": (b.get(k, 0) - a.get(k, 0)) / t0 * 100} for k in ks]
    return {"tong_truoc": t0, "tong_nay": t1, "tang_truong_pct": (t1 / t0 - 1) * 100, "chi_tiet": ct,
            "tong_phan_giam": sum(x["thay_doi"] for x in ct if x["thay_doi"] < 0), "tong_phan_tang": sum(x["thay_doi"] for x in ct if x["thay_doi"] > 0)}


@cmd({"nhan_to_1": [58365, 60000], "nhan_to_2": [3.24, 3.0], "he_so": 0.01, "ten": ["Lượt khám", "Tỷ lệ chuyển nội trú (%)"]})
def tach_hai_nhan_to(d):
    """Kết quả = nhân tố 1 × nhân tố 2 (× hệ số): tách thay đổi do từng nhân tố, ví dụ ca nội trú = lượt khám × tỷ lệ chuyển. PT 04."""
    (a0, a1), (b0, b1), k = d["nhan_to_1"], d["nhan_to_2"], d.get("he_so", 1)
    t = d.get("ten", ["nhan_to_1", "nhan_to_2"])
    return {"truoc": a0 * b0 * k, "nay": a1 * b1 * k, "thay_doi": (a1 * b1 - a0 * b0) * k,
            "do_" + t[0]: (a1 - a0) * b0 * k, "do_" + t[1]: a1 * (b1 - b0) * k,
            "ghi_chu": "Nhân tố 1 tính ở mức cũ của nhân tố 2, nhân tố 2 tính ở mức mới của nhân tố 1, nên hai phần cộng đúng bằng tổng thay đổi."}


@cmd({"luot_hen": 24000, "khong_den": 2712, "huy_truoc": 900, "ty_le_lap_lai_pct": 40, "doanh_thu_moi_luot": 0.75})
def khong_den(d):
    """Tỷ lệ không đến khám, khung giờ còn trống sau khi lấp và doanh thu bỏ lỡ (ước tính trần). PT 02."""
    n, x = d["luot_hen"], d["khong_den"]
    need(n > 0, "Số lượt hẹn đến kỳ phải lớn hơn 0")
    need(x + d.get("huy_truoc", 0) <= n, "Không đến cộng hủy trước lớn hơn số lượt hẹn: kiểm tra trạng thái lịch hẹn")
    trong = x * (1 - d.get("ty_le_lap_lai_pct", 0) / 100)
    return {"ty_le_khong_den_pct": x / n * 100, "ty_le_huy_truoc_pct": d.get("huy_truoc", 0) / n * 100, "khung_gio_con_trong": trong,
            "doanh_thu_bo_lo_uoc_tinh": trong * d["doanh_thu_moi_luot"], "ghi_chu": "Ước tính trần: một phần người bệnh sẽ hẹn lại."}


@cmd({"buoc": [["Thủ tục", 26, "cho"], ["Chờ khám", 32, "cho"], ["Chờ cận lâm sàng, kết quả", 50, "cho"], ["Khám và làm cận lâm sàng", 37, "phuc_vu"]]})
def hanh_trinh(d):
    """Thời gian hành trình khám, tỷ lệ thời gian được phục vụ và điểm nghẽn (mỗi bước: tên, phút, 'cho' hoặc 'phuc_vu'). PT 03."""
    s = d["buoc"]
    need(all(x[2] in ("cho", "phuc_vu") for x in s), "Loại bước phải là 'cho' hoặc 'phuc_vu'")
    tot = sum(x[1] for x in s)
    need(tot > 0, "Tổng thời gian bằng 0")
    pv = sum(x[1] for x in s if x[2] == "phuc_vu")
    cho = [x for x in s if x[2] == "cho"]
    return {"tong_phut": tot, "phut_phuc_vu": pv, "phut_cho_va_thu_tuc": tot - pv, "ty_le_co_gia_tri_pct": pv / tot * 100,
            "diem_nghen": max(cho, key=lambda x: x[1])[0] if cho else None}


@cmd({"co_so": [{"ten": "Cơ sở 1", "giuong_ke_hoach": 200, "giuong_mo": 200, "ngay_dieu_tri": 4920}, {"ten": "Cơ sở 2", "giuong_ke_hoach": 120, "giuong_mo": 90, "ngay_dieu_tri": 1980}], "so_ngay": 30})
def cong_suat_giuong(d):
    """Công suất giường từng cơ sở và toàn hệ thống theo hai mẫu số: giường kế hoạch và giường mở thực tế. PT 05."""
    n = d["so_ngay"]
    out = []
    for c in d["co_so"]:
        m = c.get("giuong_mo", c["giuong_ke_hoach"])
        need(m > 0 and n > 0, "Số giường và số ngày phải lớn hơn 0")
        out.append({"ten": c["ten"], "tren_giuong_ke_hoach_pct": c["ngay_dieu_tri"] / (c["giuong_ke_hoach"] * n) * 100,
                    "tren_giuong_mo_pct": c["ngay_dieu_tri"] / (m * n) * 100, "giuong_trong_binh_quan": m - c["ngay_dieu_tri"] / n})
    k = sum(c["giuong_ke_hoach"] for c in d["co_so"]) * n
    m = sum(c.get("giuong_mo", c["giuong_ke_hoach"]) for c in d["co_so"]) * n
    t = sum(c["ngay_dieu_tri"] for c in d["co_so"])
    canh = [c["ten"] for c in out if c["tren_giuong_mo_pct"] > 100]
    return {"co_so": out, "toan_he_thong": {"tren_giuong_ke_hoach_pct": t / k * 100, "tren_giuong_mo_pct": t / m * 100},
            "vuot_100_pct": canh, "ghi_chu": "Vượt 100% thường là nằm ghép, giường kê thêm chưa cập nhật hoặc đếm trùng ngày ra và ngày vào."}


@cmd({"nhom": [{"ten": "Mổ lấy thai", "so_ca": 220, "ngay_hien_tai": 4.6, "muc_tieu": 4.0}, {"ten": "Mổ ruột thừa", "so_ca": 60, "ngay_hien_tai": 3.4, "muc_tieu": 2.8},
               {"ten": "Viêm phổi trẻ em", "so_ca": 90, "ngay_hien_tai": 5.2, "muc_tieu": 5.0}, {"ten": "Thay khớp gối", "so_ca": 25, "ngay_hien_tai": 8.1, "muc_tieu": 6.5}], "so_ngay": 30})
def ngay_dieu_tri(d):
    """Ngày điều trị trung bình theo nhóm bệnh, giường-ngày tiết kiệm nếu đạt mục tiêu và số giường tương đương. PT 06."""
    g = d["nhom"]
    ca = sum(x["so_ca"] for x in g)
    need(ca > 0, "Không có ca ra viện")
    ct = [{"ten": x["ten"], "giuong_ngay_tiet_kiem": max(0, x["ngay_hien_tai"] - x["muc_tieu"]) * x["so_ca"]} for x in g]
    tk = sum(x["giuong_ngay_tiet_kiem"] for x in ct)
    return {"ngay_dieu_tri_binh_quan": sum(x["so_ca"] * x["ngay_hien_tai"] for x in g) / ca, "chi_tiet": sorted(ct, key=lambda x: -x["giuong_ngay_tiet_kiem"]),
            "tong_giuong_ngay_tiet_kiem": tk, "giuong_tuong_duong_moi_ngay": tk / d.get("so_ngay", 30),
            "ghi_chu": "Chỉ so trong cùng nhóm bệnh và mức độ nặng; mục tiêu do bác sĩ chốt."}


@cmd({"gio_mo_phong": 1560, "trong_lich": 312, "bat_dau_muon": 156, "chuyen_ca": 234, "gio_moi_ca": 2})
def phong_mo(d):
    """Hiệu suất phòng mổ, cơ cấu giờ mất và số ca thêm được nếu giảm một nửa chậm trễ đầu ngày. PT 07."""
    m = d["gio_mo_phong"]
    mat = {k: d.get(k, 0) for k in ("trong_lich", "bat_dau_muon", "chuyen_ca")}
    co_ca = m - sum(mat.values())
    need(m > 0 and co_ca >= 0, "Giờ mất lớn hơn giờ mở phòng: kiểm tra giờ trực cấp cứu có bị tính lẫn không")
    return {"gio_co_ca_mo": co_ca, "hieu_suat_pct": co_ca / m * 100, "co_cau_gio_mat_pct": {k: v / m * 100 for k, v in mat.items()},
            "ca_them_neu_giam_nua_bat_dau_muon": mat["bat_dau_muon"] / 2 / d.get("gio_moi_ca", 2)}


@cmd({"may": [{"ten": "MRI cơ sở 1", "gio_hoat_dong": 300, "ca_moi_gio": 1.5, "gio_hong": 6, "ca": [["Thường", 260, 1.0], ["Có tiêm thuốc", 65, 1.6]]},
              {"ten": "MRI cơ sở 2", "gio_hoat_dong": 260, "ca_moi_gio": 1.5, "gio_hong": 0, "ca": [["Thường", 85, 1.0], ["Có tiêm thuốc", 15, 1.6]]}]})
def may_chan_doan(d):
    """Hiệu suất máy theo ca quy đổi (số ca × hệ số thời lượng) và tỷ lệ sẵn sàng. PT 08."""
    out = []
    for m in d["may"]:
        nl = m["gio_hoat_dong"] * m["ca_moi_gio"]
        need(nl > 0, "Năng lực máy bằng 0")
        qd = sum(c[1] * c[2] for c in m["ca"])
        out.append({"ten": m["ten"], "ca_quy_doi": qd, "hieu_suat_pct": qd / nl * 100, "san_sang_pct": (m["gio_hoat_dong"] - m.get("gio_hong", 0)) / m["gio_hoat_dong"] * 100,
                    "ca_quy_doi_con_trong": nl - qd})
    return {"may": out}


@cmd({"tien_de_nghi": 23200, "tien_tu_choi_theo_ly_do": {"Sai điều kiện thuốc, vật tư": 240, "Trùng, vượt định mức": 170, "Thiếu chữ ký, chỉ định": 120, "Sai mã bệnh": 90, "Ngày giường": 50, "Khác": 30}, "tien_duoc_tra_sau_giai_trinh": 140, "so_ho_so": 9800, "ho_so_bi_tu_choi": 620})
def tu_choi_bhyt(d):
    """Tỷ lệ từ chối thanh toán theo tiền và theo hồ sơ, tỷ lệ thu hồi, lý do lớn nhất. PT 13."""
    r_ = d["tien_tu_choi_theo_ly_do"]
    tc = sum(r_.values())
    need(0 <= tc <= d["tien_de_nghi"], "Tiền bị từ chối lớn hơn tiền đề nghị")
    p = pareto({"nguyen_nhan": r_}) if tc else {"xep_hang": [], "nhom_80pct": []}
    th = d.get("tien_duoc_tra_sau_giai_trinh", 0)
    return {"tien_tu_choi": tc, "ty_le_theo_tien_pct": tc / d["tien_de_nghi"] * 100, "ty_le_theo_ho_so_pct": pct(d.get("ho_so_bi_tu_choi", 0), d.get("so_ho_so")),
            "ty_le_thu_hoi_pct": pct(th, tc), "mat_rong": tc - th, "ly_do": p["xep_hang"], "nhom_80pct": p["nhom_80pct"]}


@cmd({"ben_tra": [{"ten": "BHYT", "doanh_thu_ngay": 0.75, "cong_no": 58.5, "ngay_cham_gui": 23, "ngay_cham_gui_muc_tieu": 8}, {"ten": "Bảo hiểm tư nhân", "doanh_thu_ngay": 0.6, "cong_no": 31.2}, {"ten": "Doanh nghiệp", "doanh_thu_ngay": 0.3, "cong_no": 19.2}]})
def ngay_thu_tien(d):
    """Số ngày thu tiền theo bên trả và tiền mặt giải phóng khi bệnh viện gửi hồ sơ sớm hơn. PT 15."""
    out, gp = [], 0
    for b in d["ben_tra"]:
        need(b["doanh_thu_ngay"] > 0, "Doanh thu bình quân ngày phải lớn hơn 0")
        n = b["cong_no"] / b["doanh_thu_ngay"]
        x = {"ten": b["ten"], "so_ngay_thu_tien": n}
        if "ngay_cham_gui" in b:
            need(b["ngay_cham_gui"] <= n, "Ngày chậm gửi lớn hơn tổng số ngày thu tiền")
            t = max(0, b["ngay_cham_gui"] - b.get("ngay_cham_gui_muc_tieu", 0)) * b["doanh_thu_ngay"]
            x.update({"phan_benh_vien_cham_gui": b["ngay_cham_gui"], "phan_ben_tra_cham": n - b["ngay_cham_gui"], "tien_giai_phong": t})
            gp += t
        out.append(x)
    return {"ben_tra": out, "tong_cong_no": sum(b["cong_no"] for b in d["ben_tra"]), "tong_tien_giai_phong": gp}


@cmd({"nhom": [{"ten": "Mổ lấy thai", "so_ca": 220, "muc_tra": 16.6, "chi_phi": 16.0, "do_lech_chuan": 2.1}, {"ten": "Mổ ruột thừa", "so_ca": 60, "muc_tra": 17.4, "chi_phi": 17.0, "do_lech_chuan": 3.0},
               {"ten": "Thay khớp gối", "so_ca": 25, "muc_tra": 82.0, "chi_phi": 84.8, "do_lech_chuan": 11.0}], "kich_ban_giam_muc_tra_pct": [0, 5, 10]})
def drg(d):
    """Lãi, lỗ mỗi ca theo nhóm chẩn đoán, tác động toàn viện, độ biến thiên chi phí và kịch bản mức trả thấp hơn. PT 16."""
    g = d["nhom"]
    ct = [{"ten": x["ten"], "lai_lo_moi_ca": x["muc_tra"] - x["chi_phi"], "lai_lo_ca_nhom": (x["muc_tra"] - x["chi_phi"]) * x["so_ca"],
           "bien_thien_chi_phi": x["do_lech_chuan"] / x["chi_phi"] if x.get("do_lech_chuan") else None} for x in g]
    kb = {f"giam_{p}_pct": sum((x["muc_tra"] * (1 - p / 100) - x["chi_phi"]) * x["so_ca"] for x in g) for p in d.get("kich_ban_giam_muc_tra_pct", [0, 5, 10])}
    return {"chi_tiet": sorted(ct, key=lambda x: x["lai_lo_ca_nhom"]), "tac_dong_toan_vien_theo_kich_ban": kb,
            "ghi_chu": "Việt Nam chưa công bố mức trả chính thức; mức trả ở đây là giả định. Không lấy chi phí của chính bệnh viện làm mức trả."}


@cmd({"doanh_thu_moi_ca": 21.0, "chi_phi": {"Nhân sự": 5.1, "Vật tư": 4.2, "Phòng mổ": 2.3, "Giường": 2.0, "Chi phí chung": 1.8, "Thuốc": 1.6}, "muc_tra_co_dinh": 17.4})
def chi_phi_ca(d):
    """Chi phí mỗi ca, cơ cấu, biên mỗi ca và kết quả nếu được trả theo mức cố định. PT 17."""
    c = d["chi_phi"]
    t = sum(c.values())
    need(t > 0, "Tổng chi phí bằng 0")
    out = {"chi_phi_moi_ca": t, "co_cau_pct": {k: v / t * 100 for k, v in sorted(c.items(), key=lambda x: -x[1])},
           "lai_moi_ca": d["doanh_thu_moi_ca"] - t, "bien_moi_ca_pct": pct(d["doanh_thu_moi_ca"] - t, d["doanh_thu_moi_ca"])}
    if "muc_tra_co_dinh" in d:
        out["lai_neu_tra_co_dinh"] = d["muc_tra_co_dinh"] - t
    return out


@cmd({"doanh_thu": 90, "nhan_su": 31.5, "thuoc_vat_tu": 27, "van_hanh_khac": 13.5, "khau_hao": 7.2, "lai_vay": 4.5})
def bien_loi_nhuan(d):
    """EBITDA, lợi nhuận trước thuế và tỷ trọng từng lớp chi phí trên doanh thu. PT 18, 24."""
    dt = d["doanh_thu"]
    need(dt > 0, "Doanh thu phải lớn hơn 0")
    e = dt - d["nhan_su"] - d["thuoc_vat_tu"] - d["van_hanh_khac"]
    l = e - d.get("khau_hao", 0) - d.get("lai_vay", 0)
    return {"ebitda": e, "bien_ebitda_pct": e / dt * 100, "loi_nhuan_truoc_thue": l, "bien_truoc_thue_pct": l / dt * 100,
            "ty_trong_pct": {k: d.get(k, 0) / dt * 100 for k in ("nhan_su", "thuoc_vat_tu", "van_hanh_khac", "khau_hao", "lai_vay")}}


@cmd({"khoa": [{"ten": "Ngoại, chấn thương", "doanh_thu": 16, "chi_phi_truc_tiep": 10.56, "gio_phong_mo": 420}, {"ten": "Sản phụ khoa", "doanh_thu": 17, "chi_phi_truc_tiep": 13.26, "gio_phong_mo": 310}, {"ten": "Nhi", "doanh_thu": 11, "chi_phi_truc_tiep": 9.68}]})
def dong_gop_khoa(d):
    """Lợi nhuận đóng góp, biên đóng góp theo chuyên khoa và đóng góp trên giờ phòng mổ. PT 19."""
    out = []
    for k in d["khoa"]:
        g = k["doanh_thu"] - k["chi_phi_truc_tiep"]
        out.append({"ten": k["ten"], "dong_gop": g, "bien_dong_gop_pct": pct(g, k["doanh_thu"]), "dong_gop_moi_gio_mo": g / k["gio_phong_mo"] if k.get("gio_phong_mo") else None})
    return {"khoa": sorted(out, key=lambda x: -x["dong_gop"]), "tong_dong_gop": sum(x["dong_gop"] for x in out),
            "ghi_chu": "Chưa trừ chi phí chung toàn viện. Biên thấp chưa đủ lý do bỏ khoa: xét người bệnh khoa đó mang tới khoa khác."}


@cmd({"doanh_thu": 18, "ty_le_so_du_dam_phi_pct": 60, "chi_phi_co_dinh": 13.2, "khau_hao_va_lai_vay": 3.3, "cong_suat_pct": 55})
def hoa_von(d):
    """Điểm hòa vốn theo lợi nhuận trước thuế và theo EBITDA, quy ra công suất giường (giả định doanh thu tỷ lệ với công suất). PT 20."""
    m = d["ty_le_so_du_dam_phi_pct"] / 100
    need(0 < m <= 1, "Tỷ lệ số dư đảm phí phải trong khoảng 0-100%")
    dt, cp, kh = d["doanh_thu"], d["chi_phi_co_dinh"], d.get("khau_hao_va_lai_vay", 0)
    need(dt > 0 and kh <= cp, "Doanh thu phải dương; khấu hao và lãi vay là một phần của chi phí cố định")
    cs, hv, hve = d["cong_suat_pct"], cp / m, (cp - kh) / m
    c1 = cs * hv / dt
    return {"loi_nhuan_truoc_thue": dt * m - cp, "ebitda": dt * m - (cp - kh), "doanh_thu_hoa_von": hv, "cong_suat_hoa_von_pct": c1,
            "doanh_thu_hoa_von_ebitda": hve, "cong_suat_hoa_von_ebitda_pct": cs * hve / dt, "loi_nhuan_them_moi_diem_cong_suat": dt / cs * m,
            "con_thieu_diem_cong_suat": max(0, c1 - cs), "canh_bao": "Công suất hòa vốn vượt 100%: cơ cấu chi phí hoặc giá hiện tại không thể hòa vốn." if c1 > 100 else None}


@cmd({"ca": "Đêm", "gio_moi_ca": 8, "nguoi_benh_theo_cap": [["Cấp I", 6, 2.5], ["Cấp II", 14, 1.2], ["Cấp III", 20, 0.5]], "dieu_duong_thuc_te": 4})
def dieu_duong(d):
    """Số điều dưỡng cần theo cấp chăm sóc (tên, số người bệnh, giờ chăm sóc mỗi người trong ca), mức phủ ca và số người bệnh trên mỗi điều dưỡng. PT 22."""
    gio = sum(x[1] * x[2] for x in d["nguoi_benh_theo_cap"])
    can = gio / d["gio_moi_ca"]
    need(can > 0 and d["dieu_duong_thuc_te"] > 0, "Cần có người bệnh và điều dưỡng trong ca")
    return {"ca": d.get("ca"), "gio_cham_soc_can": gio, "dieu_duong_can": can, "muc_phu_ca_pct": d["dieu_duong_thuc_te"] / can * 100,
            "thieu": max(0, can - d["dieu_duong_thuc_te"]), "nguoi_benh_moi_dieu_duong": sum(x[1] for x in d["nguoi_benh_theo_cap"]) / d["dieu_duong_thuc_te"]}


@cmd({"nhan_vien_binh_quan": 420, "nghi_12_thang": 60, "tuyen_moi": 96, "nghi_truoc_12_thang": 26, "chi_phi_thay_mot_nguoi": 45})
def nghi_viec(d):
    """Tỷ lệ nghỉ việc 12 tháng, tỷ lệ nghỉ trong năm đầu và chi phí thay người. PT 23."""
    need(d["nhan_vien_binh_quan"] > 0, "Nhân viên bình quân phải lớn hơn 0")
    return {"ty_le_nghi_viec_pct": d["nghi_12_thang"] / d["nhan_vien_binh_quan"] * 100, "ty_le_nghi_nam_dau_pct": pct(d.get("nghi_truoc_12_thang", 0), d.get("tuyen_moi")),
            "chi_phi_thay_nguoi_nam": d["nghi_12_thang"] * d.get("chi_phi_thay_mot_nguoi", 0)}


@cmd({"su_kien": 94, "mau_so": 1800, "ten": "Tái nhập viện 30 ngày"})
def ty_le_an_toan(d):
    """Tỷ lệ tái nhập viện, nhiễm khuẩn vết mổ, biến chứng kèm khoảng tin cậy 95% (cảnh báo khi số ca nhỏ). PT 25, 26."""
    x, n = d["su_kien"], d["mau_so"]
    need(n > 0 and 0 <= x <= n, "Số sự kiện phải nằm giữa 0 và mẫu số")
    lo, hi = wilson(x, n)
    return {"ten": d.get("ten"), "ty_le_pct": x / n * 100, "khoang_tin_cay_95_pct": [lo, hi],
            "canh_bao": "Ít hơn 10 sự kiện: chưa nên so sánh giữa các khoa hay kết luận theo một tháng." if x < 10 else None}


@cmd({"su_co": 120, "ngay_dieu_tri": 20700, "suyt_xay_ra": 36, "bien_phap": 40, "bien_phap_dung_han": 31})
def mat_do_su_co(d):
    """Mật độ sự cố (hoặc nhiễm khuẩn liên quan thiết bị) trên 1.000 ngày, tỷ lệ suýt xảy ra, tỷ lệ khắc phục đúng hạn. PT 26, 27."""
    need(d["ngay_dieu_tri"] > 0, "Số ngày phải lớn hơn 0")
    return {"mat_do_tren_1000_ngay": d["su_co"] / d["ngay_dieu_tri"] * 1000, "ty_le_suyt_xay_ra_pct": pct(d.get("suyt_xay_ra", 0), d["su_co"]),
            "ty_le_khac_phuc_dung_han_pct": pct(d.get("bien_phap_dung_han", 0), d.get("bien_phap")),
            "ghi_chu": "Báo cáo tăng có thể là tín hiệu tốt; đọc cùng tỷ lệ suýt xảy ra và mức độ gây hại."}


@cmd({"diem_9_10": 560, "diem_7_8": 300, "diem_0_6": 140, "da_gui": 4000})
def nps(d):
    """NPS, khoảng sai số 95% và tỷ lệ phản hồi khảo sát. PT 29."""
    a, b, c = d["diem_9_10"], d["diem_7_8"], d["diem_0_6"]
    n = a + b + c
    need(n > 0, "Không có phản hồi")
    p, q = a / n, c / n
    return {"nps": (p - q) * 100, "sai_so_95": 1.96 * math.sqrt((p + q - (p - q) ** 2) / n) * 100, "so_phan_hoi": n, "ty_le_phan_hoi_pct": pct(n, d.get("da_gui"))}


@cmd({"kenh": [{"ten": "Tìm kiếm", "chi_phi": 420, "nguoi_benh_moi": 700}, {"ten": "Giới thiệu", "chi_phi": 160, "nguoi_benh_moi": 400}, {"ten": "Mạng xã hội", "chi_phi": 1320, "nguoi_benh_moi": 800}], "so_du_moi_thang_moi_nguoi": 0.25})
def cac(d):
    """Chi phí để có một người bệnh mới theo kênh, bình quân và thời gian hoàn chi phí. PT 31."""
    k = d["kenh"]
    n = sum(x["nguoi_benh_moi"] for x in k)
    need(n > 0, "Không có người bệnh mới")
    t = sum(x["chi_phi"] for x in k)
    m = d.get("so_du_moi_thang_moi_nguoi")
    return {"cac_binh_quan": t / n, "hoan_chi_phi_thang": t / n / m if m else None,
            "kenh": [{"ten": x["ten"], "cac": x["chi_phi"] / x["nguoi_benh_moi"] if x["nguoi_benh_moi"] else None, "ty_trong_chi_phi_pct": pct(x["chi_phi"], t), "ty_trong_nguoi_moi_pct": x["nguoi_benh_moi"] / n * 100} for x in k]}


@cmd({"so_nguoi_kham": 600, "doanh_thu": 1200, "chi_phi_truc_tiep": 888, "nguoi_chuyen_dich_vu": 84, "doanh_thu_noi_tiep_moi_nguoi": 2.4})
def goi_kham_doanh_nghiep(d):
    """Biên gói khám, tỷ lệ chuyển sang dịch vụ và doanh thu nối tiếp 6 tháng. PT 32."""
    need(d["nguoi_chuyen_dich_vu"] <= d["so_nguoi_kham"], "Số người chuyển lớn hơn số người khám")
    return {"bien_goi_kham_pct": pct(d["doanh_thu"] - d["chi_phi_truc_tiep"], d["doanh_thu"]), "ty_le_chuyen_pct": pct(d["nguoi_chuyen_dich_vu"], d["so_nguoi_kham"]),
            "doanh_thu_noi_tiep": d["nguoi_chuyen_dich_vu"] * d.get("doanh_thu_noi_tiep_moi_nguoi", 0)}


@cmd({"nhom": [{"ten": "Vật tư can thiệp", "ton_kho": 9.6, "su_dung_ngay": 0.1, "muc_tieu_ngay": 45}, {"ten": "Dịch truyền", "ton_kho": 1.1, "su_dung_ngay": 0.05, "muc_tieu_ngay": 25}], "chi_dinh": 42000, "chi_dinh_het_hang": 380})
def ton_kho(d):
    """Số ngày tồn kho theo nhóm, vốn vượt mục tiêu và tỷ lệ hết hàng. PT 33."""
    out = []
    for x in d["nhom"]:
        need(x["su_dung_ngay"] > 0, f"Nhóm '{x['ten']}' không có tiêu hao: xem như hàng chậm luân chuyển, xử lý riêng")
        n = x["ton_kho"] / x["su_dung_ngay"]
        out.append({"ten": x["ten"], "so_ngay_ton": n, "von_vuot_muc_tieu": max(0, n - x["muc_tieu_ngay"]) * x["su_dung_ngay"] if "muc_tieu_ngay" in x else None})
    return {"nhom": out, "ty_le_het_hang_pct": pct(d.get("chi_dinh_het_hang", 0), d.get("chi_dinh"))}


@cmd({"bac_si": [["BS01", 3.1, 14], ["BS02", 3.9, 18], ["BS03", 4.2, 12], ["BS04", 4.8, 9], ["BS05", 6.4, 7]]})
def vat_tu_bac_si(d):
    """Chỉ số chi phí vật tư mỗi ca so với trung vị (mã bác sĩ, chi phí mỗi ca, số ca), khoảng chênh và tiết kiệm tiềm năng. PT 34."""
    v = sorted(d["bac_si"], key=lambda x: x[1])
    need(len(v) >= 3, "Cần ít nhất 3 bác sĩ cùng loại phẫu thuật")
    n = len(v)
    med = v[n // 2][1] if n % 2 else (v[n // 2 - 1][1] + v[n // 2][1]) / 2
    idx = {x[0]: x[1] / med * 100 for x in v}
    return {"trung_vi": med, "chi_so": idx, "khoang_chenh": max(idx.values()) - min(idx.values()), "tiet_kiem_tiem_nang": sum((x[1] - med) * x[2] for x in v if x[1] > med),
            "it_ca": [x[0] for x in v if x[2] < 5], "ghi_chu": "Dùng mã bác sĩ. Chỉ so ca cùng loại và cùng mức phức tạp; đọc cùng kết cục điều trị."}


@cmd({"co_so_moi": [55, 88, 120, 150], "co_so_truoc": [75, 120, 160, 190]})
def lua_co_so(d):
    """So cơ sở mới với cơ sở trước theo số quý từ ngày mở cửa (doanh thu mỗi giường mỗi tháng). PT 35."""
    a, b = d["co_so_moi"], d["co_so_truoc"]
    need(a and len(b) >= len(a), "Cơ sở trước phải có đủ số quý để so")
    x = [i / j * 100 for i, j in zip(a, b)]
    out = {"muc_so_voi_lua_truoc_pct": x}
    if len(a) >= 2:
        nhip = (a[-1] - a[0]) / (len(a) - 1)
        out["tang_binh_quan_moi_quy"] = nhip
        out["so_quy_tu_khi_mo_de_dat_muc_quy_cuoi_lua_truoc"] = len(a) + (b[len(a) - 1] - a[-1]) / nhip if nhip > 0 else None
    return out


if __name__ == "__main__":
    main()
