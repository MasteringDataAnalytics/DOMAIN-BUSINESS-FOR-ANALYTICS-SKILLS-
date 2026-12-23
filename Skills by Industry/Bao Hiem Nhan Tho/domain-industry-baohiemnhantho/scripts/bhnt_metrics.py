#!/usr/bin/env python3
"""Công cụ tính chỉ số bảo hiểm nhân thọ. Chỉ dùng thư viện chuẩn của Python 3.

  python bhnt_metrics.py list                 liệt kê lệnh kèm ví dụ đầu vào
  python bhnt_metrics.py <lệnh> '<JSON>'      tính, trả về JSON
  python bhnt_metrics.py <lệnh> @file.json    đọc đầu vào từ file
  python bhnt_metrics.py test                 tự kiểm bằng ví dụ trong references/pt

Quy ước: khóa kết thúc bằng _pct là phần trăm (18.5 nghĩa là 18,5%). Tiền trong một lệnh dùng cùng đơn vị.
"ktc95" là khoảng tin cậy 95%, "p" là giá trị p hai phía.
"""
import json, math, sys

LENH = {}
Z = 1.959964

def lenh(ten, pt, mo_ta, vi_du):
    def g(f):
        LENH[ten] = (f, pt, mo_ta, vi_du)
        return f
    return g

def pct(a, b, n=1):
    if b == 0:
        raise ValueError('mẫu số bằng 0')
    return round(a / b * 100, n)

def duong(**k):
    for a, v in k.items():
        if not v > 0:
            raise ValueError(f'{a} phải lớn hơn 0, đang là {v}')

def trong_khoang(x, n, ten):
    if not 0 <= x <= n:
        raise ValueError(f'{ten}: {x} phải nằm trong 0 tới {n}')

def wilson(x, n):
    p = x / n
    d = 1 + Z * Z / n
    c = (p + Z * Z / (2 * n)) / d
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return [round(max(0., c - h) * 100, 1), round(min(1., c + h) * 100, 1)]

def poisson_ktc(k):
    """Khoảng tin cậy chính xác 95% cho số sự kiện k."""
    if k > 400:   # xấp xỉ Byar, đủ chính xác khi k lớn
        return k * (1 - 1 / (9 * k) - Z / (3 * math.sqrt(k))) ** 3, (k + 1) * (1 - 1 / (9 * (k + 1)) + Z / (3 * math.sqrt(k + 1))) ** 3
    def cdf(m, l):
        return sum(math.exp(-l + i * math.log(l) - math.lgamma(i + 1)) for i in range(m + 1)) if l > 0 else 1.
    def tim(f, lo, hi):
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) else (lo, m)
        return (lo + hi) / 2
    tren = 4 * k + 20
    thap = 0. if k == 0 else tim(lambda l: 1 - cdf(k - 1, l) < .025, 0, tren)
    return thap, tim(lambda l: cdf(k, l) > .025, 0, tren)

# ---------- Nhóm A: hành vi và duy trì ----------
@lenh('mat_hieu_luc', '01', 'Tỷ lệ mất hiệu lực. chiu_rui_ro = dau - khac/2, với khac là hợp đồng kết thúc vì lý do khác (đáo hạn, tử vong, hủy trong 21 ngày)',
      {'nhom': {'Ngân hàng, đóng tháng': {'dau': 4000, 'mat': 1240}, 'Đại lý, đóng năm': {'dau': 6000, 'mat': 720}}})
def mat_hieu_luc(nhom):
    o, N, X = {}, 0, 0
    for k, v in nhom.items():
        n = v['dau'] - v.get('khac', 0) / 2
        duong(**{'hợp đồng chịu rủi ro của ' + k: n}); trong_khoang(v['mat'], n, k)
        N += n; X += v['mat']
        o[k] = {'chiu_rui_ro': n, 'ty_le_pct': pct(v['mat'], n), 'ktc95_pct': wilson(v['mat'], n)}
    b = pct(X, N)
    for v in o.values():
        v['so_voi_chung_diem'] = round(v['ty_le_pct'] - b, 1)
    return {'chung_pct': b, 'nhom': o}

@lenh('duy_tri', '02, 05', 'Duy trì theo mốc tháng. Đưa phí quy năm (và số hợp đồng nếu có) lúc phát hành và còn đóng ở từng mốc. gia_dinh_pct là giả định định phí theo mốc',
      {'nhom': {'Đại lý': {'phi': 1000, 'phi_con': {'13': 860, '25': 800, '37': 760}}, 'Ngân hàng': {'phi': 800, 'phi_con': {'13': 576, '25': 512, '37': 472}, 'so': 5000, 'so_con': {'13': 3500}}},
       'gia_dinh_pct': {'13': 80}})
def duy_tri(nhom, gia_dinh_pct=None):
    g = {str(k): v for k, v in (gia_dinh_pct or {}).items()}
    o = {}
    for k, v in nhom.items():
        o[k] = {}
        for goc, con, ten in (('phi', 'phi_con', 'theo_phi_pct'), ('so', 'so_con', 'theo_so_hop_dong_pct')):
            if goc in v:
                d = {}
                for m, x in v[con].items():
                    trong_khoang(x, v[goc], f'{k} mốc {m}')
                    d[str(m)] = pct(x, v[goc])
                o[k][ten] = d
        if g and 'theo_phi_pct' in o[k]:
            o[k]['lech_gia_dinh_diem'] = {m: round(x - g[m], 1) for m, x in o[k]['theo_phi_pct'].items() if m in g}
    return {'nhom': o, 'luu_y': 'Chỉ đưa vào mỗi mốc các nhóm phát hành đã đủ số tháng đó; nhóm chưa đủ tháng thì dùng lệnh song_sot'}

@lenh('song_sot', '02, 12', 'Đường sống Kaplan-Meier. dong gồm [tháng, su_kien, so_luong]; su_kien 1 là rời đi (hoặc tử vong), 0 là còn hiệu lực tới lúc chốt số',
      {'dong': [[2, 1, 30], [6, 0, 200], [13, 1, 120], [13, 0, 300], [25, 1, 40], [25, 0, 310]], 'moc': [13, 25]})
