# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau. Tên trong ngoặc như `hap_thu` là lệnh của `scripts/realestate_metrics.py`.

Mục lục: 1 Bán được nhiều mà thiếu tiền · 2 Doanh số tăng mà doanh thu, lợi nhuận giảm · 3 Tốc độ bán chậm lại · 4 Giá bình quân giảm · 5 Chiết khấu tăng mà không bán thêm · 6 Tồn kho tăng · 7 Hủy hợp đồng tăng · 8 Công nợ khách hàng quá hạn tăng · 9 IRR dự án thấp hơn kế hoạch · 10 Chi phí xây dựng vượt dự toán · 11 Dự án chậm mở bán · 12 Lấp đầy giảm hoặc giá thuê giảm · 13 Giá trị tài sản cho thuê giảm · 14 Khách sạn, condotel không đủ trả cam kết · 15 Áp lực đáo hạn trái phiếu, nợ vay · 16 Ngân hàng siết cho vay dự án · 17 Hai phòng ban báo hai con số

## 1. Bán được nhiều mà dòng tiền vẫn âm

1. Tách doanh số ký mới, tiền thu được theo tiến độ và doanh thu bàn giao (PT 19, 24). Bán nhiều nhưng lịch thanh toán giãn, đặt cọc tối đa 5% → tiền về chậm hơn doanh số nhiều quý (`gia_thuc_thu` cho hiện giá lịch thanh toán).
2. Đặt dòng tiền thu cạnh lịch chi xây dựng và lịch đáo hạn nợ (`dao_han_no`, PT 34, 36).
3. Tỷ lệ thu đúng hạn giảm → mục 8.

## 2. Doanh số tăng mà doanh thu hoặc lợi nhuận giảm

1. Doanh thu ghi nhận khi bàn giao: đặt doanh số các năm trước cạnh tiến độ bàn giao năm nay (PT 19).
2. Lợi nhuận kỳ trước có khoản bất thường (chuyển nhượng dự án, lãi mua rẻ, đánh giá lại) → tách lợi nhuận cốt lõi (PT 37).
3. Biên gộp giảm → giá thực thu (mục 5), chi phí đất, xây dựng (PT 09, 21).

## 3. Tốc độ bán chậm lại

1. Tính hấp thụ trên cùng mẫu số qua các đợt (`hap_thu`, PT 13). Ghi rõ mẫu số: số mở bán trong đợt hay tổng nguồn cung.
2. Phễu khách (`pheu`, PT 18): lượt quan tâm giảm → thị trường, marketing; quan tâm giữ mà đặt cọc giảm → giá, sản phẩm, điều kiện vay (PT 14, 25).
3. So với nguồn cung cạnh tranh cùng phân khúc mở bán cùng thời điểm (PT 05).

## 4. Giá bình quân giảm

1. Tách thay đổi giá bình quân thành **giá từng dự án** và **cơ cấu dự án, sản phẩm** (`gia_luong_co_cau`, PT 14). Một dự án lớn giá thấp có thể kéo bình quân xuống dù không dự án nào giảm giá.
2. Kiểm cách tính giá giữa các nguồn: thông thủy hay tim tường, có VAT hay không.

## 5. Chiết khấu tăng mà không bán thêm

1. Tính giá thực thu sau chiết khấu, quà, hỗ trợ lãi suất và hiện giá lịch thanh toán (`gia_thuc_thu`, PT 15).
2. So tốc độ bán theo mức ưu đãi trong cùng dự án. Không đổi → rào cản nằm ở pháp lý, khả năng vay, không ở giá (PT 25, 40).

## 6. Tồn kho tăng

1. Phân biệt tồn kho thị trường (sản phẩm đủ điều kiện bán chưa bán) với hàng tồn kho kế toán (gồm quỹ đất, dở dang) (PT 16).
2. Phân bố theo tuổi (`tuoi_ton_kho`) và số tháng tồn kho ở tốc độ bán hiện tại (`hap_thu`). Tồn lâu dồn vào một loại sản phẩm → cơ cấu sản phẩm (PT 04).

