#!/usr/bin/env python3
"""Công cụ tính cho phân tích marketing. Chỉ dùng thư viện chuẩn của Python 3.

Cách dùng:
  python mkt_calc.py list                 liệt kê lệnh kèm ví dụ đầu vào
  python mkt_calc.py <lệnh> '<JSON>'      tính, trả về JSON
  python mkt_calc.py <lệnh> @file.json    đọc đầu vào từ file
  python mkt_calc.py test                 tự kiểm bằng ví dụ trong references/pt

Quy ước: khóa kết thúc bằng _pct nhận phần trăm (3.6 nghĩa là 3,6%). Mọi khoản tiền trong một lệnh dùng cùng đơn vị.
"""
import json, math, sys

LENH = {}
def lenh(ten, pt, mo_ta, vi_du):
    def g(f): LENH[ten] = (f, pt, mo_ta, vi_du); return f
    return g
def r(x, n=4): return round(x, n) if isinstance(x, float) else x
def tien(x): return round(x) if abs(x) >= 1000 else float(f'{x:.5g}')
def duong(**k):
    for a, v in k.items():
        if not v > 0: raise ValueError(f'{a} phải lớn hơn 0, đang là {v}')
def norm_cdf(z): return .5 * math.erfc(-z / math.sqrt(2))
def norm_ppf(p):
    lo, hi = -10., 10.
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if norm_cdf(m) < p else (lo, m)
    return (lo + hi) / 2
def chi2_sf(x, k):
    """Xác suất đuôi phải của phân phối khi bình phương, k bậc tự do."""
    if x <= 0: return 1.
    a, h = k / 2, x / 2
    if h < a + 1:
        s = t = 1 / a; n = a
        while abs(t) > abs(s) * 1e-15: n += 1; t *= h / n; s += t
        return max(0., 1 - s * math.exp(-h + a * math.log(h) - math.lgamma(a)))
    b = h + 1 - a; c = 1e300; d = 1 / b; f = d
    for i in range(1, 1000):
        an = -i * (i - a); b += 2; d = 1 / (an * d + b); c = b + an / c; e = d * c; f *= e
        if abs(e - 1) < 1e-15: break
    return f * math.exp(-h + a * math.log(h) - math.lgamma(a))

@lenh('cay_dong_luc', '01', 'Tách mức tăng của một tích (khách × đơn × giá trị đơn) thành đóng góp từng biến', {'cu': {'so_khach': 340000, 'don_moi_khach': 1.9, 'gia_tri_don': 349.845}, 'moi': {'so_khach': 390000, 'don_moi_khach': 2.0, 'gia_tri_don': 346.154}})
def cay_dong_luc(cu, moi):
    if set(cu) != set(moi): raise ValueError('hai kỳ phải có cùng tên biến')
    for k in cu: duong(**{k + '_cu': cu[k], k + '_moi': moi[k]})
    a, b = math.prod(cu.values()), math.prod(moi.values()); d = b - a
    L = a if abs(d) < 1e-12 * a else d / math.log(b / a)
    g = {k: L * math.log(moi[k] / cu[k]) for k in cu}
    return {'tong_cu': r(a), 'tong_moi': r(b), 'thay_doi': r(d), 'dong_gop': {k: r(v) for k, v in g.items()}, 'ty_trong_pct': {k: r(v / d * 100, 1) for k, v in g.items()} if abs(d) > 1e-9 else None}

@lenh('cpa', '14', 'Phân rã mức thay đổi CPA theo CPM, CTR, CVR. Nhận cpm/ctr_pct/cvr_pct, hoặc số thô chi/hien_thi/click/don và tan_suat nếu có', {'cu': {'cpm': 46000, 'ctr_pct': 1.6, 'cvr_pct': 3.6}, 'moi': {'cpm': 54000, 'ctr_pct': 1.4, 'cvr_pct': 3.4}})
def cpa(cu, moi):
    def quy_doi(x):
        if 'cpm' in x: return x
        duong(**{k: x[k] for k in ('chi', 'hien_thi', 'click', 'don')})
        return {'cpm': x['chi'] / x['hien_thi'] * 1000, 'ctr_pct': x['click'] / x['hien_thi'] * 100, 'cvr_pct': x['don'] / x['click'] * 100}
    tho = [cu, moi]; cu, moi = quy_doi(cu), quy_doi(moi)
    def c(x): duong(**x); return x['cpm'] / (1000 * x['ctr_pct'] / 100 * x['cvr_pct'] / 100)
    a, b = c(cu), c(moi); L = a if abs(b - a) < 1e-9 * a else (b - a) / math.log(b / a)
    g = {'cpm': L * math.log(moi['cpm'] / cu['cpm']), 'ctr': L * math.log(cu['ctr_pct'] / moi['ctr_pct']), 'cvr': L * math.log(cu['cvr_pct'] / moi['cvr_pct'])}
    o = {}
    if 'cpm' not in tho[0]: o['chi_so'] = [{k: float(f'{v:.5g}') for k, v in x.items()} for x in (cu, moi)]
    if all('tan_suat' in x and 'hien_thi' in x for x in tho): o['nguoi_tiep_can_suy_ra'] = [round(x['hien_thi'] / x['tan_suat']) for x in tho]
    return {**o, 'cpa_cu': tien(a), 'cpa_moi': tien(b), 'thay_doi': tien(b - a), 'thay_doi_pct': r((b / a - 1) * 100, 1), 'dong_gop': {k: tien(v) for k, v in g.items()}, 'ty_trong_pct': {k: r(v / (b - a) * 100, 1) for k, v in g.items()} if abs(b - a) > 1e-9 else None}

