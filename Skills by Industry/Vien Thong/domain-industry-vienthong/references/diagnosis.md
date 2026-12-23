# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc đào sâu nhầm nhánh. Tên trong ngoặc như `roi_mang` là lệnh của `scripts/telco_metrics.py`.

Mục lục: 1 Thuê bao tăng mà doanh thu dịch vụ không tăng · 2 Rời mạng tăng · 3 ARPU giảm · 4 Phủ 5G cao mà khách vẫn phàn nàn chậm · 5 Tốc độ Ookla tụt hạng · 6 Một khu vực tắc nghẽn · 7 Chi đầu tư cao mà doanh thu không theo · 8 Thu hút thuê bao mới tốn kém · 9 NPS giảm · 10 Khiếu nại kỹ thuật tăng, sửa phải quay lại · 11 Doanh thu chuyển vùng, kết nối giảm · 12 Mobile Money nhiều tài khoản mà ít giao dịch · 13 Chi phí điện mạng lưới tăng · 14 Hai phòng ban báo hai con số

## 1. Thuê bao tăng mà doanh thu dịch vụ không tăng

1. Tách doanh thu dịch vụ thành thuê bao hoạt động bình quân và ARPU (`arpu`, PT 25, 26).
2. Thuê bao tăng ở nhóm giá trị thấp, SIM khuyến mại, IoT → tách theo loại thuê bao và gói (`gia_luong_co_cau`, PT 21).
3. ARPU giảm do chuyển sang gói rẻ hơn hoặc giá trên GB giảm → mục 3.

## 2. Rời mạng tăng

1. Kiểm tra số dư thuê bao (`roi_mang`): lệch khác 0 là có chuyển trạng thái chưa tính, không phải rời thật.
2. Tách trả trước và trả sau, chủ động (chuyển mạng giữ số) và thụ động (không nạp) (PT 24).
3. Đặt rời mạng cạnh chất lượng mạng tại ô của thuê bao (PT 01, 05), thay đổi giá gói (PT 18) và khiếu nại (PT 28) để tìm nhánh nào đi cùng.
4. Đánh giá chiến dịch giữ chân bằng nhóm đối chứng (`doi_chung`).

## 3. ARPU giảm

1. ARPU tính trên thuê bao hoạt động và doanh thu dịch vụ, không phải doanh thu hợp nhất (`conventions.md` mục 1).
2. Tách giá, lượng, cơ cấu gói (`gia_luong_co_cau`); so giá thực dùng trên GB giữa các gói (`gia_gb`, PT 18).
3. Mẫu số tăng do thuê bao mới giá trị thấp → ARPU giảm nhưng doanh thu có thể vẫn tăng; xem cả hai.

## 4. Phủ 5G cao mà khách vẫn phàn nàn chậm

1. Đặt vùng phủ dân số cạnh thời gian trên 5G và tốc độ trải nghiệm (`phu_song`, PT 01, 03, 05); không vẽ chung một trục.
2. Thiết bị chưa hỗ trợ 5G hoặc gói chưa mở 5G → tỷ lệ chấp nhận 5G trên thuê bao có thiết bị tương thích (PT 03).
3. Chậm trong nhà mà ngoài trời ổn → vùng phủ trong nhà, Wi-Fi tại nhà (PT 29), trạm nhỏ (PT 10).

## 5. Tốc độ Ookla tụt hạng một tháng

1. Xem xu hướng ba đến sáu tháng; Ookla dựa trên lần đo chủ động nên dao động theo tháng (PT 05).
2. Đối chiếu đo kiểm nội bộ cùng giờ, cùng địa bàn; tụt thật thì sang mục 6.

## 6. Một khu vực tắc nghẽn giờ cao điểm

1. Tính mức sử dụng tài nguyên giờ cao điểm và số tháng tới ngưỡng nâng cấp (`tac_nghen`, PT 02, 07).
2. Lưu lượng tăng do video → bộ nhớ đệm, CDN (PT 08, 22); do mật độ người dùng → trạm nhỏ (PT 10).
3. Thiếu phổ tần ở băng phù hợp → PT 02, 37 trước khi đầu tư thêm trạm.

