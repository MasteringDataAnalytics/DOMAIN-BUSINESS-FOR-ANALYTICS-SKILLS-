---
name: domain-industry-thuongmaidientu
description: 'Kiến thức domain ngành Thương mại điện tử Việt Nam (Domain-Industry_Thuongmaidientu) - 40 phân tích dữ liệu cho người bán và doanh nghiệp bán hàng online, 10 nhóm: phễu chuyển đổi, GMV và doanh thu ròng, khách hàng và giữ chân, quảng cáo, KOC, affiliate, livestream, đa sàn và phí sàn, tồn kho và hoàn tất đơn, giao hàng chặng cuối và COD, hủy đơn và hoàn trả, giá và mùa sale, kinh tế đơn vị và tuân thủ; kèm cây chỉ số, công thức, chẩn đoán theo triệu chứng, bối cảnh 2025-2027 và công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về gian hàng Shopee, TikTok Shop, Lazada, website bán hàng, kể cả khi không nhắc tên skill - GMV, NMV, AOV, tỷ lệ chuyển đổi, bỏ giỏ, cohort, LTV/CAC, RFM, ROAS, ACOS, take rate, phí sàn, chi phí hoàn tất đơn, cước giao hàng, giao thất bại, COD, đối soát, hủy đơn, hoàn hàng, voucher, ngày đôi 9.9 11.11 12.12, lãi mỗi đơn, thuế khấu trừ trên sàn; câu như "GMV tăng mà không thấy lãi". Không dùng cho chuỗi cửa hàng truyền thống (dùng skill bán lẻ) hay để dựng ebook PDF.'
---

# Domain-Industry_Thuongmaidientu

