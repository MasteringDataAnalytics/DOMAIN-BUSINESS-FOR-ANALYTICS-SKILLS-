#!/usr/bin/env python3
"""Công cụ tính chỉ số sản phẩm (chỉ dùng thư viện chuẩn của Python).

Cách gọi:  python3 product_metrics.py LỆNH khóa=giá_trị ...
Tỷ lệ nhập dạng thập phân (0.05) hoặc phần trăm có dấu % (5%). Danh sách ngăn bằng dấu phẩy.
Kết quả in ra JSON; mục "luu_y" nêu giả định cần ghi kèm khi báo cáo.

LỆNH
  unit       PT 06  arpu= margin= churn= cac=
  revenue    PT 06, 27  start= new= expansion= contraction= churned=
  rice       PT 13  reach= impact= confidence= effort=
  wsjf       PT 13  value= time= risk= size=
  funnel     PT 26, 19  steps=300000,210000,165000  [names=a,b,c]
  users      PT 21  prev=retained,activated,returned  now=retained,activated,returned
  decompose  tách thay đổi của tích số  before=a,b,c  after=a,b,c  [names=...]
  mix        tách thay đổi của tỷ lệ chung thành phần do cơ cấu và phần do từng nhóm
             n1=20000,8000 x1=... n2=... x2=... [names=kênh A,kênh B]   (1 = kỳ trước, 2 = kỳ này; n = mẫu số, x = tử số)
  sample     PT 22  base= mde=      (mde là chênh lệch TUYỆT ĐỐI)
  abtest     PT 22  n1= x1= n2= x2= [split=0.5]   (1 = đối chứng, 2 = nhóm thử)
  npv        PT 28  capex= flows=0.9,1.8,2.4 rate=
  slo        PT 29  target= total= errors=
  aicost     PT 31  requests= success= handoff= human_cost= model_cost=
  sus        PT 19  answers=4,2,... (đủ 10 câu, thang 1-5)
  retention  PT 21  file=events.csv [user=user_id] [date=event_date] [days=1,7,30] [mode=exact|onafter] [asof=YYYY-MM-DD] [group=cột tách, ví dụ kenh]
  selftest   chạy lại toàn bộ ví dụ kiểm tra
"""
import csv, json, math, sys
from collections import defaultdict
from datetime import date, datetime

Z95, Z80 = 1.959964, 0.841621


def num(s):
    s = str(s).strip().replace('_', '')
    return float(s[:-1]) / 100 if s.endswith('%') else float(s)


def lst(s): return [num(x) for x in str(s).split(',')]


def div(a, b, what):
    if b == 0: raise ValueError(f'Mẫu số bằng 0: {what}')
    return a / b


def rate(x, name):
    if not 0 <= x <= 1: raise ValueError(f'{name} phải nằm trong 0-1 (hoặc ghi dạng 5%); đang nhận {x}')
    return x


def pfrom_z(z): return math.erfc(abs(z) / math.sqrt(2))


def unit(arpu, margin, churn, cac):
    arpu, cac, margin, churn = num(arpu), num(cac), rate(num(margin), 'margin'), rate(num(churn), 'churn')
    ltv, gross = div(arpu * margin, churn, 'churn'), div(arpu, churn, 'churn')
    return {'ltv': ltv, 'ltv_cac': div(ltv, cac, 'cac'), 'ltv_cac_chua_nhan_bien_gop': gross / cac,
            'hoan_von_cac_thang': div(cac, arpu * margin, 'arpu x margin'),
            'luu_y': ['Ngưỡng LTV/CAC > 3 của David Skok áp cho LTV chưa nhân biên gộp, với biên gộp từ 80%.',
                      'Rời bỏ dưới 1%/tháng làm LTV phình to: giới hạn vòng đời hoặc tính theo cohort.' if churn < .01 else 'Ghi rõ rời bỏ tính theo số khách hay theo doanh thu.']}


