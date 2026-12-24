#!/usr/bin/env python3
"""Công cụ tính cho skill domain-industry-dulichkhachsan. Chỉ dùng thư viện chuẩn của Python.

    python3 hotel_metrics.py list                      # mọi lệnh kèm ví dụ đầu vào
    python3 hotel_metrics.py selftest                  # tự kiểm bằng số ví dụ trong các file PT
    python3 hotel_metrics.py <lệnh> '<json tham số>'
    python3 hotel_metrics.py <lệnh> @thamso.json       # tham số nằm trong file

Tỷ lệ vào và ra đều là phần trăm (0-100), trừ khi ghi khác. Tiền giữ nguyên đơn vị đầu vào.
"""
import inspect
import json
import sys


class LoiDuLieu(ValueError):
    """Đầu vào không hợp lý, cần xem lại dữ liệu trước khi tính."""


def _duong(**kw):
    for k, v in kw.items():
        if v is None or v <= 0:
            raise LoiDuLieu(f'{k} phải lớn hơn 0, đang là {v}')


def _pt(**kw):
    for k, v in kw.items():
        if v is None or not 0 <= v <= 100:
            raise LoiDuLieu(f'{k} là phần trăm, phải nằm trong 0-100, đang là {v}')


def _r(x, d=2):
    return None if x is None else round(x, d)


# ---------- Doanh thu phòng, kênh, nhịp đặt ----------
def cong_suat_gia(dem, nguong_kin=92, chenh_gia_toi_thieu=10):
    """PT 01, 02. dem: [[nhãn đêm, phòng bán, phòng sẵn có, doanh thu phòng chưa thuế], ...]. Công suất, ADR, RevPAR có trọng số; đêm kín mà giá chưa cao hơn ADR bình quân nhiều; đêm vắng nhất."""
    ds = []
    for t, b, s, dt in dem:
        _duong(**{f'phòng sẵn có đêm {t}': s})
        if b > s:
            raise LoiDuLieu(f'đêm {t}: phòng bán ({b}) nhiều hơn phòng sẵn có ({s}), kiểm tra phòng hỏng, phòng bán hai lần trong ngày')
        ds.append((t, b, s, dt))
    B, S, D = (sum(x[i] for x in ds) for i in (1, 2, 3)); _duong(phong_ban=B)
    adr = D / B; bang = [{'dem': t, 'cong_suat': _r(100 * b / s, 1), 'ADR': _r(dt / b, 1) if b else None, 'RevPAR': _r(dt / s, 1)} for t, b, s, dt in ds]
    kin = [x['dem'] for x in bang if x['cong_suat'] >= nguong_kin and x['ADR'] < adr * (1 + chenh_gia_toi_thieu / 100)]
    # đêm kín có giá cao hơn bình quân nhưng chỉ nhỉnh hơn một đêm vắng hơn cũng đáng xem
    sat = []
    for x in bang:
        khac = [y['ADR'] for y in bang if y is not x and y['ADR'] and y['cong_suat'] < x['cong_suat']]
        if x['cong_suat'] >= nguong_kin and khac and x['ADR'] < max(khac) * 1.05:
            sat.append({'dem': x['dem'], 'cao_hon_dem_vang_hon_pct': _r(100 * (x['ADR'] / max(khac) - 1), 1)})
    return {'cong_suat_pct': _r(100 * B / S, 1), 'ADR': _r(adr, 1), 'RevPAR': _r(D / S, 1), 'kin_ma_gia_chua_cao': kin, 'kin_ma_gia_sat_dem_vang_hon': sat, 'dem_vang_nhat': min(bang, key=lambda x: x['cong_suat'])['dem'], 'bang': bang}


def tach_revpar(cong_suat_0, adr_0, cong_suat_1, adr_1, so_phong=None, so_dem=30):
    """PT 02. Tách thay đổi RevPAR thành phần công suất (tính theo giá kỳ trước) và phần giá (tính theo công suất kỳ này). Có so_phong thì quy ra tiền trong so_dem đêm."""
    _pt(cong_suat_0=cong_suat_0, cong_suat_1=cong_suat_1); _duong(cong_suat_0=cong_suat_0, adr_0=adr_0)
    r0, r1 = cong_suat_0 * adr_0 / 100, cong_suat_1 * adr_1 / 100
    o = {'RevPAR_truoc': _r(r0, 1), 'RevPAR_sau': _r(r1, 1), 'thay_doi': _r(r1 - r0, 1), 'thay_doi_pct': _r(100 * (r1 / r0 - 1), 1), 'do_cong_suat': _r((cong_suat_1 - cong_suat_0) * adr_0 / 100, 1),
         'do_gia': _r((adr_1 - adr_0) * cong_suat_1 / 100, 1), 'cong_suat_doi_pct': _r(100 * (cong_suat_1 / cong_suat_0 - 1), 1), 'gia_doi_pct': _r(100 * (adr_1 / adr_0 - 1), 1)}
    if so_phong:
        o['thay_doi_doanh_thu_phong'] = _r((r1 - r0) * so_phong * so_dem, 0)
    return o


def so_nhom_canh_tranh(cong_suat, adr, cong_suat_nhom, adr_nhom):
    """PT 01, 02. MPI, ARI, RGI so với nhóm cạnh tranh; 100 là ngang phần công bằng. RGI = MPI × ARI / 100."""
    _duong(cong_suat_nhom=cong_suat_nhom, adr_nhom=adr_nhom); m, a = 100 * cong_suat / cong_suat_nhom, 100 * adr / adr_nhom; g = m * a / 100
    doc = 'giá cao hơn nhưng mất khách' if m < 100 <= a else 'lấp phòng nhờ giá thấp hơn' if a < 100 <= m else 'hơn nhóm ở cả hai' if m >= 100 else 'thua nhóm ở cả hai'
    return {'MPI': _r(m, 1), 'ARI': _r(a, 1), 'RGI': _r(g, 1), 'doc': doc}


def kenh(kenh):
    """PT 03. kenh: {tên: [đêm phòng đã ở, doanh thu phòng trước hoa hồng, tổng chi phí kênh]}. ADR ròng, chi phí kênh %, tỷ trọng theo đêm phòng, doanh thu, doanh thu sau chi phí."""
    N, D, R = sum(v[0] for v in kenh.values()), sum(v[1] for v in kenh.values()), sum(v[1] - v[2] for v in kenh.values()); _duong(dem=N, doanh_thu=D, sau_chi_phi=R)
    bang = [{'kenh': k, 'ADR': _r(d / n, 1), 'chi_phi_kenh_pct': _r(100 * c / d, 1), 'ADR_rong': _r((d - c) / n, 1), 'ty_trong_dem': _r(100 * n / N, 1), 'ty_trong_doanh_thu': _r(100 * d / D, 1), 'ty_trong_sau_chi_phi': _r(100 * (d - c) / R, 1)} for k, (n, d, c) in kenh.items()]
    bang.sort(key=lambda x: -x['ADR_rong'])
    return {'ADR_rong_chung': _r(R / N, 1), 'chi_phi_kenh_chung_pct': _r(100 * (D - R) / D, 1), 'cao_nhat': bang[0]['kenh'], 'thap_nhat': bang[-1]['kenh'], 'bang': bang}


