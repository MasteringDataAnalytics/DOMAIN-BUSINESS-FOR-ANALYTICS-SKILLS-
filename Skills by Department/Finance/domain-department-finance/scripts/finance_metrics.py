#!/usr/bin/env python3
"""Bộ tính chỉ số tài chính cho skill domain-department-finance. Chỉ dùng thư viện chuẩn.

  python finance_metrics.py list                       liệt kê hàm và tham số
  python finance_metrics.py wacc '{"we":0.62,"re":0.135,"wd":0.38,"rd":0.085,"tax":0.2}'
  python finance_metrics.py selftest                   tính lại các ví dụ trong references/pt

Quy ước: tỷ lệ nhập dạng thập phân (0,11 nhập 0.11). Tiền dùng một đơn vị xuyên suốt.
Khi mẫu số bằng 0 hoặc âm làm chỉ số mất nghĩa (vốn chủ âm, EBITDA âm, lỗ...), hàm báo lỗi hoặc trả null
kèm "warnings". Đừng tự tính bù: lỗ chia vốn chủ âm ra ROE dương, trông như tốt.
"""
import inspect, json, math, sys


def _div(a, b, ten):
    if b == 0:
        raise ValueError(f"{ten}: mẫu số bằng 0, chỉ số không có nghĩa")
    return a / b


def _pos(a, b, ten, w):
    """Chia khi mẫu số dương; ngược lại trả None và ghi cảnh báo."""
    if b > 0:
        return a / b
    w.append(f"{ten}: mẫu số không dương ({b}), chỉ số không có nghĩa, trình bày bằng số tiền"); return None


# ---------- Hiệu quả và chất lượng (PT 01, 06, 07, 08, 14, 15)
def dupont(revenue, ebit, interest, net_income, avg_assets, avg_equity):
    """PT 08. ROE ba bước và năm bước."""
    ebt, w = ebit - interest, []
    m, t, l = _div(net_income, revenue, "Biên ròng"), _div(revenue, avg_assets, "Vòng quay"), _pos(avg_assets, avg_equity, "Đòn bẩy, ROE", w)
    return dict(roe=None if l is None else m * t * l, net_margin=m, asset_turnover=t, leverage=l, tax_burden=_pos(net_income, ebt, "Gánh nặng thuế", w),
                interest_burden=_pos(ebt, ebit, "Gánh nặng lãi vay", w), ebit_margin=ebit / revenue, warnings=w)


def roic(ebit, tax, avg_equity, avg_debt, cash=0, wacc=None):
    """PT 08, 14. ROIC hai cách (không trừ tiền, có trừ tiền) và lợi nhuận kinh tế."""
    w = []; nopat, ic = ebit * (1 - tax) if ebit > 0 else ebit, avg_equity + avg_debt
    r = dict(nopat=nopat, invested_capital=ic, roic=_pos(nopat, ic, "ROIC", w), roic_net_of_cash=_pos(nopat, ic - cash, "ROIC trừ tiền", w), warnings=w)
    if wacc is not None and r["roic"] is not None:
        r.update(spread=r["roic"] - wacc, economic_profit=(r["roic"] - wacc) * ic)
    return r


def earnings_quality(net_income, cfo, cfi, avg_noa):
    """PT 06. Mức đảm bảo bằng tiền và tỷ lệ dồn tích theo dòng tiền. cfi mang dấu âm khi chi đầu tư."""
    w = []
    return dict(cash_backing=_pos(cfo, net_income, "Mức đảm bảo bằng tiền", w), warnings=w, accruals_ratio=_div(net_income - cfo - cfi, avg_noa, "Tỷ lệ dồn tích"))


def peer_gap(value, peers):
    """PT 07. Khoảng cách với trung vị nhóm tương đồng. peers không gồm chính doanh nghiệp."""
    if len(peers) < 3:
        raise ValueError("Cần ít nhất 3 doanh nghiệp so sánh")
    s = sorted(peers); n = len(s); med = s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2
    return dict(median=med, gap=value - med, better_than=sum(p < value for p in peers), n_peers=n)


