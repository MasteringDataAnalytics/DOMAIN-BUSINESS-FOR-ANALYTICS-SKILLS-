#!/usr/bin/env python3
"""Công cụ tính cho skill domain-industry-nongnghiep. Chỉ dùng thư viện chuẩn của Python.

    python3 agri_metrics.py list                      # mọi lệnh kèm ví dụ đầu vào
    python3 agri_metrics.py selftest                  # tự kiểm bằng số ví dụ trong các file PT
    python3 agri_metrics.py <lệnh> '<json tham số>'
    python3 agri_metrics.py <lệnh> @thamso.json       # tham số nằm trong file

Tỷ lệ vào và ra đều là phần trăm (0-100), trừ khi ghi khác. Tiền giữ nguyên đơn vị đầu vào.
"""
import inspect
import json
import math
import sys


class LoiDuLieu(ValueError):
    """Đầu vào không hợp lý, cần xem lại dữ liệu trước khi tính."""


def _duong(**kw):
    for k, v in kw.items():
        if v is None or v <= 0:
            raise LoiDuLieu(f'{k} phải lớn hơn 0, đang là {v}')


def _r(x, d=2):
    return None if x is None else round(x, d)


# ---------- Vùng trồng ----------
def quy_doi_am(khoi_luong, am_thuc, am_chuan=14.0):
    """PT 01, 07, 25. Quy khối lượng cân về độ ẩm chuẩn = khối lượng × (100 − ẩm thực) / (100 − ẩm chuẩn). Lúa thường quy về 14%."""
    if not (0 <= am_thuc < 100 and 0 <= am_chuan < 100):
        raise LoiDuLieu('độ ẩm phải nằm trong 0-100')
    q = khoi_luong * (100 - am_thuc) / (100 - am_chuan)
    return {'khoi_luong_quy_doi': _r(q, 3), 'phan_nuoc_chenh': _r(khoi_luong - q, 3)}


def gia_quy_doi_am(gia, am_thuc, am_chuan=14.0):
    """PT 07, 12. Giá mua theo hàng ẩm quy ra giá trên một đơn vị ở độ ẩm chuẩn, để so các điểm thu mua."""
    return {'gia_o_am_chuan': _r(gia * (100 - am_chuan) / (100 - am_thuc), 3)}


def nang_suat(lo, am_chuan=14.0, tiem_nang=None):
    """PT 01. lo: [[mã lô, sản lượng cân (tấn), độ ẩm %, diện tích thu hoạch (ha)], ...]. Trả năng suất bình quân có trọng số, nhóm 25% cao và thấp, khoảng cách, mức khai thác tiềm năng."""
    ds, bo = [], []
    for ma, sl, am, dt in lo:
        if not dt or dt <= 0 or sl is None or sl < 0 or am is None or not 0 <= am < 60:
            bo.append(ma); continue
        q = sl * (100 - am) / (100 - am_chuan)
        ds.append((ma, q, dt, q / dt))
    if not ds:
        raise LoiDuLieu('không còn lô hợp lệ')
    ds.sort(key=lambda x: -x[3]); k = max(1, round(len(ds) / 4))
    tb = lambda x: sum(i[1] for i in x) / sum(i[2] for i in x)
    cao, thap, chung = tb(ds[:k]), tb(ds[-k:]), tb(ds)
    out = {'nang_suat_binh_quan': _r(chung), 'nhom_25_cao': _r(cao), 'nhom_25_thap': _r(thap),
           'khoang_cach_pct': _r(100 * (cao - thap) / thap, 1) if thap else None, 'so_lo': len(ds), 'lo_bi_loai': bo,
           'lo_thap_nhat': [[i[0], _r(i[3])] for i in ds[-k:]][::-1][:10]}
    if tiem_nang:
        out['khai_thac_tiem_nang_pct'] = _r(100 * chung / tiem_nang, 1)
    if len(ds) < 8:
        out['canh_bao'] = 'dưới 8 lô, nhóm 25% chỉ có 1-2 lô, không nên kết luận về khoảng cách'
    return out


def vat_tu(phan, san_luong, khuyen_cao_n=None, dien_tich=None):
    """PT 03. phan: {tên: [kg thương phẩm, %N, %P2O5, %K2O, giá/kg]}. Quy về nguyên chất, tính chi phí trên tấn, sản lượng (kg) trên kg N, chênh so khuyến cáo N (kg/ha). san_luong tính bằng tấn."""
    _duong(san_luong=san_luong)
    n = sum(v[0] * v[1] / 100 for v in phan.values()); p = sum(v[0] * v[2] / 100 for v in phan.values())
    k = sum(v[0] * v[3] / 100 for v in phan.values()); c = sum(v[0] * v[4] for v in phan.values())
    out = {'N_kg': _r(n, 1), 'P2O5_kg': _r(p, 1), 'K2O_kg': _r(k, 1), 'chi_phi': _r(c, 0), 'chi_phi_tren_tan': _r(c / san_luong, 0),
           'kg_san_pham_tren_kg_N': _r(1000 * san_luong / n, 1) if n else None}
    if khuyen_cao_n and dien_tich:
        out['N_tren_ha'] = _r(n / dien_tich, 1); out['chenh_khuyen_cao_pct'] = _r(100 * (n / dien_tich - khuyen_cao_n) / khuyen_cao_n, 1)
    return out