def revpar_rong(revpar, ty_trong_kenh_phi, hoa_hong, revpar_1=None, ty_trong_kenh_phi_1=None, hoa_hong_1=None, so_phong=None, so_dem=30):
    """PT 03, cây nhóm A. RevPAR sau chi phí kênh = RevPAR × (1 − tỷ trọng doanh thu kênh thu phí × hoa hồng). Đưa đủ bộ _1 để so hai kỳ và tách phần do tỷ trọng, phần do mức hoa hồng."""
    _pt(ty_trong_kenh_phi=ty_trong_kenh_phi, hoa_hong=hoa_hong); c0 = revpar * ty_trong_kenh_phi * hoa_hong / 1e4
    o = {'chi_phi_kenh_moi_phong': _r(c0, 1), 'RevPAR_rong': _r(revpar - c0, 1)}
    if ty_trong_kenh_phi_1 is not None or hoa_hong_1 is not None or revpar_1 is not None:
        r1 = revpar if revpar_1 is None else revpar_1; t1 = ty_trong_kenh_phi if ty_trong_kenh_phi_1 is None else ty_trong_kenh_phi_1; h1 = hoa_hong if hoa_hong_1 is None else hoa_hong_1
        c1 = r1 * t1 * h1 / 1e4; tt = -r1 * (t1 - ty_trong_kenh_phi) * hoa_hong / 1e4; hh = -r1 * t1 * (h1 - hoa_hong) / 1e4
        o['ky_sau'] = {'chi_phi_kenh_moi_phong': _r(c1, 1), 'RevPAR_rong': _r(r1 - c1, 1), 'thay_doi': _r((r1 - c1) - (revpar - c0), 1), 'do_ty_trong_kenh': _r(tt, 1), 'do_muc_hoa_hong': _r(hh, 1), 'do_RevPAR': _r((r1 - revpar) * (1 - ty_trong_kenh_phi * hoa_hong / 1e4), 1)}
        if so_phong: o['ky_sau']['thay_doi_tien'] = _r(((r1 - c1) - (revpar - c0)) * so_phong * so_dem, 0)
    return o


def doan(phong, dem, gia_tri_doan, phong_le_bi_tu_choi, gia_tri_le, chi_phi_bien_doi):
    """PT 04. Có nên nhận đoàn. phong, phong_le_bi_tu_choi tính mỗi đêm; gia_tri_* là ADR cộng chi tiêu khác trên đêm phòng; chi_phi_bien_doi trên mỗi đêm phòng tăng thêm. Trả giá trị ròng và số phòng lẻ bị từ chối làm hòa vốn."""
    _duong(phong=phong, dem=dem)
    if phong_le_bi_tu_choi > phong:
        raise LoiDuLieu('số phòng khách lẻ bị từ chối không thể lớn hơn số phòng của đoàn')
    f = lambda x: phong * dem * gia_tri_doan - x * dem * gia_tri_le - (phong - x) * dem * chi_phi_bien_doi
    v = f(phong_le_bi_tu_choi); d = dem * (gia_tri_le - chi_phi_bien_doi); hv = f(0) / d if d > 0 else None
    return {'doanh_thu_doan': _r(phong * dem * gia_tri_doan), 'doanh_thu_bi_thay_the': _r(phong_le_bi_tu_choi * dem * gia_tri_le), 'chi_phi_tang_them': _r((phong - phong_le_bi_tu_choi) * dem * chi_phi_bien_doi),
            'gia_tri_rong': _r(v), 'phong_le_tu_choi_hoa_von_moi_dem': _r(hv, 1), 'gia_tri_doan_toi_thieu': _r((phong * dem * gia_tri_doan - v) / (phong * dem), 1), 'ket_luan': 'nên nhận' if v > 0 else 'không nên nhận với giá này'}


def so_dem_o(nhom):
    """PT 05. nhom: {tên nhóm số đêm: [số đêm, giá mỗi đêm sau chi phí kênh, chi phí cố định mỗi lượt, chi phí mỗi đêm]}. Giá mỗi đêm sau chi phí và nhóm tốt nhất."""
    o = {}
    for k, (n, g, cl, cd) in nhom.items():
        _duong(so_dem=n); o[k] = _r(g - cl / n - cd, 1)
    return {'sau_chi_phi_moi_dem': o, 'tot_nhat': max(o, key=o.get)}


def nhip_dat(nam_nay, nam_truoc, huy_du_kien_pct=0, huy_nam_truoc_pct=0):
    """PT 06. {số ngày trước ngày đến: số phòng đã đặt} của kỳ này và kỳ so sánh, cùng thứ, cùng kỳ lễ. Chênh lệch từng mốc và mốc đầu tiên bắt đầu tụt lại. Có thể trừ phần dự kiến hủy."""
    m = sorted((int(k) for k in nam_nay if k in nam_truoc), reverse=True)
    if not m: raise LoiDuLieu('hai kỳ không có mốc ngày chung')
    b, gay = [], None
    for k in m:
        a, c = nam_nay[str(k)] * (1 - huy_du_kien_pct / 100), nam_truoc[str(k)] * (1 - huy_nam_truoc_pct / 100)
        b.append([k, _r(a, 1), _r(c, 1), _r(a - c, 1), _r(100 * (a / c - 1), 1) if c else None])
        gay = k if a < c and gay is None else (None if a >= c else gay)
    return {'cot': ['ngày trước', 'kỳ này', 'kỳ so sánh', 'chênh', 'chênh %'], 'dong': b, 'bat_dau_tut_tu_moc': gay, 'chenh_moc_gan_nhat': b[-1][3]}


def pheu(buoc):
    """PT 07. buoc: [[tên bước, số lượt], ...] từ truy cập tới đặt thành công. Tỷ lệ đi tiếp từng bước, chuyển đổi chung, bước rơi nhiều nhất."""
    o = []
    for (a, x), (b, y) in zip(buoc, buoc[1:]):
        _duong(**{a: x})
        if y > x: raise LoiDuLieu(f'bước "{b}" ({y}) lớn hơn bước "{a}" ({x}): đếm lượt và đếm người đang lẫn nhau')
        o.append({'tu': a, 'den': b, 'di_tiep_pct': _r(100 * y / x, 1), 'roi': x - y})
    return {'chuyen_doi_pct': _r(100 * buoc[-1][1] / buoc[0][1]), 'bo_do_buoc_cuoi_pct': _r(100 - 100 * buoc[-1][1] / buoc[-2][1], 1), 'di_tiep_thap_nhat': min(o, key=lambda x: x['di_tiep_pct'])['den'], 'buoc': o}


# ---------- Gói, dịch vụ bổ sung ----------
def dich_vu_bo_sung(luot_luu_tru, ty_le_mua, gia_tri_don, hoa_hong, ty_le_muc_tieu=None):
    """PT 08, 18. Khoản thu = lượt lưu trú × tỷ lệ mua × giá trị mỗi đơn × phần khách sạn được hưởng %. Có mục tiêu thì tính phần tăng thêm."""
    _pt(ty_le_mua=ty_le_mua, hoa_hong=hoa_hong); f = lambda t: luot_luu_tru * t / 100 * gia_tri_don * hoa_hong / 100
    o = {'khoan_thu': _r(f(ty_le_mua))}
    if ty_le_muc_tieu is not None: o['khoan_thu_muc_tieu'] = _r(f(ty_le_muc_tieu)); o['tang_them'] = _r(f(ty_le_muc_tieu) - f(ty_le_mua))
    return o


def tra_muon(luot, ty_le_yeu_cau, ty_le_thu_phi, muc_phi, ty_le_chap_nhan, ty_le_quyen_loi=0):
    """PT 18. Doanh thu bỏ lỡ do cho miễn phí nhận sớm, trả muộn. ty_le_quyen_loi: phần % lượt lưu trú được miễn phí theo quyền lợi thành viên, không tính là bỏ lỡ."""
    mp = luot * (ty_le_yeu_cau - ty_le_thu_phi - ty_le_quyen_loi) / 100
    if mp < 0: raise LoiDuLieu('tỷ lệ thu phí cộng quyền lợi lớn hơn tỷ lệ yêu cầu')
    return {'luot_yeu_cau': _r(luot * ty_le_yeu_cau / 100, 0), 'luot_mien_phi_co_the_thu': _r(mp, 0), 'doanh_thu_bo_lo': _r(mp * ty_le_chap_nhan / 100 * muc_phi)}


