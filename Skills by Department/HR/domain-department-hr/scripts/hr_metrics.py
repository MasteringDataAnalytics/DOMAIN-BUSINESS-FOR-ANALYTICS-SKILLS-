#!/usr/bin/env python3
"""Công cụ tính chỉ số nhân sự. Chỉ dùng thư viện chuẩn của Python 3.

  python hr_metrics.py list                 liệt kê lệnh kèm ví dụ đầu vào
  python hr_metrics.py <lệnh> '<JSON>'      tính, trả về JSON
  python hr_metrics.py <lệnh> @file.json    đọc đầu vào từ file
  python hr_metrics.py test                 tự kiểm bằng ví dụ trong references/pt

Quy ước: khóa kết thúc bằng _pct là phần trăm (18.5 nghĩa là 18,5%). Tiền trong một lệnh dùng cùng đơn vị.
"p" là giá trị p hai phía; "ktc95" là khoảng tin cậy 95%.
"""
import json, math, sys

LENH = {}
NHOM_NHO = 5   # nhóm từ 5 người trở xuống không báo cáo ra ngoài phòng Nhân sự

def lenh(ten, pt, mo_ta, vi_du):
    def g(f):
        LENH[ten] = (f, pt, mo_ta, vi_du)
        return f
    return g

def r(x, n=2):
    return round(x, n) if isinstance(x, float) else x

def pct(a, b, n=1):
    if b == 0:
        raise ValueError('mẫu số bằng 0')
    return round(a / b * 100, n)

def duong(**k):
    for a, v in k.items():
        if not v > 0:
            raise ValueError(f'{a} phải lớn hơn 0, đang là {v}')

def ty_le_hop_le(x, n, ten='nhóm'):
    if not 0 <= x <= n:
        raise ValueError(f'{ten}: số sự kiện {x} phải nằm trong 0 tới {n}')

def wilson(x, n):
    z = 1.959964
    p = x / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(max(0., c - h) * 100, 1), round(min(1., c + h) * 100, 1)]

def lchoose(n, k):
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)

def fisher(a, n1, b, n2):
    """Kiểm định chính xác Fisher hai phía cho a/n1 và b/n2."""
    k, n = a + b, n1 + n2
    def lp(x):
        return lchoose(n1, x) + lchoose(n2, k - x) - lchoose(n, k)
    p0 = lp(a)
    return min(1., sum(math.exp(lp(x)) for x in range(max(0, k - n2), min(k, n1) + 1) if lp(x) <= p0 + 1e-9))

def poisson_ktc(k):
    """Khoảng tin cậy chính xác 95% cho số sự kiện k."""
    def cdf(m, l):
        return sum(math.exp(-l + i * math.log(l) - math.lgamma(i + 1)) for i in range(m + 1)) if l > 0 else 1.
    def tim(f, lo, hi):
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) else (lo, m)
        return (lo + hi) / 2
    tren = 10 * k + 20
    thap = 0. if k == 0 else tim(lambda l: 1 - cdf(k - 1, l) < .025, 0, tren)
    return thap, tim(lambda l: cdf(k, l) > .025, 0, tren)

def canh_bao_nho(d):
    n = [k for k, v in d.items() if v <= NHOM_NHO]
    return f'Nhóm từ {NHOM_NHO} người trở xuống, không đưa vào báo cáo: ' + ', '.join(map(str, n)) if n else None

# ---------- Nhóm A: tổ chức ----------
@lenh('cau_noi', '01', 'Cầu nối headcount: đầu kỳ + tuyển - nghỉ + chuyển đến - chuyển đi. Báo lệch nếu không khớp cuối kỳ ghi nhận',
      {'khoi': {'Sản xuất': {'dau': 950, 'tuyen': 225, 'nghi': 175, 'cuoi': 1000}, 'Kinh doanh': {'dau': 470, 'tuyen': 150, 'nghi': 120, 'cuoi': 500}}})
def cau_noi(khoi):
    o, t = {}, dict(dau=0, tuyen=0, nghi=0, den=0, di=0, cuoi_tinh=0)
    for k, v in khoi.items():
        c = v['dau'] + v['tuyen'] - v['nghi'] + v.get('den', 0) - v.get('di', 0)
        o[k] = {'cuoi_tinh': c, 'tang_rong': c - v['dau'], 'tuyen_bu': min(v['tuyen'], v['nghi']),
                'ty_trong_tuyen_bu_pct': pct(min(v['tuyen'], v['nghi']), v['tuyen']) if v['tuyen'] else None}
        if 'cuoi' in v and v['cuoi'] != c:
            o[k]['LECH_voi_ghi_nhan'] = v['cuoi'] - c
        for x in ('dau', 'tuyen', 'nghi', 'den', 'di'):
            t[x] += v.get(x, 0)
        t['cuoi_tinh'] += c
    if t['den'] != t['di']:
        t['LECH_dieu_chuyen'] = 'Chuyển đến và chuyển đi toàn công ty phải bằng nhau'
    t['tang_pct'] = pct(t['cuoi_tinh'] - t['dau'], t['dau']) if t['dau'] else None
    return {'khoi': o, 'tong': t}

@lenh('tam_quan_ly', '02', 'Tầm quản lý, số tầng, vòng báo cáo từ danh sách [mã nhân viên, mã quản lý hoặc null]',
      {'bao_cao': [['GD', None], ['QL1', 'GD'], ['QL2', 'GD'], ['A', 'QL1'], ['B', 'QL1'], ['C', 'QL1'], ['D', 'QL2']]})
def tam_quan_ly(bao_cao):
    cha = {a: b for a, b in bao_cao}
    if len(cha) != len(bao_cao):
        raise ValueError('mã nhân viên bị trùng')
    lac = sorted({str(b) for b in cha.values() if b is not None and b not in cha})
    dem, tang, vong = {}, {}, set()
    for a, b in cha.items():
        if b is not None:
            dem[b] = dem.get(b, 0) + 1
        di, x = [], a
        while x is not None and x in cha and x not in di:
            di.append(x)
            x = cha[x]
        if x in di:
            vong.add(str(x))
        else:
            tang[a] = len(di)
    n = list(dem.values())
    nhom = {'1 người': sum(i == 1 for i in n), '2-3': sum(2 <= i <= 3 for i in n), '4-8': sum(4 <= i <= 8 for i in n),
            '9-15': sum(9 <= i <= 15 for i in n), 'trên 15': sum(i > 15 for i in n)}
    return {'so_quan_ly': len(n), 'tam_binh_quan': r(sum(n) / len(n)) if n else None, 'phan_phoi_so_quan_ly': nhom,
            'so_tang': max(tang.values(), default=0), 'nguoi_khong_co_quan_ly': [a for a, b in cha.items() if b is None],
            'ma_quan_ly_khong_co_trong_danh_sach': lac, 'bao_cao_vong': sorted(vong)}