## 7. Hủy hợp đồng tăng

1. Tách hủy theo đợt mở bán, kênh, đại lý và thời điểm so với mốc thanh toán lớn (PT 26, 17).
2. Hủy dồn quanh thời điểm hết ưu đãi lãi suất → khả năng chi trả theo lãi thả nổi (`kha_nang_tra`, PT 25).

## 8. Công nợ khách mua quá hạn tăng

1. Tỷ lệ thu đúng hạn và cơ cấu quá hạn theo tuổi (`thu_tien`, PT 24).
2. Quá hạn dồn vào khách vay ngân hàng chờ giải ngân → tiến độ giải ngân của ngân hàng đối tác; dồn vào khách tự trả → khả năng chi trả.

## 9. IRR dự án thấp hơn kế hoạch

1. Tính lại IRR và đỉnh vốn âm từ dòng tiền thực tế (`hieu_qua_du_an`, PT 08).
2. Thời gian kéo dài thường là nguyên nhân lớn nhất: tính chi phí vốn của chậm pháp lý (`cham_phap_ly`, PT 40) và chạy độ nhạy (`do_nhay`, PT 10).

## 10. Chi phí xây dựng vượt dự toán

1. Tách khối lượng và đơn giá (PT 21, 22). Đơn giá tăng → giá vật liệu, điều khoản điều chỉnh giá trong hợp đồng thầu; khối lượng tăng → thiết kế thay đổi, phát sinh.
2. Chậm tiến độ làm kéo dài thời gian chịu biến động giá (PT 20).

## 11. Dự án chậm mở bán

1. Đo thời gian từng bước pháp lý so với kế hoạch (PT 40), đặt cạnh mốc thi công đủ điều kiện bán (PT 20) và điều kiện bán, đặt cọc (`kiem_tra_dat_coc`, PT 41).

## 12. Lấp đầy giảm hoặc giá thuê giảm

1. Tách giá chào thuê và giá thuê hiệu dụng sau miễn tiền thuê, hỗ trợ hoàn thiện (PT 28, 29).
2. Đáo hạn hợp đồng dồn một năm (`wale`, PT 31) và nguồn cung mới cùng hạng trong khu vực.

## 13. Giá trị tài sản cho thuê giảm

1. Tách phần do NOI và phần do tỷ suất vốn hóa (`noi_cap_rate`, PT 32). NOI giữ mà giá trị giảm → cap rate thị trường tăng, không phải vận hành kém.

## 14. Khách sạn, condotel không đủ trả cam kết

1. Tách công suất phòng và giá phòng bình quân (`khach_san`, PT 33); so RevPAR với khu vực.
2. Hệ số phủ cam kết dưới 1 → cam kết lợi nhuận với người mua vượt khả năng sinh lời của tài sản.

## 15. Áp lực đáo hạn trái phiếu, nợ vay

1. Dựng lịch đáo hạn theo quý và hệ số phủ lũy kế (`dao_han_no`, PT 36); tìm quý thiếu hụt đầu tiên.
2. Đặt cạnh đòn bẩy và khả năng trả lãi (PT 35), lợi nhuận cốt lõi (PT 37).

## 16. Ngân hàng siết cho vay dự án hoặc người mua

1. Phía ngân hàng đọc LTV hiện hành, tập trung dư nợ theo chủ đầu tư và kiểm tra sức chịu đựng (`tap_trung`, PT 39). Chuẩn bị dữ liệu theo đúng các chỉ số này khi làm việc với ngân hàng.

## 17. Hai phòng ban báo hai con số

Kiểm theo thứ tự: doanh số hay doanh thu; số căn hay giá trị; có tính căn giữ chỗ, đã hủy, chuyển nhượng không; giá có VAT, phí bảo trì không; diện tích thông thủy hay tim tường; tồn kho thị trường hay kế toán; phạm vi địa lý sau sắp xếp hành chính 2025. Ghi định nghĩa đã chốt vào từ điển chỉ số (`conventions.md` mục 1).