def chuong_trinh(so_gia_dinh, dem_tang_them, gia_tri_dem, bien_phong, chi_tieu_tang_them, bien_dich_vu, chi_phi):
    """PT 10. Lợi ích tăng thêm của chương trình trẻ em, tiện ích. dem_tang_them mỗi gia đình phải lấy từ thử nghiệm có nhóm đối chứng (doi_chung), không lấy chênh lệch thô. chi_tieu_tang_them là tổng tiền."""
    a = so_gia_dinh * dem_tang_them * gia_tri_dem * bien_phong / 100; b = chi_tieu_tang_them * bien_dich_vu / 100; _duong(chi_phi=chi_phi)
    return {'loi_ich_phong': _r(a, 1), 'loi_ich_dich_vu': _r(b, 1), 'tong_loi_ich': _r(a + b, 1), 'loi_ich_rong': _r(a + b - chi_phi, 1), 'hoan_von_pct': _r(100 * (a + b - chi_phi) / chi_phi, 1)}


def dai_ngay(gop_dai_ngay, gop_ngan_ngay, xac_suat_ban=None):
    """PT 11. Ngưỡng nhận khách dài ngày = góp mỗi đêm khách dài / góp mỗi đêm khách ngắn. xac_suat_ban: {kỳ: xác suất % bán được ngắn ngày}; nhận khi thấp hơn ngưỡng."""
    _duong(gop_ngan_ngay=gop_ngan_ngay); n = 100 * gop_dai_ngay / gop_ngan_ngay; o = {'nguong_pct': _r(n, 1)}
    if xac_suat_ban: o['theo_ky'] = {k: 'nhận' if v < n else 'không nhận' for k, v in xac_suat_ban.items()}
    return o


def goi(gia_goi, thanh_phan, so_dem, adr=None, soc=None):
    """PT 12. thanh_phan {vé bay, bữa ăn, hoa hồng...: tiền}. Phần còn lại cho phòng mỗi đêm, so với ADR {đêm: giá chưa thuế, cùng đơn vị}; soc {thành phần: % tăng}."""
    _duong(so_dem=so_dem); con = gia_goi - sum(thanh_phan.values()); m = con / so_dem
    o = {'con_lai_cho_phong': _r(con, 3), 'moi_dem': _r(m, 3), 'thanh_phan_lon_nhat': max(thanh_phan, key=thanh_phan.get)}
    if adr: o['chenh_so_ADR_pct'] = {k: _r(100 * (m / v - 1), 1) for k, v in adr.items()}
    if soc:
        mat = sum(thanh_phan[k] * p / 100 for k, p in soc.items()); o['sau_soc'] = {'giam': _r(mat, 3), 'giam_pct': _r(100 * mat / con, 1) if con else None}
    return o


def su_kien_gia(dem):
    """PT 13. dem: [[đêm, phòng bán, ADR khách sạn, ADR nhóm cạnh tranh, RevPAR đêm đó, RevPAR nền], ...]. Mức trần doanh thu bỏ lỡ và mức tăng so với nền. Hai cột cuối có thể để null."""
    b, t = [], 0
    for ten, n, a, c, r, r0 in dem:
        x = max(0, c - a) * n; t += x; b.append({'dem': ten, 'bo_lo_toi_da': _r(x), 'tang_so_nen_pct': _r(100 * (r / r0 - 1), 1) if r and r0 else None})
    return {'tong_bo_lo_toi_da': _r(t), 'bang': b, 'ghi_chu': 'đây là mức trần: tăng giá tới bằng nhóm cạnh tranh có thể mất một phần khách'}


# ---------- Trải nghiệm khách ----------
def nps(diem):
    """PT 14. diem: danh sách điểm 0-10 hoặc {điểm: số khách}. NPS = % chấm 9-10 trừ % chấm 0-6."""
    d = {int(k): v for k, v in diem.items()} if isinstance(diem, dict) else {k: diem.count(k) for k in set(diem)}
    if any(not 0 <= k <= 10 for k in d): raise LoiDuLieu('điểm phải nằm trong thang 0-10')
    n = sum(d.values()); _duong(so_khach=n); p = sum(v for k, v in d.items() if k >= 9); x = sum(v for k, v in d.items() if k <= 6)
    o = {'NPS': _r(100 * (p - x) / n, 1), 'gioi_thieu_pct': _r(100 * p / n, 1), 'khong_hai_long_pct': _r(100 * x / n, 1), 'so_khach': n}
    if n < 100: o['canh_bao'] = 'dưới 100 phản hồi, NPS dao động mạnh, dùng bình quân trượt ba tháng'
    return o


def pareto(muc):
    """PT 14, 21. {chủ đề hoặc nhóm hàng: giá trị} xếp giảm dần kèm phần trăm lũy kế."""
    t = sum(muc.values()); _duong(tong=t); c, o = 0, []
    for k, v in sorted(muc.items(), key=lambda x: -x[1]):
        c += v; o.append([k, v, _r(100 * v / t, 1), _r(100 * c / t, 1)])
    return {'cot': ['mục', 'giá trị', '%', '% lũy kế'], 'dong': o}


def phan_khuc(muc):
    """PT 15. {phân khúc: [đêm phòng, doanh thu phòng, chi tiêu khác]}. Tỷ trọng theo ba thước đo và tổng chi tiêu mỗi đêm phòng."""
    T = [sum(v[i] for v in muc.values()) for i in range(3)]; _duong(dem=T[0], doanh_thu=T[1])
    b = [{'phan_khuc': k, 'ty_trong_dem': _r(100 * v[0] / T[0], 1), 'ty_trong_phong': _r(100 * v[1] / T[1], 1), 'ty_trong_khac': _r(100 * v[2] / T[2], 1) if T[2] else None, 'tong_moi_dem': _r((v[1] + v[2]) / v[0], 1)} for k, v in muc.items()]
    return {'bang': sorted(b, key=lambda x: -x['tong_moi_dem'])}


# ---------- Vận hành, ẩm thực ----------
def buong_phong(viec, phut_moi_ca, viec_sau=None):
    """PT 17. viec {loại dọn: [số phòng mỗi ngày, phút mỗi phòng]}. Tổng phút, số ca cần, phút bình quân; viec_sau để so trước và sau."""
    _duong(phut_moi_ca=phut_moi_ca); f = lambda v: sum(a * b for a, b in v.values()); t = f(viec); n = sum(a for a, _ in viec.values()); _duong(so_phong=n)
    o = {'tong_phut': _r(t, 0), 'so_ca': _r(t / phut_moi_ca, 1), 'phut_binh_quan': _r(t / n, 1), 'phong_moi_ca': _r(phut_moi_ca / (t / n), 1)}
    if viec_sau: o['sau'] = {'tong_phut': _r(f(viec_sau), 0), 'so_ca': _r(f(viec_sau) / phut_moi_ca, 1), 'giam_ca': _r((t - f(viec_sau)) / phut_moi_ca, 1)}
    return o


def thuc_don(mon):
    """PT 19. mon {tên món: [số phần bán, giá bán chưa thuế, nguyên liệu mỗi phần]}, cùng nhóm món. Ngưỡng phổ biến = 70% × tổng phần / số món; ngưỡng góp = bình quân có trọng số. Xếp bốn nhóm."""
    N = sum(v[0] for v in mon.values()); _duong(tong_phan=N); ng = .7 * N / len(mon); tb = sum(v[0] * (v[1] - v[2]) for v in mon.values()) / N
    TEN = {(1, 1): 'bán chạy, góp cao: giữ', (1, 0): 'bán chạy, góp thấp: thử tăng giá hoặc giảm định lượng', (0, 1): 'ít người gọi, góp cao: đổi vị trí, giới thiệu', (0, 0): 'ít người gọi, góp thấp: xem xét bỏ'}
    return {'nguong_so_phan': _r(ng, 0), 'gop_binh_quan': _r(tb, 1), 'mon': {k: [v[0], _r(v[1] - v[2], 1), TEN[(int(v[0] >= ng), int(v[1] - v[2] >= tb))]] for k, v in mon.items()}}