Giúp Data Analyst và Business User ở doanh nghiệp bán hàng online đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động cụ thể ở gian hàng, quảng cáo, kho, vận chuyển hay tài chính. Nền tảng là 40 phân tích (PT 01-40) chia 10 nhóm, do Mastering Data Analytics (MDA) biên soạn cho bối cảnh Việt Nam, với số liệu có nguồn đến 12/2026.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm loãng câu trả lời. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("GMV tăng mà không thấy lãi") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, tham chiếu Việt Nam, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `J.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, hệ thống, so sánh, chọn biểu đồ, lộ trình, thuật ngữ | `references/conventions.md` |
| Thị trường, sàn, phí, vận chuyển, quy định, số liệu vênh, khoảng trống dữ liệu | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/ecom_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Lưu lượng và phễu chuyển đổi | 01-04 | Phễu theo bước, chuyển đổi theo kênh và thiết bị, bỏ giỏ, tìm kiếm và trang sản phẩm |
| B. GMV, giá trị đơn và doanh thu ròng | 05-08 | Cầu nối GMV, NMV, doanh thu ròng; phân rã tăng trưởng; cơ cấu ngành hàng và giá; Pareto mã hàng |
| C. Khách hàng và giữ chân | 09-12 | Cohort, tần suất mua lại, LTV/CAC, RFM |
| D. Quảng cáo, KOC, affiliate, livestream | 13-16 | ROAS và ACOS, CAC theo kênh, KOC và affiliate, phiên livestream |
| E. Đa sàn và phí sàn | 17-20 | Take rate thực tế, lãi theo sàn và kênh riêng, mô phỏng biểu phí, sức khỏe gian hàng |
| F. Tồn kho và hoàn tất đơn | 21-24 | Thời gian xử lý đơn, chính xác lấy hàng, vòng quay tồn và hết hàng, chi phí hoàn tất |
| G. Giao hàng chặng cuối và COD | 25-28 | Chi phí giao mỗi đơn, giao thành công lần đầu, so sánh hãng vận chuyển, rủi ro COD và đối soát |
| H. Hủy đơn, hoàn trả, khiếu nại | 29-32 | Hủy theo nguyên nhân, hoàn trả theo mã hàng và lý do, chi phí hoàn, khiếu nại và đánh giá xấu |
| I. Giá, khuyến mãi, mùa sale | 33-36 | Co giãn giá và chỉ số giá, voucher, hậu kiểm ngày đôi, dự báo nhu cầu mùa sale |
| J. Kinh tế đơn vị, dòng tiền, tuân thủ | 37-40 | Lãi đóng góp mỗi đơn, lãi theo mã hàng, chu kỳ đối soát với sàn, doanh thu đa kênh và thuế |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("báo cáo doanh số tháng 11") thành câu hỏi ("đợt 11.11 tăng GMV 3 lần nhưng có lãi không sau phí sàn, voucher, quảng cáo và hoàn hàng?"). Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa.** Ba chỗ hay lệch nhất: GMV hay NMV hay doanh thu ròng (trước hay sau hủy, hoàn, voucher người bán chịu); đơn đặt hay đơn giao thành công; chi phí của đơn tính đến đâu (phí sàn, quảng cáo, affiliate, vận chuyển, hoàn, COD). Sai một trong ba thì mọi kết luận phía sau đều sai, nên kiểm tra kể cả khi người dùng không hỏi. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Đơn trùng giữa OMS và file xuất từ sàn, đơn đổi trạng thái sau ngày xuất, phí sàn ghi ở báo cáo đối soát khác kỳ với đơn, mã hàng khác nhau giữa các sàn cho cùng sản phẩm. Báo số dòng bị loại và lý do, đừng lặng lẽ bỏ.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc**: cùng kỳ có cùng ngày đôi, kế hoạch, sàn khác, hoặc nhóm đối chứng, và nói rõ đang dùng mốc nào.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc, có người phụ trách (vận hành gian hàng, quảng cáo, kho, vận chuyển, chăm sóc khách hàng, tài chính) và thời điểm, kèm chỉ số theo dõi.

## Công cụ tính

```bash
python3 scripts/ecom_metrics.py list        # mọi lệnh kèm ví dụ đầu vào
python3 scripts/ecom_metrics.py lai_moi_don '{"gia_ban":250000,"gia_von":120000,"phi_san_phan_tram":18,"phi_co_dinh_don":3000,"quang_cao_moi_don":20000,"van_chuyen_nguoi_ban_chiu":8000,"dong_goi":4000,"ty_le_hoan_phan_tram":6,"chi_phi_moi_don_hoan":35000}'
```

| Lệnh | Dùng cho |
|---|---|
| `pheu`, `gmv_doanh_thu_rong`, `phan_ra_gmv` | Chuyển đổi từng bước và bước rơi nhiều nhất; cầu nối GMV tới doanh thu ròng; tách tăng GMV thành số đơn và AOV |
| `cohort`, `ltv_cac`, `rfm` | Giữ chân theo tháng mua đầu; LTV theo lãi gộp so với CAC; phân khúc theo lần mua gần nhất, tần suất, giá trị |
| `roas`, `take_rate`, `lai_moi_don` | ROAS, ACOS và ROAS hòa vốn; phí sàn thực tế trên GMV; lãi đóng góp mỗi đơn sau mọi chi phí |
| `giao_hang`, `doi_soat` | Chi phí giao thực tế gồm giao thất bại và hoàn; số ngày tiền nằm ở sàn và hãng vận chuyển |
| `gia_luong_co_cau`, `pareto`, `doi_chung`, `chi_so_mua_vu` | Tách giá, lượng, cơ cấu; xếp hạng lý do hủy, hoàn; hiệu quả voucher so với đối chứng; mùa vụ |

Script báo lỗi khi đầu vào vô lý (đơn đặt nhiều hơn lượt thanh toán ở bước trước, tỷ lệ ngoài 0-100%). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra.

## Những lỗi làm hỏng một bài phân tích thương mại điện tử

- **Báo GMV như doanh thu.** GMV còn hủy, hoàn, voucher người bán chịu và phí sàn; doanh thu ròng có thể chỉ bằng một phần.
- **Đo ROAS trên GMV đặt hàng.** Đơn hủy và hoàn làm ROAS đẹp hơn thực tế; so ROAS với ROAS hòa vốn tính từ biên lãi mỗi đơn.
- **Lấy biểu phí niêm yết làm chi phí sàn.** Phí xử lý giao dịch, hoa hồng theo ngành, phí voucher, phí hạ tầng mỗi đơn cộng lại; tự đo take rate thực tế hằng tháng từ báo cáo đối soát.
- **Coi đơn giao thất bại là chuyện của hãng vận chuyển.** Người bán vẫn chịu cước chiều về, hàng hỏng và tiền COD nằm lâu.
- **Đọc đợt ngày đôi chỉ bằng GMV trong ngày.** Trừ phần khách mua dồn trước và mua ít đi sau, phần ăn mòn mã khác, voucher và quảng cáo.
- **So hai nguồn dữ liệu thị trường trên cùng một trục.** Metric (doanh số 4 sàn) và YouNet ECI (GMV) tăng khác nhau vì khác cách thu thập; quy mô thị trường khác nhau theo Bộ Công Thương, VECOM, e-Conomy SEA.
- **Áp tỷ lệ chuyển đổi, bỏ giỏ toàn cầu như chuẩn Việt Nam.** Chưa có số công khai theo ngành cho Việt Nam.

## Trung thực với con số

- **"Công ty Thương mại điện tử Minh Họa" là doanh nghiệp giả định.** Không lấy số ví dụ làm số của người dùng, làm trung bình ngành hay làm ngưỡng chuẩn.
- **Nhiều chỉ số chưa ai công bố cho Việt Nam**: tỷ lệ chuyển đổi và bỏ giỏ theo ngành, CAC, ROAS, giữ chân, LTV, chi phí hoàn tất đơn, tỷ lệ giao thành công lần đầu, tỷ lệ hủy và hoàn theo ngành, lãi mỗi đơn. Được hỏi "trung bình ngành" thì nói thẳng là chưa có, chỉ cách tự đo và chỉ số thay thế có nguồn ở `vietnam-context.md`.
- **Biểu phí sàn và quy định đổi nhanh.** Số chốt ở 12/2026; tra lại trang chính sách người bán và văn bản gốc trước khi dùng cho báo cáo hoặc nội dung công khai.
- **Pháp lý và thuế là thông tin tham khảo**, không phải tư vấn. Với thương mại điện tử, livestream, KOL, KOC, khuyến mại, thuế khấu trừ trên sàn, hàng nhập khẩu qua sàn, kèm khuyến nghị xác nhận tại văn bản gốc.
- **Dữ liệu người mua là dữ liệu cá nhân.** File có tên, số điện thoại, địa chỉ thì không chép lại trong kết quả; dùng mã đơn, mã khách.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Lãi mỗi đơn âm ở nhóm đơn dưới 150 nghìn đồng"), ghi định nghĩa đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, thời điểm, chỉ số theo dõi.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (chủ shop, vận hành gian hàng, quảng cáo, kho và vận chuyển, chăm sóc khách hàng, tài chính), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và nguồn (trung tâm người bán, OMS, đối soát) cho từng chỉ số, bộ lọc chính là sàn, ngành hàng, mã hàng và chiến dịch.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (lượt xem × chuyển đổi × AOV bằng GMV, GMV trừ các khoản bằng doanh thu ròng), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