def song_sot(dong, moc=(13, 25, 37)):
    t = {}
    for th, sk, n in dong:
        duong(so_luong=n)
        if sk not in (0, 1):
            raise ValueError('su_kien phải là 0 hoặc 1')
        t.setdefault(th, [0, 0])[1 - sk] += n
    con = sum(a + b for a, b in t.values()); tong = con
    s, v, ds, xa = 1., 0., [], max(t)
    for th in sorted(t):
        d, c = t[th]
        if d:
            s *= 1 - d / con
            if con > d:
                v += d / (con * (con - d))
            ds.append((th, s, v))
        con -= d + c
    o = {}
    for m in moc:
        if m > xa:
            o[str(m)] = 'chưa quan sát tới mốc này'
            continue
        q = [x for x in ds if x[0] <= m]
        S, V = (q[-1][1], q[-1][2]) if q else (1., 0.)
        e = Z * S * math.sqrt(V)
        o[str(m)] = {'con_lai_pct': round(S * 100, 1), 'ktc95_pct': [round(max(0, S - e) * 100, 1), round(min(1, S + e) * 100, 1)]}
    return {'so_quan_sat': tong, 'moc': o}

@lenh('co_cau', '01, 02, 05, 42', 'Tách thay đổi của một tỷ lệ chung: do từng nhóm đổi hay do cơ cấu đổi. n là mẫu số, x là tử số',
      {'nhom': {'Đại lý': {'truoc': {'n': 700, 'x': 602}, 'sau': {'n': 500, 'x': 430}}, 'Ngân hàng': {'truoc': {'n': 300, 'x': 216}, 'sau': {'n': 500, 'x': 360}}}})
def co_cau(nhom):
    a = sum(v['truoc']['n'] for v in nhom.values()); b = sum(v['sau']['n'] for v in nhom.values())
    duong(tong_truoc=a, tong_sau=b)
    A = sum(v['truoc']['x'] for v in nhom.values()) / a; B = sum(v['sau']['x'] for v in nhom.values()) / b
    o, tl, cc = {}, 0, 0
    for k, v in nhom.items():
        w0, w1 = v['truoc']['n'] / a, v['sau']['n'] / b
        r0 = v['truoc']['x'] / v['truoc']['n'] if v['truoc']['n'] else v['sau']['x'] / v['sau']['n']
        r1 = v['sau']['x'] / v['sau']['n'] if v['sau']['n'] else r0
        x = (r1 - r0) * (w0 + w1) / 2; y = (w1 - w0) * ((r0 + r1) / 2 - (A + B) / 2)
        tl += x; cc += y
        o[k] = {'truoc_pct': round(r0 * 100, 1), 'sau_pct': round(r1 * 100, 1), 'do_ty_le_diem': round(x * 100, 2), 'do_co_cau_diem': round(y * 100, 2)}
    return {'truoc_pct': round(A * 100, 1), 'sau_pct': round(B * 100, 1), 'thay_doi_diem': round((B - A) * 100, 2),
            'do_ty_le_nhom_diem': round(tl * 100, 2), 'do_co_cau_diem': round(cc * 100, 2), 'nhom': o}

@lenh('clv', '03', 'Giá trị vòng đời: lợi nhuận từng năm nhân xác suất còn gắn bó, chiết khấu cuối năm, trừ chi phí giữ chân mỗi năm',
      {'loi_nhuan': [-6, 5, 5, 5, 5], 'con_gan_bo_pct': [100, 86, 80, 76, 73], 'lai_suat_pct': 10, 'chi_phi_giu_nam': 0.4})
def clv(loi_nhuan, con_gan_bo_pct, lai_suat_pct, chi_phi_giu_nam=0):
    if len(loi_nhuan) != len(con_gan_bo_pct):
        raise ValueError('loi_nhuan và con_gan_bo_pct phải cùng số năm')
    r = lai_suat_pct / 100; tong = giu = 0
    for t, (l, p) in enumerate(zip(loi_nhuan, con_gan_bo_pct), 1):
        trong_khoang(p, 100, f'xác suất năm {t}')
        tong += l * p / 100 / (1 + r) ** t; giu += chi_phi_giu_nam * p / 100 / (1 + r) ** t
    return {'gia_tri_truoc_chi_phi_giu': round(tong, 2), 'chi_phi_giu_hien_tai_hoa': round(giu, 2), 'clv': round(tong - giu, 2)}

@lenh('thanh_khoan', '04', 'Chi giá trị hoàn lại theo tháng so với nguồn sẵn có. tang_pct là mức tăng của kịch bản căng thẳng. nguon là một số hoặc danh sách theo tháng',
      {'chi': [210, 220, 235, 250, 280, 310, 340, 360, 355, 330, 320, 315], 'nguon': 450, 'tang_pct': 50})
def thanh_khoan(chi, nguon, tang_pct=50):
    ng = nguon if isinstance(nguon, list) else [nguon] * len(chi)
    if len(ng) != len(chi):
        raise ValueError('nguon và chi phải cùng số tháng')
    def xet(h):
        thieu = {f'T{i}': round(c * h - n, 1) for i, (c, n) in enumerate(zip(chi, ng), 1) if c * h > n}
        return {'dinh': round(max(chi) * h, 1), 'bao_phu_thap_nhat_lan': round(min(n / (c * h) for c, n in zip(chi, ng) if c > 0), 2), 'thang_thieu': thieu or None, 'tong_thieu': round(sum(thieu.values()), 1)}
    return {'co_so': xet(1), 'cang_thang': xet(1 + tang_pct / 100),
            'chiu_duoc_muc_tang_pct': round((min(n / c for c, n in zip(chi, ng) if c > 0) - 1) * 100, 1)}