def chi_phi_thuc_pham(ton_dau, nhap, ton_cuoi, doanh_thu_mon, suat_nhan_vien=0, theo_dinh_luong=None):
    """PT 19. Chi phí thực phẩm % và chênh lệch so với định lượng của món đã bán (hao hụt, bày thừa, thất thoát)."""
    _duong(doanh_thu_mon=doanh_thu_mon); c = ton_dau + nhap - ton_cuoi - suat_nhan_vien
    if c < 0: raise LoiDuLieu('chi phí âm: kiểm tra tồn cuối kỳ hoặc phiếu nhập')
    o = {'chi_phi': _r(c), 'ty_le_pct': _r(100 * c / doanh_thu_mon, 1)}
    if theo_dinh_luong is not None: o['vuot_dinh_luong'] = _r(c - theo_dinh_luong); o['vuot_diem'] = _r(100 * (c - theo_dinh_luong) / doanh_thu_mon, 1)
    return o


def diem_ban(diem):
    """PT 20. diem {tên: [số ghế, giờ mở cửa trong kỳ, số lượt phục vụ có thể trong kỳ, số khách, doanh thu, nguyên liệu, nhân công, chi phí trực tiếp khác]}. RevPASH, lấp đầy ghế, chi tiêu mỗi khách, biên bộ phận."""
    o = {}
    for k, (g, h, l, n, d, a, b, c) in diem.items():
        _duong(ghe=g, gio=h, luot=l, khach=n, doanh_thu=d)
        o[k] = {'RevPASH': _r(d / (g * h), 3), 'lap_day_ghe_pct': _r(100 * n / (g * l), 1), 'chi_tieu_moi_khach': _r(d / n, 1), 'nguyen_lieu_pct': _r(100 * a / d, 1), 'nhan_cong_pct': _r(100 * b / d, 1), 'bien_bo_phan_pct': _r(100 * (d - a - b - c) / d, 1)}
    return o


def an_tai_phong(chi_phi_gio_cong, gop_moi_don, khung):
    """PT 22. khung {khung giờ: [đơn mỗi giờ công, số giờ công]}. Số đơn hòa vốn mỗi giờ công và lãi lỗ mỗi đêm từng khung."""
    _duong(gop_moi_don=gop_moi_don)
    return {'don_hoa_von_moi_gio_cong': _r(chi_phi_gio_cong / gop_moi_don), 'lai_lo_theo_khung': {k: _r((d * gop_moi_don - chi_phi_gio_cong) * h) for k, (d, h) in khung.items()}}


def hoan_von(von, lai_nam, nam_muc_tieu=None, gop_moi_dem_phong=None):
    """PT 23. Thời gian hoàn vốn trực tiếp; lợi nhuận lan tỏa cần chứng minh để hoàn vốn trong nam_muc_tieu, và số đêm phòng tương ứng."""
    o = {'hoan_von_nam': _r(von / lai_nam, 1) if lai_nam > 0 else None}
    if nam_muc_tieu:
        can = max(0, von / nam_muc_tieu - lai_nam); o['can_them_moi_nam'] = _r(can)
        if gop_moi_dem_phong: o['dem_phong_tang_them_can_co'] = _r(can / gop_moi_dem_phong, 0)
    return o


# ---------- Tiếp thị, chủ sở hữu ----------
def quang_ba(doi_tac, bien_gop):
    """PT 24. doi_tac {tên: [doanh thu phòng có mã, chi phí gồm cả hiện vật]}; bien_gop % của doanh thu phòng. Doanh thu trên mỗi đồng chi, điểm hòa vốn. Số có mã vừa thiếu khách không dùng mã, vừa thừa khách vốn sẽ tự đặt."""
    _duong(bien_gop=bien_gop); hv = 100 / bien_gop; b = {k: [_r(d / c, 1), 'trên hòa vốn' if d / c >= hv else 'dưới hòa vốn'] for k, (d, c) in doi_tac.items()}
    return {'hoa_von': _r(hv, 1), 'theo_doi_tac': dict(sorted(b.items(), key=lambda x: -x[1][0]))}


def mo_hinh_so_huu(nhuong_quyen, quan_ly):
    """PT 26. nhuong_quyen: {doanh_thu, bien_gop, phi: tổng phí}. quan_ly: {doanh_thu, bien_gop, phi_co_ban_pct, phi_khuyen_khich_pct, phi_he_thong_pct}; phí cơ bản và hệ thống tính trên tổng doanh thu, khuyến khích tính trên GOP. Trả mức tăng doanh thu hòa vốn khi biên GOP của bên quản lý chỉ bằng nhượng quyền."""
    a = nhuong_quyen['doanh_thu'] * nhuong_quyen['bien_gop'] / 100 - nhuong_quyen['phi']; q = quan_ly
    f = lambda dt, m: dt * m / 100 * (1 - q['phi_khuyen_khich_pct'] / 100) - dt * (q['phi_co_ban_pct'] + q['phi_he_thong_pct']) / 100
    b = f(q['doanh_thu'], q['bien_gop']); d = f(1, nhuong_quyen['bien_gop']); hv = a / d if d > 0 else None
    return {'chu_so_huu_nhuong_quyen': _r(a, 1), 'chu_so_huu_quan_ly': _r(b, 1), 'chenh': _r(b - a, 1), 'tang_doanh_thu_hoa_von_pct_neu_bien_khong_doi': _r(100 * (hv / nhuong_quyen['doanh_thu'] - 1), 1) if hv else None}


def so_chuan(bo_phan):
    """PT 27. bo_phan {tên: [tỷ lệ chi phí thực tế %, tỷ lệ chuẩn %, doanh thu làm mẫu số]}. Quy chênh lệch điểm phần trăm ra tiền vì mỗi bộ phận có mẫu số khác nhau."""
    b = {k: [_r(a - c, 1), _r((a - c) / 100 * d)] for k, (a, c, d) in bo_phan.items()}; s = sorted(b.items(), key=lambda x: -x[1][1])
    return {'cot': ['vượt chuẩn (điểm)', 'thành tiền'], 'xep_theo_tien': dict(s), 'uu_tien': s[0][0] if s[0][1][1] > 0 else None}


def goppar(phong, trevpar_0, bien_0, trevpar_1, bien_1, sau_gop_0=0, sau_gop_1=0):
    """PT 27, cây nhóm F. TRevPAR và các khoản sau GOP tính trên mỗi phòng trong kỳ. Tách thay đổi GOPPAR thành phần doanh thu và phần biên."""
    g0, g1 = trevpar_0 * bien_0 / 100, trevpar_1 * bien_1 / 100
    return {'GOPPAR_truoc': _r(g0, 1), 'GOPPAR_sau': _r(g1, 1), 'do_doanh_thu': _r((trevpar_1 - trevpar_0) * bien_0 / 100, 1), 'do_bien_GOP': _r(trevpar_1 * (bien_1 - bien_0) / 100, 1), 'chu_so_huu_moi_phong': [_r(g0 - sau_gop_0, 1), _r(g1 - sau_gop_1, 1)], 'chu_so_huu_toan_khach_san_doi': _r((g1 - sau_gop_1 - g0 + sau_gop_0) * phong, 1)}


def ky_nghi(thanh_vien, muc_phi, chi_phi_co_dinh, ty_le_dong):
    """PT 28. ty_le_dong {năm: % thành viên đóng phí}. Tỷ lệ hòa vốn, năm đầu tiên dưới hòa vốn, phần thiếu mỗi năm."""
    toi_da = thanh_vien * muc_phi; _duong(toi_da=toi_da); hv = 100 * chi_phi_co_dinh / toi_da; t = {k: _r(toi_da * v / 100 - chi_phi_co_dinh) for k, v in ty_le_dong.items()}
    return {'hoa_von_pct': _r(hv, 1), 'du_thieu_theo_nam': t, 'nam_dau_duoi_hoa_von': next((k for k in ty_le_dong if ty_le_dong[k] < hv), None)}


