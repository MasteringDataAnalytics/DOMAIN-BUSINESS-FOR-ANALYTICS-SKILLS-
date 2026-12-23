#!/usr/bin/env python3
"""Tính các chỉ số chăm sóc khách hàng dễ sai khi tính tay. Cần pandas. Xem: cs_metrics.py <lệnh> --help
  fcr       gộp lượt liên hệ thành vấn đề, tính giải quyết ngay lần đầu và liên hệ lặp (PT 28, 29)
  sla       mức dịch vụ, bỏ cuộc, trung vị và phân vị 90 thời gian chờ (PT 30)
  staff     số người cần theo Erlang C, tỷ lệ bận, hao hụt (PT 31)
  forecast  WAPE và độ lệch dự báo (PT 40)
  ci        khoảng tin cậy 95% của một tỷ lệ, để biết chênh lệch là thật hay ngẫu nhiên (PT 41)
  score     NPS, CSAT, CES từ cột điểm (PT 07, 11)"""
import argparse, math, sys

def load(path):
    import pandas as pd
    if path.lower().endswith(('.xlsx', '.xls')): d = pd.read_excel(path)
    else:   # Excel tiếng Việt thường xuất dấu chấm phẩy làm phân cách và dấu phẩy làm số thập phân
        head = open(path, encoding='utf-8-sig').readline(); sep = max(',;\t', key=head.count)
        d = pd.read_csv(path, sep=sep, decimal=',' if sep == ';' else '.', encoding='utf-8-sig')
    return d
def dt(col):
    """Ngày Việt Nam dd/mm/yyyy: pandas mặc định đọc 03/09 thành 9 tháng 3 mà không báo lỗi."""
    import pandas as pd
    if not (pd.api.types.is_object_dtype(col) or pd.api.types.is_string_dtype(col)): return pd.to_datetime(col)
    iso = col.dropna().astype(str).str.match(r'\s*\d{4}').mean() > .5
    out = pd.to_datetime(col, format='mixed', dayfirst=not iso, errors='coerce'); bad = out.isna().sum() - col.isna().sum()
    if bad: print(f'Cảnh báo: {bad} giá trị thời gian ở cột "{col.name}" không đọc được.\n')
    return out
def show(df): print(df.to_string(index=False, float_format=lambda v: f'{v:,.1f}'))
def need(df, *cols):
    miss = [c for c in cols if c and c not in df.columns]
    if miss: sys.exit(f'Không có cột: {", ".join(miss)}. Các cột đang có: {", ".join(map(str, df.columns))}')

def to_issues(df, customer, topic, time, window):
    """Cùng khách, cùng chủ đề, lượt sau cách lượt trước không quá `window` ngày = cùng một vấn đề."""
    import pandas as pd
    df = df.copy(); df[time] = dt(df[time]); keys = [customer] + ([topic] if topic else [])
    df = df.dropna(subset=keys + [time]).sort_values(keys + [time])
    gap = df.groupby(keys)[time].diff()
    df['_issue'] = (gap.isna() | (gap > pd.Timedelta(days=window))).cumsum()
    g = df.groupby('_issue'); out = g.agg(first=(time, 'min'), contacts=(time, 'size'))
    if topic: out['topic'] = g[topic].first()
    return df, out

def cmd_fcr(a):
    import pandas as pd
    raw = load(a.file); need(raw, a.customer, a.topic, a.time)
    n = raw.duplicated().sum()   # chỉ ở đây: phiếu khảo sát trùng điểm là hợp lệ, còn một lượt liên hệ trùng mọi cột là lỗi xuất dữ liệu
    if n: raw = raw.drop_duplicates(); print(f'Đã bỏ {n} dòng trùng hoàn toàn.\n')
    df, iss = to_issues(raw, a.customer, a.topic, a.time, a.window)
    lost = len(raw) - len(df); end = df[a.time].max()
    ok = iss[iss['first'] <= end - pd.Timedelta(days=a.window)]   # vấn đề mới mở cuối kỳ chưa đủ thời gian quan sát
    if ok.empty: sys.exit('Dữ liệu ngắn hơn cửa sổ quan sát, chưa tính được.')
    def row(name, d): return {'Nhóm': name, 'Số vấn đề': len(d), 'Lượt': int(d.contacts.sum()), 'Lượt mỗi vấn đề': round(d.contacts.mean(), 2),
                              'FCR %': (d.contacts == 1).mean() * 100, 'Vấn đề không xong lần đầu': int((d.contacts > 1).sum()), 'Lượt lặp': int((d.contacts - 1).sum())}
    rows = [row('TỔNG', ok)]
    if a.topic: rows += sorted((row(k, d) for k, d in ok.groupby('topic')), key=lambda r: -r['Vấn đề không xong lần đầu'])
    t = pd.DataFrame(rows); t['Lượt mỗi vấn đề'] = t['Lượt mỗi vấn đề'].map('{:.2f}'.format); show(t)
    if a.cost: print(f"\nChi phí liên hệ lặp (biến đổi): {rows[0]['Lượt lặp'] * a.cost:,.0f}".replace(',', '.') + ' đồng')
    print(f"\nCửa sổ {a.window} ngày. Bỏ {lost} lượt thiếu mã khách, chủ đề hoặc thời điểm ({lost / len(raw) * 100:.1f}%): tỷ lệ này càng cao, FCR càng bị thổi phồng."
          f"\nBỏ {len(iss) - len(ok)} vấn đề mở trong {a.window} ngày cuối vì chưa đủ thời gian quan sát. FCR này không thấy khách đã bỏ cuộc, nên đọc kèm số khảo sát.")

