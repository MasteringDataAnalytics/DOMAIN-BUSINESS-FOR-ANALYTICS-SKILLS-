#!/usr/bin/env python3
"""Tính các chỉ số bán hàng dễ sai khi làm tay. Mỗi lệnh đọc CSV hoặc XLSX, in bảng markdown kèm CẢNH BÁO.

Cột chuẩn có thể khác tên cột trong file: dùng --map chuẩn=tên_cột (lặp lại được).
  profile    opp_id, outcome, created, closed, amount
  winrate    outcome, amount              [--by cột] [--dedupe opp_id]
  velocity   outcome, amount, created, closed  [--by cột]
  bridge     customer, period, revenue    --prev P0 --curr P1
  pvm        product, period, qty, revenue  --prev P0 --curr P1
  coverage   amount, last_activity        --target T --asof NGÀY [--winrate 0.2] (thêm stage, stage_days nếu có)
  wmape      forecast, actual             (thêm naive nếu có)
  aging      amount, due                  --asof NGÀY --revenue R [--days 365] [--vat 0.08]
  attainment quota, actual                [--company-target T]
Ví dụ: python sales_metrics.py winrate opps.csv --map outcome=KetQua --map amount=GiaTri --by PhanKhuc
"""
import argparse, sys
import pandas as pd

WON = {'won', 'closed won', 'thắng', 'thang', 'trúng', 'win'}
LOST = {'lost', 'closed lost', 'thua', 'thua đối thủ', 'loss'}
NODEC = {'no decision', 'no_decision', 'không quyết định', 'khách không quyết định', 'khong quyet dinh'}
MIN_N = 30
warns = []


def warn(t):
    if t not in warns: warns.append(t)


def vn(v, d=1):
    if v is None or pd.isna(v): return 'không tính được'
    return f'{v:,.{d}f}'.replace(',', '§').replace('.', ',').replace('§', '.')


def pct(a, b, d=1):
    return vn(a / b * 100, d) + '%' if b else 'không tính được'


def table(head, rows):
    out = ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)]
    return '\n'.join(out + ['| ' + ' | '.join(map(str, r)) + ' |' for r in rows])


def norm_outcome(s):
    def f(x):
        if pd.isna(x) or str(x).strip() == '': return 'open'
        k = str(x).strip().lower()
        return 'won' if k in WON else 'lost' if k in LOST else 'nodec' if k in NODEC else 'open?' if k not in {'open', 'mở', 'đang mở'} else 'open'
    r = s.map(f)
    odd = sorted(set(s[r == 'open?'].astype(str)))
    if odd: warn(f'Giá trị kết quả không nhận ra, đang coi là còn mở: {", ".join(odd[:8])}. Kiểm tra lại hoặc chuẩn hóa về won / lost / no_decision.')
    return r.replace('open?', 'open')


def num(df, c):
    v = pd.to_numeric(df[c], errors='coerce'); bad = int(v.isna().sum())
    if bad: warn(f'Cột {c}: {bad} dòng trống hoặc không phải số, bị bỏ khỏi phép tính giá trị.')
    return v


def date(df, c):
    v = pd.to_datetime(df[c], errors='coerce', format='mixed'); bad = int((v.isna() & df[c].notna()).sum())
    if bad: warn(f'Cột {c}: {bad} ngày không đọc được. Dùng dạng YYYY-MM-DD để tránh nhầm ngày và tháng.')
    return v


def groups(df, by):
    yield 'Tất cả', df
    if by:
        for k, g in df.groupby(by, dropna=False): yield k, g


def profile(df, a):
    n = len(df); rows = []
    if 'opp_id' in df: rows.append(('Mã cơ hội trùng', int(df.opp_id.duplicated().sum()), pct(df.opp_id.duplicated().sum(), n)))
    for c in [c for c in ('outcome', 'created', 'closed', 'amount') if c in df]:
        k = int(df[c].isna().sum()); rows.append((f'Thiếu {c}', k, pct(k, n)))
    if {'created', 'closed'} <= set(df):
        cr, cl = date(df, 'created'), date(df, 'closed'); d = (cl - cr).dt.days
        rows.append(('Ngày đóng trước ngày tạo', int((d < 0).sum()), pct((d < 0).sum(), n)))
        if 'outcome' in df:
            w = norm_outcome(df.outcome) == 'won'; q = int((w & (d <= 7) & (d >= 0)).sum())
            rows.append(('Cơ hội thắng tạo và đóng trong 7 ngày', q, pct(q, int(w.sum()))))
            if w.sum() and q / w.sum() > .2: warn('Nhiều cơ hội chỉ được nhập khi gần thắng, nên tỷ lệ thắng cao giả tạo.')
    if 'outcome' in df:
        o = norm_outcome(df.outcome)
        if (o != 'open').any() and not (o == 'nodec').any(): warn('Không có kết cục "khách không quyết định". Nhiều khả năng đang bị gộp vào thua đối thủ.')
    print(f'Số dòng: {n}\n\n' + table(['Kiểm tra', 'Số dòng', 'Tỷ lệ'], rows))


