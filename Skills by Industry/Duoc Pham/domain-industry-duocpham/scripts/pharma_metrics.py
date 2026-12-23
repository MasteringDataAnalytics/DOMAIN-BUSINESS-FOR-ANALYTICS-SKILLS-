"""Tính các chỉ số trong bộ domain-industry-duocpham.

Cách dùng:
    python3 pharma_metrics.py list          # liệt kê hàm và công thức
    python3 pharma_metrics.py demo          # chạy ví dụ Công ty Dược Minh Họa (số giả định) để tự kiểm
    python3 pharma_metrics.py <hàm> '<json kwargs>'
        vd: python3 pharma_metrics.py icer '{"cost_new": 520, "cost_std": 140, "qaly_new": 2.1, "qaly_std": 1.5}'

Hoặc import: from pharma_metrics import icer
Mọi tỷ lệ trả về dạng phần trăm (0-100) trừ khi ghi khác.
"""
import json
import math
import sys


def stage_transition(entered, passed):
    """PT 02, 05. Tỷ lệ qua giai đoạn (%) = số qua / số vào × 100; trả thêm tỷ lệ loại bỏ. Chỉ tính ứng viên đã có kết quả cuối ở giai đoạn đó."""
    if entered <= 0:
        raise ValueError('entered phải > 0')
    p = 100 * passed / entered
    return {'transition_pct': round(p, 2), 'attrition_pct': round(100 - p, 2), 'n': entered, 'warning': 'mẫu nhỏ, đọc kèm số tuyệt đối' if entered < 10 else ''}


def cumulative_probability(rates_pct):
    """PT 02. Xác suất từ giai đoạn đầu tới phê duyệt = tích các tỷ lệ qua giai đoạn. rates_pct: [52.0, 28.9, 57.8, 90.6]."""
    p = 1.0
    for r in rates_pct:
        p *= r / 100
    return round(100 * p, 2)


def expected_launches(counts, probs_pct):
    """PT 01. Số sản phẩm kỳ vọng ra thị trường = Σ số dự án ở giai đoạn i × xác suất từ giai đoạn i tới cấp số."""
    return round(sum(c * p / 100 for c, p in zip(counts, probs_pct)), 2)


def early_revenue(annual_revenue, months_earlier, margin_pct=None, prep_cost=0):
    """PT 06, 09. Doanh thu có thêm nhờ ra sớm = doanh thu năm / 12 × số tháng. Có margin_pct thì trả lợi ích ròng = doanh thu có thêm × biên − chi phí hồ sơ."""
    extra = annual_revenue / 12 * months_earlier
    out = {'extra_revenue': round(extra, 2)}
    if margin_pct is not None:
        out['net_benefit'] = round(extra * margin_pct / 100 - prep_cost, 2)
    return out


def auc_trapezoid(times, conc):
    """PT 04. AUC theo phương pháp hình thang, Cmax, Tmax."""
    auc = sum((times[i + 1] - times[i]) * (conc[i] + conc[i + 1]) / 2 for i in range(len(times) - 1))
    i = max(range(len(conc)), key=lambda k: conc[k])
    return {'auc': round(auc, 3), 'cmax': conc[i], 'tmax': times[i]}


def geo_mean_ratio(test, ref):
    """PT 04. Tỷ số trung bình nhân thử/đối chiếu (%) cho Cmax hoặc AUC theo từng người tham gia (danh sách cùng thứ tự).
    Chỉ là ước tính điểm; kết luận tương đương sinh học cần khoảng tin cậy 90% từ mô hình thống kê đúng thiết kế nghiên cứu."""
    logs = [math.log(t / r) for t, r in zip(test, ref)]
    return round(100 * math.exp(sum(logs) / len(logs)), 2)


def cost_per_responder(treat_cost, response_pct, test_cost=0, positive_pct=100):
    """PT 07. Chi phí cho một ca đáp ứng = (chi phí điều trị + chi phí xét nghiệm phân bổ) / tỷ lệ đáp ứng.
    Chi phí xét nghiệm phân bổ cho mỗi người được điều trị = test_cost / tỷ lệ dương tính."""
    alloc = test_cost / (positive_pct / 100) if test_cost else 0
    return round((treat_cost + alloc) / (response_pct / 100), 2)


