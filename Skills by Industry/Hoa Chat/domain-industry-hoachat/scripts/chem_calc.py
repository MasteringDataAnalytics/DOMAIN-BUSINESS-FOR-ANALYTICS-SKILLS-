#!/usr/bin/env python3
"""Các phép tính hay gặp khi phân tích doanh nghiệp hóa chất.

Chỉ dùng thư viện chuẩn. Mỗi lệnh in kết quả kèm giới hạn của phép tính,
vì giới hạn thường quyết định con số có dùng được hay không.

Ví dụ:
  python chem_calc.py unitcost --fixed 216e9 --q0 240000 --q1 192000 --c0 9.0e6 --c1 9.6e6
  python chem_calc.py capacity --design 300000 --planned 18000 --unplanned 36000 --rate 54000 --actual 192000
  python chem_calc.py epq --demand 480 --setup 10e6 --hold 15e6 --current 10
  python chem_calc.py ccc --dio 73 --dso 48 --dpo 35 --inventory 1000e9 --carry 0.12
  python chem_calc.py reliability --hours 8000 --failures 5 --repair 60
  python chem_calc.py yield --product 9.2 --theoretical 10 --feed 12 --conforming 8.9
  python chem_calc.py roce --ebit 650e9 --capital 5000e9 --ebit1 560e9 --capital1 5600e9
"""
import argparse
import math


def vn(x, d=1):
    """Định dạng số kiểu Việt Nam: dấu chấm phân nghìn, dấu phẩy thập phân."""
    s = f'{x:,.{d}f}'
    return s.replace(',', '_').replace('.', ',').replace('_', '.')


def money(x):
    if abs(x) >= 1e9:
        return f'{vn(x / 1e9, 2)} tỷ đồng'
    if abs(x) >= 1e6:
        t = vn(x / 1e6, 3).rstrip('0').rstrip(',')
        return f'{t} triệu đồng'
    return f'{vn(x, 0)} đồng'


def unitcost(a):
    """Tách thay đổi giá thành mỗi tấn thành phần do sản lượng (hấp thụ chi phí cố định) và phần còn lại."""
    f0, f1 = a.fixed, a.fixed1 if a.fixed1 is not None else a.fixed
    fpt0, fpt1 = f0 / a.q0, f1 / a.q1
    print(f'Chi phí cố định mỗi tấn: {money(fpt0)} -> {money(fpt1)} (thay đổi {money(fpt1 - fpt0)})')
    if a.c0 is not None and a.c1 is not None:
        total = a.c1 - a.c0
        v0, v1 = a.c0 - fpt0, a.c1 - fpt1
        print(f'Giá thành mỗi tấn: {money(a.c0)} -> {money(a.c1)} (thay đổi {money(total)})')
        print(f'  Phần do chi phí cố định trên mỗi tấn: {money(fpt1 - fpt0)} ({vn((fpt1 - fpt0) / total * 100)}% thay đổi)')
        print(f'  Phần do chi phí biến đổi mỗi tấn: {money(v1 - v0)} ({vn((v1 - v0) / total * 100)}% thay đổi)')
    print('Giới hạn: giả định chi phí cố định không đổi theo sản lượng trong kỳ; sản lượng phải là sản lượng đạt chuẩn,'
          ' cùng đơn vị (tấn thương phẩm hoặc quy đổi 100% hoạt chất) ở cả hai kỳ.')


def capacity(a):
    """Cầu nối từ công suất thiết kế xuống sản lượng thực tế."""
    d = a.design
    rows = [('Công suất thiết kế', d), ('Mất do dừng có kế hoạch', -a.planned), ('Mất do dừng đột xuất', -a.unplanned),
            ('Mất do chạy giảm tải', -a.rate)]
    known = d - a.planned - a.unplanned - a.rate
    other = a.actual - known
    if abs(other) > 1e-9:
        rows.append(('Chênh lệch chưa giải thích', other))
    rows.append(('Sản lượng thực tế', a.actual))
    for name, v in rows:
        print(f'{name:<30} {vn(v, 0):>12} tấn  {vn(v / d * 100):>6}%')
    print(f'Hệ số sử dụng công suất: {vn(a.actual / d * 100)}%')
    if abs(other) / d > 0.02:
        print('Cảnh báo: phần chưa giải thích lớn hơn 2% công suất, kiểm tra lại nhật ký dừng máy hoặc công suất thiết kế.')
    print('Giới hạn: công suất thiết kế có thể đã lỗi thời sau cải tạo; ghi rõ con số đã kiểm chứng và năm.')


def epq(a):
    """Cỡ mẻ kinh tế và tổng chi phí chuẩn bị + lưu kho."""
    q = math.sqrt(2 * a.demand * a.setup / a.hold)

    def cost(x):
        return a.demand / x * a.setup + x / 2 * a.hold
    print(f'Cỡ mẻ kinh tế: {vn(q, 1)} tấn, tổng chi phí {money(cost(q))}/năm')
    if a.current:
        print(f'Cỡ mẻ hiện tại {vn(a.current, 1)} tấn: {money(cost(a.current))}/năm, chênh {money(cost(a.current) - cost(q))}')
    for x in [q * 0.8, q * 1.2]:
        print(f'  Ở {vn(x, 1)} tấn: {money(cost(x))}/năm (đường chi phí phẳng quanh điểm tối ưu)')
    print('Giới hạn: giả định nhu cầu đều, không tính hạn dùng sản phẩm, giới hạn dung tích thiết bị và chi phí chuyển mã theo trình tự.')