# ---------- Sự kiện, spa, đưa đón ----------
def su_kien(doanh_thu, chi_phi, giam_gia_pct=0):
    """PT 30. chi_phi {khoản: tiền}, gồm cả phòng miễn phí và nhân viên thời vụ. Lợi nhuận góp, biên, tác động của giảm giá."""
    _duong(doanh_thu=doanh_thu); g = doanh_thu - sum(chi_phi.values()); o = {'loi_nhuan_gop': _r(g), 'bien_pct': _r(100 * g / doanh_thu, 1), 'khoan_lon_nhat': max(chi_phi, key=chi_phi.get)}
    if giam_gia_pct: x = doanh_thu * giam_gia_pct / 100; o['sau_giam_gia'] = {'loi_nhuan_gop': _r(g - x), 'giam_loi_nhuan_pct': _r(100 * x / g, 1) if g > 0 else None}
    return o


def khai_thac(gio_ban, gio_co_the_ban, doanh_thu=None, so_don_vi=1):
    """PT 29, 31. Tỷ lệ khai thác phòng họp, phòng trị liệu = giờ đã bán (gồm dựng, dọn, chuẩn bị) / giờ có thể bán. Có doanh_thu thì tính doanh thu trên giờ sẵn có."""
    m = gio_co_the_ban * so_don_vi; _duong(gio_co_the_ban=m)
    if gio_ban > m: raise LoiDuLieu('giờ đã bán lớn hơn giờ có thể bán, kiểm tra khung giờ mở bán hoặc lịch trùng')
    o = {'khai_thac_pct': _r(100 * gio_ban / m, 1)}
    if doanh_thu is not None: o['doanh_thu_tren_gio_san_co'] = _r(doanh_thu / m, 1)
    return o


def spa_mo_hinh(doanh_thu, bien_doi_pct, co_dinh, ty_le_chia_pct, thue_co_dinh=0, von_them=None):
    """PT 32. Tự vận hành so với cho thuê chia doanh thu; doanh thu cân bằng; số năm để phần lãi hơn bù vốn bỏ thêm."""
    a = doanh_thu * (1 - bien_doi_pct / 100) - co_dinh; b = thue_co_dinh + doanh_thu * ty_le_chia_pct / 100; m = 1 - (bien_doi_pct + ty_le_chia_pct) / 100
    hv = (co_dinh + thue_co_dinh) / m if m > 0 else None; o = {'tu_van_hanh': _r(a), 'cho_thue': _r(b), 'doanh_thu_can_bang': _r(hv), 'giam_bao_nhieu_pct_thi_mat_loi_the': _r(100 * (1 - hv / doanh_thu), 1) if hv and hv < doanh_thu else None}
    if von_them and a > b: o['nam_bu_von_them'] = _r(von_them / (a - b), 1)
    return o


def tuyen_xe(tuyen, muc_tieu_lap_day=None, muc_tieu_chi_phi=None, muc_tieu_dung_gio=None):
    """PT 33. tuyen {tên: [số chuyến gồm cả chiều rỗng, ghế mỗi chuyến, số khách, tổng chi phí, % đúng giờ]}. Lấp đầy, chi phí mỗi khách, số mục tiêu đạt."""
    o = {}
    for k, (c, g, n, cp, dg) in tuyen.items():
        _duong(chuyen=c, ghe=g, khach=n); l, m = 100 * n / (c * g), cp / n
        o[k] = {'lap_day_pct': _r(l, 1), 'chi_phi_moi_khach': _r(m, 1), 'dung_gio_pct': dg}
        d = [x for x in ((l >= muc_tieu_lap_day) if muc_tieu_lap_day else None, (m <= muc_tieu_chi_phi) if muc_tieu_chi_phi else None, (dg >= muc_tieu_dung_gio) if muc_tieu_dung_gio else None) if x is not None]
        if d: o[k]['dat_muc_tieu'] = f'{sum(d)}/{len(d)}'
    return o


# ---------- Hàng không, lữ hành, khu vui chơi ----------
def _corr(x, y):
    n = len(x); a, b = sum(x) / n, sum(y) / n; sx, sy = sum((i - a) ** 2 for i in x) ** .5, sum((i - b) ** 2 for i in y) ** .5
    if not sx or not sy: raise LoiDuLieu('một chuỗi không thay đổi, không tính được tương quan')
    return sum((i - a) * (j - b) for i, j in zip(x, y)) / (sx * sy)


def ghe_bay(ghe, cong_suat, tre_toi_da=0, ghe_nam_truoc=None, cong_suat_nam_truoc=None):
    """PT 34. Tương quan số ghế bay với công suất phòng theo tháng, thử độ trễ 0..tre_toi_da kỳ. Đưa số năm trước để tính lại trên thay đổi so với cùng kỳ, loại bớt mùa vụ. Tương quan không phải nguyên nhân."""
    if len(ghe) != len(cong_suat) or len(ghe) < 6: raise LoiDuLieu('hai chuỗi phải cùng độ dài, tối thiểu 6 kỳ')
    n = len(ghe); t = {k: _r(_corr(ghe[:n - k], cong_suat[k:]), 3) for k in range(0, tre_toi_da + 1) if n - k >= 6}; o = {'tuong_quan_theo_do_tre': t, 'do_tre_tot_nhat': max(t, key=lambda k: abs(t[k]))}
    if ghe_nam_truoc and cong_suat_nam_truoc:
        o['tuong_quan_sau_khi_so_cung_ky'] = _r(_corr([a / b - 1 for a, b in zip(ghe, ghe_nam_truoc)], [a / b - 1 for a, b in zip(cong_suat, cong_suat_nam_truoc)]), 3)
    else: o['canh_bao'] = 'chưa loại mùa vụ, tương quan có thể chỉ do hai chuỗi cùng tăng mùa hè'
    return o


def khach_bay(ghe, he_so_ghe, ty_le_luu_tru, so_dem, khach_moi_phong):
    """PT 34. Nhu cầu đêm phòng từ đường bay = ghế × hệ số sử dụng ghế × tỷ lệ ở lại lưu trú × số đêm / số khách mỗi phòng."""
    _pt(he_so_ghe=he_so_ghe, ty_le_luu_tru=ty_le_luu_tru); _duong(khach_moi_phong=khach_moi_phong); k = ghe * he_so_ghe / 100
    return {'khach_bay_toi': _r(k, 0), 'dem_phong': _r(k * ty_le_luu_tru / 100 * so_dem / khach_moi_phong, 0)}


def tour(cho, khach, gia, chi_phi_khach, co_dinh, giam_cho_cuoi=0):
    """PT 35. Lấp đầy, lợi nhuận gộp, số khách hòa vốn; giam_cho_cuoi là mức giảm giá cho các chỗ còn trống. Tiền cọc không hoàn lại phải nằm trong co_dinh."""
    import math
    if khach > cho: raise LoiDuLieu('số khách lớn hơn số chỗ mở bán')
    g = gia - chi_phi_khach; ln = khach * g - co_dinh; con = cho - khach
    return {'lap_day_pct': _r(100 * khach / cho, 1), 'doanh_thu': _r(khach * gia), 'loi_nhuan_gop': _r(ln), 'bien_pct': _r(100 * ln / (khach * gia), 1) if khach else None,
            'khach_hoa_von': math.ceil(co_dinh / g - 1e-9) if g > 0 else None, 'neu_ban_het_cho': _r(ln + con * (g - giam_cho_cuoi))}


def khu_vui_choi(nhom, dong_nhat=None, suc_chua=None):
    """PT 36. nhom {tên: [số lượt khách, tiền vé, chi tiêu bên trong]} (tổng tiền). Doanh thu và chi bên trong mỗi khách; mức dùng sức chứa lúc đông nhất."""
    o = {k: {'moi_khach': _r((v + c) / n, 1), 've': _r(v / n, 1), 'ben_trong': _r(c / n, 1)} for k, (n, v, c) in nhom.items()}; r = {'nhom': o}
    if dong_nhat and suc_chua: r['su_dung_suc_chua_pct'] = _r(100 * dong_nhat / suc_chua, 1)
    return r