def hoa_von_may(co_dinh, gia_thue_ha, bien_doi_ha, dien_tich=None):
    """PT 06, 40. Diện tích hòa vốn (ha/năm) khi mua máy thay vì thuê = chi phí cố định năm / (giá thuê − chi phí biến đổi) trên ha."""
    if gia_thue_ha <= bien_doi_ha:
        return {'ha_hoa_von': None, 'ket_luan': 'chi phí biến đổi mỗi ha không thấp hơn giá thuê, mua máy không bao giờ hòa vốn'}
    h = co_dinh / (gia_thue_ha - bien_doi_ha); out = {'ha_hoa_von': _r(h, 1)}
    if dien_tich is not None:
        out['chenh_lech_nam'] = _r(dien_tich * (gia_thue_ha - bien_doi_ha) - co_dinh); out['ket_luan'] = 'mua lợi hơn' if dien_tich > h else 'thuê lợi hơn'
    return out


# ---------- Sau thu hoạch, nhà máy ----------
def that_thoat(buoc, dau_vao):
    """PT 07. buoc: [[tên bước, khối lượng quy đổi sau bước], ...] theo thứ tự; dau_vao: khối lượng quy đổi tại ruộng. Mọi số phải cùng độ ẩm chuẩn."""
    _duong(dau_vao=dau_vao); truoc, ds = dau_vao, []
    for ten, sau in buoc:
        if sau > truoc * 1.0005:
            raise LoiDuLieu(f'bước "{ten}" ra nhiều hơn vào ({sau} > {truoc}): kiểm tra cân hoặc chưa quy đổi độ ẩm')
        ds.append({'buoc': ten, 'mat': _r(truoc - sau, 3), 'pct_cua_buoc': _r(100 * (truoc - sau) / truoc), 'pct_so_voi_ruong': _r(100 * (truoc - sau) / dau_vao)}); truoc = sau
    tong = dau_vao - truoc
    for d in ds:
        d['ty_trong_trong_tong_mat'] = _r(100 * d['mat'] / tong, 1) if tong else 0
    return {'con_lai': _r(truoc, 3), 'tong_that_thoat_pct': _r(100 * tong / dau_vao), 'buoc': ds, 'lon_nhat': max(ds, key=lambda d: d['mat'])['buoc']}


def thu_hoi(nguyen_lieu, dau_ra, chinh, dinh_muc=None, gia_chinh=None, gia_thay_the=None):
    """PT 25. Cân bằng khối lượng: dau_ra {tên: khối lượng}; chinh: tên thành phẩm chính. Giá trị mất = nguyên liệu × điểm thiếu so định mức × (giá chính − giá phụ phẩm thay thế)."""
    _duong(nguyen_lieu=nguyen_lieu); t = sum(dau_ra.values()); tl = 100 * dau_ra[chinh] / nguyen_lieu
    out = {'ty_le_thu_hoi_pct': _r(tl), 'hao_hut_khong_ro_pct': _r(100 * (nguyen_lieu - t) / nguyen_lieu)}
    if t > nguyen_lieu * 1.0005:
        out['canh_bao'] = 'đầu ra lớn hơn đầu vào: sai cân, chưa quy đổi ẩm hoặc lẫn lô'
    if dinh_muc is not None:
        out['chenh_dinh_muc_diem'] = _r(tl - dinh_muc)
        if gia_chinh is not None and gia_thay_the is not None:
            out['gia_tri_mat'] = _r(max(0, nguyen_lieu * (dinh_muc - tl) / 100) * (gia_chinh - gia_thay_the))
    return out


def gia_nguyen_lieu(gia0, thu_hoi0, gia1, thu_hoi1):
    """PT 25, 30. Chi phí nguyên liệu mỗi tấn thành phẩm = giá / tỷ lệ thu hồi; tách phần tăng do giá và do thu hồi."""
    _duong(thu_hoi0=thu_hoi0, thu_hoi1=thu_hoi1)
    c0, c1, cg = gia0 * 100 / thu_hoi0, gia1 * 100 / thu_hoi1, gia1 * 100 / thu_hoi0
    return {'chi_phi_truoc': _r(c0), 'chi_phi_sau': _r(c1), 'tang_pct': _r(100 * (c1 / c0 - 1)), 'do_gia': _r(cg - c0), 'do_thu_hoi': _r(c1 - cg)}


