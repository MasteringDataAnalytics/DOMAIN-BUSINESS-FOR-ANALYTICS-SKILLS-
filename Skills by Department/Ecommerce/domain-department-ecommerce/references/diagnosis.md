# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc đào sâu nhầm nhánh. Tên trong ngoặc như `lai_moi_don` là lệnh của `scripts/ecom_metrics.py`.

Mục lục: 1 GMV tăng mà không thấy lãi · 2 Lượt xem tăng mà đơn không tăng · 3 GMV giảm · 4 ROAS đẹp mà lãi không tăng · 5 Phí sàn ăn mòn lợi nhuận · 6 Bán trên sàn A lãi, sàn B lỗ · 7 Tỷ lệ hủy đơn tăng · 8 Hoàn hàng tăng · 9 Giao thất bại nhiều, chi phí giao tăng · 10 Đơn xử lý chậm, gian hàng bị phạt · 11 Khách mới nhiều mà không quay lại · 12 Đợt ngày đôi GMV cao mà cả tháng không hơn · 13 Livestream, KOC đông người xem mà ít đơn · 14 Thiếu tiền dù sàn báo doanh số tốt · 15 Hai phòng ban báo hai con số

## 1. GMV tăng mà không thấy lãi

1. Dựng cầu nối GMV → NMV → doanh thu ròng (`gmv_doanh_thu_rong`, PT 05): phần mất ở hủy, hoàn, voucher người bán chịu hay phí sàn.
2. Tính lãi đóng góp mỗi đơn theo nhóm giá trị đơn (`lai_moi_don`, PT 37); đơn nhỏ thường lỗ vì phí cố định mỗi đơn, đóng gói và giao hàng.
3. Lãi theo mã hàng sau toàn bộ chi phí (PT 38): tăng trưởng đến từ mã biên thấp thì GMV tăng kéo lãi đi xuống.

## 2. Lượt xem tăng mà đơn không tăng

1. Tính chuyển đổi từng bước (`pheu`, PT 01) và tìm bước rơi nhiều nhất.
2. Rơi ở xem sản phẩm → thêm giỏ: giá, hình, mô tả, đánh giá (PT 04, 32, 33).
3. Rơi ở thanh toán: phí giao, thời gian giao dự kiến, phương thức thanh toán, mã giảm giá không áp được (PT 03).
4. Lượt xem mới đến từ kênh chất lượng thấp → tách theo kênh và thiết bị (PT 02).

## 3. GMV giảm

1. Tách GMV thành số đơn và AOV, AOV thành giá và số sản phẩm mỗi đơn (`phan_ra_gmv`, PT 06).
2. Số đơn giảm → phễu (mục 2), hết hàng trên sàn (PT 23), điểm sức khỏe gian hàng bị giảm hiển thị (PT 20).
3. AOV giảm → cơ cấu sang ngành hàng, phân khúc giá thấp (`gia_luong_co_cau`, PT 07).
4. So với thị phần và mùa vụ của ngành hàng trước khi kết luận là vấn đề riêng (`chi_so_mua_vu`).

## 4. ROAS đẹp mà lãi không tăng

1. Tính lại ROAS trên doanh thu sau hủy, hoàn và so với ROAS hòa vốn (`roas`, PT 13).
2. Phần lớn đơn từ quảng cáo là khách cũ hoặc tìm theo tên thương hiệu → tách từ khóa thương hiệu, đo bằng nhóm đối chứng (`doi_chung`).
3. Gộp CAC theo kênh gồm voucher, affiliate (PT 14) và so với LTV (`ltv_cac`, PT 11).

## 5. Phí sàn ăn mòn lợi nhuận

1. Tính take rate thực tế từ báo cáo đối soát theo tháng và sàn (`take_rate`, PT 17); tách từng loại phí.
2. Mô phỏng biểu phí mới trên cơ cấu đơn thật (PT 19): phí cố định mỗi đơn đánh mạnh vào đơn giá trị thấp.
3. Hành động: tăng AOV bằng combo, điều chỉnh giá theo sàn, chuyển một phần khách sang kênh riêng (PT 18).

## 6. Bán trên sàn A lãi, sàn B lỗ

1. So lãi đóng góp mỗi đơn theo sàn với cùng định nghĩa chi phí (`lai_moi_don`, PT 18).
2. Khác nhau ở take rate (PT 17), tỷ lệ hoàn (PT 30), chi phí quảng cáo (PT 13) hay cơ cấu mã hàng (PT 07).
3. Tính cả chi phí cố định của gian hàng (nhân sự, công cụ) trước khi quyết định rút khỏi sàn.