# ---------- Nhóm B: định phí và dự phòng ----------
@lenh('du_phong', '07', 'Dư hoặc thiếu dự phòng theo sản phẩm ở từng kịch bản nghĩa vụ. Cảnh báo khi dư của sản phẩm này che mức thiếu của sản phẩm khác',
      {'san_pham': {'Liên kết chung': {'giu': 2180, 'nghia_vu': {'co_so': 2000, 'lai_giam': 2300}}, 'Tử kỳ': {'giu': 460, 'nghia_vu': {'co_so': 400, 'lai_giam': 425}}}})
def du_phong(san_pham):
    o, t = {}, {}
    for k, v in san_pham.items():
        o[k] = {}
        for kb, nv in v['nghia_vu'].items():
            d = v['giu'] - nv
            o[k][kb] = {'du_thieu': round(d, 1), 'day_du_pct': pct(v['giu'], nv)}
            t.setdefault(kb, []).append((k, d))
    kb = {}
    for x, ds in t.items():
        am = [(k, d) for k, d in ds if d < 0]
        kb[x] = {'tong_du_thieu': round(sum(d for _, d in ds), 1), 'san_pham_thieu': [k for k, _ in am] or None, 'tong_thieu_truoc_bu_tru': round(sum(d for _, d in am), 1)}
    return {'san_pham': o, 'kich_ban': kb}

@lenh('ae', '08, 13, 18, 41', 'Thực tế trên giả định (A/E) theo số ca, kèm khoảng tin cậy Poisson và biên',
      {'nhom': {'18-30': {'thuc_te': 18, 'du_kien': 25}, '51-60': {'thuc_te': 162, 'du_kien': 150}}})
def ae(nhom):
    o = {}
    ds = dict(nhom)
    if len(nhom) > 1:
        ds['Toàn bộ'] = {'thuc_te': sum(v['thuc_te'] for v in nhom.values()), 'du_kien': sum(v['du_kien'] for v in nhom.values())}
    for k, v in ds.items():
        duong(**{'du_kien của ' + k: v['du_kien']})
        a, b = poisson_ktc(v['thuc_te']); lo, hi = pct(a, v['du_kien']), pct(b, v['du_kien'])
        o[k] = {'ae_pct': pct(v['thuc_te'], v['du_kien']), 'ktc95_pct': [lo, hi], 'bien_pct': round(100 - pct(v['thuc_te'], v['du_kien']), 1),
                'ket_luan': 'cao hơn giả định' if lo > 100 else 'thấp hơn giả định' if hi < 100 else 'chưa đủ số ca để nói khác giả định'}
    return o

@lenh('hoan_von', '11', 'Năm hoàn vốn (lợi nhuận lũy kế không còn âm) và giá trị hiện tại lợi nhuận tương lai (PVFP)',
      {'kich_ban': {'Cơ sở': [-45, 8, 14, 16, 17, 17, 16, 15, 14, 13], 'Bất lợi': [-45, 2, 7, 9, 10, 10, 10, 9, 9, 8]}, 'lai_suat_pct': 10})
def hoan_von(kich_ban, lai_suat_pct):
    o = {}
    for k, ds in kich_ban.items():
        l, luy, nam = 0, [], None
        for x in ds:
            l += x; luy.append(round(l, 2))
        am = [i for i, x in enumerate(luy) if x < 0]
        nam = 1 if not am else am[-1] + 2 if am[-1] + 2 <= len(ds) else None
        o[k] = {'nam_hoan_von': nam or 'chưa hoàn vốn trong số năm đưa vào', 'luy_ke': luy, 'pvfp': round(sum(x / (1 + lai_suat_pct / 100) ** t for t, x in enumerate(ds, 1)), 2)}
    return o

# ---------- Nhóm C: lợi nhuận và sản phẩm ----------
@lenh('cau_noi_ev', '14', 'Cầu nối giá trị nội tại đầu kỳ tới cuối kỳ, báo lệch nếu không cộng đúng. co_tuc đưa số dương. hoat_dong là tên các bước thuộc hoạt động',
      {'dau': 12000, 'buoc': {'Lợi nhuận kỳ vọng': 1020, 'Hợp đồng mới': 950, 'Chênh lệch hủy': -260, 'Chênh lệch lãi suất': -450}, 'co_tuc': 300, 'cuoi': 12960,
       'hoat_dong': ['Lợi nhuận kỳ vọng', 'Hợp đồng mới', 'Chênh lệch hủy']})
def cau_noi_ev(dau, buoc, co_tuc=0, cuoi=None, hoat_dong=()):
    duong(dau=dau); s = sum(buoc.values())
    o = {'cuoi_tinh': round(dau + s - co_tuc, 2), 'loi_nhuan_tren_ev_pct': pct(s, dau, 2)}
    if hoat_dong:
        o['hoat_dong_pct'] = pct(sum(buoc[x] for x in hoat_dong), dau, 2)
    if cuoi is not None and abs(o['cuoi_tinh'] - cuoi) > .5:
        o['LECH_voi_ghi_nhan'] = round(cuoi - o['cuoi_tinh'], 2)
    return o

@lenh('co_cau_san_pham', '15', 'Tỷ trọng phí, tỷ trọng lợi nhuận và chỉ số đóng góp từ phí và biên của từng sản phẩm',
      {'san_pham': {'Liên kết chung': {'phi': 46, 'bien_pct': 6}, 'Liên kết đơn vị': {'phi': 14, 'bien_pct': 9}, 'Truyền thống': {'phi': 12, 'bien_pct': 4}, 'Tử kỳ': {'phi': 8, 'bien_pct': 22}, 'Sức khỏe bổ trợ': {'phi': 13, 'bien_pct': 18}, 'Hưu trí': {'phi': 7, 'bien_pct': 3}}})