def oee(ke_hoach, chay, san_luong, chu_ky, dat):
    """PT 26. ke_hoach, chay cùng đơn vị thời gian; chu_ky: thời gian thiết kế cho một đơn vị sản phẩm. Trả A, P, Q, OEE và thành phần yếu nhất."""
    _duong(ke_hoach=ke_hoach, chay=chay, san_luong=san_luong)
    a, p, q = chay / ke_hoach, san_luong * chu_ky / chay, dat / san_luong
    out = {'A': _r(100 * a, 1), 'P': _r(100 * p, 1), 'Q': _r(100 * q, 1), 'OEE': _r(100 * a * p * q, 1), 'yeu_nhat': min((a, 'A dừng máy'), (p, 'P chạy chậm'), (q, 'Q lỗi'))[1]}
    if p > 1.0:
        out['canh_bao'] = 'P trên 100%: chu kỳ thiết kế khai quá chậm hoặc ghi thiếu giờ chạy'
    return out


def gia_thanh(truc_tiep, chi_phi_chung, gio_may, tong_gio_may, so_luong):
    """PT 30. Giá thành đơn vị; truc_tiep {khoản: chi phí mỗi đơn vị}; chi phí chung của dây chuyền phân bổ theo giờ máy."""
    _duong(tong_gio_may=tong_gio_may, so_luong=so_luong)
    chung = chi_phi_chung * gio_may / tong_gio_may / so_luong; t = sum(truc_tiep.values()) + chung
    co = dict(truc_tiep); co['Chi phí chung phân bổ'] = chung
    return {'gia_thanh_don_vi': _r(t), 'co_cau_pct': {k: _r(100 * v / t, 1) for k, v in sorted(co.items(), key=lambda x: -x[1])}}


def pareto(muc):
    """PT 27, 29. {nguyên nhân: giá trị} xếp giảm dần kèm phần trăm lũy kế."""
    t = sum(muc.values()); _duong(tong=t); c, out = 0, []
    for k, v in sorted(muc.items(), key=lambda x: -x[1]):
        c += v; out.append([k, v, _r(100 * v / t, 1), _r(100 * c / t, 1)])
    return {'cot': ['mục', 'giá trị', '%', '% lũy kế'], 'dong': out}


# ---------- Tài chính, giá ----------
def bien_gop_cay(doanh_thu_ha, chi_phi_ha, nang_suat_ha=None, soc=None):
    """PT 12. chi_phi_ha {khoản: tiền/ha}. Biên gộp, giá và năng suất hòa vốn (cần nang_suat_ha, tấn/ha). soc {'Phân bón': 25, 'gia_ban': -10} là thay đổi % để thử độ nhạy."""
    _duong(doanh_thu_ha=doanh_thu_ha); c = sum(chi_phi_ha.values()); lg = doanh_thu_ha - c
    out = {'loi_nhuan_gop_ha': _r(lg), 'bien_gop_pct': _r(100 * lg / doanh_thu_ha, 1), 'chi_phi_lon_nhat': max(chi_phi_ha, key=chi_phi_ha.get)}
    if nang_suat_ha:
        out['gia_hoa_von_moi_tan'] = _r(c / nang_suat_ha, 3); out['nang_suat_hoa_von'] = _r(c / (doanh_thu_ha / nang_suat_ha), 2)
    if soc:
        la = [k for k in soc if k != 'gia_ban' and k not in chi_phi_ha]
        if la:
            raise LoiDuLieu(f'khoản không có trong chi_phi_ha: {la}')
        m = doanh_thu_ha * (1 + soc.get('gia_ban', 0) / 100) - sum(v * (1 + soc.get(k, 0) / 100) for k, v in chi_phi_ha.items())
        out['sau_soc'] = {'loi_nhuan_gop_ha': _r(m), 'thay_doi': _r(m - lg), 'thay_doi_pct': _r(100 * (m - lg) / abs(lg), 1) if lg else None}
    return out


def dong_tien(thu, chi, dau_ky=0, han_muc=None, tre_thu=0):
    """PT 13. thu, chi: danh sách theo tháng. Trả đỉnh thiếu hụt lũy kế, khoảng cách tới hạn mức; tre_thu = số kỳ tiền về chậm để thử kịch bản."""
    if len(thu) != len(chi):
        raise LoiDuLieu('thu và chi phải cùng số kỳ')
    t2 = ([0] * tre_thu + list(thu))[:len(thu)]; l, lk = dau_ky, []
    for a, b in zip(t2, chi):
        l += a - b; lk.append(_r(l))
    m = min(lk); out = {'luy_ke': lk, 'dinh_thieu_hut': min(m, 0), 'ky_thieu_nhat': lk.index(m) + 1}
    if han_muc is not None:
        out['con_cach_han_muc'] = _r(han_muc + min(m, 0)); out['vuot_han_muc'] = han_muc + min(m, 0) < 0
    return out