def revenue(start, new, expansion, contraction, churned):
    s, n, e, c, l = map(num, (start, new, expansion, contraction, churned))
    if min(s, n, e, c, l) < 0: raise ValueError('Nhập mọi dòng doanh thu là số dương, kể cả thu hẹp và mất đi')
    lost = c + l
    return {'cuoi_ky': s + n + e - c - l, 'nrr': div(s + e - c - l, s, 'start'), 'grr': (s - c - l) / s, 'tang_truong_rong': (n + e - c - l) / s,
            'quick_ratio': (n + e) / lost if lost else None, 'thay_doi_neu_khong_co_khach_moi': e - c - l,
            'luu_y': ['NRR, GRR tính trên tập khách đầu kỳ, theo đúng độ dài kỳ đã nhập; muốn so với chuẩn năm phải tính trên 12 tháng.']}


def rice(reach, impact, confidence, effort):
    return {'rice': div(num(reach) * num(impact) * rate(num(confidence), 'confidence'), num(effort), 'effort'),
            'luu_y': ['Chỉ so các hạng mục dùng cùng đơn vị Reach (kỳ thời gian) và Effort.']}


def wsjf(value, time, risk, size):
    cod = num(value) + num(time) + num(risk)
    return {'chi_phi_tri_hoan': cod, 'wsjf': div(cod, num(size), 'size'), 'luu_y': ['Điểm chỉ có ý nghĩa tương đối trong cùng một đợt chấm.']}


def funnel(steps, names=None):
    s = lst(steps); nm = names.split(',') if names else [f'Bước {i+1}' for i in range(len(s))]
    if len(s) < 2 or len(nm) != len(s): raise ValueError('Cần ít nhất 2 bước và số tên bằng số bước')
    r = [{'tu': nm[i], 'toi': nm[i+1], 'chuyen_buoc': div(s[i+1], s[i], nm[i]), 'mat': s[i] - s[i+1]} for i in range(len(s)-1)]
    note = ['Tách theo kênh hoặc cohort trước khi kết luận; ghi rõ khung thời gian của phễu.']
    if any(x['mat'] < 0 for x in r): note.append('CẢNH BÁO: có bước sau lớn hơn bước trước, kiểm tra định nghĩa sự kiện.')
    return {'cac_buoc': r, 'toan_pheu': s[-1] / s[0], 'mat_nhieu_nguoi_nhat': max(r, key=lambda x: x['mat']), 'ty_le_chuyen_thap_nhat': min(r, key=lambda x: x['chuyen_buoc']), 'luu_y': note}


def users(prev, now):
    a, b = lst(prev), lst(now)
    if len(a) != 3 or len(b) != 3: raise ValueError('Cần đủ ba dòng: giữ lại, mới kích hoạt, quay lại')
    k = ['giu_lai', 'moi_kich_hoat', 'quay_lai']
    return {'ky_truoc': sum(a), 'ky_nay': sum(b), 'thay_doi': sum(b) - sum(a), 'dong_gop': {k[i]: b[i] - a[i] for i in range(3)}}


def decompose(before, after, names=None):
    a, b = lst(before), lst(after)
    if len(a) != len(b): raise ValueError('before và after phải có cùng số nhân tố')
    if min(a + b) <= 0: raise ValueError('Mọi nhân tố phải lớn hơn 0 để tách theo log')
    nm = names.split(',') if names else [f'Nhân tố {i+1}' for i in range(len(a))]
    A, B = math.prod(a), math.prod(b); L = A if math.isclose(A, B) else (B - A) / math.log(B / A)
    return {'truoc': A, 'sau': B, 'thay_doi': B - A, 'dong_gop': {nm[i]: L * math.log(b[i] / a[i]) for i in range(len(a))},
            'luu_y': ['Tách theo log (LMDI): các phần cộng lại đúng bằng tổng thay đổi, không phụ thuộc thứ tự nhân tố. Tách tuần tự cho số hơi khác.']}