def co_cau_san_pham(san_pham):
    P = sum(v['phi'] for v in san_pham.values()); L = sum(v['phi'] * v['bien_pct'] / 100 for v in san_pham.values())
    if L <= 0:
        raise ValueError('tổng lợi nhuận không dương, tỷ trọng đóng góp không có nghĩa; xem lợi nhuận từng sản phẩm')
    return {'bien_chung_pct': pct(L, P, 2), 'san_pham': {k: {'ty_trong_phi_pct': pct(v['phi'], P), 'loi_nhuan': round(v['phi'] * v['bien_pct'] / 100, 2),
            'ty_trong_loi_nhuan_pct': pct(v['phi'] * v['bien_pct'] / 100, L), 'chi_so_dong_gop': round(v['bien_pct'] / 100 * P / L, 2)} for k, v in san_pham.items()}}

@lenh('boi_thuong', '18, 20', 'Tỷ lệ chi trả và tỷ lệ kết hợp trên phí đã hưởng. dang_xu_ly là ước tính yêu cầu chưa giải quyết và chưa báo',
      {'nhom': {'Xây dựng': {'phi_huong': 100, 'chi_tra': 80, 'dang_xu_ly': 8, 'chi_phi': 24}, 'Văn phòng': {'phi_huong': 200, 'chi_tra': 90, 'chi_phi': 54}}, 'nguong_pct': 70})
def boi_thuong(nhom, nguong_pct=None):
    o = {}
    for k, v in nhom.items():
        c = v['chi_tra'] + v.get('dang_xu_ly', 0)
        o[k] = {'ty_le_chi_tra_pct': pct(c, v['phi_huong']), 'chua_cong_dang_xu_ly_pct': pct(v['chi_tra'], v['phi_huong']), 'ty_le_ket_hop_pct': pct(c + v.get('chi_phi', 0), v['phi_huong'])}
        if nguong_pct is not None:
            o[k]['vuot_nguong_diem'] = round(o[k]['ty_le_chi_tra_pct'] - nguong_pct, 1)
    return o

@lenh('tang_phi', '22', 'Tách tăng giảm phí khai thác mới thành do số hợp đồng và do phí bình quân',
      {'truoc': {'hop_dong': 100000, 'phi': 1500}, 'sau': {'hop_dong': 104300, 'phi': 1341}})
def tang_phi(truoc, sau):
    n0, n1, p0, p1 = truoc['hop_dong'], sau['hop_dong'], truoc['phi'], sau['phi']
    duong(hop_dong_truoc=n0, hop_dong_sau=n1, phi_truoc=p0)
    a, b = p0 / n0, p1 / n1
    return {'phi_thay_doi_pct': pct(p1 - p0, p0), 'hop_dong_thay_doi_pct': pct(n1 - n0, n0), 'phi_binh_quan_thay_doi_pct': pct(b - a, a),
            'do_so_hop_dong': round((n1 - n0) * (a + b) / 2, 2), 'do_phi_binh_quan': round((b - a) * (n0 + n1) / 2, 2)}

@lenh('ape', '14, 22', 'Phí quy năm (APE) bằng phí định kỳ quy năm cộng 10% phí đóng một lần; biên hợp đồng mới nếu có vnb',
      {'dinh_ky': 800, 'mot_lan': 200, 'vnb': 164})
def ape(dinh_ky, mot_lan=0, vnb=None):
    a = dinh_ky + .1 * mot_lan
    return {'ape': round(a, 2), **({'bien_hop_dong_moi_pct': pct(vnb, a)} if vnb is not None else {})}

# ---------- Nhóm D: vốn ----------
@lenh('von', '23', 'Tỷ lệ an toàn vốn và tỷ trọng từng rủi ro. tuong_quan (tùy chọn) là hệ số giữa từng cặp "A|B"; bỏ trống thì cộng thẳng',
      {'rui_ro': {'Thị trường': 1900, 'Bảo hiểm': 1400, 'Tín dụng': 500, 'Hoạt động': 200}, 'kha_dung': 7200, 'nguong_noi_bo_pct': 120})
def von(rui_ro, kha_dung, nguong_noi_bo_pct=None, tuong_quan=None):
    T = sum(rui_ro.values()); yc = T
    o = {}
    if tuong_quan is not None:
        t = {}
        for k, v in tuong_quan.items():
            a, b = k.split('|')
            if a not in rui_ro or b not in rui_ro or not -1 <= v <= 1:
                raise ValueError(f'cặp tương quan không hợp lệ: {k}={v}')
            t[a, b] = t[b, a] = v
        q = sum(x * y * (1 if a == b else t.get((a, b), 0)) for a, x in rui_ro.items() for b, y in rui_ro.items())
        yc = math.sqrt(max(q, 0)); o['giam_nho_da_dang_hoa'] = round(T - yc, 1)
    o.update(von_yeu_cau=round(yc, 1), ty_le_pct=pct(kha_dung, yc), ty_trong_truoc_da_dang_hoa_pct={k: pct(v, T) for k, v in rui_ro.items()})
    if nguong_noi_bo_pct is not None:
        o['khoang_dem_diem'] = round(o['ty_le_pct'] - nguong_noi_bo_pct, 1)
        o['von_du_tren_nguong'] = round(kha_dung - yc * nguong_noi_bo_pct / 100, 1)
    return o

@lenh('kich_ban', '24, 25', 'Tỷ lệ an toàn vốn sau kịch bản kết hợp, tính bằng điểm phần trăm; tác động đưa số âm, đa dạng hóa đưa số dương',
      {'co_so_pct': 180, 'tac_dong': {'Lãi suất -1 điểm': -38, 'Cổ phiếu -30%': -29, 'Hủy +50%': -17, 'Tử vong +15%': -9}, 'da_dang_hoa': 31, 'nguong_pct': [100, 120]})