def pareto(items):
    """PT 05. items: {lý do: số lượng}. Trả danh sách xếp giảm dần kèm % và % lũy kế."""
    tot = sum(items.values()); cum = 0; out = []
    for k, v in sorted(items.items(), key=lambda x: -x[1]):
        cum += v
        out.append({'item': k, 'n': v, 'pct': round(100 * v / tot, 1), 'cum_pct': round(100 * cum / tot, 1)})
    return out


def on_time_rate(done_on_time, total):
    """PT 12, 16. Tỷ lệ đúng hạn (%): CAPA đóng đúng hạn / CAPA đến hạn, hoặc đơn giao đủ đúng hạn / tổng đơn, hoặc chuyến sai lệch nhiệt độ / tổng chuyến."""
    return round(100 * done_on_time / total, 2)


def price_safety_margin(declared, actual):
    """PT 14. Biên an toàn giá (%) = (giá kê khai − giá bán thực tế bình quân) / giá kê khai × 100. Âm là đang bán cao hơn giá kê khai."""
    return round(100 * (declared - actual) / declared, 2)


def relative_price_index(price, group_avg):
    """PT 21. Chỉ số giá tương đối = giá trúng thầu bình quân / giá bình quân nhóm thầu × 100."""
    return round(100 * price / group_avg, 1)


def revenue_loss_scenario(base, competitor):
    """PT 17. Doanh thu có nguy cơ mất theo năm = kịch bản không đối thủ − kịch bản có đối thủ; trả thêm tổng và tỷ lệ năm cuối."""
    loss = [round(b - c, 2) for b, c in zip(base, competitor)]
    return {'loss_by_year': loss, 'total_loss': round(sum(loss), 2), 'last_year_ratio_pct': round(100 * competitor[-1] / base[-1], 1)}


def adherence(doses_taken, doses_prescribed):
    """PT 18. Tỷ lệ tuân thủ điều trị (%) = số liều đã dùng / số liều được kê × 100."""
    return round(100 * doses_taken / doses_prescribed, 1)


def funnel(stages):
    """PT 20, 26. stages: [[tên, số]]. Trả % so với bước đầu và % so với bước liền trước."""
    first = stages[0][1]; out = []; prev = first
    for name, v in stages:
        out.append({'stage': name, 'n': v, 'pct_of_first': round(100 * v / first, 1), 'pct_of_prev': round(100 * v / prev, 1)})
        prev = v
    return out


def icer(cost_new, cost_std, qaly_new, qaly_std):
    """PT 22, 36. ICER = (chi phí mới − chi phí chuẩn) / (QALY mới − QALY chuẩn). Việt Nam chưa công bố ngưỡng chi trả chính thức: mọi ngưỡng so sánh phải ghi là giả định."""
    dq = qaly_new - qaly_std
    if dq <= 0:
        return {'icer': None, 'note': 'Thuốc mới không thêm QALY: không tính ICER, xem có bị trội hay không'}
    return {'icer': round((cost_new - cost_std) / dq, 2)}


def persistence(active_by_month):
    """PT 23. Tỷ lệ duy trì điều trị theo tháng (%) từ số người còn được cấp thuốc; tháng đầu là số người bắt đầu. Trả cả tháng còn 50% (nếu có)."""
    start = active_by_month[0]
    pct = [round(100 * a / start, 1) for a in active_by_month]
    med = next((i for i, p in enumerate(pct) if p <= 50), None)
    return {'pct': pct, 'median_month_index': med}


def channel_cost(components, revenue=None):
    """PT 33. Tỷ lệ chi phí kênh = tổng các thành phần (chiết khấu, thông tin thuốc, vận chuyển, vốn công nợ). components là % doanh thu kênh, hoặc số tiền nếu truyền revenue."""
    tot = sum(components.values())
    return round(100 * tot / revenue, 2) if revenue else round(tot, 2)


def working_capital_cost(receivable, annual_rate_pct, days):
    """PT 33. Chi phí vốn công nợ = phải thu bình quân × lãi suất năm × số ngày / 365."""
    return round(receivable * annual_rate_pct / 100 * days / 365, 2)


def rnpv(cashflows, probs_pct, rate_pct, upfront=0):
    """PT 29, 30. rNPV = Σ xác suất_t × dòng tiền_t / (1 + r)^t − phí ban đầu. cashflows và probs_pct theo năm, năm 1 ở vị trí 0."""
    v = sum(cf * p / 100 / (1 + rate_pct / 100) ** (t + 1) for t, (cf, p) in enumerate(zip(cashflows, probs_pct)))
    return round(v - upfront, 2)