def fixed_assets(revenue, avg_net_ppe, capex, depreciation, accumulated_dep=None, gross_ppe=None):
    """PT 15. Vòng quay, tỷ lệ tái đầu tư, mức độ hao mòn."""
    r = dict(turnover=_div(revenue, avg_net_ppe, "Vòng quay"), reinvestment=_div(capex, depreciation, "Tái đầu tư"))
    if gross_ppe:
        r["wear"] = accumulated_dep / gross_ppe
    return r


# ---------- Giải thích thay đổi (PT 09, 10, 11, 16)
def price_volume_mix(rows):
    """PT 10. rows: [{"name","q0","p0","q1","p1"}]. Trả tác động giá, sản lượng, cơ cấu; tổng luôn khớp thay đổi doanh thu.
    Sản phẩm mới hoặc ngừng bán được tách riêng vì không có giá hai kỳ."""
    both = [r for r in rows if r["q0"] and r["q1"]]
    new = sum(r["q1"] * r["p1"] for r in rows if not r["q0"]); gone = -sum(r["q0"] * r["p0"] for r in rows if not r["q1"])
    Q0, Q1 = sum(r["q0"] for r in both), sum(r["q1"] for r in both); R0 = sum(r["q0"] * r["p0"] for r in both)
    price = sum((r["p1"] - r["p0"]) * r["q1"] for r in both); vol = (Q1 - Q0) * _div(R0, Q0, "Giá bình quân")
    mix = sum((r["q1"] - Q1 * r["q0"] / Q0) * r["p0"] for r in both)
    rev0, rev1 = sum(r["q0"] * r["p0"] for r in rows), sum(r["q1"] * r["p1"] for r in rows)
    return dict(revenue0=rev0, price=price, volume=vol, mix=mix, new_products=new, discontinued=gone, revenue1=rev1,
                check=round(rev0 + price + vol + mix + new + gone - rev1, 6))


def whale_curve(profits):
    """PT 09. Lợi nhuận từng khách hàng -> đường lũy kế theo thập phân vị, % tổng lợi nhuận."""
    s = sorted(profits, reverse=True); tot = sum(s)
    if tot <= 0:
        raise ValueError("Tổng lợi nhuận không dương, đường lũy kế theo % không có nghĩa; trình bày bằng số tiền")
    cum, c = [], 0
    for p in s:
        c += p; cum.append(c / tot)
    n = len(s); dec = [cum[max(0, math.ceil(n * k / 10) - 1)] for k in range(1, 11)]
    return dict(deciles=dec, peak=max(cum), loss_making=sum(p < 0 for p in s), profit_destroyed=-sum(p for p in s if p < 0))


def forecast_error(actual, forecast):
    """PT 11. WAPE đo độ lớn sai số, độ chệch đo hướng (dương là dự báo cao hơn thực tế)."""
    if len(actual) != len(forecast):
        raise ValueError("Hai chuỗi khác độ dài")
    return dict(wape=_div(sum(abs(a - f) for a, f in zip(actual, forecast)), sum(abs(a) for a in actual), "WAPE"), bias=_div(sum(forecast) - sum(actual), sum(actual), "Độ chệch"))


def cost_structure(revenue, variable_cost, fixed_cost):
    """PT 16. Biên đóng góp, đòn bẩy hoạt động, doanh thu hòa vốn."""
    w = []; cm = revenue - variable_cost; ebit = cm - fixed_cost
    return dict(contribution=cm, contribution_margin=cm / revenue, ebit=ebit, dol=_pos(cm, ebit, "DOL", w), breakeven_revenue=_pos(fixed_cost, cm / revenue, "Hòa vốn", w), warnings=w)