def kich_ban(co_so_pct, tac_dong, da_dang_hoa=0, nguong_pct=(100,)):
    s = sum(tac_dong.values()); c = co_so_pct + s + da_dang_hoa
    return {'sau_ket_hop_pct': round(c, 1), 'neu_khong_co_da_dang_hoa_pct': round(co_so_pct + s, 1), 'tung_cu_soc_pct': {k: round(co_so_pct + v, 1) for k, v in tac_dong.items()},
            'ty_trong_ton_that_pct': {k: pct(v, s) for k, v in tac_dong.items()} if s else None, 'khoang_dem_diem': {str(n): round(c - n, 1) for n in nguong_pct}}

@lenh('roac', '26', 'Lợi nhuận trên vốn phân bổ và giá trị tạo thêm sau chi phí vốn',
      {'san_pham': {'Liên kết chung': {'von': 1800, 'loi_nhuan': 162}, 'Truyền thống': {'von': 900, 'loi_nhuan': 54}, 'Liên kết đơn vị': {'von': 500, 'loi_nhuan': 70}, 'Tử kỳ, sức khỏe': {'von': 400, 'loi_nhuan': 84}, 'Hưu trí': {'von': 400, 'loi_nhuan': 20}}, 'chi_phi_von_pct': 12, 'tong_von_yeu_cau': 4000})
def roac(san_pham, chi_phi_von_pct, tong_von_yeu_cau=None):
    V = sum(v['von'] for v in san_pham.values()); L = sum(v['loi_nhuan'] for v in san_pham.values())
    o = {'chung_pct': pct(L, V, 2), 'gia_tri_tao_them': round(L - V * chi_phi_von_pct / 100, 1),
         'san_pham': {k: {'roac_pct': pct(v['loi_nhuan'], v['von']), 'ty_trong_von_pct': pct(v['von'], V), 'gia_tri_tao_them': round(v['loi_nhuan'] - v['von'] * chi_phi_von_pct / 100, 1)} for k, v in san_pham.items()}}
    if tong_von_yeu_cau is not None and abs(V - tong_von_yeu_cau) > .5:
        o['LECH_tong_von'] = round(V - tong_von_yeu_cau, 1)
    return o

@lenh('giai_phap_von', '27, 28', 'So các giải pháp vốn: chi phí mỗi điểm cải thiện, chi phí trên vốn giải phóng so với chi phí vốn',
      {'phuong_an': {'Tái bảo hiểm 50%': {'chi_phi': 28, 'von_giai_phong': 180}, 'Tái bảo hiểm 80%': {'chi_phi': 52, 'von_giai_phong': 290}, 'Nợ thứ cấp': {'chi_phi': 40, 'cai_thien_diem': 12}}, 'chi_phi_von_pct': 12})
def giai_phap_von(phuong_an, chi_phi_von_pct):
    o = {}
    for k, v in phuong_an.items():
        o[k] = {}
        if 'cai_thien_diem' in v:
            duong(cai_thien_diem=v['cai_thien_diem']); o[k]['chi_phi_moi_diem'] = round(v['chi_phi'] / v['cai_thien_diem'], 2)
        if 'von_giai_phong' in v:
            c = pct(v['chi_phi'], v['von_giai_phong'])
            o[k].update(chi_phi_tren_von_giai_phong_pct=c, loi_ich_rong=round(v['von_giai_phong'] * chi_phi_von_pct / 100 - v['chi_phi'], 1), re_hon_tu_giu_von=c < chi_phi_von_pct)
    return o

# ---------- Nhóm E: đầu tư và tài sản - nợ ----------
@lenh('ky_han', '29', 'Chênh lệch kỳ hạn và tác động ước tính khi lãi suất đổi. Có giá trị tài sản, nghĩa vụ thì tính được tiền; thay_doi_diem âm là lãi suất giảm',
      {'khoi': {'Liên kết chung': {'kh_ts': 5.8, 'kh_no': 8.5, 'ts': 10500, 'no': 10000}, 'Hưu trí': {'kh_ts': 6.1, 'kh_no': 12.4, 'ts': 2100, 'no': 2000}}, 'thay_doi_diem': -1})
def ky_han(khoi, thay_doi_diem=-1):
    o, t = {}, 0
    for k, v in khoi.items():
        o[k] = {'chenh_lech_nam': round(v['kh_no'] - v['kh_ts'], 1)}
        if 'ts' in v and 'no' in v:
            a, b = -v['kh_ts'] * v['ts'] * thay_doi_diem / 100, -v['kh_no'] * v['no'] * thay_doi_diem / 100
            o[k].update(tai_san_doi=round(a, 1), nghia_vu_doi=round(b, 1), tac_dong_rong=round(a - b, 1), ky_han_tai_san_can_co=round(v['kh_no'] * v['no'] / v['ts'], 1)); t += a - b
    return {'khoi': o, 'tong_tac_dong_rong': round(t, 1), 'luu_y': 'Ước tính tuyến tính, bỏ qua độ lồi và hành vi hủy; dùng để xếp ưu tiên, không thay mô hình dòng tiền'}

# ---------- Nhóm F: kênh ----------
@lenh('kenh', '31', 'Chi phí khai thác theo kênh, chi phí cho một đồng phí còn lại ở tháng 13, và VNB ròng trên chi phí nếu có vnb trước chi phí kênh',
      {'kenh': {'Đại lý': {'phi_nam_dau': 1000, 'chi_phi': 950, 'duy_tri_13_pct': 86, 'gia_tri_truoc_chi_phi': 1300}, 'Ngân hàng': {'phi_nam_dau': 900, 'chi_phi': 540, 'duy_tri_13_pct': 72, 'gia_tri_truoc_chi_phi': 700}}})
def kenh(kenh):
    o = {}
    for k, v in kenh.items():
        duong(duy_tri_13_pct=v['duy_tri_13_pct'])
        o[k] = {'ty_le_chi_phi_pct': pct(v['chi_phi'], v['phi_nam_dau']), 'chi_phi_moi_dong_phi_ben': round(v['chi_phi'] / (v['phi_nam_dau'] * v['duy_tri_13_pct'] / 100), 2)}
        if 'gia_tri_truoc_chi_phi' in v:
            r = v['gia_tri_truoc_chi_phi'] - v['chi_phi']
            o[k].update(gia_tri_rong=round(r, 1), roi_pct=pct(r, v['chi_phi']), gia_tri_rong_tren_phi_pct=pct(r, v['phi_nam_dau']))
    return o