def ccc(a):
    c = a.dio + a.dso - a.dpo
    print(f'Chu kỳ chuyển đổi tiền mặt: {vn(a.dio, 0)} + {vn(a.dso, 0)} - {vn(a.dpo, 0)} = {vn(c, 0)} ngày')
    if a.inventory and a.carry:
        print(f'Chi phí lưu kho ước tính: {money(a.inventory * a.carry)}/năm')
    print('Giới hạn: số ngày tính trên số dư bình quân; hóa chất mùa vụ (phân bón) nên tính theo tháng, không lấy số cuối năm.')


def reliability(a):
    mtbf = a.hours / a.failures
    av = mtbf / (mtbf + a.repair)
    print(f'MTBF (thời gian chạy bình quân giữa hai lần hỏng): {vn(mtbf, 0)} giờ')
    print(f'MTTR (thời gian sửa bình quân): {vn(a.repair, 1)} giờ')
    print(f'Độ sẵn sàng vốn có: {vn(av * 100, 2)}%')
    if a.failures < 3:
        print('Cảnh báo: dưới 3 lần hỏng, MTBF rất bất định; nên gộp nhiều thiết bị cùng loại hoặc dùng thời gian dài hơn.')
    print('Giới hạn: chỉ tính hỏng đột xuất; giờ chạy lấy từ DCS hoặc historian, không lấy từ lịch ca.')


def yld(a):
    print(f'Hiệu suất so với lý thuyết: {vn(a.product / a.theoretical * 100)}%')
    if a.feed:
        print(f'Hiệu suất trên nguyên liệu đưa vào: {vn(a.product / a.feed * 100)}%')
    if a.conforming is not None:
        print(f'Tỷ lệ đạt chuẩn: {vn(a.conforming / a.product * 100)}%; hiệu suất đạt chuẩn so với lý thuyết: '
              f'{vn(a.conforming / a.theoretical * 100)}%')
    print('Giới hạn: lượng lý thuyết theo tỷ lượng phản ứng phải dùng cùng cơ sở hoạt chất; ghi rõ đang dùng định nghĩa hiệu suất nào.')


def roce(a):
    r0 = a.ebit / a.capital
    print(f'ROCE: {vn(r0 * 100)}%')
    if a.ebit1 is not None and a.capital1 is not None:
        r1 = a.ebit1 / a.capital1
        mix = a.ebit1 / a.capital - r0          # profit effect at old capital
        cap = r1 - a.ebit1 / a.capital          # capital effect
        print(f'ROCE kỳ sau: {vn(r1 * 100)}% (thay đổi {vn((r1 - r0) * 100)} điểm)')
        print(f'  Do lợi nhuận hoạt động: {vn(mix * 100)} điểm; do vốn sử dụng: {vn(cap * 100)} điểm')
        print('  (thứ tự tách: lợi nhuận trước, vốn sau; đổi thứ tự sẽ cho phần chia hơi khác)')
    print('Giới hạn: vốn sử dụng nên lấy bình quân đầu và cuối kỳ; tài sản đầu tư dở dang làm ROCE thấp tạm thời.')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='cmd', required=True)
    u = s.add_parser('unitcost'); u.add_argument('--fixed', type=float, required=True); u.add_argument('--fixed1', type=float)
    u.add_argument('--q0', type=float, required=True); u.add_argument('--q1', type=float, required=True)
    u.add_argument('--c0', type=float); u.add_argument('--c1', type=float); u.set_defaults(f=unitcost)
    c = s.add_parser('capacity')
    for k in ['design', 'planned', 'unplanned', 'rate', 'actual']:
        c.add_argument('--' + k, type=float, required=True)
    c.set_defaults(f=capacity)
    e = s.add_parser('epq')
    for k in ['demand', 'setup', 'hold']:
        e.add_argument('--' + k, type=float, required=True)
    e.add_argument('--current', type=float); e.set_defaults(f=epq)
    k = s.add_parser('ccc')
    for x in ['dio', 'dso', 'dpo']:
        k.add_argument('--' + x, type=float, required=True)
    k.add_argument('--inventory', type=float); k.add_argument('--carry', type=float); k.set_defaults(f=ccc)
    r = s.add_parser('reliability')
    for x in ['hours', 'failures', 'repair']:
        r.add_argument('--' + x, type=float, required=True)
    r.set_defaults(f=reliability)
    y = s.add_parser('yield'); y.add_argument('--product', type=float, required=True); y.add_argument('--theoretical', type=float, required=True)
    y.add_argument('--feed', type=float); y.add_argument('--conforming', type=float); y.set_defaults(f=yld)
    o = s.add_parser('roce'); o.add_argument('--ebit', type=float, required=True); o.add_argument('--capital', type=float, required=True)
    o.add_argument('--ebit1', type=float); o.add_argument('--capital1', type=float); o.set_defaults(f=roce)
    a = p.parse_args()
    a.f(a)


if __name__ == '__main__':
    main()