# ---------- Vốn và đầu tư (PT 14, 17, 18, 19, 21, 22, 23)
def wacc(we, re, wd, rd, tax, wp=0, rp=0):
    """PT 17. Trọng số theo giá thị trường hoặc cơ cấu mục tiêu, tổng phải bằng 1."""
    if abs(we + wd + wp - 1) > 1e-6:
        raise ValueError("Tổng trọng số phải bằng 1")
    return dict(wacc=we * re + wd * rd * (1 - tax) + wp * rp)


def capm(rf, beta, erp, tax=None, debt_equity=None, target_debt_equity=None):
    """PT 17. Chi phí vốn chủ; nếu có tỷ lệ nợ trên vốn chủ thì gỡ và gắn lại đòn bẩy cho beta."""
    r = {}
    if debt_equity is not None:
        r["beta_asset"] = beta / (1 + (1 - tax) * debt_equity); beta = r["beta_asset"] * (1 + (1 - tax) * (target_debt_equity if target_debt_equity is not None else debt_equity))
    return dict(r, beta_used=beta, re=rf + beta * erp)


def npv(rate, investment, flows):
    """PT 14. flows là dòng tiền cuối năm 1, 2, ...; investment nhập số dương."""
    pv = sum(f / (1 + rate) ** t for t, f in enumerate(flows, 1))
    cf = [-investment] + list(flows); chg = sum((a < 0) != (b < 0) for a, b in zip(cf, cf[1:])); irr = None
    g = lambda r: sum(f / (1 + r) ** t for t, f in enumerate(cf))
    if chg == 1:
        lo, hi = -.99, 10.
        if g(lo) * g(hi) < 0:
            for _ in range(200):
                m = (lo + hi) / 2; lo, hi = (m, hi) if g(lo) * g(m) > 0 else (lo, m)
            irr = (lo + hi) / 2
    return dict(npv=pv - investment, pi=_div(pv, investment, "PI"), irr=irr, irr_note=None if chg == 1 else "Dòng tiền đổi dấu nhiều lần hoặc không đổi dấu: IRR không dùng được, chỉ dùng NPV")


def leverage(debt, cash, ebit, ebitda, interest, covenant_max=None, fcf_by_year=None, maturities=None):
    """PT 18, 28, 34. Đòn bẩy, khả năng trả lãi, khoảng đệm cam kết, năm có nợ đáo hạn vượt dòng tiền tự do."""
    w = []; nd = _pos(debt - cash, ebitda, "Nợ ròng / EBITDA", w)
    r = dict(net_debt=debt - cash, net_debt_ebitda=nd, debt_ebitda=_pos(debt, ebitda, "Nợ / EBITDA", w), ebit_cover=_pos(ebit, interest, "Trả lãi", w), ebitda_cover=_pos(ebitda, interest, "EBITDA / lãi vay", w), warnings=w)
    if covenant_max and nd is None:
        w.append("EBITDA không dương: coi như đã vi phạm cam kết đòn bẩy, kiểm tra hợp đồng ngay")
    elif covenant_max:
        r["headroom"] = (covenant_max - nd) / covenant_max
    if maturities and fcf_by_year:
        r["refinancing_gap"] = {y: m - fcf_by_year[y] for y, m in maturities.items() if y in fcf_by_year and m > fcf_by_year[y]}
    return r


def dilution(old_shares, new_shares, issue_price, market_price, intrinsic_price, net_income=None, extra_income=0):
    """PT 19. Pha loãng sở hữu, giá lý thuyết sau phát hành, giá trị mỗi cổ phiếu của người không tham gia."""
    n = old_shares + new_shares; r = dict(ownership_kept=old_shares / n, dilution=new_shares / n, proceeds=new_shares * issue_price,
        terp=(old_shares * market_price + new_shares * issue_price) / n, value_per_share=(old_shares * intrinsic_price + new_shares * issue_price) / n)
    r["value_change"] = r["value_per_share"] / intrinsic_price - 1
    if net_income is not None:
        r.update(eps_before=net_income / old_shares, eps_after=(net_income + extra_income) / n); r["eps_change"] = r["eps_after"] / r["eps_before"] - 1
    return r