## 7. Tỷ lệ hủy đơn tăng

1. Xếp hạng lý do hủy và tách lỗi do người bán (hết hàng, chậm xử lý) với khách đổi ý (`pareto`, PT 29).
2. Hủy do hết hàng → đồng bộ tồn kho đa sàn (PT 23); hủy do chờ lâu → thời gian xử lý (PT 21).
3. Khách đổi ý tăng sau đợt voucher sâu → đặt nhiều rồi hủy; xem cạnh voucher (PT 34).

## 8. Hoàn hàng tăng

1. Tỷ lệ hoàn theo mã hàng và lý do (`pareto`, PT 30); tìm mã có tỷ lệ cao bất thường.
2. Lý do "không đúng mô tả" → nội dung trang sản phẩm, kích cỡ (PT 04); "hàng lỗi, sai hàng" → kiểm hàng và lấy hàng (PT 22).
3. Tính chi phí hoàn đầy đủ: cước hai chiều, hàng không bán lại được, phí sàn không hoàn (PT 31).

## 9. Giao thất bại nhiều, chi phí giao tăng

1. Tính chi phí giao thực tế mỗi đơn thành công gồm giao thất bại và hoàn (`giao_hang`, PT 25, 26).
2. So hãng vận chuyển theo vùng, cùng loại đơn (PT 27); tỷ lệ thất bại khác nhau theo vùng.
3. Đơn COD giá trị cao, khách mới chiếm phần lớn đơn thất bại → xác nhận đơn, khuyến khích thanh toán trước (PT 28).

## 10. Đơn xử lý chậm, gian hàng bị phạt

1. Đo thời gian từ đặt đơn tới bàn giao vận chuyển theo giờ đặt và ca kho (PT 21).
2. Chậm vào ngày đôi → năng lực kho, nhân sự thời vụ (PT 36); chậm hằng ngày → quy trình lấy hàng, vị trí kho (PT 22).
3. Theo dõi điểm sức khỏe gian hàng và các chỉ số sàn tính phạt (PT 20).

## 11. Khách mới nhiều mà không quay lại

1. Giữ chân theo cohort tháng mua đầu (`cohort`, PT 09) và tách theo kênh thu hút.
2. Khách từ voucher sâu, livestream giá sốc quay lại ít → so LTV theo kênh (`ltv_cac`, PT 11).
3. Phân khúc RFM (`rfm`, PT 12) để biết nhóm nào đáng giữ, chăm sóc sau mua theo nhóm.

## 12. Đợt ngày đôi GMV cao mà cả tháng không hơn

1. Đo cả cửa sổ 7 ngày trước và sau, so với cùng cửa sổ không sale (PT 35).
2. Trừ mua dồn, ăn mòn mã khác, rồi tính lãi tăng thêm sau voucher, quảng cáo, phí sàn và hoàn.
3. Dự báo nhu cầu cho đợt sau theo mã hàng (PT 36) để tránh hết hàng hoặc tồn sau sale.

## 13. Livestream, KOC đông người xem mà ít đơn

1. Tính đơn và GMV trên mỗi nghìn người xem, tỷ lệ hủy, hoàn của đơn từ phiên (PT 16, 15).
2. Tách theo khung giờ, người dẫn, mã hàng giới thiệu; đơn thực tế sau hủy và hoàn mới là căn cứ.
3. Tính lãi sau hoa hồng KOC, affiliate và voucher riêng của phiên.

## 14. Thiếu tiền dù sàn báo doanh số tốt

1. Tính số ngày tiền nằm ở sàn và hãng vận chuyển (`doi_soat`, PT 39).
2. Đối soát tiền COD và phí với sàn theo đơn (PT 28, 39); tìm khoản lệch, đơn chưa về tiền.
3. Tồn kho tăng trước mùa sale (PT 23) và thuế khấu trừ trên sàn (PT 40) cũng làm tiền về ít hơn doanh số.

## 15. Hai phòng ban báo hai con số cho cùng một chỉ số

1. Đối chiếu định nghĩa ở `conventions.md` mục 1: GMV, NMV hay doanh thu ròng; đơn đặt hay giao thành công.
2. Kiểm tra nguồn: trung tâm người bán (theo ngày đặt), đối soát (theo kỳ tiền về), kế toán (theo hóa đơn) lệch nhau ở cuối kỳ.
3. Chốt một định nghĩa có người chịu trách nhiệm, ghi vào từ điển chỉ số trước khi dựng tiếp báo cáo.