@lenh('hoa_von', '03, 18', 'Điểm hòa vốn của MER hoặc ROAS, có hoặc không tính đơn mua lại', {'bien_pct': 52, 'he_so_don_luy_ke': 1.5})
def hoa_von(bien_pct, he_so_don_luy_ke=1.0):
    duong(bien_pct=bien_pct, he_so_don_luy_ke=he_so_don_luy_ke)
    return {'hoa_von_don_dau': r(100 / bien_pct, 3), 'hoa_von_co_mua_lai': r(100 / bien_pct / he_so_don_luy_ke, 3), 'ghi_chu': 'Hệ số đơn lũy kế chỉ áp dụng cho khách mới tăng thêm.'}

@lenh('chien_dich', '30, 31, 36', 'Hòa vốn của một chiến dịch, phiên live hoặc hợp đồng KOL có phí cố định', {'phi_co_dinh': 90, 'don_dat': 3000, 'huy_hoan_pct': 18, 'dong_gop_moi_don': 0.05, 'chi_phi_moi_don_hoan': 0.02, 'don_dang_nao_cung_mua': 500})
def chien_dich(phi_co_dinh, don_dat, dong_gop_moi_don, huy_hoan_pct=0, chi_phi_moi_don_hoan=0, don_dang_nao_cung_mua=0):
    duong(don_dat=don_dat, dong_gop_moi_don=dong_gop_moi_don); g = 1 - huy_hoan_pct / 100; tc = don_dat * g; hoan = (don_dat - tc) * chi_phi_moi_don_hoan
    m = g * dong_gop_moi_don - (1 - g) * chi_phi_moi_don_hoan; lai = tc * dong_gop_moi_don - hoan - phi_co_dinh
    return {'don_thanh_cong': r(tc, 1), 'lai_so_sach': r(lai), 'lai_tang_them': r(lai - don_dang_nao_cung_mua * dong_gop_moi_don), 'don_dat_hoa_von': math.ceil(phi_co_dinh / m - 1e-9) if m > 0 else None, 'don_dat_hoa_von_tinh_ca_khach_dang_nao_cung_mua': math.ceil((phi_co_dinh + don_dang_nao_cung_mua * dong_gop_moi_don) / m - 1e-9) if m > 0 else None, 'ghi_chu': 'dong_gop_moi_don là tiền còn lại của một đơn giao thành công sau giá vốn, phí sàn, hoa hồng, đóng gói, trước phí cố định. don_dang_nao_cung_mua phải đo bằng nhóm đối chứng hoặc doanh số nền, không đoán.'}

@lenh('roas_bien', '18', 'ROAS biên giữa các mức chi', {'chi': [0.8, 1.0, 1.25, 1.5, 1.8], 'doanh_thu': [2.55, 2.93, 3.25, 3.47, 3.65], 'hoa_von': 1.28})
def roas_bien(chi, doanh_thu, hoa_von=None):
    if len(chi) != len(doanh_thu) or len(chi) < 2: raise ValueError('cần ít nhất hai mức chi, hai danh sách dài bằng nhau')
    P = sorted(zip(chi, doanh_thu)); out = []
    for i, (c, d) in enumerate(P):
        x = {'chi': c, 'doanh_thu': d, 'roas_trung_binh': r(d / c, 2)}
        if i:
            m = (d - P[i - 1][1]) / (c - P[i - 1][0]); x['roas_bien'] = r(m, 2)
            if hoa_von: x['so_voi_hoa_von'] = 'ngang' if abs(m / hoa_von - 1) < .02 else 'trên' if m > hoa_von else 'dưới'
        out.append(x)
    g = 'Doanh thu lấy từ nền tảng tự báo thì ROAS biên chỉ là ước tính thô. Nên lấy từ thử nghiệm (PT 41) hoặc MMM (PT 42).'
    if len(P) == 2: g += ' Chỉ có hai điểm: chưa tách được tác động của chi khỏi mùa vụ, ưu đãi, giá thầu.'
    if any(x.get('roas_bien', 1) < 0 for x in out): g += ' Có ROAS biên âm: doanh thu giảm khi chi tăng, là cảnh báo chứ chưa phải bằng chứng nhân quả.'
    return {'bang': out, 'ghi_chu': g}

@lenh('ngan_sach', '18', 'Có nên tăng ngân sách: CPA hòa vốn, tiền còn lại sau quảng cáo, khoảng an toàn, kịch bản', {'chi': 520, 'don': 3735, 'gia_tri_don': 0.32, 'bien_pct': 45, 'tang_chi_pct': 30, 'cpa_tang_pct': [0, 10, 20]})
def ngan_sach(chi, don, gia_tri_don, bien_pct, tang_chi_pct=0, cpa_tang_pct=(0, 10, 20)):
    duong(chi=chi, don=don, gia_tri_don=gia_tri_don, bien_pct=bien_pct)
    if gia_tri_don > chi: raise ValueError('gia_tri_don lớn hơn tổng chi: kiểm tra đơn vị, mọi khoản tiền phải cùng đơn vị')
    m = gia_tri_don * bien_pct / 100; a = chi / don; c2 = chi * (1 + tang_chi_pct / 100)
    k = [{'cpa_tang_pct': u, 'don': round(c2 / (a * (1 + u / 100))), 'con_lai_sau_quang_cao': r(c2 / (a * (1 + u / 100)) * m - c2, 2)} for u in cpa_tang_pct]
    return {'cpa': r(a, 5), 'cpa_hoa_von': r(m, 5), 'roas': r(don * gia_tri_don / chi, 2), 'roas_hoa_von': r(100 / bien_pct, 2), 'con_lai_sau_quang_cao': r(don * m - chi, 2), 'cpa_con_duoc_tang_pct': r((m / a - 1) * 100, 1), 'chi_moi': r(c2, 2), 'don_tang_them_can_co': math.ceil((c2 - chi) / m - 1e-9), 'kich_ban': k, 'ghi_chu': 'Tính theo đơn đầu tiên, chưa gồm mua lại, hủy và hoàn.'}