def payout(cfo, capex, net_borrowing, dividends, buyback, net_income):
    """PT 21, 25. FCFE và độ bao phủ chi trả cho cổ đông."""
    e = cfo - capex + net_borrowing
    return dict(fcfe=e, coverage=_div(e, dividends + buyback, "Độ bao phủ"), payout_ratio=dividends / net_income if net_income > 0 else None)


def acquisition(standalone, synergies, integration_cost, price):
    """PT 22. Giá trị tạo ra cho bên mua; synergies là giá trị hiện tại."""
    return dict(value_to_buyer=standalone + sum(synergies) - integration_cost - price, premium=(price - standalone) / standalone, synergy_needed=price + integration_cost - standalone)


def etr_bridge(statutory, items):
    """PT 23. items: {"tên": điểm % dạng thập phân}. Cầu nối từ thuế suất phổ thông tới thuế suất thực tế."""
    return dict(etr=statutory + sum(items.values()), largest=max(items, key=lambda k: abs(items[k])))


# ---------- Tiền (PT 25, 26, 27, 28, 29, 30)
def free_cash_flow(cfo, interest, tax, capex, net_borrowing=0, ebitda=None):
    """PT 25. FCFF, FCFE. Giả định lãi vay đã trừ trong dòng tiền kinh doanh."""
    r = dict(fcff=cfo + interest * (1 - tax) - capex, fcfe=cfo - capex + net_borrowing)
    if ebitda and ebitda > 0:
        r["cash_conversion"] = cfo / ebitda
    return r


def cash_cycle(receivables, credit_sales, inventory, cogs, payables, purchases=None, inv_open=None, inv_close=None, days=365):
    """PT 26. Nhập số bình quân. DPO tính trên giá trị mua hàng; thiếu thì suy từ giá vốn và tồn kho, cuối cùng mới dùng giá vốn."""
    basis = "giá trị mua hàng"
    if purchases is None and inv_open is not None and inv_close is not None:
        purchases, basis = cogs + inv_close - inv_open, "suy từ giá vốn và tồn kho"
    if purchases is None:
        purchases, basis = cogs, "giá vốn (xấp xỉ, cần ghi chú)"
    dso, dio, dpo = _div(receivables, credit_sales, "DSO") * days, _div(inventory, cogs, "DIO") * days, _div(payables, purchases, "DPO") * days
    return dict(dso=dso, dio=dio, dpo=dpo, ccc=dso + dio - dpo, dpo_basis=basis)


def cash_release(current_days, target_days, annual_base, days=365):
    """PT 26. Tiền giải phóng khi đổi số ngày. annual_base là doanh thu bán chịu, giá vốn hoặc giá trị mua hàng tương ứng."""
    return dict(cash=(current_days - target_days) * annual_base / days)


def skip_discount_cost(discount, days_after):
    """PT 27. Chi phí quy năm (lãi kép) khi bỏ qua chiết khấu, ví dụ 2/10 net 30 -> discount=0.02, days_after=20."""
    return dict(annual_cost=(1 + discount / (1 - discount)) ** (365 / days_after) - 1)


def cash_runway(opening, weekly_net, minimum, committed_undrawn=0):
    """PT 25, 28. Số dư theo tuần, tuần đầu tiên dưới mức tối thiểu, phần thiếu lớn nhất."""
    b, out = opening, []
    for x in weekly_net:
        b += x; out.append(b)
    low = min(out); w = out.index(low) + 1; first = next((i for i, v in enumerate(out, 1) if v < minimum), None)
    return dict(balances=out, lowest=low, lowest_week=w, first_breach_week=first, shortfall=max(0, minimum - low), covered_by_facility=committed_undrawn >= max(0, minimum - low))