def vi_the_gia(da_mua_chua_ban, da_ban_chua_mua, gia, thay_doi_pct, phong_ve_pct=0):
    """PT 14. Lãi lỗ của vị thế ròng khi giá đổi. thay_doi_pct là một số hoặc danh sách kịch bản. Chưa tính rủi ro cơ sở, phí, ký quỹ."""
    v = da_mua_chua_ban - da_ban_chua_mua; ds = thay_doi_pct if isinstance(thay_doi_pct, list) else [thay_doi_pct]
    return {'vi_the_rong': v, 'kich_ban': [{'gia_doi_pct': x, 'khong_phong_ve': _r(v * gia * x / 100, 0), 'co_phong_ve': _r(v * (1 - phong_ve_pct / 100) * gia * x / 100, 0)} for x in ds]}


def dau_tu(von, dong_tien_nam, lai_suat):
    """PT 15. NPV, IRR, thời gian hoàn vốn (có nội suy trong năm) từ dòng tiền TĂNG THÊM từng năm; lai_suat %."""
    npv = lambda r: -von + sum(c / (1 + r) ** (i + 1) for i, c in enumerate(dong_tien_nam))
    irr = None; a, b = -0.95, 10.0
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
    out = {'NPV': _r(npv(lai_suat / 100)), 'IRR_pct': _r(irr, 1), 'hoan_von_nam': _r(hv, 1)}
    if sum(1 for x, y in zip([-von] + dong_tien_nam, dong_tien_nam) if x * y < 0) > 1:
        out['canh_bao'] = 'dòng tiền đổi dấu nhiều lần, IRR có thể không duy nhất, dùng NPV'
    return out


def hop_dong(cam_ket, thuc_giao, mat_mua=0, gia_thi_truong=None, gia_hop_dong=None):
    """PT 16. Tỷ lệ thực hiện hợp đồng và bẻ kèo; mat_mua là sản lượng thiếu có xác nhận mất mùa, không tính là bẻ kèo."""
    _duong(cam_ket=cam_ket); thieu = max(0, cam_ket - thuc_giao)
    if mat_mua > thieu + 1e-9:
        raise LoiDuLieu('phần mất mùa lớn hơn phần thiếu, kiểm tra biên bản xác nhận')
    out = {'thuc_hien_pct': _r(100 * thuc_giao / cam_ket, 1), 'khong_giao_pct': _r(100 * thieu / cam_ket, 1), 'mat_mua_pct': _r(100 * mat_mua / cam_ket, 1), 'be_keo_pct': _r(100 * (thieu - mat_mua) / cam_ket, 1)}
    if gia_thi_truong and gia_hop_dong:
        out['gia_thi_truong_cao_hon_pct'] = _r(100 * (gia_thi_truong / gia_hop_dong - 1), 1)
    return out


def tap_trung(ty_trong):
    """PT 10, 19, 39. {đối tác: giá trị}. Tỷ trọng lớn nhất, ba lớn nhất, HHI. Gộp công ty cùng tập đoàn trước khi tính."""
    t = sum(ty_trong.values()); _duong(tong=t); s = sorted(((100 * v / t, k) for k, v in ty_trong.items()), reverse=True)
    return {'lon_nhat': [s[0][1], _r(s[0][0], 1)], 'ba_lon_nhat_pct': _r(sum(x for x, _ in s[:3]), 1), 'HHI': _r(sum(x * x for x, _ in s), 0)}


def gia_luong_co_cau(muc):
    """PT 12, 18, 35. muc {mặt hàng hoặc kênh: [lượng kỳ trước, đơn giá hoặc lợi nhuận đơn vị kỳ trước, lượng kỳ này, đơn giá kỳ này]}. Tách thay đổi tổng thành giá, sản lượng, cơ cấu."""
    q0 = sum(v[0] for v in muc.values()); q1 = sum(v[2] for v in muc.values()); _duong(tong_luong_ky_truoc=q0)
    t0 = sum(v[0] * v[1] for v in muc.values()); t1 = sum(v[2] * v[3] for v in muc.values()); tb = t0 / q0
    gia = sum((v[3] - v[1]) * v[2] for v in muc.values()); lg = (q1 - q0) * tb
    return {'ky_truoc': _r(t0), 'ky_nay': _r(t1), 'thay_doi': _r(t1 - t0), 'do_gia': _r(gia), 'do_san_luong': _r(lg), 'do_co_cau': _r(t1 - t0 - gia - lg)}