def dedupe(df):
    if 'opp_id' in df and df.opp_id.duplicated().any():
        k = int(df.opp_id.duplicated().sum()); warn(f'Đã bỏ {k} dòng trùng opp_id, giữ dòng cuối.')
        return df.drop_duplicates('opp_id', keep='last')
    if 'opp_id' not in df: warn('Không có opp_id nên chưa kiểm tra được bản ghi trùng.')
    return df


def winrate(df, a):
    df = dedupe(df).copy(); df['o'] = norm_outcome(df.outcome); df['v'] = num(df, 'amount') if 'amount' in df else float('nan'); rows = []
    op = int((df.o == 'open').sum())
    if op: warn(f'{op} cơ hội còn mở không nằm trong mẫu số.')
    for k, g in groups(df, a.by):
        c = g[g.o != 'open']; w = c[c.o == 'won']; l = c[c.o == 'lost']; nd = c[c.o == 'nodec']
        rows.append((k, len(c), len(w), pct(len(w), len(c)), pct(w.v.sum(), c.v.sum()), pct(len(w), len(w) + len(l)), pct(len(nd), len(c))))
        if len(c) < MIN_N: warn(f'Nhóm {k}: chỉ {len(c)} cơ hội đã đóng, dưới {MIN_N}, không nên kết luận.')
    print(table(['Nhóm', 'Đã đóng', 'Thắng', 'Tỷ lệ thắng (số lượng)', 'Tỷ lệ thắng (giá trị)', 'Thắng khi có quyết định', 'Không quyết định'], rows))


def velocity(df, a):
    df = dedupe(df).copy(); df['o'] = norm_outcome(df.outcome); df['v'] = num(df, 'amount')
    df['d'] = (date(df, 'closed') - date(df, 'created')).dt.days; rows = []
    for k, g in groups(df, a.by):
        c = g[g.o != 'open']; w = c[(c.o == 'won')]
        cyc = w.d[w.d >= 0]
        if not len(c) or not len(w) or not cyc.mean(): rows.append((k, len(c), len(w), '-', '-', '-', '-')); continue
        wr, av = len(w) / len(c), w.v.mean()
        rows.append((k, len(c), len(w), vn(av), f'{vn(cyc.mean(), 0)} / {vn(cyc.median(), 0)}', pct(len(w), len(c)), vn(len(c) * wr * av / cyc.mean(), 2)))
        if len(c) < MIN_N: warn(f'Nhóm {k}: chỉ {len(c)} cơ hội đã đóng, dưới {MIN_N}, không nên kết luận.')
    if a.by: warn('Tốc độ tính gộp không bằng tổng các nhóm. Dùng số theo nhóm để so sánh.')
    print(table(['Nhóm', 'Đã đóng', 'Thắng', 'Giá trị bình quân', 'Chu kỳ bình quân / trung vị (ngày)', 'Tỷ lệ thắng', 'Giá trị mỗi ngày'], rows))


def two(df, a, key, cols):
    df = df.copy(); df['period'] = df.period.astype(str)
    for c in cols: df[c] = num(df, c)
    miss = [p for p in (a.prev, a.curr) if p not in set(df.period)]
    if miss: sys.exit(f'Không có kỳ {miss} trong dữ liệu. Các kỳ có: {sorted(set(df.period))}')
    g = df.groupby([key, 'period'])[cols].sum().unstack(fill_value=0)
    return g


def bridge(df, a):
    g = two(df, a, 'customer', ['revenue'])['revenue']; p, c = g[a.prev], g[a.curr]; d = c - p
    if (g < 0).any().any(): warn('Có khách doanh thu âm (hàng trả lại, điều chỉnh). Kiểm tra trước khi xếp nhóm.')
    new, ch = c[(p <= 0) & (c > 0)].sum(), p[(p > 0) & (c <= 0)].sum()
    both = (p > 0) & (c > 0); up, dn = d[both & (d > 0)].sum(), -d[both & (d < 0)].sum(); P, C = p.sum(), c.sum()
    rows = [('Doanh thu ' + a.prev, vn(P)), ('− Rời bỏ', vn(ch)), ('− Thu hẹp', vn(dn)), ('+ Mở rộng', vn(up)), ('+ Khách mới', vn(new)), ('Doanh thu ' + a.curr, vn(C))]
    other = C - (P - ch - dn + up + new)
    if abs(other) > 1e-6 * max(1, abs(C)): rows.insert(5, ('Điều chỉnh khác', vn(other)))
    print(table(['Khoản', 'Giá trị'], rows)); act = int((p > 0).sum())
    print('\n' + table(['Chỉ số', 'Kết quả'], [('Tỷ lệ giữ doanh thu gộp', pct(P - ch - dn, P)), ('Tỷ lệ giữ doanh thu ròng', pct(P - ch - dn + up, P)), ('Tỷ lệ khách rời bỏ', pct(int(((p > 0) & (c <= 0)).sum()), act)), ('Tăng trưởng', pct(C - P, P))]))
    warn('Khách "mới" gồm cả khách cũ quay lại nếu dữ liệu chỉ có hai kỳ.')