def altman_private(working_capital, retained, ebit, equity_book, revenue, assets, liabilities):
    """PT 28. Altman Z' cho doanh nghiệp sản xuất chưa niêm yết. Dưới 1,23 là vùng nguy hiểm, trên 2,90 là an toàn."""
    z = .717 * working_capital / assets + .847 * retained / assets + 3.107 * ebit / assets + .420 * equity_book / liabilities + .998 * revenue / assets
    return dict(z=z, zone="nguy hiểm" if z < 1.23 else "an toàn" if z > 2.9 else "vùng xám")


def fx_hedge(net_short_fc, spot, move, hedge_ratio, r_local=None, r_foreign=None, days=None):
    """PT 30. Lỗ khi ngoại tệ tăng giá, có và không phòng ngừa; tỷ giá kỳ hạn theo ngang giá lãi suất (cơ sở 360 ngày)."""
    e = net_short_fc * spot; r = dict(exposure=e, loss_unhedged=e * move, loss_hedged=e * move * (1 - hedge_ratio))
    if days:
        r["forward"] = spot * (1 + r_local * days / 360) / (1 + r_foreign * days / 360)
    return r


# ---------- Định giá và rủi ro đầu tư (PT 31, 32, 36, 37, 38, 40, 42)
def dcf(fcff, wacc, g, net_debt, shares, minority=0, non_core=0, market_price=None):
    """PT 31. DCF hai giai đoạn, dòng tiền cuối năm. Trả kèm tỷ trọng giá trị cuối kỳ để biết kết quả dựa vào giả định nào."""
    if wacc <= g:
        raise ValueError("WACC phải lớn hơn g")
    n = len(fcff); pv = sum(f / (1 + wacc) ** t for t, f in enumerate(fcff, 1)); tv = fcff[-1] * (1 + g) / (wacc - g); pvtv = tv / (1 + wacc) ** n
    ev = pv + pvtv; eq = ev - net_debt - minority + non_core
    r = dict(pv_explicit=pv, terminal=tv, pv_terminal=pvtv, ev=ev, terminal_share=pvtv / ev, equity=eq, per_share=eq / shares)
    if fcff[-1] <= 0:
        r["warnings"] = ["Dòng tiền năm cuối không dương: giá trị cuối kỳ không có nghĩa, kéo dài dự phóng tới khi ổn định"]
    elif r["terminal_share"] > .75:
        r["warnings"] = ["Giá trị cuối kỳ trên 75% EV: kết luận phụ thuộc chủ yếu vào g và WACC, trình bày kèm bảng độ nhạy"]
    if market_price:
        r["gap"] = r["per_share"] / market_price - 1
    return r


def dcf_grid(fcff, waccs, gs, net_debt, shares, minority=0, non_core=0):
    """PT 31. Bảng độ nhạy giá trị mỗi cổ phiếu theo WACC và g."""
    return {f"WACC {w:.3%}": {f"g {g:.3%}": round(dcf(fcff, w, g, net_debt, shares, minority, non_core)["per_share"], 4) for g in gs} for w in waccs}


def bond(coupon, ytm, years, face=100, freq=1, shift=.01):
    """PT 32. Giá, thời lượng điều chỉnh, độ lồi, thay đổi giá khi lợi suất tăng hoặc giảm."""
    c, y, n = coupon * face / freq, ytm / freq, int(round(years * freq))
    P = lambda q: sum(c / (1 + q) ** t for t in range(1, n + 1)) + face / (1 + q) ** n
    p = P(y); fl = [(t, c + (face if t == n else 0)) for t in range(1, n + 1)]
    mac = sum(t * f / (1 + y) ** t for t, f in fl) / p / freq; cx = sum(t * (t + 1) * f / (1 + y) ** (t + 2) for t, f in fl) / p / freq ** 2
    return dict(price=p, macaulay=mac, modified_duration=mac / (1 + y), convexity=cx, change_up=P(y + shift / freq) / p - 1, change_down=P(y - shift / freq) / p - 1)