def mix(n1, x1, n2, x2, names=None):
    n1, x1, n2, x2 = map(lst, (n1, x1, n2, x2)); k = len(n1)
    if k < 2 or not (len(x1) == len(n2) == len(x2) == k): raise ValueError('Bốn danh sách phải cùng số nhóm, tối thiểu 2 nhóm')
    if min(n1 + n2) <= 0: raise ValueError('Mỗi nhóm phải có mẫu số lớn hơn 0 ở cả hai kỳ')
    nm = names.split(',') if names else [f'Nhóm {i+1}' for i in range(k)]
    if len(nm) != k: raise ValueError('Số tên phải bằng số nhóm')
    A, B = sum(n1), sum(n2); w1, w2 = [v / A for v in n1], [v / B for v in n2]; r1, r2 = [a / b for a, b in zip(x1, n1)], [a / b for a, b in zip(x2, n2)]
    R1, R2 = sum(x1) / A, sum(x2) / B
    cc = [(w2[i] - w1[i]) * ((r1[i] + r2[i]) / 2 - (R1 + R2) / 2) for i in range(k)]; tl = [(w1[i] + w2[i]) / 2 * (r2[i] - r1[i]) for i in range(k)]
    return {'ty_le_chung_truoc': R1, 'ty_le_chung_sau': R2, 'thay_doi': R2 - R1, 'do_co_cau': sum(cc), 'do_tung_nhom_thay_doi': sum(tl),
            'chi_tiet': {nm[i]: {'ty_trong': [w1[i], w2[i]], 'ty_le': [r1[i], r2[i]], 'do_co_cau': cc[i], 'do_ty_le': tl[i]} for i in range(k)},
            'luu_y': ['Hai phần cộng lại đúng bằng tổng thay đổi. Phần cơ cấu lớn nghĩa là thành phần người dùng đổi, chưa chắc sản phẩm tốt lên hay xấu đi.']}


def sample(base, mde):
    p, d = rate(num(base), 'base'), num(mde)
    if d <= 0 or p + d >= 1: raise ValueError('mde phải dương và base + mde nhỏ hơn 1')
    q = p + d; m = (p + q) / 2
    ex = (Z95 * math.sqrt(2 * m * (1 - m)) + Z80 * math.sqrt(p * (1 - p) + q * (1 - q))) ** 2 / d ** 2
    return {'moi_nhom_quy_tac_16': math.ceil(16 * p * (1 - p) / d ** 2 - 1e-6), 'moi_nhom_cong_thuc_day_du': math.ceil(ex), 'mde_tuong_doi': d / p if p else None,
            'luu_y': ['Mức ý nghĩa 5% hai phía, lực kiểm định 80%, hai nhóm bằng nhau.', 'mde là chênh lệch tuyệt đối (0.5% nghĩa là 0,5 điểm phần trăm).', 'Chốt cỡ mẫu trước khi chạy và không dừng sớm.']}


def abtest(n1, x1, n2, x2, split='0.5'):
    n1, x1, n2, x2, sp = map(num, (n1, x1, n2, x2, split))
    if not (0 <= x1 <= n1 and 0 <= x2 <= n2 and n1 and n2 and 0 < sp < 1): raise ValueError('Kiểm tra lại n, x (x không vượt n) và split')
    p1, p2 = x1 / n1, x2 / n2; d = p2 - p1; se = math.sqrt(p1*(1-p1)/n1 + p2*(1-p2)/n2)
    pool = (x1 + x2) / (n1 + n2); z = div(d, math.sqrt(pool*(1-pool)*(1/n1 + 1/n2)), 'phương sai')
    N = n1 + n2; e2 = N * sp; e1 = N - e2; srm = math.erfc(math.sqrt(((n1-e1)**2/e1 + (n2-e2)**2/e2) / 2))
    lo, hi = d - Z95*se, d + Z95*se
    if srm < .001: kl = 'KHÔNG ĐỌC KẾT QUẢ: tỷ lệ chia nhóm lệch so với thiết kế, tìm lỗi kỹ thuật trước.'
    elif lo > 0: kl = 'Nhóm thử cao hơn đối chứng, khoảng tin cậy nằm hẳn phía dương.'
    elif hi < 0: kl = 'Nhóm thử thấp hơn đối chứng, khoảng tin cậy nằm hẳn phía âm.'
    else: kl = 'Chưa kết luận được: khoảng tin cậy cắt qua 0. Không đồng nghĩa với "không có tác động".'
    note = ['Chỉ có giá trị nếu cỡ mẫu và chỉ số chính đã chốt trước khi chạy.', 'Quy mức cải thiện về giá trị kinh doanh tuyệt đối.']
    if min(x1, x2, n1-x1, n2-x2) < 10: note.append('CẢNH BÁO: ít hơn 10 sự kiện ở một ô, xấp xỉ chuẩn không đáng tin.')
    return {'doi_chung': p1, 'nhom_thu': p2, 'chenh_lech_tuyet_doi': d, 'cai_thien_tuong_doi': d / p1 if p1 else None, 'khoang_tin_cay_95': [lo, hi],
            'p_value': pfrom_z(z), 'p_chia_nhom_SRM': srm, 'ket_luan': kl, 'luu_y': note}


