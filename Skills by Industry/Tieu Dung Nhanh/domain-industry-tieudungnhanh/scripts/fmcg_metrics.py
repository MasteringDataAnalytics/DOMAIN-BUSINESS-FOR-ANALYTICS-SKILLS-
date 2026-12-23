#!/usr/bin/env python3
"""Hàm tính chỉ số hàng tiêu dùng nhanh (FMCG) dùng chung cho 43 phân tích.

Cách dùng:
  python3 fmcg_metrics.py list                      # xem danh sách hàm và tham số
  python3 fmcg_metrics.py <ham> '<json tham số>'    # chạy một hàm
  python3 fmcg_metrics.py selftest                  # kiểm tra bằng các ví dụ trong tài liệu

Ví dụ:
  python3 fmcg_metrics.py promo_depth '{"base_units":100000,"price":30000,"unit_cost":15000,"scenarios":[[10,135000],[20,190000]]}'

Mọi tỷ lệ trả về ở dạng phần trăm (đã nhân 100), làm tròn 2 chữ số.
"""
import inspect, json, sys


def _r(x, d=2):
    return None if x is None else round(x, d)


def distribution(outlets_with_stock, target_outlets, category_sales_with_stock=None, category_sales_total=None, total_sku_listings=None):
    """Độ phủ theo số điểm bán, độ phủ có trọng số và số SKU bình quân mỗi điểm bán (PT 27)."""
    out = {'numeric_distribution_pct': _r(outlets_with_stock / target_outlets * 100)}
    if category_sales_with_stock is not None and category_sales_total:
        out['weighted_distribution_pct'] = _r(category_sales_with_stock / category_sales_total * 100)
    if total_sku_listings is not None and outlets_with_stock:
        out['sku_per_outlet'] = _r(total_sku_listings / outlets_with_stock)
    return out


def out_of_stock(oos_store_sku_days, total_store_sku_days, avg_daily_sales_when_in_stock=None, switch_within_company_pct=0):
    """Tỷ lệ hết hàng và doanh số mất (PT 17). switch_within_company_pct: phần người mua chuyển sang SKU khác của chính doanh nghiệp."""
    rate = oos_store_sku_days / total_store_sku_days * 100
    out = {'oos_rate_pct': _r(rate), 'availability_pct': _r(100 - rate)}
    if avg_daily_sales_when_in_stock is not None:
        out['lost_sales'] = _r(avg_daily_sales_when_in_stock * oos_store_sku_days * (1 - switch_within_company_pct / 100))
    return out


def promo_depth(base_units, price, unit_cost, scenarios):
    """Lợi nhuận gộp tăng thêm theo từng mức giảm giá (PT 13).
    scenarios: danh sách [mức giảm %, sản lượng trong khuyến mại]. Trả về cả sản lượng hòa vốn cần có."""
    base_margin = price - unit_cost
    base_gp = base_units * base_margin
    rows = []
    for disc, units in scenarios:
        m = price * (1 - disc / 100) - unit_cost
        rows.append({'discount_pct': disc, 'promo_units': units, 'unit_margin': _r(m),
                     'uplift_pct': _r((units - base_units) / base_units * 100),
                     'incremental_gross_profit': _r(units * m - base_gp),
                     'breakeven_units': _r(base_gp / m) if m > 0 else None})
    return {'base_gross_profit': base_gp, 'scenarios': rows}


def promo_roi(promo_sales, baseline_sales, gross_margin_pct, program_cost, pull_forward=0, cannibalization=0):
    """Doanh số tăng thêm thật và ROI khuyến mại thương mại (PT 16, 42). Doanh số tính theo giá trị."""
    inc = promo_sales - baseline_sales - pull_forward - cannibalization
    gp = inc * gross_margin_pct / 100
    return {'incremental_sales': _r(inc), 'incremental_gross_profit': _r(gp),
            'roi_pct': _r((gp - program_cost) / program_cost * 100),
            'naive_uplift_pct': _r((promo_sales - baseline_sales) / baseline_sales * 100)}


def romi(incremental_gross_profit, marketing_cost):
    """ROMI tính trên lợi nhuận gộp tăng thêm (PT 01, 04, 10)."""
    return {'romi_pct': _r((incremental_gross_profit - marketing_cost) / marketing_cost * 100)}