def pvm(df, a):
    g = two(df, a, 'product', ['qty', 'revenue']); q0, q1 = g['qty'][a.prev], g['qty'][a.curr]; r0, r1 = g['revenue'][a.prev], g['revenue'][a.curr]
    both = (q0 > 0) & (q1 > 0); rows = []; P = V = 0
    for k in g.index[both]:
        p0, p1 = r0[k] / q0[k], r1[k] / q1[k]; pe, ve = (p1 - p0) * q1[k], (q1[k] - q0[k]) * p0; P += pe; V += ve
        rows.append((k, vn(r0[k]), vn(pe), vn(ve), vn(r1[k])))
    n, x = r1[~both & (q1 > 0)].sum(), r0[~both & (q0 > 0)].sum(); T0, T1 = r0.sum(), r1.sum()
    print(table(['Sản phẩm bán cả hai kỳ', a.prev, 'Hiệu ứng giá', 'Hiệu ứng lượng', a.curr], rows))
    chk = T1 - T0 - (P + V + n - x)
    print('\n' + table(['Tổng hợp', 'Giá trị'], [('Doanh thu ' + a.prev, vn(T0)), ('Hiệu ứng giá', vn(P)), ('Hiệu ứng lượng', vn(V)), ('Sản phẩm mới', vn(n)), ('Sản phẩm ngừng bán', vn(-x)), ('Doanh thu ' + a.curr, vn(T1)), ('Chênh lệch đối chiếu', vn(chk, 4))]))
    if abs(chk) > 1e-6 * max(1, abs(T1)): warn('Tổng hiệu ứng chưa khớp doanh thu, có dòng doanh thu nhưng không có lượng.')
    warn('Công thức: giá × lượng kỳ này, lượng × giá kỳ trước. Đổi thứ tự tách sẽ ra số khác. Nếu nhóm gồm nhiều mã, hiệu ứng giá có lẫn cơ cấu, nên tính ở cấp mã sản phẩm.')


def coverage(df, a):
    v = num(df, 'amount').fillna(0); la = date(df, 'last_activity'); asof = pd.Timestamp(a.asof)
    stale = la.isna() | ((asof - la).dt.days > 30)
    if la.isna().any(): warn(f'{int(la.isna().sum())} cơ hội không có ngày tương tác, đang tính là đứng yên.')
    if {'stage', 'stage_days'} <= set(df):
        sd = num(df, 'stage_days'); stale |= sd > 2 * sd.groupby(df.stage).transform('median'); warn('Trung vị ngày ở giai đoạn lấy từ pipeline hiện tại. Có lịch sử giai đoạn thì nên dùng trung vị lịch sử.')
    O, S = v.sum(), v[stale].sum(); rows = [('Pipeline mở', vn(O)), ('Trong đó đứng yên', f'{vn(S)} ({pct(S, O)})'), ('Độ phủ', vn(O / a.target, 2) + ' lần'), ('Độ phủ sạch', vn((O - S) / a.target, 2) + ' lần')]
    if a.winrate: rows += [('Độ phủ cần thiết', vn(1 / a.winrate, 2) + ' lần'), ('Pipeline sạch còn thiếu', vn(max(0, a.target / a.winrate - (O - S))))]
    else: warn('Chưa có tỷ lệ thắng theo giá trị nên chưa biết độ phủ cần thiết. Không dùng mức 3 lần mặc định.')
    print(table(['Chỉ số', 'Kết quả'], rows))


def wmape(df, a):
    f, t = num(df, 'forecast'), num(df, 'actual'); ok = f.notna() & t.notna(); f, t = f[ok], t[ok]; T = t.sum(); e = (f - t).abs().sum()
    rows = [('Sai số tuyệt đối có trọng số', pct(e, T)), ('Độ lệch hệ thống', pct((f - t).sum(), T))]
    if 'naive' in df: n = num(df, 'naive')[ok]; en = (n - t).abs().sum(); rows += [('Sai số của dự báo đơn giản', pct(en, T)), ('Giá trị gia tăng của quy trình', vn((en - e) / T * 100) + ' điểm phần trăm')]
    else: warn('Chưa có dự báo đơn giản (cột naive) nên chưa biết quy trình dự báo có tạo thêm giá trị không.')
    print(table(['Chỉ số', 'Kết quả'], rows)); warn('Chỉ hợp lệ khi cột forecast là bản đã khóa từ đầu kỳ.')