# ---------- Dùng chung ----------
def gia_luong_co_cau(muc):
    """PT 02, 03, 15, 35. muc {kênh, phân khúc hoặc tour: [đêm phòng kỳ trước, giá hoặc lợi nhuận đơn vị kỳ trước, đêm phòng kỳ này, giá kỳ này]}. Tách thay đổi tổng thành giá, sản lượng, cơ cấu."""
    q0, q1 = sum(v[0] for v in muc.values()), sum(v[2] for v in muc.values()); _duong(tong_luong_ky_truoc=q0)
    t0, t1 = sum(v[0] * v[1] for v in muc.values()), sum(v[2] * v[3] for v in muc.values()); gia = sum((v[3] - v[1]) * v[2] for v in muc.values() if v[0]); lg = (q1 - q0) * t0 / q0
    return {'ky_truoc': _r(t0), 'ky_nay': _r(t1), 'thay_doi': _r(t1 - t0), 'do_gia': _r(gia), 'do_san_luong': _r(lg), 'do_co_cau': _r(t1 - t0 - gia - lg)}


def doi_chung(ap_dung_truoc, ap_dung_sau, doi_chung_truoc, doi_chung_sau):
    """PT 07, 10, 16, 17, 24. Tác động ròng = thay đổi của nhóm áp dụng trừ thay đổi của nhóm đối chứng cùng kỳ (tầng phòng, ca, thị trường không áp dụng)."""
    a, b = ap_dung_sau - ap_dung_truoc, doi_chung_sau - doi_chung_truoc
    return {'nhom_ap_dung': _r(a, 3), 'nhom_doi_chung': _r(b, 3), 'tac_dong_rong': _r(a - b, 3)}


def dau_tu(von, dong_tien_nam, lai_suat):
    """PT 16, 23, 32. NPV, IRR, thời gian hoàn vốn từ dòng tiền TĂNG THÊM từng năm; lai_suat %."""
    npv = lambda r: -von + sum(c / (1 + r) ** (i + 1) for i, c in enumerate(dong_tien_nam)); irr = None; a, b = -.95, 10.0
    if npv(a) * npv(b) < 0:
        for _ in range(200):
            m = (a + b) / 2
            if npv(a) * npv(m) <= 0: b = m
            else: a = m
        irr = 100 * (a + b) / 2
    l, hv = -von, None
    for i, c in enumerate(dong_tien_nam):
        if l < 0 <= l + c and hv is None: hv = i + (-l / c)
        l += c
    return {'NPV': _r(npv(lai_suat / 100)), 'IRR_pct': _r(irr, 1), 'hoan_von_nam': _r(hv, 1)}


_CS, _GIA, _T = [58, 56, 60, 66, 84, 95, 70], [1720, 1700, 1740, 1800, 2100, 2150, 1950], ['Hai', 'Ba', 'Tư', 'Năm', 'Sáu', 'Bảy', 'Chủ nhật']
VD = {
 'cong_suat_gia': dict(dem=[[t, c, 100, c * g] for t, c, g in zip(_T, _CS, _GIA)]),
 'tach_revpar': dict(cong_suat_0=70, adr_0=2000, cong_suat_1=74, adr_1=1950, so_phong=200, so_dem=30),
 'so_nhom_canh_tranh': dict(cong_suat=69.9, adr=1913, cong_suat_nhom=72, adr_nhom=1850),
 'kenh': dict(kenh={'OTA': [4800, 9120000, 1641600], 'Trực tiếp': [1400, 2800000, 168000]}),
 'revpar_rong': dict(revpar=1340, ty_trong_kenh_phi=45, hoa_hong=18, ty_trong_kenh_phi_1=58, hoa_hong_1=20, so_phong=300),
 'doan': dict(phong=60, dem=2, gia_tri_doan=1.8, phong_le_bi_tu_choi=35, gia_tri_le=2.6, chi_phi_bien_doi=0.4),
 'so_dem_o': dict(nhom={'1 đêm': [1, 2100, 250, 230], '2 đêm': [2, 2050, 250, 215], '4 đêm': [4, 1890, 250, 210]}),
 'nhip_dat': dict(nam_nay={'60': 70, '45': 98, '30': 140, '14': 198}, nam_truoc={'60': 66, '45': 102, '30': 156, '14': 226}),
 'pheu': dict(buoc=[['Truy cập', 50000], ['Tìm phòng', 14000], ['Chọn phòng', 4200], ['Điền thông tin', 2100], ['Đặt', 900]]),
 'dich_vu_bo_sung': dict(luot_luu_tru=2800, ty_le_mua=12, gia_tri_don=1.6, hoa_hong=15, ty_le_muc_tieu=20),
 'tra_muon': dict(luot=2000, ty_le_yeu_cau=31, ty_le_thu_phi=9, muc_phi=0.3, ty_le_chap_nhan=50),
 'chuong_trinh': dict(so_gia_dinh=240, dem_tang_them=0.3, gia_tri_dem=2.6, bien_phong=60, chi_tieu_tang_them=132.24, bien_dich_vu=40, chi_phi=180),
 'dai_ngay': dict(gop_dai_ngay=910, gop_ngan_ngay=1250, xac_suat_ban={'Tháng 9': 58, 'Tháng 12': 85}),
 'goi': dict(gia_goi=11.4, thanh_phan={'Vé máy bay': 5.6, 'Bữa ăn': 1.1, 'Đưa đón': 0.5, 'Hoa hồng': 0.9}, so_dem=2, adr={'Thứ Ba': 1.7, 'Thứ Bảy': 2.15}, soc={'Vé máy bay': 10}),
 'su_kien_gia': dict(dem=[['Đêm trước', 186, 1.80, 2.30, None, None], ['Đêm 1', 198, 1.95, 2.60, None, None], ['Đêm 2', 196, 1.95, 2.55, None, None]]),
 'nps': dict(diem={'10': 80, '9': 60, '8': 40, '7': 30, '5': 25, '3': 15}),
 'pareto': dict(muc={'Chờ nhận phòng': 62, 'Wifi yếu': 41, 'Tiếng ồn': 28, 'Bữa sáng đông': 24, 'Vệ sinh': 15, 'Khác': 20}),
 'phan_khuc': dict(muc={'Hội nghị': [18, 28500, 19200], 'Gia đình': [42, 85500, 24000], 'Còn lại': [40, 76000, 16800]}),
 'buong_phong': dict(viec={'Trả phòng': [70, 38], 'Đang ở': [140, 22]}, phut_moi_ca=420, viec_sau={'Trả phòng': [70, 33], 'Đang ở': [140, 18]}),
 'thuc_don': dict(mon={'Phở bò': [620, 95, 0], 'Cơm hải sản': [410, 150, 0], 'Burger': [480, 110, 0], 'Cá hấp': [140, 240, 0], 'Mì Ý': [210, 85, 0], 'Salad': [260, 100, 0], 'Bò nướng': [330, 210, 0], 'Set chay': [90, 120, 0]}),
 'chi_phi_thuc_pham': dict(ton_dau=300, nhap=1600, ton_cuoi=280, doanh_thu_mon=4250, suat_nhan_vien=47.5, theo_dinh_luong=1402.5),
 'diem_ban': dict(diem={'Món Á': [80, 150, 60, 1968, 747840, 254000, 299000, 127500]}),
 'an_tai_phong': dict(chi_phi_gio_cong=90, gop_moi_don=60, khung={'6-10 giờ': [3.1, 4], '22-6 giờ': [0.6, 8]}),
 'hoan_von': dict(von=14, lai_nam=0.8, nam_muc_tieu=7, gop_moi_dem_phong=0.0012),
 'quang_ba': dict(doi_tac={'Hãng bay': [720, 100], 'Khu vui chơi': [560, 100], 'Hội chợ': [180, 100]}, bien_gop=33),
 'mo_hinh_so_huu': dict(nhuong_quyen=dict(doanh_thu=120, bien_gop=36, phi=4.7), quan_ly=dict(doanh_thu=130, bien_gop=38, phi_co_ban_pct=1.62, phi_khuyen_khich_pct=6.7, phi_he_thong_pct=1.92)),
 'so_chuan': dict(bo_phan={'Ẩm thực': [75.5, 70, 36], 'Năng lượng': [7.3, 5, 120], 'Bảo trì': [3.3, 4, 120]}),
 'goppar': dict(phong=200, trevpar_0=600, bien_0=36, trevpar_1=615, bien_1=34, sau_gop_0=66, sau_gop_1=66),
 'ky_nghi': dict(thanh_vien=1200, muc_phi=0.009, chi_phi_co_dinh=9.2, ty_le_dong={'1': 96, '3': 90, '7': 74}),
 'su_kien': dict(doanh_thu=480, chi_phi={'Thực phẩm, đồ uống': 158, 'Nhân công': 72, 'Thuê thiết bị': 41, 'Hoa hồng': 24, 'Phòng miễn phí, giảm giá': 33}, giam_gia_pct=10),
 'khai_thac': dict(gio_ban=1060, gio_co_the_ban=360, doanh_thu=480000, so_don_vi=6),
 'spa_mo_hinh': dict(doanh_thu=6, bien_doi_pct=25, co_dinh=3.2, ty_le_chia_pct=18, von_them=3.1),
 'tuyen_xe': dict(tuyen={'Sân bay': [100, 25, 1700, 125800, 91], 'Trung tâm': [100, 25, 600, 76800, 88]}, muc_tieu_lap_day=60, muc_tieu_chi_phi=90, muc_tieu_dung_gio=90),
 'ghe_bay': dict(ghe=[104, 118, 96, 98, 103, 121, 126, 114, 88, 85, 90, 102], cong_suat=[98, 116, 99, 101, 99, 114, 125, 108, 90, 83, 95, 104], tre_toi_da=2),
 'khach_bay': dict(ghe=100000, he_so_ghe=80, ty_le_luu_tru=60, so_dem=2.5, khach_moi_phong=2),
 'tour': dict(cho=30, khach=24, gia=8.4, chi_phi_khach=6.6, co_dinh=24, giam_cho_cuoi=0.5),
 'khu_vui_choi': dict(nhom={'Ngày thường': [1, 320, 170], 'Cuối tuần': [1, 360, 170], 'Khách lưu trú': [1, 250, 275]}, dong_nhat=4100, suc_chua=5000),
 'gia_luong_co_cau': dict(muc={'Trực tiếp': [300, 1880, 220, 1880], 'OTA': [700, 1558, 780, 1558]}),
 'doi_chung': dict(ap_dung_truoc=2.1, ap_dung_sau=2.5, doi_chung_truoc=2.1, doi_chung_sau=2.2),
 'dau_tu': dict(von=6, dong_tien_nam=[2.9, 2.9, 2.9, 2.9, 2.9], lai_suat=10),
}
LENH = {k: globals()[k] for k in VD}