def brand_revenue_tree(households, frequency, spend_per_trip, gross_margin_pct=None, marketing_cost=None):
    """Doanh thu thương hiệu = số hộ mua × tần suất × giá trị mỗi lần mua (cây nhóm A)."""
    rev = households * frequency * spend_per_trip
    out = {'brand_revenue': _r(rev)}
    if gross_margin_pct is not None:
        gp = rev * gross_margin_pct / 100
        out['gross_profit'] = _r(gp)
        if marketing_cost is not None:
            out['marketing_profit'] = _r(gp - marketing_cost)
    return out


def tree_change(prev, curr):
    """Tách thay đổi của một tích nhiều thừa số (vd hộ mua × tần suất × giá trị lần mua) theo phương pháp log, cộng đúng bằng tổng thay đổi.
    prev, curr: dict cùng khóa, giá trị dương."""
    import math
    p = math.prod(prev.values()); c = math.prod(curr.values())
    total = c - p
    if abs(math.log(c / p)) < 1e-12:
        return {'total_change': 0, 'contribution': {k: 0 for k in prev}}
    w = total / math.log(c / p)
    return {'prev': _r(p), 'curr': _r(c), 'total_change': _r(total),
            'contribution': {k: _r(w * math.log(curr[k] / prev[k])) for k in prev}}


def price_volume_mix(rows):
    """Cầu nối doanh thu giá - lượng - cơ cấu giữa hai kỳ (PT 21, 23, 43).
    rows: [{"sku":..,"q0":..,"p0":..,"q1":..,"p1":..}]. Lượng tính bằng đơn vị quy đổi chung (vd thùng)."""
    Q0 = sum(r['q0'] for r in rows); Q1 = sum(r['q1'] for r in rows)
    R0 = sum(r['q0'] * r['p0'] for r in rows); R1 = sum(r['q1'] * r['p1'] for r in rows)
    avg0 = R0 / Q0
    volume = (Q1 - Q0) * avg0
    mix = sum((r['q1'] - Q1 * r['q0'] / Q0) * r['p0'] for r in rows)
    price = sum(r['q1'] * (r['p1'] - r['p0']) for r in rows)
    return {'revenue_prev': _r(R0), 'revenue_curr': _r(R1), 'volume_effect': _r(volume), 'mix_effect': _r(mix),
            'price_effect': _r(price), 'check_sum_equals_change': _r(volume + mix + price - (R1 - R0), 6) == 0}


def channel_price_chain(factory_price, margins):
    """Giá qua từng tầng phân phối (PT 32). margins: [["Nhà phân phối", số tiền cộng thêm], ...].
    Trả về giá bán ra mỗi tầng và biên tính trên giá bán của tầng đó."""
    p = factory_price; rows = []
    for name, add in margins:
        sell = p + add
        rows.append({'tier': name, 'buy': _r(p), 'sell': _r(sell), 'margin_on_sell_pct': _r(add / sell * 100)})
        p = sell
    return {'consumer_price': _r(p), 'factory_share_pct': _r(factory_price / p * 100), 'tiers': rows}


def distributor_kpis(orders, on_time_orders, in_full_orders, inventory, avg_daily_sell_out, active_outlets, assigned_outlets, otif_orders=None):
    """Chỉ số nhà phân phối (PT 31): giao đúng hạn, đủ hàng, OTIF, ngày tồn kho, tỷ lệ điểm bán hoạt động."""
    out = {'on_time_pct': _r(on_time_orders / orders * 100), 'in_full_pct': _r(in_full_orders / orders * 100),
           'days_of_inventory': _r(inventory / avg_daily_sell_out),
           'active_outlet_pct': _r(active_outlets / assigned_outlets * 100)}
    if otif_orders is not None:
        out['otif_pct'] = _r(otif_orders / orders * 100)
    return out


def sell_in_vs_sell_out(sell_in, sell_out, opening_stock=0):
    """So bán vào và bán ra để phát hiện ôm hàng ở kênh (PT 31, 30)."""
    return {'closing_stock': _r(opening_stock + sell_in - sell_out), 'sell_out_to_sell_in_pct': _r(sell_out / sell_in * 100),
            'channel_stock_build': _r(sell_in - sell_out)}


def inventory_turn(cogs_period, avg_inventory, days_in_period=365):
    """Vòng quay tồn kho và số ngày tồn kho (PT 30)."""
    t = cogs_period / avg_inventory
    return {'turns': _r(t), 'days_of_inventory': _r(days_in_period / t)}