def aging(df, a):
    v = num(df, 'amount').fillna(0) / (1 + a.vat); late = (pd.Timestamp(a.asof) - date(df, 'due')).dt.days
    if a.vat == 0: warn('Đang coi công nợ đã trừ thuế giá trị gia tăng. Nếu chưa, chạy lại với --vat.')
    if late.isna().any(): warn(f'{int(late.isna().sum())} hóa đơn thiếu ngày đến hạn, đang tính là trong hạn.')
    late = late.fillna(0); T = v.sum(); b = [('Trong hạn', late <= 0), ('Quá 1-30 ngày', late.between(1, 30)), ('Quá 31-60 ngày', late.between(31, 60)), ('Quá 61-90 ngày', late.between(61, 90)), ('Quá trên 90 ngày', late > 90)]
    print(table(['Tuổi nợ', 'Giá trị', 'Tỷ trọng'], [(k, vn(v[m].sum()), pct(v[m].sum(), T)) for k, m in b])); od, cu = v[late > 0].sum(), v[late <= 0].sum()
    print('\n' + table(['Chỉ số', 'Kết quả'], [('Công nợ', vn(T)), ('Quá hạn', f'{vn(od)} ({pct(od, T)})'), ('Số ngày thu tiền', vn(T / a.revenue * a.days)), ('Mức tốt nhất có thể đạt', vn(cu / a.revenue * a.days)), ('Tiền giải phóng khi giảm 1 ngày', vn(a.revenue / a.days, 2))]))


def attainment(df, a):
    q, r = num(df, 'quota'), num(df, 'actual'); m = r / q * 100; n = int(m.notna().sum())
    b = pd.cut(m, [-1e9, 50, 80, 100, 120, 1e9], right=False, labels=['Dưới 50%', '50-80%', '80-100%', '100-120%', 'Từ 120%']).value_counts(sort=False)
    print(table(['Nhóm mức đạt', 'Số người', 'Tỷ lệ'], [(k, int(x), pct(x, n)) for k, x in b.items()]))
    rows = [('Tỷ lệ người đạt chỉ tiêu', pct(int((m >= 100).sum()), n)), ('Trung vị mức đạt', vn(m.median()) + '%'), ('Mức đạt tổng', pct(r.sum(), q.sum()))]
    if a.company_target: rows.append(('Mức giao vượt', vn((q.sum() / a.company_target - 1) * 100) + '%'))
    print('\n' + table(['Chỉ số', 'Kết quả'], rows)); warn('Tách người đang hòa nhập và quy đổi chỉ tiêu theo số tháng làm việc trước khi kết luận về cá nhân.')


NEED = dict(profile=[], winrate=['outcome'], velocity=['outcome', 'amount', 'created', 'closed'], bridge=['customer', 'period', 'revenue'], pvm=['product', 'period', 'qty', 'revenue'], coverage=['amount', 'last_activity'], wmape=['forecast', 'actual'], aging=['amount', 'due'], attainment=['quota', 'actual'])


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('cmd', choices=NEED); p.add_argument('file'); p.add_argument('--map', action='append', default=[]); p.add_argument('--sheet', default=0)
    p.add_argument('--by'); p.add_argument('--prev'); p.add_argument('--curr'); p.add_argument('--asof')
    p.add_argument('--target', type=float); p.add_argument('--winrate', type=float); p.add_argument('--revenue', type=float); p.add_argument('--days', type=float, default=365); p.add_argument('--vat', type=float, default=0); p.add_argument('--company-target', type=float)
    a = p.parse_args(argv); warns.clear()
    df = pd.read_excel(a.file, sheet_name=a.sheet) if a.file.lower().endswith(('.xlsx', '.xls')) else pd.read_csv(a.file)
    for m in a.map:
        std, _, col = m.partition('=')
        if col not in df: p.error(f'không có cột "{col}". Các cột: {list(df.columns)}')
        df[std] = df[col]
    miss = [c for c in NEED[a.cmd] if c not in df]
    if miss: p.error(f'thiếu cột {miss}. Dùng --map. Các cột có trong file: {list(df.columns)}')
    for c in {'bridge': ['prev', 'curr'], 'pvm': ['prev', 'curr'], 'coverage': ['target', 'asof'], 'aging': ['asof', 'revenue']}.get(a.cmd, []):
        if getattr(a, c) is None: p.error(f'cần --{c}')
    globals()[a.cmd](df, a)
    if warns: print('\nCẢNH BÁO:\n' + '\n'.join('- ' + w for w in warns))


if __name__ == '__main__': main()