# ---------- So sánh tỷ lệ, công bằng ----------
@lenh('so_ty_le', '04, 23', 'So tỷ lệ của hai nhóm: tỷ số công bằng, kiểm định Fisher, khoảng tin cậy. Nhóm = [số sự kiện, headcount bình quân của nhóm]',
      {'so_sanh': [42, 812], 'tham_chieu': [75, 1138]})
def so_ty_le(so_sanh, tham_chieu):
    (a, n1), (b, n2) = so_sanh, tham_chieu
    n1, n2 = round(n1), round(n2)
    duong(co_nhom_so_sanh=n1, co_nhom_tham_chieu=n2)
    ty_le_hop_le(a, n1, 'nhóm so sánh')
    ty_le_hop_le(b, n2, 'nhóm tham chiếu')
    ts = (a / n1) / (b / n2) if b else None
    p = fisher(a, n1, b, n2)
    co = ts is not None and (ts < .8 or ts > 1.25)
    if p < .05:
        doc = 'Chênh lệch vượt dao động ngẫu nhiên. Vẫn cần kiểm soát cấp bậc, xếp loại, thâm niên trước khi nói nguyên nhân.'
    elif co:
        doc = 'Tỷ số ngoài dải sàng lọc 0,8 tới 1,25 nhưng chưa vượt dao động ngẫu nhiên: cần điều tra, chưa phải kết luận.'
    else:
        doc = 'Chưa thấy khác biệt rõ.'
    return {'ty_le_so_sanh_pct': pct(a, n1), 'ktc95_so_sanh': wilson(a, n1), 'ty_le_tham_chieu_pct': pct(b, n2), 'ktc95_tham_chieu': wilson(b, n2),
            'ty_so': r(ts) if ts is not None else None, 'ngoai_dai_0_8_toi_1_25': co, 'p': r(p, 4), 'cach_doc': doc,
            'canh_bao': canh_bao_nho({'nhóm so sánh': n1, 'nhóm tham chiếu': n2})}

@lenh('co_cau', '05, 18', 'Tách thay đổi của tỷ lệ chung thành phần do tỷ lệ từng khối và phần do cơ cấu nhân sự. Khối = [số sự kiện, headcount bình quân]',
      {'cu': {'Sản xuất': [150, 1000], 'Kinh doanh': [80, 400]}, 'moi': {'Sản xuất': [150, 1000], 'Kinh doanh': [120, 600]}})
def co_cau(cu, moi):
    if set(cu) != set(moi):
        raise ValueError('hai kỳ phải có cùng danh sách khối')
    N0, N1 = sum(v[1] for v in cu.values()), sum(v[1] for v in moi.values())
    t0, t1 = sum(v[0] for v in cu.values()) / N0, sum(v[0] for v in moi.values()) / N1
    o = {}
    for k in cu:
        p0, p1, w0, w1 = cu[k][0] / cu[k][1], moi[k][0] / moi[k][1], cu[k][1] / N0, moi[k][1] / N1
        o[k] = {'do_ty_le_diem': r((p1 - p0) * (w0 + w1) / 2 * 100), 'do_co_cau_diem': r((w1 - w0) * ((p0 + p1) / 2 - (t0 + t1) / 2) * 100)}
    return {'ty_le_cu_pct': r(t0 * 100), 'ty_le_moi_pct': r(t1 * 100), 'thay_doi_diem': r((t1 - t0) * 100),
            'do_ty_le_diem': r(sum(v['do_ty_le_diem'] for v in o.values())), 'do_co_cau_diem': r(sum(v['do_co_cau_diem'] for v in o.values())), 'khoi': o}

# ---------- Nhóm B: tuyển dụng ----------
@lenh('pheu', '06', 'Phễu tuyển dụng: tỷ lệ từng vòng, hồ sơ cho một người tuyển, hồ sơ cần cho mục tiêu',
      {'vong': [['Ứng tuyển', 13800], ['Qua sàng lọc', 4140], ['Phỏng vấn', 1656], ['Đề nghị', 600], ['Nhận việc', 460]], 'can_tuyen': 520})
def pheu(vong, can_tuyen=None):
    b = [{'vong': vong[0][0], 'so': vong[0][1]}]
    for (_, x), (t, y) in zip(vong, vong[1:]):
        if y > x:
            raise ValueError(f'vòng {t} có {y} lớn hơn vòng trước {x}: kiểm tra cách đếm theo cặp ứng viên và yêu cầu tuyển')
        b.append({'vong': t, 'so': y, 'so_vong_truoc_pct': pct(y, x), 'mat': x - y})
    duong(so_nguoi_nhan_viec=vong[-1][1])
    h = vong[0][1] / vong[-1][1]
    o = {'bang': b, 'ho_so_cho_mot_nguoi': r(h, 1)}
    if can_tuyen:
        o['ho_so_can_cho_muc_tieu'] = math.ceil(can_tuyen * h - 1e-9)
    return o

@lenh('loi_moi', '09', 'Tỷ lệ từ chối lời mời, loại lời mời đang chờ khỏi mẫu số. Khối = [tổng lời mời, đang chờ, bị từ chối]',
      {'khoi': {'Toàn công ty': [600, 25, 115], 'Kinh doanh': [210, 0, 60]}})
def loi_moi(khoi):
    o = {}
    for k, (n, cho, tu) in khoi.items():
        m = n - cho
        duong(loi_moi_da_co_ket_qua=m)
        ty_le_hop_le(tu, m, k)
        o[k] = {'da_co_ket_qua': m, 'tu_choi_pct': pct(tu, m), 'nhan_loi_pct': round(100 - pct(tu, m), 1), 'ktc95_tu_choi': wilson(tu, m)}
    return o

@lenh('chi_phi_tuyen', '08', 'Chi phí tuyển một người và chi phí cho một người ở lại theo nguồn. Nguồn = [số tuyển, chi phí trực tiếp mỗi người, tỷ lệ ở lại 12 tháng %]',
      {'nguon': {'Giới thiệu': [92, 6, 83.8], 'Trang việc làm': [207, 10, 65.3], 'Website': [115, 10, 72.4], 'Headhunt': [46, 55, 77.8]}, 'chi_phi_noi_bo': 598})
def chi_phi_tuyen(nguon, chi_phi_noi_bo=0):
    n = sum(v[0] for v in nguon.values())
    tt = sum(v[0] * v[1] for v in nguon.values())
    duong(tong_so_tuyen=n)
    o = {k: {'ty_trong_so_tuyen_pct': pct(a, n), 'ty_trong_chi_phi_pct': pct(a * c, tt) if tt else None, 'chi_phi_mot_nguoi_o_lai': r(c / (g / 100), 1)} for k, (a, c, g) in nguon.items()}
    return {'chi_phi_truc_tiep': r(float(tt)), 'chi_phi_tuyen_mot_nguoi': r((tt + chi_phi_noi_bo) / n), 'nguon': o}

