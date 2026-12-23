#!/usr/bin/env python3
"""Hàm tính các chỉ số chuỗi cung ứng hay bị tính sai. Chỉ dùng thư viện chuẩn.

  python scm_metrics.py            chạy bộ kiểm tra với các ví dụ minh họa
  from scm_metrics import wmape, perfect_order, safety_stock

Tỷ lệ trả về dạng thập phân (0.841 = 84,1%), trừ khi tên hàm ghi rõ đơn vị khác.
"""
from math import sqrt
from statistics import mean, stdev, NormalDist, variance


def _div(a, b, what):
    if not b:
        raise ValueError(f"Mẫu số bằng 0: {what}")
    return a / b


# --- Dự báo (PT 02, 36) ---
def wmape(actual, forecast):
    """Có thể lớn hơn 1. Hai dãy cùng mã hàng, địa điểm, kỳ và cùng độ trễ dự báo."""
    if len(actual) != len(forecast):
        raise ValueError("actual và forecast phải cùng độ dài")
    return _div(sum(abs(a - f) for a, f in zip(actual, forecast)), sum(actual), "tổng thực tế")


def forecast_accuracy(actual, forecast):
    return max(0.0, 1 - wmape(actual, forecast))


def forecast_bias(actual, forecast):
    """Dương = dự báo cao hơn thực tế."""
    return _div(sum(forecast) - sum(actual), sum(actual), "tổng thực tế")


def mase(actual, forecast, history, season=1):
    """Dưới 1 = tốt hơn dự báo naive trên dữ liệu lịch sử (Hyndman và Koehler)."""
    if len(actual) != len(forecast):
        raise ValueError("actual và forecast phải cùng độ dài")
    if len(history) <= season:
        raise ValueError("history phải dài hơn season")
    naive = mean(abs(history[i] - history[i - season]) for i in range(season, len(history)))
    return _div(mean(abs(a - f) for a, f in zip(actual, forecast)), naive, "sai số naive")


# --- Đơn hàng (PT 11) ---
def perfect_order(lines, order_key="order_id",
                  flags=("on_time", "in_full", "undamaged", "docs_ok")):
    """Đếm đơn đạt mọi điều kiện ở mọi dòng. lines: danh sách dict, mỗi dict một dòng hàng.

    Trả về tỷ lệ hoàn hảo, OTIF (hai cờ đầu), từng tỷ lệ thành phần theo đơn,
    và số nhân các tỷ lệ (chỉ để đối chiếu, không dùng làm kết quả).

    Trước khi gọi: gom các lần giao của cùng một dòng đơn thành một dòng (ngày giao cuối cùng, tổng số
    giao), dùng ngày cam kết ban đầu, và tách riêng đơn chưa giao xong.
    """
    orders = {}
    for ln in lines:
        missing = [f for f in flags if ln.get(f) is None]
        if missing:
            raise ValueError(f"Đơn {ln.get(order_key)} thiếu cờ {missing}; không tự coi là đạt")
        o = orders.setdefault(ln[order_key], {f: True for f in flags})
        for f in flags:
            o[f] = o[f] and bool(ln[f])
    n = len(orders)
    comp = {f: _div(sum(o[f] for o in orders.values()), n, "số đơn") for f in flags}
    prod = 1.0
    for v in comp.values():
        prod *= v
    return {"orders": n,
            "perfect": sum(all(o.values()) for o in orders.values()) / n,
            "otif": sum(o[flags[0]] and o[flags[1]] for o in orders.values()) / n,
            "components": comp, "product_for_reference_only": prod}


def perfect_order_bounds(component_rates):
    """Khi chỉ có các tỷ lệ thành phần theo đơn (không có dữ liệu từng đơn), chỉ kết luận được một khoảng.

    Thấp nhất: các lỗi không trùng đơn nào. Cao nhất: mọi lỗi dồn vào cùng các đơn.
    """
    r = list(component_rates)
    return {"low": max(0.0, 1 - sum(1 - x for x in r)), "high": min(r)}


# --- Tồn kho và mua hàng (PT 04, 19, 23, 28) ---
def z_for_cycle_service(level):
    """Mức phục vụ theo chu kỳ (xác suất không hết hàng trong một chu kỳ), không phải fill rate."""
    return NormalDist().inv_cdf(level)


def safety_stock(z, lead_time, sd_demand, avg_demand=0, sd_lead_time=0):
    """Nhu cầu và thời gian đặt hàng phải cùng đơn vị thời gian (ngày với ngày, tuần với tuần)."""
    return z * sqrt(lead_time * sd_demand ** 2 + avg_demand ** 2 * sd_lead_time ** 2)