def selftest():
    K = []
    def ck(ten, co, dung, eps=0.06):
        K.append((ten, co == dung if isinstance(dung, (str, bool, list, type(None))) else abs(co - dung) <= eps, co, dung))
    g = lambda n, **k: LENH[n](**{**VD[n], **k})
    r = g('cong_suat_gia'); ck('PT01 công suất 69,9%', r['cong_suat_pct'], 69.9); ck('PT01 ADR 1.913', r['ADR'], 1912.7); ck('PT01 thứ Bảy sát thứ Sáu', r['kin_ma_gia_sat_dem_vang_hon'], [{'dem': 'Bảy', 'cao_hon_dem_vang_hon_pct': 2.4}]); ck('PT01 vắng nhất', r['dem_vang_nhat'], 'Ba')
    r = g('tach_revpar'); ck('PT02 tách đủ', r['do_cong_suat'] + r['do_gia'], r['thay_doi'], .11); ck('PT02 tháng 2 +15,6%', tach_revpar(80, 2000, 84.08, 2200)['thay_doi_pct'], 15.6)
    r = g('so_nhom_canh_tranh'); ck('PT01 RGI = MPI × ARI', r['RGI'], r['MPI'] * r['ARI'] / 100, .1); ck('PT01 cách đọc', r['doc'], 'giá cao hơn nhưng mất khách')
    r = g('kenh'); ck('PT03 OTA ròng 1.558', r['bang'][1]['ADR_rong'], 1558); ck('PT03 trực tiếp ròng 1.880', r['bang'][0]['ADR_rong'], 1880)
    r = g('revpar_rong'); s = r['ky_sau']; ck('Cây A 108,5', r['chi_phi_kenh_moi_phong'], 108.5); ck('Cây A 155,4', s['chi_phi_kenh_moi_phong'], 155.4); ck('Cây A khoảng 420 triệu', s['thay_doi_tien'], -422100, 300); ck('Cây A tách đủ', s['do_ty_trong_kenh'] + s['do_muc_hoa_hong'] + s['do_RevPAR'], s['thay_doi'], .11)
    r = g('doan'); ck('PT04 giá trị ròng 14', r['gia_tri_rong'], 14); ck('PT04 thêm 3 phòng là hết lợi ích', r['phong_le_tu_choi_hoa_von_moi_dem'], 38.2)
    r = g('so_dem_o'); ck('PT05 một đêm 1.620', r['sau_chi_phi_moi_dem']['1 đêm'], 1620); ck('PT05 hai đêm tốt nhất', r['tot_nhat'], '2 đêm')
    r = g('nhip_dat'); ck('PT06 tụt từ mốc 45', r['bat_dau_tut_tu_moc'], 45); ck('PT06 thiếu 28 phòng', r['chenh_moc_gan_nhat'], -28); ck('PT06 −12%', r['dong'][-1][4], -12.4)
    r = g('pheu'); ck('PT07 chuyển đổi 1,8%', r['chuyen_doi_pct'], 1.8, .001); ck('PT07 bỏ dở 57%', r['bo_do_buoc_cuoi_pct'], 57.1); ck('PT07 tìm sang chọn 30%', r['buoc'][1]['di_tiep_pct'], 30)
    r = g('dich_vu_bo_sung'); ck('PT08 81 triệu', r['khoan_thu'], 80.64, .01); ck('PT08 lên 134', r['khoan_thu_muc_tieu'], 134.4)
    r = g('tra_muon'); ck('PT18 440 lượt', r['luot_mien_phi_co_the_thu'], 440); ck('PT18 66 triệu', r['doanh_thu_bo_lo'], 66)
    r = g('chuong_trinh'); ck('PT10 lợi ích 165', r['tong_loi_ich'], 165.2); ck('PT10 thiếu 15', r['loi_ich_rong'], -14.8)
    r = g('dai_ngay'); ck('PT11 ngưỡng 73%', r['nguong_pct'], 72.8); ck('PT11 tháng 12 không nhận', r['theo_ky']['Tháng 12'], 'không nhận')
    r = g('goi'); ck('PT12 còn 3,3', r['con_lai_cho_phong'], 3.3); ck('PT12 thứ Ba −3%', r['chenh_so_ADR_pct']['Thứ Ba'], -2.9); ck('PT12 vé +10% mất 17%', r['sau_soc']['giam_pct'], 17)
    ck('PT13 khoảng 340 triệu', g('su_kien_gia')['tong_bo_lo_toi_da'], 339.3)
    ck('PT14 NPS', g('nps')['NPS'], 40); ck('PT14 hai chủ đề 54%', g('pareto')['dong'][1][3], 54.2)
    r = {x['phan_khuc']: x['tong_moi_dem'] for x in g('phan_khuc')['bang']}; ck('PT15 hội nghị 2.650', r['Hội nghị'], 2650); ck('PT15 gia đình cao thứ hai', g('phan_khuc')['bang'][1]['phan_khuc'], 'Gia đình')
    r = g('buong_phong'); ck('PT17 13,7 ca', r['so_ca'], 13.7); ck('PT17 còn 11,5 ca', r['sau']['so_ca'], 11.5)
    r = g('thuc_don'); ck('PT19 ngưỡng 222', r['nguong_so_phan'], 222); ck('PT19 góp 130', r['gop_binh_quan'], 130.2); ck('PT19 cá hấp', r['mon']['Cá hấp'][2], 'ít người gọi, góp cao: đổi vị trí, giới thiệu')
    r = g('chi_phi_thuc_pham'); ck('Cây D 37%', r['ty_le_pct'], 37); ck('Cây D vượt 4 điểm', r['vuot_diem'], 4)
    r = g('diem_ban')['Món Á']; ck('PT20 lấp đầy 41%', r['lap_day_ghe_pct'], 41); ck('PT20 380 nghìn', r['chi_tieu_moi_khach'], 380); ck('PT20 biên 9%', r['bien_bo_phan_pct'], 9)
    r = g('an_tai_phong'); ck('PT22 1,5 đơn', r['don_hoa_von_moi_gio_cong'], 1.5); ck('PT22 lỗ 432', r['lai_lo_theo_khung']['22-6 giờ'], -432)
    r = g('hoan_von'); ck('PT23 17,5 năm', r['hoan_von_nam'], 17.5); ck('PT23 cần 1,2 tỷ', r['can_them_moi_nam'], 1.2); ck('PT23 1.000 đêm', r['dem_phong_tang_them_can_co'], 1000, 1)
    r = g('quang_ba'); ck('PT24 hòa vốn 3', r['hoa_von'], 3); ck('PT24 hội chợ', r['theo_doi_tac']['Hội chợ'][1], 'dưới hòa vốn')
    r = g('mo_hinh_so_huu'); ck('PT26 38,5', r['chu_so_huu_nhuong_quyen'], 38.5); ck('PT26 41,5', r['chu_so_huu_quan_ly'], 41.5); q = dict(VD['mo_hinh_so_huu']['quan_ly'], doanh_thu=123.6, bien_gop=36); ck('PT26 kịch bản xấu 37,2', g('mo_hinh_so_huu', quan_ly=q)['chu_so_huu_quan_ly'], 37.2, .11)
    r = g('so_chuan'); ck('PT27 ẩm thực 1,98', r['xep_theo_tien']['Ẩm thực'][1], 1.98, .001); ck('PT27 năng lượng đi trước', r['uu_tien'], 'Năng lượng')
    r = g('goppar'); ck('Cây F 216 còn 209', r['GOPPAR_sau'], 209.1); ck('Cây F chủ sở hữu', r['chu_so_huu_moi_phong'], [150.0, 143.1]); ck('Cây F tách đủ', r['do_doanh_thu'] + r['do_bien_GOP'], r['GOPPAR_sau'] - r['GOPPAR_truoc'], .11)
    r = g('ky_nghi'); ck('PT28 hòa vốn 85%', r['hoa_von_pct'], 85.2); ck('PT28 thiếu 1,2 tỷ', r['du_thieu_theo_nam']['7'], -1.21, .01)
    r = g('su_kien'); ck('PT30 góp 152', r['loi_nhuan_gop'], 152); ck('PT30 biên 31,7%', r['bien_pct'], 31.7); ck('PT30 giảm gần một phần ba', r['sau_giam_gia']['giam_loi_nhuan_pct'], 31.6)
    r = g('spa_mo_hinh'); ck('PT32 tự làm 1,3', r['tu_van_hanh'], 1.3); ck('PT32 cho thuê 1,08', r['cho_thue'], 1.08); ck('PT32 cân bằng 5,6', r['doanh_thu_can_bang'], 5.61, .01); ck('PT32 giảm 6-7%', r['giam_bao_nhieu_pct_thi_mat_loi_the'], 6.4); ck('PT32 lâu mới bù vốn', r['nam_bu_von_them'], 14.1)
    ck('PT32 tại doanh thu cân bằng, hai mô hình bằng nhau', (lambda x: x['tu_van_hanh'] - x['cho_thue'])(spa_mo_hinh(3.2 / .57, 25, 3.2, 18)), 0, .001)
    r = g('tuyen_xe'); ck('PT33 sân bay 74 nghìn', r['Sân bay']['chi_phi_moi_khach'], 74); ck('PT33 đạt 3/3', r['Sân bay']['dat_muc_tieu'], '3/3'); ck('PT33 trung tâm 24%', r['Trung tâm']['lap_day_pct'], 24)
    r = g('ghe_bay'); ck('PT34 tương quan 0,96', r['tuong_quan_theo_do_tre'][0], .957, .002); ck('PT34 nhắc mùa vụ', 'canh_bao' in r, True); ck('PT34 khách bay', g('khach_bay')['dem_phong'], 60000)
    r = g('tour'); ck('PT35 lợi nhuận 19,2', r['loi_nhuan_gop'], 19.2); ck('PT35 hòa vốn 14', r['khach_hoa_von'], 14); ck('PT35 biên 9,5%', r['bien_pct'], 9.5); ck('PT35 bán hết không giảm giá', g('tour', giam_cho_cuoi=0)['neu_ban_het_cho'], 30); ck('PT35 giảm 500 nghìn vẫn lợi', r['neu_ban_het_cho'], 27)
    r = g('khu_vui_choi')['nhom']; ck('PT36 khách lưu trú 525', r['Khách lưu trú']['moi_khach'], 525); ck('PT36 cuối tuần 530', r['Cuối tuần']['moi_khach'], 530)
    r = g('gia_luong_co_cau'); ck('tách giá, lượng, cơ cấu đủ', r['do_gia'] + r['do_san_luong'] + r['do_co_cau'], r['thay_doi'], .02); ck('giá từng kênh không đổi thì do cơ cấu', r['do_gia'], 0); ck('PT10 tác động ròng 0,3 đêm', g('doi_chung')['tac_dong_rong'], .3, .001); ck('PT23 bar 2,1 năm', g('dau_tu')['hoan_von_nam'], 2.1)
    for ten, f in (('bán quá phòng', lambda: cong_suat_gia([['a', 101, 100, 1]])), ('phễu tăng ngược', lambda: pheu([['a', 10], ['b', 11]])), ('khách quá chỗ', lambda: tour(30, 31, 1, .5, 1)), ('quá giờ', lambda: khai_thac(11, 10)), ('điểm ngoài thang', lambda: nps([11]))):
        try: f(); K.append((ten, False, 'không báo lỗi', 'LoiDuLieu'))
        except LoiDuLieu: K.append((ten, True, '', ''))
    for t, ok, co, dung in K:
        if not ok: print('SAI', t, co, '≠', dung)
    print(f'{sum(k[1] for k in K)}/{len(K)} phép thử đúng, {len(LENH)} lệnh')
    return all(k[1] for k in K)


def main(a):
    if not a or a[0] in ('-h', '--help', 'help'): print(__doc__); return 0
    if a[0] == 'list':
        for k, f in LENH.items(): print(f'{k}{inspect.signature(f)}\n   {f.__doc__}\n   vd: {k} \'{json.dumps(VD[k], ensure_ascii=False)}\'\n')
        return 0
    if a[0] == 'selftest': return 0 if selftest() else 1
    if a[0] not in LENH: print(f'Không có lệnh "{a[0]}". Có: ' + ', '.join(LENH)); return 2
    try:
        s = a[1] if len(a) > 1 else '{}'
        if s.startswith('@'): s = open(s[1:], encoding='utf-8').read()
        print(json.dumps(LENH[a[0]](**json.loads(s)), ensure_ascii=False, indent=1)); return 0
    except (LoiDuLieu, TypeError, ValueError, KeyError, ZeroDivisionError, OSError) as e:
        print(f'Lỗi: {e}\nCách dùng: {a[0]}{inspect.signature(LENH[a[0]])}'); return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