@lenh('song_sot', '10, 07', 'Đường ở lại Kaplan-Meier. Mỗi người = [số ngày quan sát, 1 nếu đã nghỉ, 0 nếu còn làm]. Dùng được cho lứa chưa đủ 12 tháng, hoặc cho yêu cầu tuyển đang mở',
      {'nguoi': [[20, 1], [60, 1], [75, 0], [200, 1], [365, 0], [365, 0], [365, 0], [365, 0]], 'moc': [30, 90, 180, 365]})
def song_sot(nguoi, moc=(30, 90, 180, 365)):
    s, d = 1., []
    for t in sorted({x[0] for x in nguoi if x[1]}):
        rui = sum(x[0] >= t for x in nguoi)
        s *= 1 - sum(x[0] == t and x[1] for x in nguoi) / rui
        d.append((t, s))
    o = {}
    for m in moc:
        con = sum(x[0] >= m for x in nguoi)
        o[str(m)] = {'con_lai_pct': r(next((v for t, v in reversed(d) if t <= m), 1.) * 100, 1) if con else None, 'so_nguoi_quan_sat_toi_moc': con}
    return {'so_nguoi': len(nguoi), 'da_nghi': sum(x[1] for x in nguoi), 'moc_ngay': o, 'ghi_chu': 'Mốc có ít người quan sát thì ước lượng không chắc.'}

# ---------- Nhóm E: nghỉ việc ----------
@lenh('nghi_viec', '18', 'Tỷ lệ nghỉ theo loại, tỷ lệ quy năm, tỷ lệ giữ người kiểu Workday. Nếu chưa đủ 12 tháng thì khai so_thang',
      {'dau_ky': 1900, 'tuyen': 460, 'headcount_binh_quan': 1950, 'loai': {'Tự nghỉ': 273, 'Công ty cho nghỉ': 68, 'Nghỉ hưu và khác': 19}, 'dang_tiec': 96, 'so_thang': 12})
def nghi_viec(headcount_binh_quan, loai, dau_ky=None, tuyen=None, dang_tiec=None, so_thang=12):
    h = headcount_binh_quan
    duong(headcount_binh_quan=h, so_thang=so_thang)
    n = sum(loai.values())
    o = {'tong_nghi': n, 'ty_le_chung_pct': pct(n, h), 'theo_loai_pct': {k: pct(v, h) for k, v in loai.items()}}
    if dang_tiec is not None:
        o['dang_tiec_pct'] = pct(dang_tiec, h)
    if so_thang != 12:
        o['quy_nam_chung_pct'] = r(n / h * 12 / so_thang * 100, 1)
        o['quy_nam_theo_loai_pct'] = {k: r(v / h * 12 / so_thang * 100, 1) for k, v in loai.items()}
        o['canh_bao'] = f'Mới có {so_thang} tháng: tỷ lệ quy năm bị méo nếu kỳ này rơi vào mùa nghỉ sau Tết.'
    if dau_ky is not None and tuyen is not None:
        o['ty_le_giu_nguoi_pct'] = pct(dau_ky - n + tuyen, dau_ky + tuyen)
        o['ghi_chu'] = 'Tỷ lệ giữ người không bằng 100% trừ tỷ lệ nghỉ, vì hai mẫu số khác nhau.'
    return o

@lenh('chi_phi_nghi', '20', 'Chi phí nghỉ việc theo nhóm và ngân sách giữ chân hòa vốn. Nhóm = [số tự nghỉ, chi phí thay thế mỗi người]',
      {'nhom': {'Sản xuất': [130, 30], 'Kinh doanh': [98, 95], 'Kho vận': [29, 30], 'Văn phòng': [16, 140]}, 'chi_phi_chuong_trinh': 1200, 'nhom_muc_tieu': 'Kinh doanh'})
def chi_phi_nghi(nhom, chi_phi_chuong_trinh=None, nhom_muc_tieu=None):
    t, n = sum(a * c for a, c in nhom.values()), sum(a for a, _ in nhom.values())
    o = {'tong': t, 'binh_quan_mot_nguoi': r(t / n, 1), 'nhom': {k: {'chi_phi': a * c, 'ty_trong_nguoi_pct': pct(a, n), 'ty_trong_chi_phi_pct': pct(a * c, t)} for k, (a, c) in nhom.items()}}
    if chi_phi_chuong_trinh:
        c = nhom[nhom_muc_tieu][1] if nhom_muc_tieu else t / n
        o['so_nguoi_can_giu_them_de_hoa_von'] = math.ceil(chi_phi_chuong_trinh / c - 1e-9)
    o['ghi_chu'] = 'Chi phí thay thế gồm cả năng suất mất, không phải toàn bộ là tiền mặt.'
    return o

# (năm, tháng nữ, tháng nam): lộ trình tuổi nghỉ hưu trong điều kiện lao động bình thường, Nghị định 135/2020/NĐ-CP
def tuoi_huu_thang(nam, gioi):
    if gioi == 'nam':
        return min(60 * 12 + 3 * (nam - 2020), 62 * 12)
    return min(55 * 12 + 4 * (nam - 2020), 60 * 12)

@lenh('tuoi_huu', '21', 'Tháng đủ tuổi nghỉ hưu theo lộ trình lao động bình thường. Người = [mã, "nam" hoặc "nu", năm sinh, tháng sinh]',
      {'nguoi': [['NV1', 'nam', 1965, 6], ['NV2', 'nu', 1970, 1]]})