@lenh('clv', '04, 37', 'CLV có chiết khấu và thời gian hoàn vốn từ đóng góp mỗi khách theo từng kỳ', {'dong_gop_tung_ky': [152, 20, 15, 12, 10, 10, 9], 'cac': 200, 'chiet_khau_moi_ky_pct': 1})
def clv(dong_gop_tung_ky, cac, chiet_khau_moi_ky_pct=0):
    duong(cac=cac); d = chiet_khau_moi_ky_pct / 100; s = p = 0.; hv = None
    for t, g in enumerate(dong_gop_tung_ky):
        s += g; p += g / (1 + d) ** t
        if hv is None and s >= cac: hv = t
    return {'dong_gop_luy_ke': r(s, 2), 'dong_gop_chiet_khau': r(p, 2), 'clv_sau_cac': r(p - cac, 2), 'ty_le_luy_ke_tren_cac': r(s / cac, 2), 'ky_hoan_von': hv, 'ghi_chu': 'Kỳ 0 là đơn đầu tiên. ky_hoan_von rỗng nghĩa là chưa hoàn vốn trong số kỳ đã nhập.'}

@lenh('khuyen_mai', '36', 'Đóng góp thuần của một chương trình khuyến mãi', {'doanh_thu_ct': 24, 'bien_km_pct': 24, 'doanh_thu_nen': 10, 'mua_som': 4.5, 'thay_the': 1.5, 'bien_thuong_pct': 44, 'quang_cao_them': 0.9})
def khuyen_mai(doanh_thu_ct, bien_km_pct, doanh_thu_nen, bien_thuong_pct, mua_som=0, thay_the=0, quang_cao_them=0):
    b, k = bien_thuong_pct / 100, bien_km_pct / 100; mat = doanh_thu_nen + mua_som + thay_the
    dg = doanh_thu_ct * k - mat * b - quang_cao_them
    return {'tang_gop': r(doanh_thu_ct - doanh_thu_nen), 'tang_thuan_doanh_thu': r(doanh_thu_ct - mat), 'dong_gop_thuan': r(dg), 'bien_km_can_de_hoa_von_pct': r((mat * b + quang_cao_them) / doanh_thu_ct * 100, 1), 'ghi_chu': 'Chưa cộng giá trị mua lại của khách mới do chương trình mang về.'}

@lenh('dia_ly', '41', 'Doanh thu tăng thêm và iROAS của thử nghiệm địa lý', {'thu_truoc': 10, 'thu_sau': 11.9, 'dc_truoc': 9, 'dc_sau': 9.45, 'chi': 0.6, 'roas_bao_cao': 3.6})
def dia_ly(thu_truoc, thu_sau, dc_truoc, dc_sau, chi, roas_bao_cao=None):
    duong(thu_truoc=thu_truoc, dc_truoc=dc_truoc, chi=chi)
    kv = thu_truoc * dc_sau / dc_truoc; t = thu_sau - kv; o = {'ky_vong': r(kv), 'tang_them': r(t), 'iroas': r(t / chi, 2), 'did_tuyet_doi': r((thu_sau - thu_truoc) - (dc_sau - dc_truoc))}
    if roas_bao_cao: o['he_so_tang_them'] = r(t / chi / roas_bao_cao, 2)
    o['ghi_chu'] = 'Một cặp vùng không cho khoảng tin cậy. Cần dữ liệu nhiều vùng hoặc nhiều kỳ trước để ước lượng sai số.'; return o

@lenh('co_mau', '43', 'Cỡ mẫu mỗi nhóm cho thử nghiệm A/B theo tỷ lệ chuyển đổi', {'cvr_goc_pct': 2.5, 'cvr_ky_vong_pct': 2.8, 'y_nghia_pct': 5, 'luc_pct': 80})
def co_mau(cvr_goc_pct, cvr_ky_vong_pct, y_nghia_pct=5, luc_pct=80):
    a, b = cvr_goc_pct / 100, cvr_ky_vong_pct / 100
    if a == b: raise ValueError('hai tỷ lệ phải khác nhau')
    z = norm_ppf(1 - y_nghia_pct / 200) + norm_ppf(luc_pct / 100)
    n = math.ceil(z * z * (a * (1 - a) + b * (1 - b)) / (b - a) ** 2)
    return {'moi_nhom': n, 'tong_hai_nhom': 2 * n}