@lenh('pheu', '32', 'Phễu bán hàng: tỷ lệ chuyển tiếp từng bước, bước rơi lớn nhất, số còn lại trên 1.000 ở đầu phễu',
      {'buoc': [['Được giới thiệu', 10000], ['Tư vấn đầy đủ', 4200], ['Nộp hồ sơ', 1500], ['Phát hành', 1250], ['Còn hiệu lực tháng 13', 900]]})
def pheu(buoc):
    o = []
    for (a, x), (b, y) in zip(buoc, buoc[1:]):
        if y > x:
            raise ValueError(f'bước {b} lớn hơn bước {a}, kiểm tra định nghĩa và kỳ dữ liệu')
        o.append({'tu': a, 'toi': b, 'chuyen_tiep_pct': pct(y, x), 'mat': x - y})
    return {'buoc': o, 'chung_pct': pct(buoc[-1][1], buoc[0][1]), 'tren_1000': round(buoc[-1][1] / buoc[0][1] * 1000, 1), 'mat_nhieu_nhat': max(o, key=lambda x: x['mat'])['toi'], 'ty_le_thap_nhat': min(o, key=lambda x: x['chuyen_tiep_pct'])['toi']}

# ---------- Nhóm G, H: tái bảo hiểm, báo cáo tài chính ----------
@lenh('tai_bao_hiem', '34', 'Chi phí ròng tái bảo hiểm. Nên đưa nhiều năm vì bồi thường thu hồi dao động',
      {'nam': {'2026': {'phi_nhuong': 320, 'thu_hoi': 190, 'hoa_hong': 64, 'quan_ly': 6}}})
def tai_bao_hiem(nam):
    o = {}; T = N = 0
    for k, v in nam.items():
        r = v['phi_nhuong'] - v['thu_hoi'] - v.get('hoa_hong', 0) + v.get('quan_ly', 0); T += r; N += v['phi_nhuong']
        o[k] = {'chi_phi_rong': round(r, 1), 'tren_phi_nhuong_pct': pct(r, v['phi_nhuong'])}
    return {'nam': o, 'binh_quan_nam': round(T / len(nam), 1), 'binh_quan_tren_phi_nhuong_pct': pct(T, N)}

@lenh('csm', '36', 'Biên dịch vụ hợp đồng ban đầu theo IFRS 17; nhóm hợp đồng lỗ thì ghi nhận lỗ ngay',
      {'nhom': {'Phát hành 2026, có lãi': {'pv_vao': 1000, 'pv_ra': 850, 'dieu_chinh_rui_ro': 40}, 'Phát hành 2026, lỗ': {'pv_vao': 300, 'pv_ra': 310, 'dieu_chinh_rui_ro': 12}}})
def csm(nhom):
    o = {}
    for k, v in nhom.items():
        d = v['pv_vao'] - v['pv_ra'] - v['dieu_chinh_rui_ro']
        o[k] = {'csm': round(max(d, 0), 2), 'lo_ghi_nhan_ngay': round(max(-d, 0), 2)}
    return o

@lenh('dac', '37', 'So hai cách phân bổ chi phí khai thác hoãn lại cho một nhóm hợp đồng: đều theo thời hạn và theo lợi nhuận kỳ vọng',
      {'chi_phi': 900, 'loi_nhuan_ky_vong': [50, 100, 150, 150, 150, 150, 150]})
def dac(chi_phi, loi_nhuan_ky_vong):
    if min(loi_nhuan_ky_vong) < 0:
        raise ValueError('lợi nhuận kỳ vọng có năm âm, phân bổ theo lợi nhuận không dùng được')
    n, S = len(loi_nhuan_ky_vong), sum(loi_nhuan_ky_vong); duong(tong_loi_nhuan=S)
    a, b, o = chi_phi, chi_phi, []
    for t, x in enumerate(loi_nhuan_ky_vong, 1):
        p, q = chi_phi / n, chi_phi * x / S; a -= p; b -= q
        o.append({'nam': t, 'deu': round(p, 1), 'so_du_deu': round(abs(a), 1), 'theo_loi_nhuan': round(q, 1), 'so_du_theo_loi_nhuan': round(abs(b), 1)})
    return {'nam': o, 'khong_thu_hoi_duoc': round(max(0, chi_phi - S), 1)}

# ---------- Nhóm I, J, K ----------
@lenh('thu_nghiem', '33, 39', 'So hai nhóm thử nghiệm và đối chứng: chênh lệch, khoảng tin cậy, giá trị p, phí giữ thêm',
      {'doi_chung': {'n': 2000, 'x': 1560}, 'thu_nghiem': {'n': 2000, 'x': 1780}, 'hop_dong_ap_dung': 50000, 'phi_binh_quan': 15})
def thu_nghiem(doi_chung, thu_nghiem, hop_dong_ap_dung=None, phi_binh_quan=None):
    a, b = doi_chung, thu_nghiem; duong(n_doi_chung=a['n'], n_thu_nghiem=b['n'])
    trong_khoang(a['x'], a['n'], 'đối chứng'); trong_khoang(b['x'], b['n'], 'thử nghiệm')
    p, q = a['x'] / a['n'], b['x'] / b['n']; d = q - p
    e = Z * math.sqrt(p * (1 - p) / a['n'] + q * (1 - q) / b['n']); m = (a['x'] + b['x']) / (a['n'] + b['n'])
    s = math.sqrt(m * (1 - m) * (1 / a['n'] + 1 / b['n'])); pv = math.erfc(abs(d) / s / math.sqrt(2)) if s else 1.
    o = {'doi_chung_pct': round(p * 100, 1), 'thu_nghiem_pct': round(q * 100, 1), 'tac_dong_diem': round(d * 100, 1), 'ktc95_diem': [round((d - e) * 100, 1), round((d + e) * 100, 1)], 'p': round(pv, 4),
         'ket_luan': 'có khác biệt' if pv < .05 else 'chưa đủ bằng chứng'}
    if min(a['x'], a['n'] - a['x'], b['x'], b['n'] - b['x']) < 5:
        o['canh_bao'] = 'Ít hơn 5 sự kiện ở một nhóm, xấp xỉ chuẩn không đáng tin'
    if hop_dong_ap_dung and phi_binh_quan:
        o['phi_giu_them'] = round(d * hop_dong_ap_dung * phi_binh_quan, 1); o['phi_giu_them_ktc95'] = [round((d + i * e) * hop_dong_ap_dung * phi_binh_quan, 1) for i in (-1, 1)]
    return o