def remaining_shelf_life(days_left, total_shelf_life_days, retailer_min_pct=None):
    """Phần hạn dùng còn lại khi giao (PT 28). retailer_min_pct: ngưỡng nhà bán lẻ yêu cầu, nếu có."""
    pct = days_left / total_shelf_life_days * 100
    out = {'remaining_shelf_life_pct': _r(pct)}
    if retailer_min_pct is not None:
        out['meets_retailer_rule'] = pct >= retailer_min_pct
    return out


def cannibalization(new_sku_sales, loss_from_existing_skus):
    """Tỷ lệ ăn mòn khi ra sản phẩm mới (PT 35): phần doanh số mới lấy từ sản phẩm cũ của chính doanh nghiệp."""
    return {'cannibalization_pct': _r(loss_from_existing_skus / new_sku_sales * 100),
            'net_incremental_sales': _r(new_sku_sales - loss_from_existing_skus)}


def private_label_gap(brand_price, private_label_price, brand_share_prev, brand_share_curr):
    """Khoảng cách giá với nhãn riêng và mức mất thị phần tương đối (PT 22)."""
    return {'price_gap_pct': _r((brand_price - private_label_price) / brand_price * 100),
            'share_change_pts': _r(brand_share_curr - brand_share_prev),
            'relative_share_loss_pct': _r((brand_share_prev - brand_share_curr) / brand_share_prev * 100)}


def trade_spend_ratio(total_trade_spend, gross_revenue):
    """Tỷ lệ chi phí thương mại trên doanh thu gộp (PT 42). Gom đủ chiết khấu trên hóa đơn, hỗ trợ trưng bày, hàng tặng trước khi tính."""
    return {'trade_spend_pct': _r(total_trade_spend / gross_revenue * 100)}


def input_cost_impact(weights_and_changes):
    """Tác động thay đổi giá nguyên liệu lên giá thành (PT 26, 40).
    weights_and_changes: [[tên, tỷ trọng trong giá thành %, thay đổi giá %], ...]. Trả về số điểm phần trăm giá thành tăng."""
    rows = [{'input': n, 'impact_pts': _r(w * c / 100)} for n, w, c in weights_and_changes]
    return {'unit_cost_change_pct': _r(sum(w * c / 100 for _, w, c in weights_and_changes)), 'by_input': rows}


FUNCS = {k: v for k, v in dict(globals()).items() if inspect.isfunction(v) and not k.startswith('_')}


def selftest():
    # Ví dụ PT 13: 100.000 lốc, giá 30.000, giá vốn 15.000
    r = promo_depth(100000, 30000, 15000, [[10, 135000], [20, 190000], [30, 240000], [40, 290000]])
    assert [x['incremental_gross_profit'] for x in r['scenarios']] == [120e6, 210e6, -60e6, -630e6], r
    # Ví dụ PT 32: giá xuất xưởng 150, cộng 9 / 6 / 15
    c = channel_price_chain(150, [['Nhà phân phối', 9], ['Đại lý cấp 2', 6], ['Tạp hóa', 15]])
    assert c['consumer_price'] == 180 and c['tiers'][0]['margin_on_sell_pct'] == 5.66, c
    # Ví dụ PT 26: 4,65 điểm phần trăm
    assert input_cost_impact([['Lon nhôm', 8, 16], ['Sữa bột', 30, 10], ['Đường', 12, 6], ['Hạt nhựa PET', 5, -7]])['unit_cost_change_pct'] == 4.65
    # Cầu nối giá - lượng - cơ cấu phải cộng đúng
    assert price_volume_mix([{'sku': 'a', 'q0': 10, 'p0': 5, 'q1': 12, 'p1': 5.5}, {'sku': 'b', 'q0': 5, 'p0': 9, 'q1': 4, 'p1': 9}])['check_sum_equals_change']
    t = tree_change({'ho': 1000, 'tan_suat': 6, 'gia_tri': 50}, {'ho': 880, 'tan_suat': 6, 'gia_tri': 50})
    assert abs(sum(t['contribution'].values()) - t['total_change']) < 0.05
    print('selftest ok')


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] == 'list':
        for k, f in FUNCS.items():
            if k in ('selftest',):
                continue
            print(f'{k}{inspect.signature(f)}\n    {(f.__doc__ or "").strip().splitlines()[0]}')
    elif sys.argv[1] == 'selftest':
        selftest()
    else:
        args = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
        print(json.dumps(FUNCS[sys.argv[1]](**args), ensure_ascii=False, indent=2))