## 7. Chi đầu tư cao mà doanh thu không theo

1. Tính chi đầu tư trên doanh thu (`dau_tu_nang_luong`, PT 04) và so theo hạng mục, địa bàn.
2. Đầu tư vào vùng phủ đã cao, ít người dùng → xếp ưu tiên theo lưu lượng, rời mạng, doanh thu tiềm năng của ô.
3. Cân nhắc chia sẻ hạ tầng (`chia_se_ha_tang`, PT 09) và NPV từng dự án (`dau_tu`).

## 8. Thu hút thuê bao mới tốn kém

1. Tính SAC, LTV theo biên gộp và tháng hoàn vốn (`ltv_sac`, PT 27).
2. Tách theo kênh bán và ưu đãi; kênh có SAC thấp nhưng rời mạng sớm cho LTV thấp.
3. Thuê bao rời trong 90 ngày đầu cao → chất lượng kênh, SIM ảo, ưu đãi kích hoạt (PT 24, 26).

## 9. NPS giảm

1. Kiểm tra sai số trước (`nps`): mẫu nhỏ thì thay đổi vài điểm có thể chưa có ý nghĩa.
2. Tách theo hành trình (mạng, cước, chăm sóc, cửa hàng) và nhóm thuê bao (PT 28).
3. Đặt cạnh chất lượng mạng tại ô và khiếu nại (`pareto`), PT 01, 33.

## 10. Khiếu nại kỹ thuật tăng, sửa phải quay lại nhiều

1. Tính sửa đúng lần đầu và đúng hẹn (`hien_truong`, PT 33).
2. Xếp hạng nguyên nhân (`pareto`): thiết bị đầu cuối và Wi-Fi trong nhà (PT 29), cáp quang (PT 06), thiếu vật tư (PT 34).
3. So theo đội, địa bàn; khoảng cách lớn giữa các đội là vấn đề quy trình, đào tạo.

## 11. Doanh thu chuyển vùng hoặc kết nối giảm

1. Tách lượng (khách đến, thuê bao đi) và đơn giá theo đối tác (PT 30, 31).
2. Khách dùng ứng dụng OTT, eSIM du lịch thay chuyển vùng → so lượng khách quốc tế đến với số thuê bao chuyển vùng.
3. Đối soát lệch với đối tác → chi phí kết cuối và tranh chấp (PT 31).

## 12. Mobile Money nhiều tài khoản mà ít giao dịch

1. Tính tỷ lệ hoạt động 30 ngày trên tài khoản đã đăng ký (PT 20).
2. Phễu từ đăng ký, xác thực, nạp tiền tới giao dịch đầu tiên; tìm bước rơi nhiều nhất.
3. Đối chiếu hạn mức và quy định hiện hành trước khi đề xuất sản phẩm.

## 13. Chi phí điện mạng lưới tăng

1. Tách giá điện và lượng điện; tính kWh trên TB lưu lượng (`dau_tu_nang_luong`, PT 46).
2. Lượng tăng nhanh hơn lưu lượng → thiết bị cũ, trạm chạy liên tục ở giờ thấp điểm.
3. Đánh giá giải pháp tiết kiệm bằng nhóm trạm đối chứng (`doi_chung`).

## 14. Hai phòng ban báo hai con số cho cùng một chỉ số

1. Đối chiếu định nghĩa ở `conventions.md` mục 1: thuê bao, doanh thu, vùng phủ, địa bàn.
2. Kiểm tra nguồn: tính cước, quản lý khách hàng, kế toán khác nhau ở thời điểm ghi nhận và trạng thái thuê bao.
3. Chốt một định nghĩa có người chịu trách nhiệm, ghi vào từ điển chỉ số trước khi dựng tiếp báo cáo.
