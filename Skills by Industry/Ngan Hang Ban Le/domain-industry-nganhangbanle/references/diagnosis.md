# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc đào sâu nhầm nhánh. Tên trong ngoặc như `gia_luong_co_cau` là lệnh của `scripts/bank_metrics.py`.

Mục lục: 1 Dư nợ tăng, lợi nhuận giảm · 2 NIM giảm · 3 Nợ xấu tăng · 4 Chi phí dự phòng tăng đột biến · 5 CIR tăng · 6 Tiền gửi giảm, CASA giảm · 7 Khách mở tài khoản nhiều mà ít hoạt động · 8 Bán chéo thấp · 9 NPS giảm · 10 Gian lận tăng hoặc khách phàn nàn bị chặn · 11 Trả trước hạn tăng · 12 Thu nhập phí giảm · 13 Chi nhánh lỗ · 14 Phê duyệt vay chậm · 15 CAR sát ngưỡng · 16 Hai phòng ban báo hai con số

## 1. Dư nợ tăng nhưng lợi nhuận giảm

1. Chẻ ROE (`roe_tree`) cho hai kỳ; xem dòng nào kéo xuống: NII, phí, chi phí hoạt động hay dự phòng.
2. NII tăng chậm hơn dư nợ → NIM giảm: sang mục 2.
3. Dự phòng tăng → sang mục 3, 4. Chi phí hoạt động tăng → mục 5.
4. Tách thay đổi thu lãi theo sản phẩm thành **lãi suất, khối lượng, cơ cấu** (`gia_luong_co_cau`): tăng trưởng dồn vào sản phẩm biên thấp (vay mua nhà ưu đãi, khách hàng lớn) là nguyên nhân phổ biến (PT 13, 34).

## 2. NIM giảm

1. Tính NIM theo số dư bình quân, không theo cuối kỳ (`nim`). Một phần "giảm" biến mất ở bước này khi dư nợ dồn vào cuối kỳ.
2. Tách lợi suất tài sản và chi phí vốn. Chi phí vốn tăng → CASA giảm hoặc huy động kỳ hạn dài lãi cao (`casa`, PT 36).
3. Lợi suất tài sản giảm → gói ưu đãi, cạnh tranh giá (PT 34), cơ cấu sản phẩm (`gia_luong_co_cau`), hoặc tài sản định giá lại nhanh hơn nợ khi lãi suất giảm (`repricing_gap`, PT 33).

## 3. Tỷ lệ nợ xấu tăng

1. Kiểm phạm vi và mẫu số: nội bảng hay gồm ngoại bảng, dư nợ tăng hay giảm. Mẫu số giảm (thu hẹp cho vay) cũng làm tỷ lệ tăng.
2. Xem theo vintage và roll rate (`roll_rate`): **khoản vay mới** xấu nhanh → tiêu chuẩn thẩm định (PT 23); **khoản cũ** chuyển nhóm → môi trường kinh tế, ngành (PT 16), lãi thả nổi (PT 17).
3. Tập trung ở một sản phẩm, kênh hay đối tác → PT 13, 28. Tập trung ở khoản hết ưu đãi lãi suất → tính DTI theo lãi thả nổi (`ltv_dti`).

## 4. Chi phí dự phòng tăng đột biến

1. Tính lại dự phòng yêu cầu theo 5 nhóm nợ (`du_phong`) và so với số đã trích: tăng do nợ chuyển nhóm hay do giảm giá trị tài sản bảo đảm được khấu trừ.
2. Một vài khoản lớn chiếm phần lớn → `pareto`, PT 16. Rải đều → chất lượng danh mục, PT 19, 21.

## 5. CIR tăng

1. Tách tử số và mẫu số: chi phí tăng hay thu nhập hoạt động giảm. CIR tăng vì TOI giảm thì vấn đề nằm ở mục 2, 12 chứ không ở chi phí.
2. Chi phí tăng → chẻ theo nhân sự, chi nhánh, công nghệ, tuân thủ (PT 24, 25, 27). Đầu tư công nghệ thường làm CIR tăng trước rồi mới giảm; đọc theo nhiều kỳ.

## 6. Tiền gửi hoặc CASA giảm

1. Tách số dư thành số khách nhân số dư bình quân mỗi khách (PT 36). Mất khách khác hẳn khách rút bớt.
2. Khách rút sang kỳ hạn dài trong ngân hàng → cơ cấu, không phải mất tiền; rút ra ngoài → so lãi suất đối thủ, kênh thanh toán (PT 39).
3. CASA giảm mùa vụ (cuối năm, Tết) → `chi_so_mua_vu` trước khi kết luận.