@lenh('ab', '43', 'Đọc kết quả A/B: lệch tỷ lệ mẫu, z, p, khoảng tin cậy 95%, mức tăng nhỏ nhất phát hiện được. So CVR hai kỳ thì để ty_le_chia_a_pct là null', {'n_a': 40000, 'don_a': 1000, 'n_b': 40000, 'don_b': 1120, 'ty_le_chia_a_pct': 50})
def ab(n_a, don_a, n_b, don_b, ty_le_chia_a_pct=50):
    duong(n_a=n_a, n_b=n_b)
    if not (0 <= don_a <= n_a and 0 <= don_b <= n_b): raise ValueError('số đơn phải từ 0 tới số phiên')
    def z_p(x1, m1, x2, m2):
        q = (x1 + x2) / (m1 + m2); s = math.sqrt(q * (1 - q) * (1 / m1 + 1 / m2)); z = (x2 / m2 - x1 / m1) / s if s else 0.
        return z, math.erfc(abs(z) / math.sqrt(2))
    N = n_a + n_b; o = {}; lech = False
    if ty_le_chia_a_pct is not None:
        ea = N * ty_le_chia_a_pct / 100; eb = N - ea; x2 = (n_a - ea) ** 2 / ea + (n_b - eb) ** 2 / eb; srm = chi2_sf(x2, 1); lech = srm < .001
        o = {'srm_chi2': r(x2, 1), 'srm_p': float(f'{srm:.2g}'), 'srm_ket_luan': 'LỆCH TỶ LỆ MẪU: không dùng z, p, khoảng tin cậy bên dưới để kết luận, chỉ để đối chiếu' if lech else 'không thấy lệch tỷ lệ mẫu'}
    pa, pb = don_a / n_a, don_b / n_b; z, p = z_p(don_a, n_a, don_b, n_b); se = math.sqrt(pa * (1 - pa) / n_a + pb * (1 - pb) / n_b)
    o.update({'cvr_a_pct': r(pa * 100, 3), 'cvr_b_pct': r(pb * 100, 3), 'chenh_diem_pct': r((pb - pa) * 100, 3), 'chenh_tuong_doi_pct': r((pb / pa - 1) * 100, 1) if pa else None, 'z': r(z, 2), 'p': r(p, 4), 'ktc95_diem_pct': [r((pb - pa - 1.95996 * se) * 100, 3), r((pb - pa + 1.95996 * se) * 100, 3)]})
    if don_a and don_b:
        l = math.log(pb / pa); sl = math.sqrt((1 - pa) / don_a + (1 - pb) / don_b); o['ktc95_tuong_doi_pct'] = [r((math.exp(l + k * 1.95996 * sl) - 1) * 100, 1) for k in (-1, 1)]
    if pa: o['muc_tang_nho_nhat_phat_hien_duoc_pct'] = r((norm_ppf(.975) + norm_ppf(.8)) * math.sqrt(pa * (1 - pa) * (1 / n_a + 1 / n_b)) / pa * 100, 1)
    if lech:
        t = ty_le_chia_a_pct / 100; ma, mb = max(n_a, n_b * t / (1 - t)), max(n_b, n_a * (1 - t) / t); z2, p2 = z_p(don_a, ma, don_b, mb)
        o['neu_phien_thieu_khong_mua'] = {'chenh_tuong_doi_pct': r((don_b / mb / (don_a / ma) - 1) * 100, 1) if don_a else None, 'p': r(p2, 3)}
    o['ghi_chu'] = 'Giá trị p chỉ đúng khi cỡ mẫu và thời điểm dừng đã chốt từ trước. Kiểm tra thêm giá trị đơn, biên, tỷ lệ hoàn. So hai kỳ (không phải thử nghiệm) thì đặt ty_le_chia_a_pct là null, và chênh lệch không nói lên nguyên nhân.'
    return o

@lenh('ty_le', '25', 'Khoảng tin cậy Wilson 95% cho một tỷ lệ, ví dụ tỷ lệ được AI nhắc', {'dat': 42, 'tong': 300})
def ty_le(dat, tong):
    duong(tong=tong); z = 1.95996; p = dat / tong; d = 1 + z * z / tong; c = (p + z * z / 2 / tong) / d; h = z * math.sqrt(p * (1 - p) / tong + z * z / 4 / tong ** 2) / d
    return {'ty_le_pct': r(p * 100, 1), 'ktc95_pct': [r((c - h) * 100, 1), r((c + h) * 100, 1)], 'ghi_chu': 'Khoảng này giả định các lần đo độc lập. Lặp cùng một câu hỏi làm khoảng thật rộng hơn.'}

@lenh('gia', '49', 'Độ co giãn và tổng đóng góp ở từng mức giá', {'gia': [279, 299, 329, 359], 'so_luong': [5200, 4700, 4050, 3350], 'phi_theo_gia_pct': 23, 'chi_phi_moi_don_vi': 118})
def gia(gia, so_luong, phi_theo_gia_pct, chi_phi_moi_don_vi):
    P = sorted(zip(gia, so_luong)); out = []
    for i, (g, q) in enumerate(P):
        duong(gia=g, so_luong=q); u = g * (1 - phi_theo_gia_pct / 100) - chi_phi_moi_don_vi; x = {'gia': g, 'so_luong': q, 'doanh_thu': r(g * q, 1), 'dong_gop_don_vi': r(u, 2), 'tong_dong_gop': r(u * q, 1)}
        if i: x['co_gian'] = r(math.log(q / P[i - 1][1]) / math.log(g / P[i - 1][0]), 2)
        out.append(x)
    return {'bang': out, 'gia_tot_nhat_theo_dong_gop': max(out, key=lambda x: x['tong_dong_gop'])['gia'], 'gia_tot_nhat_theo_doanh_thu': max(out, key=lambda x: x['doanh_thu'])['gia'], 'ghi_chu': 'Chỉ đúng khi quảng cáo, mùa vụ, giá đối thủ giữ như nhau giữa các mức giá.'}

@lenh('san', '35', 'Lãi lỗ gian hàng trên sàn, từ GMV xuống đóng góp sau marketing', {'gmv': 96, 'huy_hoan': 9.6, 'voucher_shop': 8.4, 'gia_von': 29.6, 'phi_san_van_chuyen': 17.2, 'marketing': 15})
def san(gmv, huy_hoan, voucher_shop, gia_von, phi_san_van_chuyen, marketing, tang_phi_diem_pct=2):
    dt = gmv - huy_hoan - voucher_shop; duong(doanh_thu_thuan=dt); a = dt - gia_von - phi_san_van_chuyen; b = a - marketing
    return {'doanh_thu_thuan': r(dt), 'dong_gop_truoc_mkt': r(a), 'bien_truoc_mkt_pct': r(a / dt * 100, 1), 'dong_gop_sau_mkt': r(b), 'bien_sau_mkt_pct': r(b / dt * 100, 1), 'mer': r(dt / marketing, 2) if marketing else None, 'mer_hoa_von': r(dt / a, 2) if a > 0 else None, f'neu_san_tang_phi_{tang_phi_diem_pct}_diem': r(b - dt * tang_phi_diem_pct / 100), 'ghi_chu': 'Mức tăng phí tính trên doanh thu thuần (sau hủy hoàn và voucher của shop).'}