def npv(capex, flows, rate_=None, **kw):
    c, f, r = num(capex), lst(flows), num(rate_ if rate_ is not None else kw['rate'])
    pv = sum(x / (1 + r) ** (t + 1) for t, x in enumerate(f)); cum = 0; pay = None
    for t, x in enumerate(f):
        if pay is None and x > 0 and cum + x >= c: pay = t + (c - cum) / x
        cum += x
    return {'npv': pv - c, 'roi': div(sum(f) - c, c, 'capex'), 'hoan_von_nam': pay, 'muc_dat_dong_tien_de_hoa_von': div(c, pv, 'giá trị hiện tại dòng tiền'),
            'npv_khi_dong_tien_giam_20pct': .8 * pv - c, 'npv_khi_von_tang_20pct': pv - 1.2 * c,
            'luu_y': ['Dòng tiền coi như nhận cuối mỗi năm.', 'Thời gian hoàn vốn tính trên dòng tiền chưa chiết khấu.', 'Lãi suất chiết khấu lấy theo quy định của tài chính công ty.']}


def slo(target, total, errors):
    t, n, e = rate(num(target), 'target'), num(total), num(errors); al = (1 - t) * n
    return {'ty_le_tot': 1 - div(e, n, 'total'), 'loi_duoc_phep': al, 'tieu_ngan_sach_loi': div(e, al, 'ngân sách lỗi (SLO 100%)'), 'con_lai': al - e}


def aicost(requests, success, handoff, human_cost, model_cost):
    n, s, h = num(requests), rate(num(success), 'success'), rate(num(handoff), 'handoff'); hc = n * h * num(human_cost); mc = num(model_cost)
    return {'tac_vu_thanh_cong': n * s, 'chi_phi_nguoi': hc, 'chi_phi_mo_hinh': mc, 'tong_chi_phi': hc + mc, 'chi_phi_moi_tac_vu_thanh_cong': div(hc + mc, n * s, 'tác vụ thành công'),
            'luu_y': ['Đọc tỷ lệ thành công theo từng chủ đề, không chỉ bình quân.']}


def sus(answers):
    a = lst(answers)
    if len(a) != 10 or any(x not in (1, 2, 3, 4, 5) for x in a): raise ValueError('SUS cần đủ 10 câu, mỗi câu là số nguyên từ 1 tới 5')
    return {'sus': 2.5 * sum((x - 1) if i % 2 == 0 else (5 - x) for i, x in enumerate(a)), 'luu_y': ['Đây là điểm của một người; báo cáo điểm trung bình kèm cỡ mẫu. SUS không phải phần trăm.']}