@lenh('pareto', '40', 'Xếp nguyên nhân từ cao xuống thấp kèm tỷ trọng cộng dồn; mục "Khác" luôn để cuối',
      {'nguyen_nhan': {'Thiếu chứng từ y tế': 410, 'Chờ xác minh bệnh có sẵn': 260, 'Sai thông tin thụ hưởng': 120, 'Chờ giám định': 90, 'Lỗi hệ thống': 60, 'Khác': 60}})
def pareto(nguyen_nhan):
    T = sum(nguyen_nhan.values()); c, o = 0, []
    for k, v in sorted(nguyen_nhan.items(), key=lambda x: (x[0].lower() == 'khác', -x[1])):
        c += v; o.append({'ten': k, 'so': v, 'ty_trong_pct': pct(v, T), 'cong_don_pct': pct(c, T)})
    return o

@lenh('chia_lai', '46, 47', 'Quỹ đệm và số năm duy trì được mức chia lãi hiện tại nếu thặng dư giữ nguyên',
      {'thang_du': 420, 'chia_khach': 330, 'co_dong': 82, 'du_tru': 120, 'thang_du_xau': 330})
def chia_lai(thang_du, chia_khach, co_dong=0, du_tru=0, thang_du_xau=None):
    g = thang_du - chia_khach - co_dong
    o = {'chia_khach_pct': pct(chia_khach, thang_du), 'giu_lai': round(g, 1), 'giu_lai_pct': pct(g, thang_du)}
    if thang_du_xau is not None:
        h = thang_du_xau - chia_khach - co_dong
        o.update(quy_dem_sau_mot_nam_xau=round(du_tru + h, 1), so_nam_duy_tri_neu_xau=round(du_tru / -h, 1) if h < 0 else 'không cạn')
    return o

@lenh('vay', '49', 'Tỷ lệ vay trên giá trị hoàn lại và số tháng tới khi nợ vay cộng lãi chạm giá trị hoàn lại, nếu khách không trả và không đóng thêm phí',
      {'du_no': 80, 'gia_tri_hoan_lai': 100, 'lai_vay_nam_pct': 9, 'tang_gthl_nam_pct': 3})
def vay(du_no, gia_tri_hoan_lai, lai_vay_nam_pct, tang_gthl_nam_pct=0):
    duong(du_no=du_no, gia_tri_hoan_lai=gia_tri_hoan_lai)
    t = du_no / gia_tri_hoan_lai; g = math.log(1 + lai_vay_nam_pct / 100) - math.log(1 + tang_gthl_nam_pct / 100)
    return {'ty_le_pct': round(t * 100, 1), 'thang_toi_luc_cham': 0 if t >= 1 else math.ceil(-math.log(t) / g * 12) if g > 0 else 'không chạm'}

def chay(ten, d):
    if not isinstance(d, dict):
        raise ValueError('đầu vào phải là một đối tượng JSON {...}')
    return LENH[ten][0](**d)