@lenh('san_hai_ky', '35', 'So hai kỳ của một gian hàng: khoản nào ăn thêm quá tốc độ bán hàng', {'cu': {'gmv': 12.0, 'huy_hoan': 1.2, 'voucher_shop': 0.9, 'gia_von': 3.9, 'phi_san_van_chuyen': 2.2, 'marketing': 1.9}, 'moi': {'gmv': 15.6, 'huy_hoan': 2.5, 'voucher_shop': 2.0, 'gia_von': 4.6, 'phi_san_van_chuyen': 3.1, 'marketing': 3.2}})
def san_hai_ky(cu, moi):
    K = ('voucher_shop', 'gia_von', 'phi_san_van_chuyen', 'marketing'); h0, h1 = cu['gmv'] - cu['huy_hoan'], moi['gmv'] - moi['huy_hoan']; duong(hang_ban_cu=h0, hang_ban_moi=h1)
    c0, c1 = h0 - sum(cu[k] for k in K), h1 - sum(moi[k] for k in K); g = moi['gmv'] / cu['gmv']
    d = {'tang_gmv': c0 * (g - 1), 'ty_le_huy_hoan': c0 * (h1 / h0 - g), **{k: cu[k] * h1 / h0 - moi[k] for k in K}}
    return {'gmv_tang_pct': r((g - 1) * 100, 1), 'hang_ban_sau_huy_hoan_tang_pct': r((h1 / h0 - 1) * 100, 1), 'ty_le_huy_hoan_pct': [r(x['huy_hoan'] / x['gmv'] * 100, 1) for x in (cu, moi)], 'pct_tren_hang_ban': {k: [r(cu[k] / h0 * 100, 1), r(moi[k] / h1 * 100, 1)] for k in K}, 'dong_gop_sau_mkt': [r(c0), r(c1)], 'thay_doi': r(c1 - c0), 'tach_thay_doi': {k: r(v, 3) for k, v in d.items()}, 'ghi_chu': 'Số âm là khoản làm giảm đóng góp. Giả định giá vốn đã trừ hàng hoàn bán lại được; hàng hoàn hỏng thì cộng thêm vào phần mất.'}

@lenh('thi_phan', '50', 'Tách mức tăng doanh thu thành phần thị trường và phần giành thị phần', {'dt_cu': 250, 'dt_moi': 300, 'tt_cu': 3400, 'tt_moi': 3750})
def thi_phan(dt_cu, dt_moi, tt_cu, tt_moi):
    duong(tt_cu=tt_cu, tt_moi=tt_moi); g = tt_moi / tt_cu - 1; a = dt_cu * g
    return {'thi_phan_cu_pct': r(dt_cu / tt_cu * 100, 2), 'thi_phan_moi_pct': r(dt_moi / tt_moi * 100, 2), 'thi_truong_tang_pct': r(g * 100, 1), 'phan_do_thi_truong': r(a, 2), 'phan_gianh_thi_phan': r(dt_moi - dt_cu - a, 2), 'ghi_chu': 'Doanh thu thương hiệu và quy mô thị trường phải cùng phạm vi ngành hàng, cùng mức giá.'}

@lenh('thanh_vien', '53', 'Mức tăng thật cần có để chương trình thành viên hòa vốn', {'doanh_thu_thanh_vien': 159.12, 'bien_pct': 44, 'chi_phi': 4.86, 'muc_tang_pct': [0, 4, 8, 12, 16]})
def thanh_vien(doanh_thu_thanh_vien, bien_pct, chi_phi, muc_tang_pct=(0, 5, 10, 15)):
    M = doanh_thu_thanh_vien * bien_pct / 100; duong(dong_gop_thanh_vien=M); q = chi_phi / M
    return {'hoa_von_muc_tang_pct': r((1 / (1 - q) - 1) * 100, 1) if q < 1 else None, 'dong_gop_thuan': {str(u): r(M * (1 - 1 / (1 + u / 100)) - chi_phi, 2) for u in muc_tang_pct}, 'ghi_chu': 'Mức tăng thật phải đo bằng nhóm giữ lại, không lấy chênh lệch thành viên với người ngoài.'}

@lenh('pheu_b2b', '56', 'Tỷ lệ chuyển từng bước, chi phí mỗi hợp đồng và tốc độ phễu', {'buoc': [2400, 600, 240, 144, 36], 'chi_marketing': 900, 'gia_tri_hop_dong': 85, 'chu_ky_ngay': 75})
def pheu_b2b(buoc, chi_marketing, gia_tri_hop_dong, chu_ky_ngay):
    duong(**{f'buoc_{i + 1}': b for i, b in enumerate(buoc)}, chu_ky_ngay=chu_ky_ngay)
    return {'ty_le_chuyen_pct': [r(b / a * 100, 1) for a, b in zip(buoc, buoc[1:])], 'toan_pheu_pct': r(buoc[-1] / buoc[0] * 100, 2), 'chi_phi_moi_khach_tiem_nang': r(chi_marketing / buoc[0]), 'chi_phi_moi_hop_dong': r(chi_marketing / buoc[-1], 2), 'toc_do_pheu_moi_ngay': r(buoc[-1] * gia_tri_hop_dong / chu_ky_ngay, 2)}

@lenh('het_hang', '52', 'Doanh thu mất tối đa vì hết hàng', {'doanh_thu': 14, 'het_hang_pct': 9})
def het_hang(doanh_thu, het_hang_pct):
    if not 0 <= het_hang_pct < 100: raise ValueError('het_hang_pct phải từ 0 tới dưới 100')
    return {'doanh_thu_mat_toi_da': r(doanh_thu * (1 / (1 - het_hang_pct / 100) - 1)), 'ghi_chu': 'Đây là mức trên: một phần khách đợi hoặc mua ở nơi khác.'}