def hhi(weights):
    """PT 36. Chỉ số tập trung đối tác; weights cộng lại bằng 1."""
    if abs(sum(weights) - 1) > .005:
        raise ValueError("Tổng tỷ trọng phải bằng 1")
    return dict(hhi=sum(w * w for w in weights), largest=max(weights))


def portfolio(weights, returns, stdevs, corr, rf=0):
    """PT 37, 40. Lợi suất, độ lệch chuẩn, Sharpe của danh mục nhiều tài sản; corr là ma trận tương quan."""
    n = len(weights); r = sum(w * x for w, x in zip(weights, returns)); v = sum(weights[i] * weights[j] * stdevs[i] * stdevs[j] * corr[i][j] for i in range(n) for j in range(n))
    return dict(ret=r, stdev=math.sqrt(v), sharpe=_div(r - rf, math.sqrt(v), "Sharpe"))


def var_parametric(position, daily_stdev, days, z=1.65):
    """PT 38. VaR tham số. Khi so với rủi ro tính theo năm, phải quy về cùng khung thời gian (days=250)."""
    return dict(var=z * daily_stdev * position * math.sqrt(days), var_1y=z * daily_stdev * position * math.sqrt(250))


def property_npv(price, noi, growth, discount, exit_cap, years):
    """PT 42. NPV mua bất động sản, thoái vốn cuối năm theo NOI năm kế tiếp chia tỷ suất vốn hóa."""
    pv = sum(noi * (1 + growth) ** (t - 1) / (1 + discount) ** t for t in range(1, years + 1)); ex = noi * (1 + growth) ** years / exit_cap
    return dict(npv=pv + ex / (1 + discount) ** years - price, entry_cap=noi / price, exit_value=ex)


# ---------- Kịch bản và kiểm soát (PT 13, 52, 53)
def tornado(base, drivers):
    """PT 13. drivers: {"tên": tác động tuyệt đối}. Xếp hạng và phép thử ngược: bội số biến động làm lợi nhuận về 0."""
    return [dict(driver=k, impact=v, pct_of_base=v / base, times_to_zero=_div(base, v, k)) for k, v in sorted(drivers.items(), key=lambda x: -abs(x[1]))]


def benford(amounts):
    """PT 52. Tần suất chữ số đầu so với luật Benford. MAD trên 0,015 là lệch rõ; chỉ là dấu hiệu để chọn mẫu kiểm tra, không phải bằng chứng."""
    d = [int(f"{abs(a):e}"[0]) for a in amounts if a]; n = len(d)
    if n < 300:
        raise ValueError("Cần ít nhất 300 giao dịch để phép thử có ý nghĩa")
    ex = {k: math.log10(1 + 1 / k) for k in range(1, 10)}; ob = {k: d.count(k) / n for k in ex}
    return dict(mad=sum(abs(ob[k] - ex[k]) for k in ex) / 9, observed=ob, expected=ex)


FUNCS = {k: v for k, v in list(globals().items()) if inspect.isfunction(v) and not k.startswith("_")}