def retention(file, user='user_id', date='event_date', days='1,7,30', mode='exact', asof=None, group=None):
    if mode not in ('exact', 'onafter'): raise ValueError('mode là exact hoặc onafter')
    ev = defaultdict(set); bad = 0; first = {}
    with open(file, encoding='utf-8-sig', newline='') as fh:
        rd = csv.DictReader(fh)
        for c in (user, date) + ((group,) if group else ()):
            if c not in (rd.fieldnames or []): raise ValueError(f'Không thấy cột {c}; các cột hiện có: {rd.fieldnames}')
        for row in rd:
            try: d = datetime.fromisoformat((row[date] or '').strip()[:10]).date()
            except ValueError: bad += 1; continue
            if not row[user]: bad += 1; continue
            ev[row[user]].add(d)
            if group and (row[user] not in first or d < first[row[user]][0]): first[row[user]] = (d, row[group] or '(trống)')
    if not ev: raise ValueError('Không đọc được sự kiện hợp lệ nào (ngày cần dạng YYYY-MM-DD)')
    end = datetime.fromisoformat(asof).date() if asof else max(max(v) for v in ev.values())
    D = [int(x) for x in str(days).split(',')]; co = defaultdict(list)
    for u, v in ev.items():
        m = min(v).strftime('%Y-%m'); co[m].append((min(v), v))
        if group: co[f'{m} | {first[u][1]}'].append((min(v), v))
    out = {}
    for k in sorted(co):
        r = {'co_nguoi_dung': len(co[k])}
        for d in D:
            el = [(s, v) for s, v in co[k] if (end - s).days >= d]
            hit = sum(1 for s, v in el if any(((x - s).days == d) if mode == 'exact' else ((x - s).days >= d and x <= end) for x in v))
            r[f'D{d}'] = {'du_thoi_gian': len(el), 'con_hoat_dong': hit, 'ty_le': hit / len(el) if el else None}
        out[k] = r
    return {'cach_do': 'hoạt động đúng ngày N' if mode == 'exact' else 'hoạt động vào ngày N hoặc sau đó', 'du_lieu_toi_ngay': str(end), 'cohort': out, 'dong_loi_bo_qua': bad,
            'luu_y': ['Cohort lấy theo sự kiện đầu tiên CÓ TRONG FILE: nếu file không chứa toàn bộ lịch sử, người dùng cũ sẽ bị tính thành người mới.',
                      'Chỉ tính người đã đủ N ngày kể từ lần đầu, để cohort mới không bị thấp giả.'] + (['Mỗi người dùng được gán vào nhóm ghi ở sự kiện đầu tiên.'] if group else []) + (['Với onafter, cohort cũ có nhiều thời gian quay lại hơn nên thường cao hơn; không so trực tiếp với cohort mới.'] if mode == 'onafter' else [])}