@lenh('khai_vuot', '40', 'Hệ số khai vượt của nền tảng so với doanh thu nội bộ', {'kenh': {'Meta': [60, 39], 'TikTok': [28, 20]}, 'doanh_thu_that': 228})
def khai_vuot(kenh, doanh_thu_that=None):
    a, b = (sum(v[i] for v in kenh.values()) for i in (0, 1)); o = {'he_so': {k: r(v[0] / v[1], 2) for k, v in kenh.items()}, 'he_so_chung': r(a / b, 2)}
    if doanh_thu_that: o['nen_tang_nhan_pct_doanh_thu_that'] = r(a / doanh_thu_that * 100, 1)
    return o

@lenh('brand_lift', '64', 'Mức nâng tuyệt đối, tương đối, so với dư địa; giá trị p; chi phí mỗi người được nâng', {'doi_chung_pct': 21, 'xem_pct': 27, 'n_doi_chung': 2400, 'n_xem': 2400, 'nguoi_tiep_can': 6000000, 'chi': 1800000000})
def brand_lift(doi_chung_pct, xem_pct, n_doi_chung, n_xem, nguoi_tiep_can=None, chi=None):
    duong(n_doi_chung=n_doi_chung, n_xem=n_xem, doi_chung_pct=doi_chung_pct)
    if not (doi_chung_pct < 100 and 0 <= xem_pct <= 100): raise ValueError('tỷ lệ phải nằm trong khoảng 0 tới 100')
    a, b = doi_chung_pct / 100, xem_pct / 100; d = b - a; q = (a * n_doi_chung + b * n_xem) / (n_doi_chung + n_xem)
    p = math.erfc(abs(d) / math.sqrt(q * (1 - q) * (1 / n_doi_chung + 1 / n_xem)) / math.sqrt(2)); se = math.sqrt(a * (1 - a) / n_doi_chung + b * (1 - b) / n_xem)
    o = {'nang_tuyet_doi_diem': r(d * 100, 2), 'ktc95_diem': [r((d - 1.95996 * se) * 100, 2), r((d + 1.95996 * se) * 100, 2)], 'nang_tuong_doi_pct': r(d / a * 100, 1), 'nang_so_voi_du_dia_pct': r(d / (1 - a) * 100, 1), 'p': float(f'{p:.2g}'), 'ket_luan': 'có ý nghĩa ở mức 5%' if p < .05 else 'chưa đủ chắc chắn để kết luận'}
    if nguoi_tiep_can and d > 0:
        o['nguoi_duoc_nang'] = round(nguoi_tiep_can * d)
        if chi: o['chi_phi_moi_nguoi_duoc_nang'] = tien(chi / (nguoi_tiep_can * d))
    o['ghi_chu'] = 'Chỉ đúng khi nhóm đối chứng được chia ngẫu nhiên. Chỉ áp cho nền tảng đã đo, không áp cho cả chiến dịch.' + ('' if p < .05 else ' Mức nâng chưa có ý nghĩa thì không nên báo cáo chi phí mỗi người được nâng.')
    return o

@lenh('uu_dai', '70, 32', 'Lợi nhuận tăng thêm của ưu đãi theo nhóm khách, từ thử nghiệm có nhóm không nhận', {'nhom': {'Dễ thuyết phục': [10000, 14, 8], 'Một phần': [10000, 12.5, 9.5], 'Đằng nào cũng mua': [10000, 22, 21.6], 'Phản ứng ngược': [10000, 9, 10]}, 'dong_gop_moi_don': 152000, 'gia_tri_uu_dai': 30000, 'chi_phi_tin': 800})
def uu_dai(nhom, dong_gop_moi_don, gia_tri_uu_dai, chi_phi_tin=0):
    duong(dong_gop_moi_don=dong_gop_moi_don); b = {}
    for k, (n, nh, kh) in nhom.items():
        duong(so_khach=n); u = (nh - kh) / 100; b[k] = {'muc_tang_them_diem': r(nh - kh, 2), 'don_tang_them': r(n * u, 1), 'loi_nhuan_tang_them': round(n * u * dong_gop_moi_don - n * nh / 100 * gia_tri_uu_dai - n * chi_phi_tin)}
    L = [v['loi_nhuan_tang_them'] for v in b.values()]
    return {'nhom': b, 'gui_tat_ca': sum(L), 'chi_gui_nhom_co_lai': sum(x for x in L if x > 0), 'nhom_nen_gui': [k for k, v in b.items() if v['loi_nhuan_tang_them'] > 0], 'ghi_chu': 'Ba số mỗi nhóm: số khách, % mua khi nhận, % mua khi không nhận. Kiểm tra mức tăng thêm có ý nghĩa thống kê bằng lệnh ab trước khi dùng.'}

@lenh('nhip_chi', '71', 'Nhịp chi theo kênh và dự báo cuối tháng', {'ngan_sach_thang': 5.5, 'kenh': {'Meta Ads': [0.6, 0.78], 'Google Ads': [0.45, 0.44], 'TikTok Ads': [0.35, 0.46], 'Quảng cáo trên sàn': [0.4, 0.42], 'Khác': [0.8, 0.95]}, 'nguong_lech_pct': 15})
def nhip_chi(ngan_sach_thang, kenh, nguong_lech_pct=15):
    for k, v in kenh.items(): duong(**{'ke_hoach_' + k: v[0]})
    a, b = (sum(v[i] for v in kenh.values()) for i in (0, 1)); f = ngan_sach_thang * b / a
    return {'nhip_chi_pct': {k: r(v[1] / v[0] * 100, 1) for k, v in kenh.items()}, 'nhip_chung_pct': r(b / a * 100, 1), 'du_bao_cuoi_thang': r(f, 2), 'vuot_ngan_sach': r(f - ngan_sach_thang, 2), 'kenh_can_xem': [k for k, v in kenh.items() if abs(v[1] / v[0] - 1) * 100 > nguong_lech_pct], 'ghi_chu': 'Hai số mỗi kênh: kế hoạch lũy kế, thực chi lũy kế. Kế hoạch phải có trọng số ngày đôi, ngày lương; chia đều theo ngày sẽ cảnh báo sai.'}