def test():
    V = {k: chay(k, v[3]) for k, v in LENH.items()}
    K = []
    def e(t, a, b, s=.06):
        K.append((t, a, b, a == b if isinstance(b, (str, bool, list)) or b is None or isinstance(a, str) else abs(a - b) <= s))
    v = V['mat_hieu_luc']['nhom']; e('PT01 ngân hàng', v['Ngân hàng, đóng tháng']['ty_le_pct'], 31.); e('PT01 đại lý', v['Đại lý, đóng năm']['ty_le_pct'], 12.)
    v = V['duy_tri']['nhom']; e('PT02 đại lý 37', v['Đại lý']['theo_phi_pct']['37'], 76.); e('PT02 ngân hàng 13', v['Ngân hàng']['theo_phi_pct']['13'], 72.); e('PT02 lệch', v['Ngân hàng']['lech_gia_dinh_diem']['13'], -8.); e('PT02 theo số', v['Ngân hàng']['theo_so_hop_dong_pct']['13'], 70.)
    v = V['song_sot']; e('KM 13', v['moc']['13']['con_lai_pct'], 81.9); e('KM 25', v['moc']['25']['con_lai_pct'], 72.5)
    v = V['co_cau']; e('Cơ cấu đổi', v['thay_doi_diem'], -2.8); e('Do tỷ lệ', v['do_ty_le_nhom_diem'], 0.); e('Do cơ cấu', v['do_co_cau_diem'], -2.8)
    e('CLV', V['clv']['clv'], 4.69, .02)
    v = V['thanh_khoan']; e('PT04 đỉnh', v['cang_thang']['dinh'], 540.); e('PT04 tháng 6', v['cang_thang']['thang_thieu']['T6'], 15.); e('PT04 cơ sở', v['co_so']['thang_thieu'], None); e('PT04 chịu được', v['chiu_duoc_muc_tang_pct'], 25.); e('PT04 tháng 5 đủ', str('T5' in v['cang_thang']['thang_thieu']), 'False')
    v = V['du_phong']; e('PT07 thiếu', v['san_pham']['Liên kết chung']['lai_giam']['du_thieu'], -120); e('PT07 tổng', v['kich_ban']['lai_giam']['tong_du_thieu'], -85)
    v = V['ae']; e('PT13 trẻ', v['18-30']['ae_pct'], 72.); e('PT13 51-60', v['51-60']['ae_pct'], 108.); e('PT13 biên', v['51-60']['bien_pct'], -8.); e('PT13 chưa đủ ca', v['51-60']['ket_luan'], 'chưa đủ số ca để nói khác giả định')
    a, b = poisson_ktc(3); e('Poisson 3 dưới', a, .6187, 1e-3); e('Poisson 3 trên', b, 8.7673, 1e-3); a, b = poisson_ktc(400); c, d = 400 * (1 - 1 / 3600 - Z / 60) ** 3, 401 * (1 - 1 / 3609 + Z / (3 * math.sqrt(401))) ** 3; e('Poisson nối 1', a, c, .1); e('Poisson nối 2', b, d, .1)
    v = V['hoan_von']; e('PT11 cơ sở', v['Cơ sở']['nam_hoan_von'], 5); e('PT11 bất lợi', v['Bất lợi']['nam_hoan_von'], 7)
    v = V['cau_noi_ev']; e('PT14 cuối', v['cuoi_tinh'], 12960); e('PT14 lợi nhuận', v['loi_nhuan_tren_ev_pct'], 10.5); e('PT14 hoạt động', v['hoat_dong_pct'], 14.25); e('PT14 báo lệch', cau_noi_ev(12000, {'a': 1000}, 0, 12960).get('LECH_voi_ghi_nhan'), -40)
    v = V['co_cau_san_pham']['san_pham']; e('PT15 bảo vệ', v['Tử kỳ']['ty_trong_loi_nhuan_pct'] + v['Sức khỏe bổ trợ']['ty_trong_loi_nhuan_pct'], 46.6, .1); e('PT15 liên kết chung', v['Liên kết chung']['ty_trong_loi_nhuan_pct'], 31.3)
    v = V['boi_thuong']; e('PT20 xây dựng', v['Xây dựng']['ty_le_ket_hop_pct'], 112.); e('PT20 văn phòng', v['Văn phòng']['ty_le_ket_hop_pct'], 72.)
    v = V['tang_phi']; e('PT22 phí', v['phi_thay_doi_pct'], -10.6); e('PT22 bình quân', v['phi_binh_quan_thay_doi_pct'], -14.3); e('PT22 cộng đúng', v['do_so_hop_dong'] + v['do_phi_binh_quan'], -159, .02)
    e('APE', V['ape']['ape'], 820)
    v = V['von']; e('PT23 tỷ lệ', v['ty_le_pct'], 180.); e('PT23 thị trường', v['ty_trong_truoc_da_dang_hoa_pct']['Thị trường'], 47.5); e('Vốn tương quan 0', von({'a': 3, 'b': 4}, 10, tuong_quan={})['von_yeu_cau'], 5.)
    v = V['kich_ban']; e('PT25 sau', v['sau_ket_hop_pct'], 118); e('PT24 lãi suất', v['tung_cu_soc_pct']['Lãi suất -1 điểm'], 142); e('PT25 tỷ trọng', v['ty_trong_ton_that_pct']['Lãi suất -1 điểm'] + v['ty_trong_ton_that_pct']['Cổ phiếu -30%'], 72.1, .1)
    v = V['roac']; e('PT26 chung', v['chung_pct'], 9.75, .001); e('PT26 tử kỳ', v['san_pham']['Tử kỳ, sức khỏe']['roac_pct'], 21.)
    v = V['giai_phap_von']; e('PT28 50%', v['Tái bảo hiểm 50%']['chi_phi_tren_von_giai_phong_pct'], 15.6); e('PT28 80%', v['Tái bảo hiểm 80%']['chi_phi_tren_von_giai_phong_pct'], 17.9); e('PT27 nợ thứ cấp', v['Nợ thứ cấp']['chi_phi_moi_diem'], 3.33)
    v = V['ky_han']['khoi']; e('PT29 hưu trí', v['Hưu trí']['chenh_lech_nam'], 6.3); e('PT29 tác động', v['Liên kết chung']['tac_dong_rong'], -241.)
    v = V['kenh']; e('PT31 đại lý', v['Đại lý']['ty_le_chi_phi_pct'], 95.); e('PT31 phí bền', v['Ngân hàng']['chi_phi_moi_dong_phi_ben'], .83)
    v = V['pheu']; e('PT32 trên 1.000', v['tren_1000'], 90.); e('PT32 mất nhiều', v['mat_nhieu_nhat'], 'Tư vấn đầy đủ'); e('PT32 tư vấn', v['buoc'][0]['chuyen_tiep_pct'], 42.)
    v = V['tai_bao_hiem']; e('PT34 ròng', v['binh_quan_nam'], 72.); e('PT34 tỷ lệ', v['binh_quan_tren_phi_nhuong_pct'], 22.5)
    v = V['csm']; e('PT36 CSM', v['Phát hành 2026, có lãi']['csm'], 110); e('PT36 lỗ', v['Phát hành 2026, lỗ']['lo_ghi_nhan_ngay'], 22)
    v = V['dac']['nam']; e('PT37 hết', v[-1]['so_du_theo_loi_nhuan'], 0.); e('PT37 năm 1', v[0]['theo_loi_nhuan'], 50.)
    v = V['thu_nghiem']; e('PT39 tác động', v['tac_dong_diem'], 11.); e('PT39 kết luận', v['ket_luan'], 'có khác biệt')
    e('PT40 hai nguyên nhân', V['pareto'][1]['cong_don_pct'], 67.)
    v = V['chia_lai']; e('PT46 giữ lại', v['giu_lai'], 8); e('PT46 quỹ đệm', v['quy_dem_sau_mot_nam_xau'], 38)
    e('PT49 tỷ lệ', V['vay']['ty_le_pct'], 80.); e('PT49 tháng', V['vay']['thang_toi_luc_cham'], 48)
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