def reorder_point(avg_demand, lead_time, ss):
    return avg_demand * lead_time + ss


def eoq(annual_demand, order_cost, holding_cost_per_unit_year):
    return sqrt(_div(2 * annual_demand * order_cost, holding_cost_per_unit_year, "chi phí lưu giữ"))


def pooled_safety_stock(current_ss, sites_now, sites_new):
    """Quy tắc căn bậc hai: chỉ cho tồn kho an toàn, khi nhu cầu các điểm độc lập và tương đương."""
    return current_ss * sqrt(_div(sites_new, sites_now, "số điểm hiện tại"))


def net_requirement(gross, ss, on_hand, scheduled):
    return max(0, gross + ss - on_hand - scheduled)


def inventory_turns(cogs, avg_inventory_at_cost):
    return _div(cogs, avg_inventory_at_cost, "tồn kho bình quân")


# --- Tài chính (PT 01, 31, 32) ---
def cash_to_cash(inventory, receivables, payables, revenue, cogs, days=365):
    """DIO và DPO trên giá vốn, DSO trên doanh thu."""
    dio = _div(inventory, cogs, "giá vốn") * days
    dso = _div(receivables, revenue, "doanh thu") * days
    dpo = _div(payables, cogs, "giá vốn") * days
    return {"dio": dio, "dso": dso, "dpo": dpo, "c2c": dio + dso - dpo}


def return_on_working_capital(revenue, cogs, sc_cost, inventory, receivables, payables):
    return _div(revenue - cogs - sc_cost, inventory + receivables - payables, "vốn lưu động")


def landed_cost_per_unit(components, qty_received):
    """components: dict các khoản tiền của lô. Chia cho số lượng NHẬN được, không phải số đặt."""
    return _div(sum(components.values()), qty_received, "số lượng nhận")


# --- Sản xuất, chất lượng (PT 13, 15, 26) ---
def oee(availability, performance, quality):
    if performance > 1:
        raise ValueError("Hiệu suất tốc độ vượt 100%: tốc độ chuẩn đang đặt thấp, kiểm lại trước khi tính")
    return availability * performance * quality


def rolled_throughput_yield(first_pass_yields):
    r = 1.0
    for y in first_pass_yields:
        r *= y
    return r


def capability(mean_, sd, lsl, usl):
    """Cpk nếu sd là độ lệch chuẩn trong nhóm; Ppk nếu sd là độ lệch chuẩn toàn bộ dữ liệu."""
    return min(_div(usl - mean_, 3 * sd, "độ lệch chuẩn"), _div(mean_ - lsl, 3 * sd, "độ lệch chuẩn"))


def schedule_attainment(plan, actual):
    """Theo từng mã hàng, không bù phần vượt của mã này cho phần hụt của mã khác."""
    if len(plan) != len(actual):
        raise ValueError("plan và actual phải cùng độ dài")
    return _div(sum(min(p, a) for p, a in zip(plan, actual)), sum(plan), "tổng kế hoạch")


# --- Vận tải, an toàn, rủi ro (PT 05, 24, 25, 29) ---
def freight_per_tonne_km(trips):
    """trips: danh sách (cước, tấn, km). Mẫu số cộng tấn × km từng chuyến, không lấy tổng tấn × tổng km."""
    return _div(sum(c for c, _, _ in trips), sum(t * k for _, t, k in trips), "tấn-km")


def incident_rates(recordable, lost_time, restricted_or_transferred, hours):
    return {"TRIR": _div(recordable * 200_000, hours, "giờ làm việc"),
            "LTIFR": lost_time * 1_000_000 / hours,
            "DART": (lost_time + restricted_or_transferred) * 200_000 / hours}


def revenue_at_risk(ttr_weeks, tts_weeks, weekly_revenue):
    gap = ttr_weeks - tts_weeks
    return {"gap_weeks": gap, "revenue_at_risk": max(0, gap) * weekly_revenue}


def bullwhip(orders, demand):
    """Cùng mã hàng, đơn vị, độ dài kỳ. Báo cáo cả hai khi hai tầng có bình quân khác nhau."""
    return {"variance_ratio": _div(variance(orders), variance(demand), "phương sai nhu cầu"),
            "normalized": _div(stdev(orders) / mean(orders), stdev(demand) / mean(demand), "hệ số biến thiên") ** 2}