def tuoi_huu(nguoi):
    o, dem = {}, {}
    for ma, g, ns, ts in nguoi:
        g = {'nữ': 'nu'}.get(g.lower(), g.lower())
        if g not in ('nam', 'nu') or not 1 <= ts <= 12:
            raise ValueError(f'{ma}: giới tính phải là nam hoặc nu, tháng sinh từ 1 tới 12')
        for y in range(2021, 2100):
            a = tuoi_huu_thang(y, g)
            m = ns * 12 + ts - 1 + a
            if m // 12 <= y:
                break
        o[ma] = {'tuoi': f'{a // 12} tuổi {a % 12} tháng', 'thang_du_tuoi': f'{m % 12 + 1:02d}/{m // 12}'}
        if m // 12 < 2021:
            o[ma] = {'thang_du_tuoi': 'trước 2021, tra theo quy định cũ'}
        else:
            dem[m // 12] = dem.get(m // 12, 0) + 1
    return {'nguoi': o, 'so_nguoi_theo_nam': {str(k): dem[k] for k in sorted(dem)}, 'ghi_chu': 'Chưa xét nghề nặng nhọc, độc hại, vùng đặc biệt khó khăn, suy giảm khả năng lao động. Đối chiếu Nghị định 135/2020/NĐ-CP.'}

# ---------- Nhóm G: đãi ngộ, chi phí ----------
@lenh('compa', '25', 'Hệ số so với điểm giữa dải và vị trí trong dải. Người = [mã, lương, mức thấp nhất, mức cao nhất, điểm giữa hoặc null]',
      {'nguoi': [['NV1', 18, 16, 24, 20], ['NV2', 26, 16, 24, None]]})
def compa(nguoi):
    o, hs = {}, []
    for ma, l, lo, hi, *g in nguoi:
        if not 0 < lo < hi:
            raise ValueError(f'{ma}: dải lương không hợp lệ')
        g = g[0] if g and g[0] else (lo + hi) / 2
        c = l / g
        hs.append(c)
        o[ma] = {'compa_ratio': r(c), 'vi_tri_trong_dai_pct': pct(l - lo, hi - lo), 'ngoai_dai': 'dưới sàn' if l < lo else 'trên trần' if l > hi else None}
    khoang = [('dưới 0,8', 0, .8), ('0,8 - 0,9', .8, .9), ('0,9 - 1,1', .9, 1.1), ('1,1 - 1,2', 1.1, 1.2000001), ('trên 1,2', 1.2000001, 99)]
    return {'binh_quan': r(sum(hs) / len(hs)), 'phan_phoi': {t: sum(a <= c < b for c in hs) for t, a, b in khoang}, 'nguoi': o}

@lenh('chi_phi_nhan_su', '26', 'Tách tăng chi phí nhân sự thành do thêm người và do đơn giá; tỷ lệ trên doanh thu; tỷ suất vốn nhân lực. Tiền cùng đơn vị',
      {'cu': {'chi_phi_ns': 378000, 'headcount_bq': 1850, 'doanh_thu': 2800000}, 'moi': {'chi_phi_ns': 420000, 'headcount_bq': 1950, 'doanh_thu': 3000000, 'tong_chi_phi': 2790000, 'fte': 1900}, 'lao_dong_ngoai': 36000})
def chi_phi_nhan_su(cu, moi, lao_dong_ngoai=None):
    a, b = cu['chi_phi_ns'] / cu['headcount_bq'], moi['chi_phi_ns'] / moi['headcount_bq']
    o = {'tang': moi['chi_phi_ns'] - cu['chi_phi_ns'], 'tang_pct': pct(moi['chi_phi_ns'] - cu['chi_phi_ns'], cu['chi_phi_ns']),
         'do_them_nguoi': r((moi['headcount_bq'] - cu['headcount_bq']) * a), 'do_don_gia': r((b - a) * moi['headcount_bq']), 'chi_phi_moi_nguoi': [r(a), r(b)]}
    if 'doanh_thu' in cu and 'doanh_thu' in moi:
        o['doanh_thu_tang_pct'] = pct(moi['doanh_thu'] - cu['doanh_thu'], cu['doanh_thu'])
        o['chi_phi_tren_doanh_thu_pct'] = [pct(cu['chi_phi_ns'], cu['doanh_thu']), pct(moi['chi_phi_ns'], moi['doanh_thu'])]
        if lao_dong_ngoai:
            o['tong_luc_luong_tren_doanh_thu_pct'] = pct(moi['chi_phi_ns'] + lao_dong_ngoai, moi['doanh_thu'])
        if 'tong_chi_phi' in moi:
            o['ty_suat_von_nhan_luc'] = r((moi['doanh_thu'] - (moi['tong_chi_phi'] - moi['chi_phi_ns'])) / moi['chi_phi_ns'])
        if 'fte' in moi:
            o['doanh_thu_moi_fte'] = r(moi['doanh_thu'] / moi['fte'])
    return o

@lenh('tang_luong', '25', 'Phân bổ ngân sách tăng lương theo xếp loại, giữ tổng ngân sách. Loại = [quỹ lương của nhóm, hệ số mong muốn so với loại đạt]',
      {'nhom': {'Loại 5': [60, 2.0], 'Loại 4': [120, 1.4], 'Loại 3': [140, 1.0], 'Loại 2': [15, 0.3]}, 'ngan_sach': 18})
def tang_luong(nhom, ngan_sach):
    m = sum(q * h for q, h in nhom.values())
    duong(tong_he_so=m)
    x = ngan_sach / m
    return {'muc_tang_pct': {k: r(x * h * 100, 1) for k, (q, h) in nhom.items()}, 'tien': {k: r(x * h * q) for k, (q, h) in nhom.items()}, 'tang_binh_quan_pct': pct(ngan_sach, sum(q for q, _ in nhom.values()))}

# ---------- Nhóm H: thời gian ----------
@lenh('vang_mat', '28', 'Tỷ lệ vắng mặt không gồm phép năm. Khối = [ngày công kế hoạch, ngày vắng đột xuất, ngày vắng có kế hoạch không gồm phép năm]',
      {'khoi': {'Toàn công ty': [546000, 14196, 7644]}})
def vang_mat(khoi):
    return {k: {'vang_pct': pct(a + b, n), 'dot_xuat_pct': pct(a, n), 'co_ke_hoach_pct': pct(b, n), 'ty_trong_dot_xuat_pct': pct(a, a + b) if a + b else None} for k, (n, a, b) in khoi.items()}

@lenh('lam_them', '29', 'Người vượt trần làm thêm. tran_nam là 200 hoặc 300 tùy ngành. gio_nam: giờ lũy kế từng người; gio_thang (tùy chọn): {mã: [giờ từng tháng]}',
      {'gio_nam': {'NV1': 80, 'NV2': 190, 'NV3': 215, 'NV4': 310}, 'tran_nam': 200, 'gio_thang': {'NV2': [10, 45, 20]}})
def lam_them(gio_nam, tran_nam=200, gio_thang=None):
    if tran_nam not in (200, 300):
        raise ValueError('tran_nam phải là 200 hoặc 300 theo Điều 107 Bộ luật Lao động')
    n, v = len(gio_nam), [k for k, x in gio_nam.items() if x > tran_nam]
    o = {'so_nguoi': n, 'binh_quan_gio': r(sum(gio_nam.values()) / n, 1), 'vuot_tran_nam': v, 'vuot_tran_nam_pct': pct(len(v), n),
         'sap_cham_tran': [k for k, x in gio_nam.items() if .75 * tran_nam <= x <= tran_nam],
         'phan_phoi': {'dưới 100': sum(x < 100 for x in gio_nam.values()), '100 - dưới 150': sum(100 <= x < 150 for x in gio_nam.values()), '150 - 200': sum(150 <= x <= 200 for x in gio_nam.values()), 'trên 200 - 300': sum(200 < x <= 300 for x in gio_nam.values()), 'trên 300': sum(x > 300 for x in gio_nam.values())}}
    if tran_nam == 300:
        o['tren_200_gio_phai_thong_bao'] = [k for k, x in gio_nam.items() if 200 < x <= 300]
    if gio_thang:
        o['vuot_40_gio_thang'] = {k: [i + 1 for i, x in enumerate(t) if x > 40] for k, t in gio_thang.items() if any(x > 40 for x in t)}
    return o

# ---------- Nhóm I: gắn kết ----------
@lenh('enps', '30', 'Chỉ số eNPS và tỷ lệ tham gia. Khai số người chấm 9-10, 7-8, 0-6',
      {'cham_9_10': 460, 'cham_7_8': 634, 'cham_0_6': 346, 'duoc_moi': 2000})
def enps(cham_9_10, cham_7_8, cham_0_6, duoc_moi=None):
    n = cham_9_10 + cham_7_8 + cham_0_6
    duong(so_nguoi_tra_loi=n)
    a, b = cham_9_10 / n, cham_0_6 / n
    s, e = (a - b) * 100, 1.959964 * math.sqrt((a + b - (a - b) ** 2) / n) * 100
    o = {'tra_loi': n, 'enps': round(s), 'ktc95': [round(s - e), round(s + e)], 'cham_cao_pct': r(a * 100, 1), 'cham_thap_pct': r(b * 100, 1)}
    if duoc_moi:
        o['tham_gia_pct'] = pct(n, duoc_moi)
        if n / duoc_moi < .6:
            o['canh_bao'] = 'Tham gia dưới 60%: người không trả lời thường ít gắn kết hơn, điểm có thể cao hơn thực tế.'
    if n <= NHOM_NHO:
        o['canh_bao'] = f'Chỉ {n} người trả lời, không hiển thị điểm.'
    return o

# ---------- Nhóm J: hoạch định ----------
@lenh('hoach_dinh', '36', 'Số cần tuyển theo kịch bản nghỉ việc. con_lam_nguoi_moi_pct (tùy chọn): tỷ lệ người mới tuyển còn làm tới cuối năm',
      {'headcount': 2000, 'nhu_cau': 2150, 'ty_le_nghi_pct': [16.0, 18.5, 21.0], 'chi_phi_tuyen': 15, 'nang_luc_tuyen': 460, 'con_lam_nguoi_moi_pct': 85})
def hoach_dinh(headcount, nhu_cau, ty_le_nghi_pct, chi_phi_tuyen=None, nang_luc_tuyen=None, con_lam_nguoi_moi_pct=None):
    o = {}
    for t in ty_le_nghi_pct:
        con = headcount * (1 - t / 100)
        c = max(0, math.ceil(nhu_cau - con - 1e-9))
        d = {'con_lai': round(con), 'can_tuyen_toi_thieu': c}
        x = c
        if con_lam_nguoi_moi_pct:
            x = d['can_tuyen_ke_ca_nguoi_moi_nghi'] = math.ceil(c / (con_lam_nguoi_moi_pct / 100) - 1e-9)
        if chi_phi_tuyen:
            d['chi_phi'] = x * chi_phi_tuyen
        if nang_luc_tuyen:
            d['vuot_nang_luc_tuyen'] = max(0, x - nang_luc_tuyen)
        o[f'nghỉ {t}%'] = d
    return o

@lenh('lech_ke_hoach', '36', 'Tách chênh lệch headcount so với kế hoạch: do đầu kỳ, do tuyển, do nghỉ',
      {'ke_hoach': {'dau': 1900, 'tuyen': 540, 'nghi': 380}, 'thuc_te': {'dau': 1900, 'tuyen': 460, 'nghi': 360}})
def lech_ke_hoach(ke_hoach, thuc_te):
    k, t = ke_hoach, thuc_te
    a = {'do_dau_ky': t['dau'] - k['dau'], 'do_tuyen': t['tuyen'] - k['tuyen'], 'do_nghi_viec': k['nghi'] - t['nghi']}
    return {'cuoi_ke_hoach': k['dau'] + k['tuyen'] - k['nghi'], 'cuoi_thuc_te': t['dau'] + t['tuyen'] - t['nghi'], **a, 'tong_lech': sum(a.values()), 'thuc_hien_tuyen_pct': pct(t['tuyen'], k['tuyen'])}

@lenh('roi_ai', '40', 'Hoàn vốn công cụ AI. gio_tiet_kiem là giờ ròng sau khi trừ thời gian kiểm tra và sửa',
      {'gio_tiet_kiem': 952, 'don_gia_gio': 0.12, 'chi_phi': 240, 'loi_ich_khac': 0, 'dung': 184, 'mau': 200})
def roi_ai(gio_tiet_kiem, don_gia_gio, chi_phi, loi_ich_khac=0, dung=None, mau=None):
    l = gio_tiet_kiem * don_gia_gio + loi_ich_khac
    o = {'loi_ich': r(l), 'ty_suat_hoan_von_pct': pct(l - chi_phi, chi_phi), 'gio_can_de_hoa_von': math.ceil((chi_phi - loi_ich_khac) / don_gia_gio - 1e-9)}
    if mau:
        ty_le_hop_le(dung, mau, 'mẫu chấm')
        o['chinh_xac_pct'], o['ktc95_chinh_xac'] = pct(dung, mau), wilson(dung, mau)
    return o

# ---------- Nhóm K: an toàn, khiếu nại ----------
@lenh('an_toan', '41', 'Tần suất và mức nghiêm trọng trên 1.000.000 giờ, kèm khoảng tin cậy. Khối = [số vụ phải nghỉ việc, tổng giờ làm, số ngày nghỉ hoặc null]',
      {'khoi': {'Toàn công ty': [12, 4271550, 186], 'Kho vận': [3, 436800, None], 'Sản xuất': [8, 2203500, None], 'Kinh doanh': [1, 1008800, None]}})
def an_toan(khoi):
    o = {}
    for k, (v, g, *ng) in khoi.items():
        duong(tong_gio=g)
        a, b = poisson_ktc(v)
        o[k] = {'tan_suat': r(v / g * 1e6), 'ktc95': [r(a / g * 1e6), r(b / g * 1e6)]}
        if ng and ng[0] is not None:
            o[k]['muc_nghiem_trong'] = r(ng[0] / g * 1e6, 1)
            o[k]['ngay_moi_vu'] = r(ng[0] / v, 1) if v else None
    o['ghi_chu'] = 'Hệ số 1.000.000 giờ. Khoảng tin cậy chồng nhau thì chưa kết luận khối nào nguy hiểm hơn.'
    return o

# ---------- Phân tích bổ sung PT 44-47 ----------
@lenh('xep_ca', '44', 'Số người cần theo ca từ khối lượng công việc, so với lịch đang xếp. nang_suat = đơn vị mỗi giờ công; vang_pct gồm mọi loại vắng dự kiến',
      {'ca': {'Sáng': {'khoi_luong': 9600, 'dang_xep': 60}, 'Chiều': {'khoi_luong': 14400, 'dang_xep': 60}, 'Đêm': {'khoi_luong': 4000, 'dang_xep': 51}}, 'nang_suat': 25, 'gio_huu_ich': 7, 'vang_pct': 5})
def xep_ca(ca, nang_suat, gio_huu_ich, vang_pct=0):
    duong(nang_suat=nang_suat, gio_huu_ich=gio_huu_ich)
    if not 0 <= vang_pct < 100:
        raise ValueError('vang_pct phải từ 0 tới dưới 100')
    o, can_t, thieu, thua, mat_t, xep_t = {}, 0, 0, 0, 0, 0
    for k, v in ca.items():
        can = math.ceil(v['khoi_luong'] / nang_suat / gio_huu_ich - 1e-9)
        xep = math.ceil(can / (1 - vang_pct / 100) - 1e-9)
        mat = round(v['dang_xep'] * (1 - vang_pct / 100))
        o[k] = {'can_co_mat': can, 'can_xep': xep, 'dang_xep': v['dang_xep'], 'du_kien_co_mat': mat, 'chenh': mat - can, 'do_phu_pct': pct(mat, can) if can else None}
        can_t += can; mat_t += mat; xep_t += xep
        thieu += max(0, can - mat); thua += max(0, mat - can)
    return {'ca': o, 'tong_can_co_mat': can_t, 'tong_can_xep': xep_t, 'tong_dang_xep': sum(v['dang_xep'] for v in ca.values()), 'tong_du_kien_co_mat': mat_t,
            'luot_thieu': thieu, 'luot_thua': thua, 'muc_khop_pct': r((1 - (thieu + thua) / can_t) * 100, 1), 'doc': 'Tổng đủ mà vẫn có ca thiếu nghĩa là chia ca chưa đúng, chưa phải thiếu người.' if thieu and mat_t >= can_t else None}

@lenh('sai_so_du_bao', '44', 'Sai số dự báo khối lượng: WAPE và độ chệch. Độ chệch dương là dự báo cao hơn thực tế',
      {'thuc_te': [9600, 14400, 4000], 'du_bao': [10500, 12600, 4200]})
def sai_so_du_bao(thuc_te, du_bao):
    if len(thuc_te) != len(du_bao):
        raise ValueError('hai dãy phải cùng độ dài')
    t = sum(thuc_te)
    return {'wape_pct': pct(sum(abs(a - b) for a, b in zip(thuc_te, du_bao)), t), 'do_chech_pct': pct(sum(du_bao) - t, t)}

LTT_VUNG = {2026: {'I': 5.31, 'II': 4.73, 'III': 4.14, 'IV': 3.70}, 2027: {'I': 5.70, 'II': 5.08, 'III': 4.45, 'IV': 4.04}}
BAC_THUE = [(10, .05), (30, .10), (60, .20), (100, .30), (float('inf'), .35)]
def thue_tncn(x):
    t, lo = 0., 0
    for hi, s in BAC_THUE:
        if x <= lo:
            break
        t += (min(x, hi) - lo) * s
        lo = hi
    return t

@lenh('gop_thuc_nhan', '45', 'Lương gộp sang thực nhận, đơn vị triệu đồng một tháng, cá nhân cư trú. mien_thue là tiền làm thêm, làm đêm trong giới hạn luật. luong_dong_bh bỏ trống thì lấy bằng thu nhập trừ mien_thue',
      {'nguoi': {'NV1': {'thu_nhap': 30, 'phu_thuoc': 1}, 'NV2': {'thu_nhap': 60}, 'NV3': {'thu_nhap': 14, 'mien_thue': 3, 'luong_dong_bh': 9}}, 'nam': 2026, 'vung': 'I'})
def gop_thuc_nhan(nguoi, nam=2026, vung='I', tran_bhxh=50.6):
    if nam not in LTT_VUNG:
        raise ValueError('chỉ có tham số năm 2026 và 2027')
    tn, o = 20 * LTT_VUNG[nam][vung], {}
    for k, v in nguoi.items():
        g, m = v['thu_nhap'], v.get('mien_thue', 0)
        c = v.get('luong_dong_bh', g - m)
        if not 0 <= m <= g:
            raise ValueError(f'{k}: mien_thue phải nằm trong thu nhập')
        a, b = min(c, tran_bhxh), min(c, tn)
        bh = a * .095 + b * .01
        tt = max(0., g - m - bh - 15.5 - 6.2 * v.get('phu_thuoc', 0))
        th = thue_tncn(tt)
        o[k] = {'bao_hiem_nld': r(bh, 3), 'thu_nhap_tinh_thue': r(tt, 3), 'thue': r(th, 3), 'thuc_nhan': r(g - bh - th, 3), 'ty_le_thuc_nhan_pct': pct(g - bh - th, g),
                'bao_hiem_dn_dong': r(a * .205 + b * .01, 3), 'chi_phi_doanh_nghiep': r(g + a * .205 + b * .01, 3)}
    return {'nguoi': o, 'tham_so': {'tran_bhxh_bhyt': tran_bhxh, 'tran_bhtn': r(tn, 1), 'giam_tru': [15.5, 6.2]}, 'ghi_chu': 'Dùng để kiểm mẫu, chưa gồm khoản miễn thuế, giảm trừ khác và kinh phí công đoàn. Tham số chốt 12/2026.'}

@lenh('cau_noi_luong', '45', 'Cầu nối quỹ lương giữa hai kỳ và phần chưa giải thích được',
      {'ky_truoc': 28.2, 'ky_nay': 29.3, 'giai_thich': {'Thêm người': 0.35, 'Làm thêm giờ': 0.42, 'Tăng lương': 0.25, 'Nghỉ không lương': -0.10}, 'nguong_pct': 0.5})
def cau_noi_luong(ky_truoc, ky_nay, giai_thich, nguong_pct=0.5):
    c = ky_nay - ky_truoc - sum(giai_thich.values())
    return {'thay_doi': r(float(ky_nay - ky_truoc), 3), 'da_giai_thich': r(float(sum(giai_thich.values())), 3), 'chua_giai_thich': r(float(c), 3), 'chua_giai_thich_pct': pct(abs(c), ky_nay, 2), 'vuot_nguong': abs(c) / ky_nay * 100 > nguong_pct}

@lenh('phuc_loi', '46', 'So chi phí với giá trị cảm nhận của từng phúc lợi và trần được trừ thuế. Khoản = [chi phí, số người đủ điều kiện, số người dùng, điểm giá trị]',
      {'khoan': {'Bảo hiểm sức khỏe': [6.0, 2000, 1420, 36], 'Hỗ trợ đi lại': [4.2, 2000, 1500, 28], 'Du lịch': [3.6, 2000, 1240, 12], 'Khám sức khỏe': [1.56, 2000, 1860, 9], 'Thẻ phòng tập': [1.2, 2000, 180, 3], 'Học phí cho con': [1.0, 800, 520, 12]}, 'quy_luong_nam': 343})
def phuc_loi(khoan, quy_luong_nam=None):
    tc, tg = sum(v[0] for v in khoan.values()), sum(v[3] for v in khoan.values())
    o = {}
    for k, (c, dk, dung, g) in khoan.items():
        ty_le_hop_le(dung, dk, k)
        o[k] = {'su_dung_pct': pct(dung, dk), 'ty_trong_chi_phi_pct': pct(c, tc), 'ty_trong_gia_tri_pct': pct(g, tg), 'gia_tri_tren_chi_phi': r((g / tg) / (c / tc)), 'chi_phi_mot_nguoi_dung': r(c / dung, 5) if dung else None}
    k = {'tong_chi_phi': r(float(tc), 3), 'khoan': dict(sorted(o.items(), key=lambda x: x[1]['gia_tri_tren_chi_phi']))}
    if quy_luong_nam:
        k['tran_mot_thang_luong'] = r(quy_luong_nam / 12, 2)
        k['phan_vuot_tran'] = r(max(0., tc - quy_luong_nam / 12), 2)
    return k

def chay(ten, dl):
    return LENH[ten][0](**dl)

def test():
    V, K = {k: chay(k, v[3]) for k, v in LENH.items()}, []
    def e(t, a, b, s=1e-9):
        K.append((t, a, b, abs(a - b) <= s))
    tong = chay('cau_noi', {'khoi': {'SX': {'dau': 950, 'tuyen': 225, 'nghi': 175}, 'KD': {'dau': 470, 'tuyen': 150, 'nghi': 120}, 'KV': {'dau': 190, 'tuyen': 50, 'nghi': 40}, 'VP': {'dau': 290, 'tuyen': 35, 'nghi': 25}}})['tong']
    e('PT01 cuối kỳ', tong['cuoi_tinh'], 2000); e('PT01 tăng %', tong['tang_pct'], 5.3)
    e('PT01 báo lệch', chay('cau_noi', {'khoi': {'X': {'dau': 10, 'tuyen': 2, 'nghi': 1, 'cuoi': 12}}})['khoi']['X']['LECH_voi_ghi_nhan'], 1)
    v = V['tam_quan_ly']; e('PT02 tầm', v['tam_binh_quan'], 2.0); e('PT02 tầng', v['so_tang'], 3)
    v = chay('tam_quan_ly', {'bao_cao': [['A', 'B'], ['B', 'A'], ['C', 'Z']]}); e('PT02 vòng', len(v['bao_cao_vong']), 2); e('PT02 mã lạc', len(v['ma_quan_ly_khong_co_trong_danh_sach']), 1)
    v = V['so_ty_le']; e('PT04 nữ', v['ty_le_so_sanh_pct'], 5.2); e('PT04 nam', v['ty_le_tham_chieu_pct'], 6.6); e('PT04 tỷ số', v['ty_so'], .78, .011)
    e('Fisher bảng nếm trà 3/4 và 1/4', fisher(3, 4, 1, 4), 34 / 70, 1e-9); e('Fisher 1/10 và 11/14', fisher(1, 10, 11, 14), .002759, 1e-5)
    v = V['co_cau']; e('co_cau cộng khớp', v['do_ty_le_diem'] + v['do_co_cau_diem'], v['thay_doi_diem'], .02); e('co_cau chỉ do cơ cấu', v['do_ty_le_diem'], 0)
    v = V['pheu']; e('PT06 hồ sơ mỗi người', v['ho_so_cho_mot_nguoi'], 30.0)
    for a, b in zip(v['bang'][1:], (30.0, 40.0, 36.2, 76.7)): e('PT06 vòng', a['so_vong_truoc_pct'], b)
    v = V['loi_moi']; e('PT09 chung', v['Toàn công ty']['tu_choi_pct'], 20.0); e('PT09 Kinh doanh', v['Kinh doanh']['tu_choi_pct'], 28.6)
    v = V['chi_phi_tuyen']; e('PT08 một người', v['chi_phi_tuyen_mot_nguoi'], 15.0); e('PT08 trực tiếp', v['chi_phi_truc_tiep'], 6302)
    for k, b in zip(('Giới thiệu', 'Trang việc làm', 'Website', 'Headhunt'), (7.2, 15.3, 13.8, 70.7)): e('PT08 ' + k, v['nguon'][k]['chi_phi_mot_nguoi_o_lai'], b)
    v = chay('song_sot', {'nguoi': [[60, 1]] * 50 + [[200, 1]] * 68 + [[365, 0]] * 302}); e('PT10 90 ngày', v['moc_ngay']['90']['con_lai_pct'], 88.1); e('PT10 365 ngày', v['moc_ngay']['365']['con_lai_pct'], 71.9)
    e('KM có mất dấu', V['song_sot']['moc_ngay']['365']['con_lai_pct'], 7 / 8 * 6 / 7 * 4 / 5 * 100, .05)
    v = V['nghi_viec']; e('PT18 chung', v['ty_le_chung_pct'], 18.5); e('PT18 tự nghỉ', v['theo_loai_pct']['Tự nghỉ'], 14.0); e('PT18 đáng tiếc', v['dang_tiec_pct'], 4.9); e('PT18 giữ', v['ty_le_giu_nguoi_pct'], 84.7)
    v = V['chi_phi_nghi']; e('PT20 tổng', v['tong'], 16320); e('PT20 bình quân', v['binh_quan_mot_nguoi'], 59.8); e('PT20 KD', v['nhom']['Kinh doanh']['ty_trong_chi_phi_pct'], 57.0); e('PT20 hòa vốn', v['so_nguoi_can_giu_them_de_hoa_von'], 13)
    for y, g, b in ((2026, 'nam', 738), (2026, 'nu', 684), (2027, 'nam', 741), (2027, 'nu', 688), (2028, 'nam', 744), (2035, 'nu', 720), (2040, 'nu', 720)): e(f'PT21 tuổi {g} {y}', tuoi_huu_thang(y, g), b)
    def h(g, y, m): return chay('tuoi_huu', {'nguoi': [['x', g, y, m]]})['nguoi']['x']['thang_du_tuoi']
    for a, b in ((h('nam', 1961, 1), '04/2021'), (h('nam', 1961, 9), '12/2021'), (h('nam', 1961, 10), '04/2022'), (h('nu', 1966, 1), '05/2021'), (h('nu', 1966, 9), '05/2022')): K.append(('NĐ 135 phụ lục I', a, b, a == b))
    v = V['compa']; e('PT25 compa', v['nguoi']['NV1']['compa_ratio'], .9); e('PT25 vị trí', v['nguoi']['NV1']['vi_tri_trong_dai_pct'], 25.0)
    v = V['tang_luong']; e('PT25 đúng ngân sách', sum(v['tien'].values()), 18, .02)
    v = V['chi_phi_nhan_su']; e('PT26 do người', v['do_them_nguoi'] / 1000, 20.4, .05); e('PT26 do đơn giá', v['do_don_gia'] / 1000, 21.6, .05); e('PT26 tỷ lệ', v['chi_phi_tren_doanh_thu_pct'][1], 14.0); e('PT26 vốn nhân lực', v['ty_suat_von_nhan_luc'], 1.5); e('PT11 cả lao động ngoài', v['tong_luc_luong_tren_doanh_thu_pct'], 15.2); e('PT26 mỗi FTE', v['doanh_thu_moi_fte'], 1578.95, .01)
    v = V['vang_mat']['Toàn công ty']; e('PT28 vắng', v['vang_pct'], 4.0); e('PT28 đột xuất', v['dot_xuat_pct'], 2.6)
    v = V['lam_them']; e('PT29 vượt', len(v['vuot_tran_nam']), 2); e('PT29 tháng', len(v['vuot_40_gio_thang']), 1); e('PT29 trần 300', len(chay('lam_them', {'gio_nam': {'a': 215, 'b': 310}, 'tran_nam': 300})['vuot_tran_nam']), 1)
    v = V['enps']; e('PT30 eNPS', v['enps'], 8); e('PT30 tham gia', v['tham_gia_pct'], 72.0)
    for k, b in (('nghỉ 16.0%', 470), ('nghỉ 18.5%', 520), ('nghỉ 21.0%', 570)): e('PT36 ' + k, V['hoach_dinh'][k]['can_tuyen_toi_thieu'], b)
    v = V['lech_ke_hoach']; e('PT36 lệch', v['tong_lech'], -60); e('PT36 do tuyển', v['do_tuyen'], -80); e('PT36 thực hiện', v['thuc_hien_tuyen_pct'], 85.2)
    v = V['roi_ai']; e('PT40 ROI', v['ty_suat_hoan_von_pct'], -52.4); e('PT40 chính xác', v['chinh_xac_pct'], 92.0)
    v = V['an_toan']; e('PT41 chung', v['Toàn công ty']['tan_suat'], 2.81); e('PT41 nghiêm trọng', v['Toàn công ty']['muc_nghiem_trong'], 43.5); e('PT41 Kho vận', v['Kho vận']['tan_suat'], 6.87); e('PT41 Sản xuất', v['Sản xuất']['tan_suat'], 3.63); e('PT41 Kinh doanh', v['Kinh doanh']['tan_suat'], .99)
    a, b = poisson_ktc(3); e('Poisson 3 dưới', a, .6187, 1e-3); e('Poisson 3 trên', b, 8.7673, 1e-3); e('Poisson 0 trên', poisson_ktc(0)[1], 3.6889, 1e-3)
    v = V['xep_ca']; e('PT44 cần có mặt', v['tong_can_co_mat'], 161); e('PT44 cần xếp', v['tong_can_xep'], 171); e('PT44 chiều', v['ca']['Chiều']['chenh'], -26); e('PT44 đêm', v['ca']['Đêm']['chenh'], 25); e('PT44 khớp', v['muc_khop_pct'], 67.1)
    v = V['sai_so_du_bao']; e('PT44 WAPE', v['wape_pct'], 10.4); e('PT44 chệch', v['do_chech_pct'], -2.5)
    for a, b in ((4.5, .225), (14.5, .95), (34.5, 3.4), (120, .5 + 2 + 6 + 12 + 7)): e(f'PT45 thuế {a}', thue_tncn(a), b, 1e-9)
    v = V['gop_thuc_nhan']['nguoi']; e('PT45 30 triệu', v['NV1']['thuc_nhan'], 26.593, .001); e('PT45 60 triệu', v['NV2']['thuc_nhan'], 50.274, .001); e('PT45 bảo hiểm có trần', v['NV2']['bao_hiem_nld'], 5.407, .001); e('PT45 không thuế', v['NV3']['thue'], 0)
    v = V['cau_noi_luong']; e('PT45 chưa giải thích', v['chua_giai_thich'], .18, 1e-9); e('PT45 tỷ lệ', v['chua_giai_thich_pct'], .61)
    v = V['phuc_loi']; e('PT46 tổng', v['tong_chi_phi'], 17.56); e('PT46 phòng tập', v['khoan']['Thẻ phòng tập']['gia_tri_tren_chi_phi'], .44); e('PT46 học phí', v['khoan']['Học phí cho con']['gia_tri_tren_chi_phi'], 2.11); e('PT46 trần', v['tran_mot_thang_luong'], 28.58)
    for t, a, b, ok in K:
        print('ĐẠT ' if ok else 'HỎNG', t, a, b)
    n = sum(not k[3] for k in K)
    print(f'{len(K) - n}/{len(K)} đạt')
    return 1 if n else 0

def main(a):
    if len(a) < 2 or a[1] in ('-h', '--help', 'list'):
        print(__doc__)
        for k, (f, pt, m, v) in LENH.items():
            print(f'{k}  (PT {pt}): {m}\n    {json.dumps(v, ensure_ascii=False)}')
        return 0
    if a[1] == 'test':
        return test()
    if a[1] not in LENH:
        print(json.dumps({'loi': f'không có lệnh {a[1]}', 'lenh_co_san': list(LENH)}, ensure_ascii=False))
        return 2
    try:
        s = a[2] if len(a) > 2 else sys.stdin.read()
        if s.startswith('@'):
            with open(s[1:], encoding='utf-8') as f:
                s = f.read()
        print(json.dumps(chay(a[1], json.loads(s)), ensure_ascii=False, indent=1))
        return 0
    except (ValueError, TypeError, KeyError, IndexError, AttributeError, ZeroDivisionError, OSError) as x:
        print(json.dumps({'loi': f'{type(x).__name__}: {x}', 'vi_du_dau_vao': LENH[a[1]][3]}, ensure_ascii=False))
        return 2

if __name__ == '__main__':
    sys.exit(main(sys.argv))