@lenh('quang_cao_san', '63', 'Quảng cáo trên sàn: TACoS, ROAS báo cáo và iROAS so với hòa vốn', {'doanh_thu_gian_hang': 78, 'bien_pct': 40, 'loai': {'Từ khóa thương hiệu': [1.2, 13.2, 0.9], 'Từ khóa ngành hàng': [2.4, 12.0, 3.1], 'Gợi ý, khám phá': [1.6, 7.2, 2.2], 'Livestream': [0.8, 3.6, 1.8]}})
def quang_cao_san(doanh_thu_gian_hang, bien_pct, loai):
    duong(doanh_thu_gian_hang=doanh_thu_gian_hang, bien_pct=bien_pct); h = 100 / bien_pct; o = {}; co = all(len(v) > 2 and v[2] is not None for v in loai.values())
    for k, v in loai.items():
        duong(**{'chi_' + k: v[0]}); o[k] = {'roas_bao_cao': r(v[1] / v[0], 2)}
        if len(v) > 2 and v[2] is not None: o[k].update({'iroas': v[2], 'so_voi_hoa_von': 'trên' if v[2] > h * 1.02 else 'dưới' if v[2] < h * .98 else 'ngang'})
    c = sum(v[0] for v in loai.values()); q = {'loai': o, 'tacos_pct': r(c / doanh_thu_gian_hang * 100, 1), 'roas_hoa_von': r(h, 2), 'roas_bao_cao_chung': r(sum(v[1] for v in loai.values()) / c, 2)}
    if co: q['iroas_chung'] = r(sum(v[0] * v[2] for v in loai.values()) / c, 2)
    q['ghi_chu'] = 'Ba số mỗi loại: chi, doanh thu sàn báo, iROAS từ thử nghiệm (có thể bỏ). ROI của GMV Max gộp cả đơn tự nhiên, không so với ROAS kênh khác.'
    return q