def _selftest():
    F = [420, 480, 540, 600, 650]; T = [
        ("PT08 ROE", dupont(12000, 1200, 250, 760, 10000, 4200)["roe"], .181, .0005), ("PT08 ROIC", roic(1200, .2, 4200, 3300, 1500, .11)["roic"], .128, .0005),
        ("PT08 ROIC trừ tiền", roic(1200, .2, 4200, 3300, 1500)["roic_net_of_cash"], .16, .0005), ("PT01 lợi nhuận kinh tế", roic(1200, .2, 4200, 3300, 0, .11)["economic_profit"], 135, .5),
        ("PT07 khoảng cách", peer_gap(10, [14.1, 12.6, 11.2, 8.3])["gap"], -1.9, .001), ("PT15 vòng quay", fixed_assets(12000, 5000, 300, 500)["turnover"], 2.4, .001),
        ("PT10 cơ cấu", price_volume_mix([dict(name="chuẩn", q0=100, p0=30, q1=112, p1=31.5), dict(name="cao cấp", q0=40, p0=50, q1=36, p1=52)])["mix"], -126, .5),
        ("PT16 DOL", cost_structure(12, 7.8, 3)["dol"], 3.5, .001), ("PT17 WACC", wacc(.62, .135, .38, .085, .2)["wacc"], .11, .001), ("PT17 CAPM", capm(.045, 1.28, .079)["re"], .146, .001),
        ("PT14 NPV", npv(.11, 300, [90] * 5)["npv"], 32.6, .1), ("PT14 IRR", npv(.11, 300, [90] * 5)["irr"], .152, .001), ("PT18 nợ ròng", leverage(3300, 1500, 1200, 1700, 250, 2.5)["net_debt_ebitda"], 1.06, .005),
        ("PT18 khoảng đệm", leverage(3300, 1500, 1200, 1700, 250, 2.5)["headroom"], .58, .005), ("PT19 giá trị cổ phiếu", dilution(100, 23, 40, 46, 57)["value_per_share"], 53.8, .05), ("PT19 giá lý thuyết", dilution(100, 23, 40, 46, 57)["terp"], 44.9, .05),
        ("PT21 độ bao phủ", payout(390, 300, 160, 360, 0, 760)["coverage"], .69, .005), ("PT22 giá trị bên mua", acquisition(800, [150, 90], 60, 920)["value_to_buyer"], 60, .001),
        ("PT23 ETR", etr_bridge(.2, dict(a=-.025, b=.022, c=-.009, d=.012))["etr"], .2, .0001), ("PT25 FCFF", free_cash_flow(390, 250, .2, 300, 160)["fcff"], 290, .001),
        ("PT26 tiền giải phóng", cash_release(52, 42, 9000)["cash"], 247, .5), ("PT30 lỗ sau phòng ngừa", fx_hedge(40, 26, .03, .6)["loss_hedged"], 12.5, .05),
        ("PT31 EV", dcf(F, .11, .04, 1800, 100, 175)["ev"], 7675, 1), ("PT31 mỗi cổ phiếu", dcf(F, .11, .04, 1800, 100, 175)["per_share"], 57, .05), ("PT32 giá", bond(.09, .094, 5)["price"], 98.5, .05),
        ("PT32 thời lượng", bond(.09, .094, 5)["modified_duration"], 3.87, .01), ("PT32 lợi suất tăng 1 điểm", bond(.09, .094, 5)["change_up"], -.038, .0005), ("PT38 VaR", var_parametric(1040, .0025, 10)["var"], 13.6, .05),
        ("PT37 lợi suất", portfolio([.75, .25], [.064, .088], [.005, .07], [[1, 0], [0, 1]], .045)["ret"], .07, .0001), ("PT37 độ lệch chuẩn", portfolio([.75, .25], [.064, .088], [.005, .07], [[1, 0], [0, 1]], .045)["stdev"], .018, .0002),
        ("PT42 NPV", property_npv(800, 60, .04, .11, .075, 10)["npv"], 27, .6)]
    bad = 0
    for n, got, exp, tol in T:
        ok = abs(got - exp) <= tol; bad += not ok; print(f"{'đạt ' if ok else 'LỆCH'}  {n:28s} {got:12.4f}  tài liệu {exp}")
    print(f"{len(T) - bad}/{len(T)} khớp"); return bad


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "list":
        for k, f in FUNCS.items(): print(f"{k}{inspect.signature(f)}\n    {(f.__doc__ or '').strip().splitlines()[0]}")
    elif a[0] == "selftest": sys.exit(bool(_selftest()))
    elif a[0] in FUNCS:
        try: print(json.dumps(FUNCS[a[0]](**json.loads(a[1] if len(a) > 1 else sys.stdin.read())), ensure_ascii=False, indent=1))
        except (ValueError, TypeError, KeyError) as e: sys.exit(f"Lỗi: {e}")
    else: sys.exit(f"Không có hàm {a[0]}. Chạy 'list' để xem.")