## 7. Mở mới nhiều mà ít khách hoạt động

1. Đo tỷ lệ hoạt động 90 ngày theo nhóm mở cùng tháng và theo kênh mở (`tham_nhap`, PT 10).
2. Kênh mở qua đối tác, chiến dịch thưởng thường cho tỷ lệ ngủ đông cao; tính CAC trên khách hoạt động, không trên tài khoản mở (`clv_cac`, PT 04).

## 8. Bán chéo thấp hoặc không tăng

1. Đo số sản phẩm mỗi khách hoạt động, không mỗi khách đăng ký (`tham_nhap`, PT 03).
2. Phễu chiến dịch (`pheu`): rơi ở bước nhận ưu đãi → nhắm sai phân khúc (PT 01, 40); rơi ở bước mua → sản phẩm, giá, quy trình.
3. Đo doanh thu tăng thêm so với nhóm đối chứng không nhận ưu đãi, không đếm số tin đã gửi.

## 9. NPS giảm

1. Kiểm cỡ mẫu và sai số (`nps`): giảm 3 điểm với 400 phản hồi thường nằm trong sai số.
2. Tách theo điểm chạm, kênh, phân khúc (PT 02, 05). Đặt cạnh thời gian xử lý khiếu nại (PT 12) và sự cố ứng dụng (PT 30, 32).

## 10. Gian lận tăng, hoặc khách phàn nàn bị chặn giao dịch

1. Tính độ chính xác cảnh báo, tỷ lệ phát hiện và báo nhầm (`gian_lan`, PT 22). Siết ngưỡng làm giảm gian lận lọt nhưng tăng báo nhầm và khiếu nại.
2. Gian lận dồn vào một kiểu (chiếm tài khoản, lừa đảo chuyển khoản) → xác thực, sinh trắc học (PT 31).

## 11. Trả trước hạn tăng

1. Tính SMM, CPR theo sản phẩm và vintage (`tra_truoc_han`, PT 43).
2. Tăng ở khoản hết ưu đãi lãi suất → khách tái cấp vốn ở nơi khác; so lãi thả nổi với lãi chào mới của thị trường (PT 34).

## 12. Thu nhập phí giảm

1. Tách theo loại phí (`pareto`, PT 38): bảo hiểm, thanh toán, thẻ, ngoại hối.
2. Phí bảo hiểm giảm sau siết quy định bán kèm → không phải lỗi bán hàng; xem lại cơ cấu nguồn thu. Phí thanh toán giảm do miễn phí chuyển khoản → đo thu nhập trên khách thay vì trên giao dịch (PT 39).

## 13. Chi nhánh lỗ

1. Tính lợi nhuận chi nhánh có ghi nhận đúng giá vốn điều chuyển nội bộ (FTP, Funds Transfer Pricing) cho tiền gửi huy động (PT 27). Thiếu FTP thì chi nhánh huy động giỏi trông lỗ.
2. So lưu lượng giao dịch tại quầy với kênh số trong cùng địa bàn (PT 28, 30) trước khi đề xuất đóng, gộp.

## 14. Phê duyệt vay chậm

1. Đo thời gian từng bước (`pheu` theo số hồ sơ và thời gian, PT 23): bổ sung hồ sơ, định giá tài sản, phê duyệt.
2. Bước định giá chậm ở một khu vực → nguồn lực định giá; bổ sung hồ sơ nhiều → danh mục hồ sơ đầu vào chưa rõ.

## 15. CAR sát ngưỡng

1. Tính CET1, vốn cấp 1, CAR so với ngưỡng cộng bộ đệm của năm (`car`, PT 26).
2. RWA tăng nhanh hơn vốn → cơ cấu danh mục có hệ số rủi ro cao (vay mua nhà LTV cao theo Thông tư 14/2025, PT 14, 17).

## 16. Hai phòng ban báo hai con số

Kiểm theo thứ tự: số dư cuối kỳ hay bình quân; phạm vi pháp nhân (riêng lẻ hay hợp nhất); nội bảng hay gồm ngoại bảng; ngày chốt; định nghĩa khách hoạt động; giao dịch nội bộ có bị loại không. Ghi định nghĩa đã chốt vào từ điển chỉ số (`conventions.md` mục 1).