def _selftest():
    ok = lambda name, got, want, tol: print(
        f"{'OK  ' if abs(got - want) <= tol else 'SAI '} {name}: {got:.4g} (kỳ vọng {want})") or abs(got - want) <= tol
    r = []
    # 10.000 đơn dựng đúng ví dụ PT 11: hoàn hảo 8.410, OTIF 8.960, thành phần 93/95/96/97%
    T, F = True, False
    groups = [((T, T, T, T), 8410), ((T, T, F, T), 370), ((T, T, T, F), 180), ((T, F, T, T), 340),
              ((F, F, T, T), 160), ((F, T, F, T), 30), ((F, T, T, F), 120), ((F, T, T, T), 390)]
    lines, i = [], 0
    for g, n in groups:
        for _ in range(n):
            i += 1
            lines.append(dict(order_id=i, on_time=g[0], in_full=g[1], undamaged=g[2], docs_ok=g[3]))
    p = perfect_order(lines)
    r += [ok("Số đơn PT 11", p["orders"], 10000, 0), ok("Đơn hoàn hảo", p["perfect"], .841, 1e-9),
          ok("OTIF", p["otif"], .896, 1e-9), ok("Đúng hạn", p["components"]["on_time"], .93, 1e-9),
          ok("Đủ hàng", p["components"]["in_full"], .95, 1e-9),
          ok("Không hư hỏng", p["components"]["undamaged"], .96, 1e-9),
          ok("Đúng chứng từ", p["components"]["docs_ok"], .97, 1e-9),
          ok("Tích 4 tỷ lệ (chỉ đối chiếu)", p["product_for_reference_only"], .823, 5e-4)]
    b = perfect_order_bounds(p["components"].values())
    r += [ok("Cận dưới", b["low"], .81, 1e-9), ok("Cận trên", b["high"], .93, 1e-9)]
    ss = safety_stock(1.65, 9, 120, 400, 2)
    r += [ok("Tồn kho an toàn", ss, 1450, 5), ok("Điểm đặt lại", reorder_point(400, 9, ss), 5050, 5),
          ok("Giảm khi độ lệch thời gian còn 1 ngày", 1 - safety_stock(1.65, 9, 120, 400, 1) / ss, .39, .005),
          ok("Z ở mức 95%", z_for_cycle_service(.95), 1.645, .001), ok("EOQ", eoq(24000, 1.2e6, 8000), 2700, 20),
          ok("Gộp 3 kho còn 2", pooled_safety_stock(45, 3, 2), 37, .5), ok("Vòng quay", inventory_turns(2800, 476), 5.9, .05)]
    c = cash_to_cash(476, 449, 368, 4000, 2800)
    r += [ok("Chu kỳ tiền mặt", c["c2c"], 55, .5), ok("Lợi nhuận trên vốn lưu động", return_on_working_capital(4000, 2800, 384, 476, 449, 368), 1.46, .01)]
    r += [ok("Chi phí đến nơi", landed_cost_per_unit(dict(gia=100, cuoc=9, thue=5.5, cang=4, von=3.5, phat_sinh=1.5), 1), 123.5, 1e-9)]
    r += [ok("OEE", oee(.64, .90, .97), .56, .005), ok("Đạt xuyên suốt", rolled_throughput_yield([.97, .96, .98]), .913, .001)]
    s = incident_rates(14, 6, 4, 1_250_000)
    r += [ok("TRIR", s["TRIR"], 2.2, .05), ok("LTIFR", s["LTIFR"], 4.8, 1e-9), ok("DART", s["DART"], 1.6, 1e-9)]
    r += [ok("Cước tấn-km", freight_per_tonne_km([(150e9, 96000, 420)]), 3720, 5), ok("Doanh thu rủi ro", revenue_at_risk(10, 3, 12)["revenue_at_risk"], 84, 0)]
    r += [ok("WMAPE", wmape([100, 50], [80, 60]), .2, 1e-9), ok("Độ lệch", forecast_bias([100, 50], [80, 60]), -10 / 150, 1e-9),
          ok("Độ chính xác chặn 0", forecast_accuracy([10], [40]), 0, 0), ok("MASE", mase([12, 14], [11, 15], [10, 12, 10, 12]), .5, 1e-9),
          ok("Mức thực hiện lịch", schedule_attainment([100, 100], [150, 60]), .8, 1e-9), ok("Cpk", capability(10, 1, 7, 14), 1, 1e-9),
          ok("Khuếch đại", bullwhip([8, 12, 8, 12], [9, 11, 9, 11])["variance_ratio"], 4, 1e-9)]
    print(f"{sum(r)}/{len(r)} đạt")
    return all(r)


if __name__ == "__main__":
    raise SystemExit(0 if _selftest() else 1)