def chung_nhan(dien_tich, chi_phi_ha, san_luong, gia_thuong, gia_cao_hon_pct, ban_dung_kenh_pct, mat_nang_suat_pct=0, bien_gop_pct=100):
    """PT 20. Lợi ích ròng năm của chứng nhận. san_luong là sản lượng có chứng nhận sau chuyển đổi; phần mất do năng suất giảm tính theo biên gộp."""
    them = san_luong * ban_dung_kenh_pct / 100 * gia_thuong * gia_cao_hon_pct / 100; cp = dien_tich * chi_phi_ha
    mat = san_luong / (1 - mat_nang_suat_pct / 100) * mat_nang_suat_pct / 100 * gia_thuong * bien_gop_pct / 100
    hv = 100 * (cp + mat) / (san_luong * gia_thuong * gia_cao_hon_pct / 100) if gia_cao_hon_pct else None
    return {'tang_doanh_thu': _r(them), 'chi_phi': _r(cp), 'mat_do_nang_suat': _r(mat), 'loi_ich_rong': _r(them - cp - mat), 'can_ban_dung_kenh_pct_de_hoa_von': _r(hv, 1)}


def tru_hang(gia_ngay, gia_du_kien, thang, phi_kho_thang=0, hao_hut_thang_pct=0, lai_nam_pct=0):
    """PT 21. Lợi ích trữ một đơn vị hàng so với bán ngay, và giá tối thiểu phải đạt để hòa vốn. Đây là vị thế rủi ro giá (PT 14)."""
    con = (1 - hao_hut_thang_pct / 100) ** thang; cp = phi_kho_thang * thang + gia_ngay * lai_nam_pct / 100 * thang / 12
    return {'loi_ich': _r(gia_du_kien * con - gia_ngay - cp), 'gia_hoa_von': _r((gia_ngay + cp) / con), 'con_lai_pct': _r(100 * con, 1)}


def chi_so_mua_vu(gia):
    """PT 21. gia: {năm: [12 giá tháng]}. Chỉ số mùa vụ từng tháng, chuẩn hóa theo bình quân từng năm rồi lấy trung bình các năm."""
    for y, g in gia.items():
        if len(g) != 12: raise LoiDuLieu(f'năm {y} không đủ 12 tháng')
    cs = [_r(sum(100 * g[m] / (sum(g) / 12) for g in gia.values()) / len(gia), 1) for m in range(12)]
    out = {'chi_so': cs, 'thang_cao': cs.index(max(cs)) + 1, 'thang_thap': cs.index(min(cs)) + 1, 'bien_do_diem': _r(max(cs) - min(cs), 1)}
    if len(gia) < 3: out['canh_bao'] = 'dưới 3 năm, chỉ số còn lẫn biến động riêng của từng năm'
    return out


# ---------- Rủi ro, tuân thủ, công nghệ ----------
def ton_that_khi_hau(rui_ro, bao_hiem=0):
    """PT 22. rui_ro: [[tên, xác suất %, ha phơi nhiễm, thiệt hại/ha], ...]. Tổn thất kỳ vọng và tổn thất nếu xảy ra; bao_hiem = giá trị được bồi thường kỳ vọng."""
    ds = sorted(({'rui_ro': t, 'ky_vong': _r(p / 100 * h * d), 'neu_xay_ra': _r(h * d)} for t, p, h, d in rui_ro), key=lambda x: -x['ky_vong']); s = sum(x['ky_vong'] for x in ds)
    return {'tong_ky_vong': _r(s), 'duoc_bao_hiem_pct': _r(100 * bao_hiem / s, 1) if s else None, 'xep_hang': ds}


def can_bang_nuoc(nhu_cau, nguon, du_tru=None, ngay=30):
    """PT 24. nhu_cau, nguon: danh sách theo tháng (nguồn đã loại phần nước mặn). Áp lực nước, tháng thiếu, số ngày dự trữ theo tháng cần nhiều nhất."""
    ds = [{'thang': i + 1, 'can_bang': _r(n - c), 'ap_luc_pct': _r(100 * c / n, 1) if n else None} for i, (c, n) in enumerate(zip(nhu_cau, nguon))]
    out = {'theo_thang': ds, 'thieu_hut_lon_nhat': _r(min(0, min(d['can_bang'] for d in ds)))}
    if du_tru is not None: out['so_ngay_du_tru'] = _r(du_tru / (max(nhu_cau) / ngay), 1)
    return out