def selftest():
    import os, tempfile
    ok = 0
    def eq(n, got, want, tol):
        nonlocal ok
        assert abs(got - want) <= tol, f'{n}: {got} khác {want}'
        ok += 1
    u = unit('200000', '75%', '2.5%', '2400000'); eq('ltv', u['ltv'], 6e6, 1); eq('ltv/cac', u['ltv_cac'], 2.5, 1e-9); eq('skok', u['ltv_cac_chua_nhan_bien_gop'], 3.33, .01); eq('payback', u['hoan_von_cac_thang'], 16, 1e-9)
    r = revenue(8, .63, .12, .05, .20); eq('cuối kỳ', r['cuoi_ky'], 8.5, 1e-9); eq('quick', r['quick_ratio'], 3, 1e-9); eq('growth', r['tang_truong_rong'], .0625, 1e-9); eq('không khách mới', r['thay_doi_neu_khong_co_khach_moi'], -.13, 1e-9)
    eq('rice1', rice(24000, 2, '80%', 2)['rice'], 19200, 1e-6); eq('rice2', rice(36000, .5, '50%', 10)['rice'], 900, 1e-6)
    f = funnel('300000,210000,165000,120000,42000'); eq('phễu', f['toan_pheu'], .14, 1e-9); eq('mất nhiều', f['mat_nhieu_nguoi_nhat']['mat'], 90000, 0)
    w = users('820000,135000,45000', '780000,120000,50000'); eq('người dùng', w['thay_doi'], -50000, 0); eq('giữ lại', w['dong_gop']['giu_lai'], -40000, 0)
    d = decompose('400000,0.3,60000', '400000,0.14,60000'); eq('tách', sum(d['dong_gop'].values()), d['thay_doi'], 1); eq('hụt', d['thay_doi'], -3.84e9, 1)
    s = sample('5%', '0.5%'); eq('cỡ mẫu', s['moi_nhom_quy_tac_16'], 30400, 0); eq('cỡ mẫu đủ', s['moi_nhom_cong_thuc_day_du'], 31234, 5)
    t = abtest(10000, 500, 10000, 600); eq('ab', t['chenh_lech_tuyet_doi'], .01, 1e-12); eq('ab p', t['p_value'], .00203, .0002); assert 'KHÔNG ĐỌC' in abtest(10000, 500, 9000, 500)['ket_luan']; ok += 1
    n = npv(3, '.9,1.8,2.4', rate='15%'); eq('npv', n['npv'], .72, .005); eq('roi', n['roi'], .7, 1e-9); eq('hoàn vốn', n['hoan_von_nam'], 2.125, 1e-9); eq('npv -20', n['npv_khi_dong_tien_giam_20pct'], -.02, .005); eq('npv vốn', n['npv_khi_von_tang_20pct'], .12, .005)
    o = slo('99.9%', 4e6, 5200); eq('slo', o['tieu_ngan_sach_loi'], 1.3, 1e-6); eq('được phép', o['loi_duoc_phep'], 4000, 1e-3)
    a = aicost(200000, '78%', '15%', 8000, 180e6); eq('ai', a['chi_phi_moi_tac_vu_thanh_cong'], 2692, 1); eq('ai người', a['chi_phi_nguoi'], 240e6, 1)
    m = mix('70,30', '28,4.5', '30,70', '12,10.5'); eq('cơ cấu', m['do_co_cau'], -.1, 1e-9); eq('nhóm', m['do_tung_nhom_thay_doi'], 0, 1e-9); eq('mix tổng', m['thay_doi'], -.1, 1e-9)
    eq('sus', sus('5,1,5,1,5,1,5,1,5,1')['sus'], 100, 0); eq('sus3', sus('3,3,3,3,3,3,3,3,3,3')['sus'], 50, 0)
    with tempfile.NamedTemporaryFile('w', suffix='.csv', delete=False) as fh:
        fh.write('user_id,event_date\na,2026-01-01\na,2026-01-08\nb,2026-01-01\nb,2026-01-12\nc,2026-01-10\n')
    x = retention(fh.name, days='7'); eq('D7', x['cohort']['2026-01']['D7']['ty_le'], .5, 0); eq('đủ thời gian', x['cohort']['2026-01']['D7']['du_thoi_gian'], 2, 0)
    eq('D7+', retention(fh.name, days='7', mode='onafter')['cohort']['2026-01']['D7']['ty_le'], 1, 0); os.unlink(fh.name)
    return {'dat': ok, 'ket_qua': 'Tất cả ví dụ kiểm tra đều khớp'}


CMD = {f.__name__: f for f in (unit, revenue, rice, wsjf, funnel, users, decompose, mix, sample, abtest, npv, slo, aicost, sus, retention, selftest)}


def clean(o):
    if isinstance(o, float): return float(f'{o:.6g}') if abs(o) < 1e6 else round(o, 2)
    if isinstance(o, dict): return {k: clean(v) for k, v in o.items()}
    return [clean(v) for v in o] if isinstance(o, list) else o


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in CMD: print(__doc__); sys.exit(0 if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help') else 2)
    try:
        kw = dict(a.split('=', 1) for a in sys.argv[2:])
        print(json.dumps(clean(CMD[sys.argv[1]](**kw)), ensure_ascii=False, indent=1))
    except (ValueError, TypeError, KeyError, OSError) as e:
        print(f'LỖI: {e}\nXem cách gọi: python3 product_metrics.py --help', file=sys.stderr); sys.exit(1)