def chay(ten, dl): return LENH[ten][0](**dl)
def test():
    V = {k: chay(k, v[3]) for k, v in LENH.items()}; K = []
    def e(t, a, b, s): K.append((t, a, b, abs(a - b) <= s))
    v = V['cay_dong_luc']['ty_trong_pct']; e('PT01 khách', v['so_khach'], 77.1, .1); e('PT01 đơn', v['don_moi_khach'], 28.8, .1); e('PT01 giá trị', v['gia_tri_don'], -6.0, .1)
    v = V['cpa']; e('PT14 CPA cũ', v['cpa_cu'], 79861, 1); e('PT14 CPA mới', v['cpa_moi'], 113445, 1); e('PT14 CPM', v['dong_gop']['cpm'], 15340, 1); e('PT14 CTR', v['dong_gop']['ctr'], 12775, 1); e('PT14 CVR', v['dong_gop']['cvr'], 5469, 1)
    v = V['hoa_von']; e('PT18 hòa vốn đơn đầu', v['hoa_von_don_dau'], 1.92, .005); e('PT18 hòa vốn 6 tháng', v['hoa_von_co_mua_lai'], 1.28, .005)
    for a, b in zip(V['roas_bien']['bang'][1:], (1.90, 1.28, .88, .60)): e('PT18 ROAS biên', a['roas_bien'], b, .006)
    e('PT36 đóng góp thuần', V['khuyen_mai']['dong_gop_thuan'], -2.18, .001); v = V['dia_ly']; e('PT41 tăng thêm', v['tang_them'], 1.40, .001); e('PT41 iROAS', v['iroas'], 2.33, .005); e('PT41 hệ số', v['he_so_tang_them'], .65, .005)
    v = V['ab']; e('PT43 z', v['z'], 2.64, .01); e('PT43 p', v['p'], .008, .0005); e('PT43 cận dưới', v['ktc95_diem_pct'][0], .08, .005); e('PT43 cận trên', v['ktc95_diem_pct'][1], .52, .005)
    e('PT43 cỡ mẫu', V['co_mau']['moi_nhom'], (1.959964 + .841621) ** 2 * (.025 * .975 + .028 * .972) / .003 ** 2, 2)
    for a, b, c in zip(V['gia']['bang'], (503.5, 527.5, 548.1, 530.7), (0, -1.46, -1.56, -2.17)): e('PT49 đóng góp', a['tong_dong_gop'] / 1000, b, .2); e('PT49 co giãn', a.get('co_gian', 0), c, .006)
    e('PT49 giá tốt nhất', V['gia']['gia_tot_nhat_theo_dong_gop'], 329, 0); v = V['san']; e('PT35 trước MKT', v['dong_gop_truoc_mkt'], 31.2, .01); e('PT35 sau MKT %', v['bien_sau_mkt_pct'], 20.8, .05)
    v = V['thi_phan']; e('PT50 thị trường', v['phan_do_thi_truong'], 25.7, .05); e('PT50 giành', v['phan_gianh_thi_phan'], 24.3, .05); v = V['thanh_vien']; e('PT53 hòa vốn', v['hoa_von_muc_tang_pct'], 7.5, .05); e('PT53 12%', v['dong_gop_thuan']['12'], 2.64, .005)
    v = V['pheu_b2b']; e('PT56 tốc độ', v['toc_do_pheu_moi_ngay'], 40.8, .01); e('PT56 mỗi hợp đồng', v['chi_phi_moi_hop_dong'], 25, 0); e('PT52 hết hàng', V['het_hang']['doanh_thu_mat_toi_da'], 1.38, .006); e('PT40 Meta', V['khai_vuot']['he_so']['Meta'], 1.54, .005)
    e('chi2 3,841 với 1 bậc', chi2_sf(3.841459, 1), .05, 1e-6); e('chi2 11,07 với 5 bậc', chi2_sf(11.0705, 5), .05, 1e-5)
    e('SRM lệch', chay('ab', {'n_a': 50000, 'don_a': 1000, 'n_b': 48500, 'don_b': 1000})['srm_p'], 1.8e-6, 1e-5)
    v = chay('cpa', {'cu': {'chi': 360e6, 'hien_thi': 8e6, 'click': 136000, 'don': 4080, 'tan_suat': 2.1}, 'moi': {'chi': 520e6, 'hien_thi': 9.2e6, 'click': 128800, 'don': 3735, 'tan_suat': 3.4}}); e('CPA số thô', v['cpa_moi'], 520e6 / 3735, 1); e('tổng đóng góp', sum(v['dong_gop'].values()), v['thay_doi'], 2); e('người tiếp cận', v['nguoi_tiep_can_suy_ra'][1], 2705882, 1)
    v = V['ngan_sach']; e('PT18 còn lại', v['con_lai_sau_quang_cao'], 3735 * .144 - 520, .01); e('PT18 CPA còn tăng', v['cpa_con_duoc_tang_pct'], 3.4, .05); e('PT18 đơn cần', v['don_tang_them_can_co'], 1084, 0)
    v = chay('ab', {'n_a': 52140, 'don_a': 1302, 'n_b': 49310, 'don_b': 1331}); e('AB lệch chi2', v['srm_chi2'], 78.9, .05); e('AB bù phiên', v['neu_phien_thieu_khong_mua']['chenh_tuong_doi_pct'], 2.2, .05); e('AB bù phiên p', v['neu_phien_thieu_khong_mua']['p'], .57, .006); e('AB cận trên tương đối', v['ktc95_tuong_doi_pct'][1], 16.6, .1)
    v = V['san_hai_ky']; e('sàn hai kỳ cộng khớp', sum(v['tach_thay_doi'].values()), v['thay_doi'], .003); e('sàn hai kỳ voucher', v['tach_thay_doi']['voucher_shop'], -.908, .001); e('sàn hai kỳ sau MKT', v['dong_gop_sau_mkt'][1], .2, 1e-6)
    v = V['chien_dich']; e('chiến dịch lãi', v['lai_so_sach'], 2460 * .05 - 540 * .02 - 90, 1e-6); e('chiến dịch tăng thêm', v['lai_tang_them'], 22.2 - 25, 1e-6); e('chiến dịch hòa vốn', v['don_dat_hoa_von'], 2407, 0)
    v = V['brand_lift']; e('PT64 tương đối', v['nang_tuong_doi_pct'], 28.6, .05); e('PT64 dư địa', v['nang_so_voi_du_dia_pct'], 7.6, .05); e('PT64 chi phí', v['chi_phi_moi_nguoi_duoc_nang'], 5000, 1)
    e('PT64 nhận biết p', chay('brand_lift', {'doi_chung_pct': 44, 'xem_pct': 46.5, 'n_doi_chung': 2400, 'n_xem': 2400})['p'], .082, .0005); e('PT64 cân nhắc p', chay('brand_lift', {'doi_chung_pct': 18, 'xem_pct': 18.6, 'n_doi_chung': 2400, 'n_xem': 2400})['p'], .59, .005)
    v = V['uu_dai']; e('PT70 tất cả', v['gui_tat_ca'] / 1e6, -76.8, .05); e('PT70 nhóm 1', v['nhom']['Dễ thuyết phục']['loi_nhuan_tang_them'] / 1e6, 41.2, .01); e('PT70 nhóm 3', v['nhom']['Đằng nào cũng mua']['loi_nhuan_tang_them'] / 1e6, -67.9, .05)
    v = V['nhip_chi']; e('PT71 nhịp', v['nhip_chung_pct'], 117.3, .05); e('PT71 dự báo', v['du_bao_cuoi_thang'], 6.45, .005); v = V['quang_cao_san']; e('PT63 TACoS', v['tacos_pct'], 7.7, .05); e('PT63 iROAS', v['iroas_chung'], 2.25, .005); e('PT58 tỷ lệ', chay('ty_le', {'dat': 27, 'tong': 240})['ktc95_pct'][1], 15.9, .05)
    for t, a, b, ok in K: print('ĐẠT ' if ok else 'HỎNG', t, a, b)
    n = sum(not k[3] for k in K); print(f'{len(K) - n}/{len(K)} đạt'); return n

def main(a):
    if len(a) < 2 or a[1] in ('-h', '--help', 'list'):
        print(__doc__)
        for k, (f, pt, m, v) in LENH.items(): print(f'{k}  (PT {pt}): {m}\n    {json.dumps(v, ensure_ascii=False)}')
        return 0
    if a[1] == 'test': return test()
    if a[1] not in LENH: print(json.dumps({'loi': f'không có lệnh {a[1]}', 'lenh_co_san': list(LENH)}, ensure_ascii=False)); return 2
    try:
        s = a[2] if len(a) > 2 else sys.stdin.read()
        if s.startswith('@'): s = open(s[1:], encoding='utf-8').read()
        print(json.dumps(chay(a[1], json.loads(s)), ensure_ascii=False, indent=1)); return 0
    except (ValueError, TypeError, KeyError, ZeroDivisionError, OSError) as x:
        print(json.dumps({'loi': str(x), 'vi_du_dau_vao': LENH[a[1]][3]}, ensure_ascii=False)); return 2
if __name__ == '__main__': sys.exit(main(sys.argv))