def deal_net_value(pv_revenue, costs):
    """PT 29. Giá trị ròng thỏa thuận = giá trị hiện tại doanh thu kỳ vọng − Σ các khoản (giá vốn, phí ban đầu, phí mốc, phí bản quyền, chi phí thương mại hóa)."""
    net = pv_revenue - sum(costs.values())
    return {'net_value': round(net, 2), 'net_pct_of_revenue': round(100 * net / pv_revenue, 1)}


def competition_mix(revenue_by_competitors):
    """PT 31. Tỷ trọng doanh thu theo mức cạnh tranh. Đầu vào: {'<=3': x, '4-10': y, '>10': z}."""
    tot = sum(revenue_by_competitors.values())
    return {k: round(100 * v / tot, 1) for k, v in revenue_by_competitors.items()}


def per_rep_sales(territory_sales, reps, target=None):
    """PT 32. Doanh số mỗi trình dược viên = doanh số địa bàn / số trình dược viên; so mục tiêu nếu có."""
    v = territory_sales / reps
    return {'per_rep': round(v, 2), 'vs_target_pct': round(100 * v / target - 100, 1) if target else None}


def budget_impact(current_cost, deltas):
    """PT 36. Tác động ngân sách = chi phí khi dùng thuốc mới − chi phí hiện tại; deltas: {khoản: +/- số tiền}."""
    new = current_cost + sum(deltas.values())
    return {'new_cost': round(new, 2), 'impact': round(new - current_cost, 2)}


def protected_revenue_change(series):
    """PT 34. Thay đổi doanh thu được bảo hộ từ đỉnh tới năm cuối (%)."""
    peak = max(series)
    return round(100 * (series[-1] - peak) / peak, 1)


def ddi_risk(severity, likelihood):
    """PT 37. Mức rủi ro tương tác = mức nghiêm trọng × khả năng dùng kèm, thang 1-3 mỗi trục; ≥6 cao, 3-4 trung bình, ≤2 thấp. Mức nghiêm trọng phải do chuyên gia y khoa chấm."""
    s = severity * likelihood
    return {'score': s, 'level': 'cao' if s >= 6 else ('trung bình' if s >= 3 else 'thấp')}


FUNCS = {k: v for k, v in globals().items() if callable(v) and not k.startswith('_') and v.__module__ == __name__}


def demo():
    checks = [
        ('PT 01 kỳ vọng 22,8 sản phẩm', expected_launches([18, 11, 6, 5], [40, 60, 75, 90]), 22.8),
        ('PT 02 LOA BIO 7,9%', round(cumulative_probability([52.0, 28.9, 57.8, 90.6]), 1), 7.9),
        ('PT 07 chi phí/ca đáp ứng chọn theo xét nghiệm', round(cost_per_responder(400, 52, 5, 40)), 793),
        ('PT 09 ung thư ra sớm 8 tháng', early_revenue(120, 8)['extra_revenue'], 80.0),
        ('PT 14 vitamin', price_safety_margin(100, 106), -6.0),
        ('PT 20 tới người bệnh', funnel([['Yêu cầu', 120], ['Nhận thuốc', 51]])[-1]['pct_of_first'], 42.5),
        ('PT 29 giá trị ròng', deal_net_value(260, {'gv': 104, 'up': 20, 'mốc': 15, 'bq': 26, 'tm': 55})['net_value'], 40),
        ('PT 33 kênh bệnh viện', channel_cost({'ck': 6, 'ttt': 8, 'vc': 2, 'cn': 4}), 20),
        ('PT 34 giảm từ đỉnh', protected_revenue_change([310, 330, 280, 180, 150, 95]), -71.2),
        ('PT 36 tác động ngân sách', budget_impact(30, {'thuốc': 8, 'nv': -6, 'bc': -3, 'xn': -1})['impact'], -2),
    ]
    ok = True
    for name, got, exp in checks:
        good = abs(got - exp) < 0.11
        ok &= good
        print(('OK  ' if good else 'SAI ') + f'{name}: {got} (kỳ vọng {exp})')
    print('Tất cả khớp' if ok else 'Có kết quả lệch')


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] == 'list':
        for k, f in FUNCS.items():
            if k != 'demo':
                print(f'{k}: {(f.__doc__ or "").strip().splitlines()[0]}')
    elif sys.argv[1] == 'demo':
        demo()
    else:
        f = FUNCS[sys.argv[1]]
        print(json.dumps(f(**json.loads(sys.argv[2] if len(sys.argv) > 2 else '{}')), ensure_ascii=False, indent=2))