def truy_xuat(lo):
    """PT 32, 34. lo: [[mã lô, nguồn thu mua, danh sách mã vùng trồng, true/false đủ chuỗi], ...]. Tỷ lệ truy xuất đầy đủ theo nguồn, mức gom lô, và số lô bị kéo theo nếu một mã vùng bị đình chỉ."""
    _duong(so_lo=len(lo)); ng, vung = {}, {}
    for ma, n, vs, ok in lo:
        d = ng.setdefault(n, [0, 0]); d[1] += 1; d[0] += bool(ok and vs)
        for v in set(vs): vung[v] = vung.get(v, 0) + 1
    return {'day_du_pct': _r(100 * sum(d[0] for d in ng.values()) / len(lo), 1), 'theo_nguon_pct': {k: _r(100 * a / b, 1) for k, (a, b) in ng.items()},
            'muc_gom_lo': _r(sum(len(set(x[2])) for x in lo) / len(lo), 1), 'ma_vung_anh_huong_nhieu_lo_nhat': sorted(vung.items(), key=lambda x: -x[1])[:5]}


def pheu_thu_hoi(xuat, xac_dinh, thong_bao, thu_ve, da_tieu_dung=0):
    """PT 33. Tỷ lệ thu hồi trên tổng đã xuất và trên phần còn thu hồi được; bước mất nhiều nhất."""
    b = [('không xác định được nơi nhận', xuat - xac_dinh), ('chưa thông báo được', xac_dinh - thong_bao), ('đã báo nhưng chưa về kho', thong_bao - thu_ve)]
    if min(x[1] for x in b) < 0: raise LoiDuLieu('bước sau lớn hơn bước trước')
    return {'thu_hoi_pct': _r(100 * thu_ve / xuat, 1), 'tren_phan_con_thu_duoc_pct': _r(100 * thu_ve / (xuat - da_tieu_dung), 1), 'mat_theo_buoc': dict(b), 'lon_nhat': max(b, key=lambda x: x[1])[0]}


def doi_chung(ap_dung_truoc, ap_dung_sau, doi_chung_truoc, doi_chung_sau):
    """PT 40, 41. Khác biệt trong khác biệt: phần thay đổi của nhóm áp dụng sau khi trừ thay đổi của nhóm đối chứng cùng vụ (thời tiết, giá chung)."""
    a, b = ap_dung_sau - ap_dung_truoc, doi_chung_sau - doi_chung_truoc
    return {'nhom_ap_dung': _r(a, 3), 'nhom_doi_chung': _r(b, 3), 'tac_dong_rong': _r(a - b, 3)}


VD = {
 'quy_doi_am': dict(khoi_luong=100, am_thuc=24), 'gia_quy_doi_am': dict(gia=6000, am_thuc=24),
 'nang_suat': dict(lo=[['L01', 8.6, 22, 1.0], ['L02', 13.9, 24, 1.8], ['L03', 7.1, 26, 1.1]], tiem_nang=8.0),
 'vat_tu': dict(phan={'Urê': [150, 46, 0, 0, 16000], 'DAP': [100, 18, 46, 0, 22000], 'Kali': [80, 0, 0, 60, 13000]}, san_luong=6.5, khuyen_cao_n=80, dien_tich=1),
 'hoa_von_may': dict(co_dinh=180, gia_thue_ha=2.4, bien_doi_ha=1.2, dien_tich=130),
 'that_thoat': dict(buoc=[['Thu hoạch', 96.8], ['Vận chuyển', 95.0], ['Phơi sấy', 90.9], ['Xay xát', 89.3], ['Lưu kho', 88.2]], dau_vao=100),
 'thu_hoi': dict(nguyen_lieu=100, dau_ra={'Gạo nguyên': 47, 'Tấm': 15, 'Cám': 10, 'Trấu': 22}, chinh='Gạo nguyên', dinh_muc=50, gia_chinh=14, gia_thay_the=9),
 'gia_nguyen_lieu': dict(gia0=100, thu_hoi0=50, gia1=102, thu_hoi1=47),
 'oee': dict(ke_hoach=480, chay=413, san_luong=3400, chu_ky=0.1, dat=3250),
 'gia_thanh': dict(truc_tiep={'Nguyên liệu': 68000, 'Bao bì': 6500, 'Nhân công': 3200, 'Năng lượng': 2800, 'Khấu hao': 4500}, chi_phi_chung=700000000, gio_may=100, tong_gio_may=500, so_luong=20000),
 'pareto': dict(muc={'Độ ẩm vượt chuẩn': 38, 'Đóng gói': 24, 'Tạp chất': 16, 'Khác': 22}),
 'bien_gop_cay': dict(doanh_thu_ha=48, chi_phi_ha={'Giống': 2.4, 'Phân bón': 7.8, 'Thuốc': 4.2, 'Công': 6.5, 'Máy, thủy lợi': 5.1, 'Thu hoạch, vận chuyển': 3.5}, nang_suat_ha=6.9, soc={'Phân bón': 25}),
 'dong_tien': dict(thu=[60, 40, 50, 120, 160], chi=[90, 110, 132, 60, 40], han_muc=200),
 'vi_the_gia': dict(da_mua_chua_ban=2000, da_ban_chua_mua=0, gia=4500, thay_doi_pct=[-20, -10, 10], phong_ve_pct=70),
 'dau_tu': dict(von=70, dong_tien_nam=[20, 20, 20, 20, 20, 20, 20, 20], lai_suat=10),
 'hop_dong': dict(cam_ket=1000, thuc_giao=710, mat_mua=120, gia_thi_truong=6.89, gia_hop_dong=6.5),
 'tap_trung': dict(ty_trong={'Khách A': 52, 'Khách B': 18, 'Khách C': 12, 'Còn lại 1': 10, 'Còn lại 2': 8}),
 'gia_luong_co_cau': dict(muc={'Thương hiệu': [75, 30, 67, 30], 'Nhãn riêng': [25, 12, 41, 12]}),
 'chung_nhan': dict(dien_tich=100, chi_phi_ha=1.2, san_luong=280, gia_thuong=100, gia_cao_hon_pct=4, ban_dung_kenh_pct=90),
 'tru_hang': dict(gia_ngay=70, gia_du_kien=95, thang=4, phi_kho_thang=2.5, hao_hut_thang_pct=0.5, lai_nam_pct=8),
 'chi_so_mua_vu': dict(gia={'2024': [140, 135, 110, 95, 80, 70, 72, 85, 95, 100, 108, 110]}),
 'ton_that_khi_hau': dict(rui_ro=[['Mặn, lúa ven biển', 40, 800, 20], ['Hạn, cà phê', 25, 500, 45]], bao_hiem=3000),
 'can_bang_nuoc': dict(nhu_cau=[1.4, 1.6, 1.9], nguon=[2.0, 1.7, 1.3], du_tru=1.1, ngay=31),
 'truy_xuat': dict(lo=[['TP01', 'Liên kết', ['V1'], True], ['TP02', 'Đại lý', ['V1', 'V2'], False], ['TP03', 'Đại lý', [], False]]),
 'pheu_thu_hoi': dict(xuat=12000, xac_dinh=11400, thong_bao=10800, thu_ve=9100),
 'doi_chung': dict(ap_dung_truoc=6.4, ap_dung_sau=6.9, doi_chung_truoc=6.3, doi_chung_sau=6.7),
}
LENH = {k: globals()[k] for k in VD}