def cmd_sla(a):
    import pandas as pd
    d = load(a.file); need(d, a.queued, a.answered, a.by)
    q, s = dt(d[a.queued]), dt(d[a.answered]); d['_w'] = (s - q).dt.total_seconds()
    if d[a.answered].notna().sum() == len(d): print('Lưu ý: không có lượt nào trống thời điểm trả lời, có thể tệp đã bỏ các lượt khách bỏ cuộc.\n')
    if (d['_w'] < 0).any(): sys.exit(f"Có {(d['_w'] < 0).sum()} lượt trả lời trước khi vào hàng chờ, kiểm tra lại dữ liệu.")
    d['_g'] = q.dt.strftime('%H:') + (q.dt.minute // 30 * 30).astype(str).str.zfill(2) if a.interval else (d[a.by] if a.by else 'TỔNG')
    def row(n, x):
        w = x['_w'].dropna(); return {'Nhóm': n, 'Lượt vào': len(x), f'Trả lời trong {a.threshold:g} giây %': (w <= a.threshold).sum() / len(x) * 100, 'Bỏ cuộc %': x['_w'].isna().mean() * 100, 'Chờ trung vị (giây)': w.median(), 'Chờ phân vị 90 (giây)': w.quantile(.9)}
    rows = [row('TỔNG', d)] + ([row(k, x) for k, x in d.groupby('_g')] if a.by or a.interval else [])
    show(pd.DataFrame(rows)); print('\nMẫu số là mọi lượt vào, gồm cả lượt bỏ cuộc. Ô thời điểm trả lời để trống được hiểu là bỏ cuộc.')

def erlang_c(load_, n):
    if n <= load_: return 1.0
    b = 1.0
    for i in range(1, n + 1): b = load_ * b / (i + load_ * b)
    return b / (1 - load_ / n * (1 - b))
def cmd_staff(a):
    load_ = a.contacts * a.aht / (a.interval * 60); n = max(1, math.ceil(load_))
    sl = lambda n: 0.0 if n <= load_ else 1 - erlang_c(load_, n) * math.exp(-(n - load_) * a.threshold / a.aht)
    while sl(n) < a.target / 100 or load_ / n > a.max_occ / 100: n += 1
    print(f'Tải: {load_:.1f} Erlang\nSố người trực cần: {n}\nMức dịch vụ dự kiến: {sl(n) * 100:.1f}% trong {a.threshold:g} giây\nTỷ lệ bận: {load_ / n * 100:.1f}%\nSố người cần xếp ca (hao hụt {a.shrinkage:g}%): {math.ceil(n / (1 - a.shrinkage / 100) - 1e-9)}')
    print('Erlang C giả định khách không bỏ cuộc và một người xử lý một cuộc: dùng cho thoại. Kênh bỏ cuộc cao nên dùng Erlang A; kênh chat cần chia theo số cuộc đồng thời.')

def cmd_forecast(a):
    import pandas as pd
    d = load(a.file); need(d, a.actual, a.forecast, a.by)
    def row(n, x):
        e = x[a.actual] - x[a.forecast]; s = x[a.actual].sum(); return {'Nhóm': n, 'Thực tế': s, 'Dự báo': x[a.forecast].sum(), 'WAPE %': e.abs().sum() / s * 100, 'Độ lệch %': e.sum() / s * 100}
    show(pd.DataFrame([row('TỔNG', d)] + ([row(k, x) for k, x in d.groupby(a.by)] if a.by else []))); print('\nĐộ lệch dương: dự báo thấp hơn thực tế.')

def cmd_ci(a):
    if a.file:
        import pandas as pd
        d = load(a.file); need(d, a.by, a.value); g = d.dropna(subset=[a.value]).groupby(a.by)[a.value].agg(['mean', 'size']); base = d[a.value].mean() * 100
        if not d[a.value].dropna().isin([0, 1]).all(): sys.exit('Cột giá trị phải là 0 hoặc 1 (ví dụ 1 = hài lòng).')
        rows = [(k, r['mean'] * 100, int(r['size'])) for k, r in g.iterrows()]
    else:
        if a.p is None or not a.n: sys.exit('Cần --file, --by, --value hoặc --p và --n.')
        rows, base = [('Mẫu', a.p, a.n)], a.base
    for k, p, n in sorted(rows, key=lambda r: -r[1]):
        z = 1.96; q = p / 100; m = z * math.sqrt(q * (1 - q) / n); c = (q + z * z / (2 * n)) / (1 + z * z / n); w = z * math.sqrt(q * (1 - q) / n + z * z / (4 * n * n)) / (1 + z * z / n)
        lo, hi = ((q - m) * 100, (q + m) * 100) if n * q >= 5 and n * (1 - q) >= 5 and not a.wilson else ((c - w) * 100, (c + w) * 100)
        v = '' if base is None else ('  khác mức chung' if lo > base or hi < base else '  chưa đủ căn cứ để nói khác mức chung')
        print(f'{k}: {p:.1f}% (n={n}), khoảng tin cậy 95%: {lo:.1f}-{hi:.1f}%{v}')
    if base is not None: print(f'Mức chung: {base:.1f}%')
    print('Mẫu nhỏ hoặc tỷ lệ sát 0%, 100% tự chuyển sang công thức Wilson. So nhiều nhóm cùng lúc: cứ 20 nhóm có khoảng 1 nhóm "khác" do ngẫu nhiên.')

def cmd_score(a):
    d = load(a.file); need(d, a.column); s = d[a.column].dropna(); n = len(s); lo, hi, f = {'nps': (0, 10, None), 'csat': (1, 5, 4), 'ces': (1, 7, 5)}[a.kind]
    if n == 0 or s.min() < lo or s.max() > hi: sys.exit(f'{a.kind.upper()} cần thang {lo}-{hi}, dữ liệu đang trong khoảng {s.min()}-{s.max()}.')
    print(f'NPS = {((s >= 9).mean() - (s <= 6).mean()) * 100:.1f} (n={n}; 9-10: {(s >= 9).mean() * 100:.1f}%, 0-6: {(s <= 6).mean() * 100:.1f}%)' if a.kind == 'nps'
          else f'{a.kind.upper()} = {(s >= f).mean() * 100:.1f}% chọn {f}-{hi} (n={n}; trung bình {s.mean():.2f}/{hi})')
    if len(d) > n: print(f'{len(d) - n} dòng không có điểm.')

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = p.add_subparsers(dest='c', required=True)
x = sp.add_parser('fcr'); x.add_argument('file'); x.add_argument('--customer', required=True); x.add_argument('--time', required=True); x.add_argument('--topic'); x.add_argument('--window', type=int, default=7); x.add_argument('--cost', type=float, help='chi phí biến đổi mỗi lượt, đồng'); x.set_defaults(f=cmd_fcr)
x = sp.add_parser('sla'); x.add_argument('file'); x.add_argument('--queued', required=True); x.add_argument('--answered', required=True); x.add_argument('--threshold', type=float, default=20); x.add_argument('--by'); x.add_argument('--interval', action='store_true', help='theo khung 30 phút'); x.set_defaults(f=cmd_sla)
x = sp.add_parser('staff'); x.add_argument('--contacts', type=float, required=True, help='số cuộc trong khung'); x.add_argument('--interval', type=float, default=30, help='độ dài khung, phút'); x.add_argument('--aht', type=float, required=True, help='giây'); x.add_argument('--target', type=float, default=80); x.add_argument('--threshold', type=float, default=20); x.add_argument('--shrinkage', type=float, default=30); x.add_argument('--max-occ', type=float, default=85); x.set_defaults(f=cmd_staff)
x = sp.add_parser('forecast'); x.add_argument('file'); x.add_argument('--actual', required=True); x.add_argument('--forecast', required=True); x.add_argument('--by'); x.set_defaults(f=cmd_forecast)
x = sp.add_parser('ci'); x.add_argument('--file'); x.add_argument('--by'); x.add_argument('--value'); x.add_argument('--p', type=float, help='tỷ lệ, %%'); x.add_argument('--n', type=int); x.add_argument('--base', type=float); x.add_argument('--wilson', action='store_true'); x.set_defaults(f=cmd_ci)
x = sp.add_parser('score'); x.add_argument('kind', choices=['nps', 'csat', 'ces']); x.add_argument('file'); x.add_argument('--column', required=True); x.set_defaults(f=cmd_score)
if __name__ == '__main__': a = p.parse_args(); a.f(a)