def selftest():
    K = []
    def ck(ten, co, dung, eps=0.06):
        K.append((ten, co == dung if isinstance(dung, (str, bool, type(None))) else abs(co - dung) <= eps, co, dung))
    g = lambda n, **k: LENH[n](**({**VD[n], **k}))
    ck('PT01 quy ẩm 24% về 14%', g('quy_doi_am')['khoi_luong_quy_doi'], 88.372, .001)
    ck('giá quy ẩm nghịch với khối lượng', g('gia_quy_doi_am')['gia_o_am_chuan'] * g('quy_doi_am')['khoi_luong_quy_doi'] / 100, 6000, 1)
    lo = [[f'C{i}', 7.8, 14, 1] for i in range(2)] + [[f'G{i}', 7.1, 14, 1] for i in range(4)] + [[f'T{i}', 5.6, 14, 1] for i in range(2)]
    r = nang_suat(lo, tiem_nang=8.0); ck('PT01 khoảng cách 39%', r['khoang_cach_pct'], 39.3); ck('PT01 khai thác 86%', r['khai_thac_tiem_nang_pct'], 86.2)
    ck('PT01 loại lô thiếu diện tích', len(nang_suat(lo + [['X', 5, 14, 0]])['lo_bi_loai']), 1)
    ck('PT03 N nguyên chất', g('vat_tu')['N_kg'], 87.0); ck('PT03 vượt khuyến cáo', g('vat_tu')['chenh_khuyen_cao_pct'], 8.8)
    ck('PT06 hòa vốn', g('hoa_von_may')['ha_hoa_von'], 150); ck('PT06 thuê lợi hơn', g('hoa_von_may')['ket_luan'], 'thuê lợi hơn')
    r = g('that_thoat'); ck('PT07 tổng 11,8%', r['tong_that_thoat_pct'], 11.8); ck('PT07 bước lớn nhất', r['lon_nhat'], 'Phơi sấy')
    r = g('thu_hoi'); ck('PT25 hao hụt 6%', r['hao_hut_khong_ro_pct'], 6); ck('PT25 thiếu 3 điểm', r['chenh_dinh_muc_diem'], -3); ck('PT25 giá trị mất', r['gia_tri_mat'], 15)
    r = g('gia_nguyen_lieu'); ck('Cây F +8,5%', r['tang_pct'], 8.51); ck('Cây F tách đủ', r['do_gia'] + r['do_thu_hoi'], r['chi_phi_sau'] - r['chi_phi_truoc'], .02)
    r = g('oee'); ck('PT26 OEE = A×P×Q', r['OEE'], 67.7, .1)
    r = g('gia_thanh'); ck('PT30 92.000 đồng', r['gia_thanh_don_vi'], 92000); ck('PT30 nguyên liệu 74%', r['co_cau_pct']['Nguyên liệu'], 73.9)
    ck('PT27 hai nguyên nhân 62%', g('pareto')['dong'][1][3], 62)
    r = g('bien_gop_cay'); ck('PT12 lợi nhuận 18,5', r['loi_nhuan_gop_ha'], 18.5); ck('PT12 biên 38,5%', r['bien_gop_pct'], 38.5); ck('PT12 sốc phân bón', r['sau_soc']['thay_doi'], -1.95, .001); ck('PT12 khoản lớn nhất', r['chi_phi_lon_nhat'], 'Phân bón')
    r = g('dong_tien'); ck('PT13 đỉnh −182', r['dinh_thieu_hut'], -182); ck('PT13 cách hạn mức 18', r['con_cach_han_muc'], 18); ck('PT13 tháng 3', r['ky_thieu_nhat'], 3); ck('PT13 trễ một kỳ thì vượt', g('dong_tien', tre_thu=1)['vuot_han_muc'], True)
    r = g('vi_the_gia')['kich_ban'][0]; ck('PT14 lỗ 1,8 triệu USD', r['khong_phong_ve'], -1800000); ck('PT14 phòng vệ 70%', r['co_phong_ve'], -540000)
    r = g('dau_tu'); ck('PT15 hoàn vốn 3,5 năm', r['hoan_von_nam'], 3.5); ck('PT15 NPV', r['NPV'], 36.70, .01); ck('PT15 NPV tại IRR = 0', dau_tu(70, [20] * 8, dau_tu(70, [20] * 8, 10)['IRR_pct'])['NPV'], 0, .2)
    r = g('hop_dong'); ck('PT16 thực hiện 71%', r['thuc_hien_pct'], 71); ck('PT16 bẻ kèo 17 điểm', r['be_keo_pct'], 17); ck('PT16 chênh giá 6%', r['gia_thi_truong_cao_hon_pct'], 6)
    r = g('tap_trung'); ck('PT19 khách lớn nhất', r['lon_nhat'][1], 52); ck('PT10 HHI', r['HHI'], 3336, 1)
    r = g('gia_luong_co_cau'); ck('Cây H tách đủ', r['do_gia'] + r['do_san_luong'] + r['do_co_cau'], r['thay_doi'], .02); ck('Cây H do cơ cấu', r['do_co_cau'], -252, .5)
    r = g('chung_nhan'); ck('PT20 lợi ích ròng', r['loi_ich_rong'], 888); ck('PT20 bán đủ để hòa vốn', chung_nhan(**{**VD['chung_nhan'], 'ban_dung_kenh_pct': r['can_ban_dung_kenh_pct_de_hoa_von']})['loi_ich_rong'], 0, 1)
    r = g('tru_hang'); ck('PT21 bán đúng giá hòa vốn thì lợi ích 0', g('tru_hang', gia_du_kien=r['gia_hoa_von'])['loi_ich'], 0, .02)
    r = g('chi_so_mua_vu'); ck('PT21 chính vụ 70%', r['chi_so'][5], 70); ck('PT21 cảnh báo ít năm', 'canh_bao' in r, True)
    ck('PT22 kỳ vọng', g('ton_that_khi_hau')['tong_ky_vong'], 12025); r = g('can_bang_nuoc'); ck('PT24 thiếu 0,6', r['thieu_hut_lon_nhat'], -.6, .001); ck('PT24 18 ngày', r['so_ngay_du_tru'], 17.9)
    r = g('truy_xuat'); ck('PT32 đầy đủ 1/3', r['day_du_pct'], 33.3); ck('PT32 mã V1 kéo 2 lô', r['ma_vung_anh_huong_nhieu_lo_nhat'][0][1], 2)
    r = g('pheu_thu_hoi'); ck('PT33 76%', r['thu_hoi_pct'], 75.8); ck('PT33 bước mất lớn nhất', r['lon_nhat'], 'đã báo nhưng chưa về kho')
    ck('PT40 tác động ròng', g('doi_chung')['tac_dong_rong'], .1, .001)
    for ten, f in (('bước ra lớn hơn vào', lambda: that_thoat([['a', 101]], 100)), ('mất mùa lớn hơn thiếu', lambda: hop_dong(100, 90, 20)), ('diện tích bằng 0', lambda: nang_suat([['a', 1, 14, 0]]))):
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
    except (LoiDuLieu, TypeError, json.JSONDecodeError, OSError) as e:
        print(f'Lỗi: {e}\nCách dùng: {a[0]}{inspect.signature(LENH[a[0]])}'); return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
