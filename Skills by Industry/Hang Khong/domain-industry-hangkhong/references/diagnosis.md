# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau. Tên trong ngoặc như `rask_cask` là lệnh của `scripts/airline_metrics.py`.

Mục lục: 1 Khách tăng mà lợi nhuận giảm · 2 Đường bay lỗ dù hệ số ghế cao · 3 Hệ số ghế giảm · 4 CASK tăng · 5 Chi phí nhiên liệu vượt kế hoạch · 6 Đúng giờ giảm · 7 Tàu nằm đất nhiều · 8 Giờ khai thác tàu thấp · 9 Doanh thu phụ trợ không tăng · 10 Yield giảm · 11 Chi phí điểm thưởng tăng · 12 Mùa cao điểm thiếu năng lực · 13 Đường bay mới chưa có lãi · 14 Liên danh không mang lại khách · 15 Hai phòng ban báo hai con số

## 1. Khách vận chuyển tăng nhưng lợi nhuận giảm

1. Tính chênh lệch RASK và CASK cho hai kỳ (`rask_cask`). RASK giảm → yield (mục 10) hoặc hệ số ghế (mục 3). CASK tăng → mục 4, 5.
2. Tách doanh thu thành **giá vé, số khách, cơ cấu đường bay** (`gia_luong_co_cau`): tăng trưởng dồn vào chặng ngắn, giá thấp làm yield bình quân giảm dù từng chặng giữ giá.
3. Lợi nhuận có khoản bán và thuê lại tàu ở kỳ trước → tách khỏi lợi nhuận vận tải (PT 09).

## 2. Đường bay lỗ dù hệ số ghế cao

1. So hệ số ghế thực tế với hệ số ghế hòa vốn = CASK / yield (`rask_cask`). Hệ số 88% vẫn lỗ khi hòa vốn ở 95%.
2. Tính lợi nhuận chặng hai tầng (`loi_nhuan_chang`): dương sau biến phí mà âm sau phân bổ → giữ ngắn hạn, xem lại tần suất hoặc loại tàu (PT 03).
3. Yield thấp do nhiều khách giá rẻ, khách đoàn → quản trị doanh thu (PT 22, 25).

## 3. Hệ số sử dụng ghế giảm

1. Tính toàn mạng bằng RPK/ASK (`ask_rpk`), không bình quân đơn giản các chặng.
2. ASK tăng nhanh hơn RPK → thêm tàu, thêm tần suất trước nhu cầu (PT 13); RPK giảm → nhu cầu, cạnh tranh (PT 04, 06).
3. So cùng mùa lịch bay, cùng tuần quanh Tết (`chi_so_mua_vu`).

## 4. CASK tăng

1. Tách CASK trừ nhiên liệu khỏi phần nhiên liệu (`rask_cask`).
2. Phần trừ nhiên liệu tăng → giờ khai thác tàu thấp (mục 8), MRO (PT 14), tổ bay (PT 17), phí sân bay (PT 20, 35).
3. Điều chỉnh độ dài chặng bình quân trước khi so giữa kỳ hoặc giữa hãng.

## 5. Chi phí nhiên liệu vượt kế hoạch

1. Tách giá và lượng: giá Jet A1 và tỷ giá so với lượng tiêu hao trên giờ bay (`nhien_lieu`, PT 10, 33).
2. Lượng tăng → loại tàu, tải, đường bay, thời gian chờ; giá tăng → tỷ lệ và mức phòng ngừa giá; chở thêm nhiên liệu có đúng không (`tankering`, PT 36).

## 6. Tỷ lệ đúng giờ giảm

1. Kiểm định nghĩa: cất cánh hay hạ cánh, ngưỡng 15 phút, có tính chuyến hủy không (`otp`).
2. Xếp nguyên nhân chậm (`otp` với nguyên nhân, `pareto`). "Tàu bay về muộn" chiếm phần lớn → đọc theo chuỗi vòng quay tàu: tìm chuyến đầu tiên gây chậm trong ngày (PT 15).
3. Chậm dồn vào một sân bay → slot, phục vụ mặt đất (PT 16, 19); vào một loại tàu → kỹ thuật (PT 11).

## 7. Tàu nằm đất ngoài kế hoạch nhiều

1. Tỷ lệ ngày nằm đất ngoài kế hoạch và chi phí MRO trên giờ bay (`mro`, PT 11, 14).
2. Dồn vào một dòng động cơ → nguồn cung phụ tùng, chương trình bảo dưỡng của nhà sản xuất; ghi nhận cả chi phí thuê ướt thay thế.

## 8. Giờ khai thác tàu thấp

1. Giờ block mỗi tàu mỗi ngày (`khai_thac_tau`, PT 08), tách tàu nằm đất (mục 7) khỏi tàu sẵn sàng mà không có lịch.
2. Có tàu mà không có lịch → giới hạn slot, giờ cấm bay đêm, mạng bay (PT 01, 16).

## 9. Doanh thu phụ trợ không tăng

1. Đo trên mỗi khách và cơ cấu theo loại dịch vụ (`phu_tro`, PT 23). Ghi mẫu số.
2. Phễu mua tại các điểm chạm (`pheu`): đặt chỗ trực tuyến, làm thủ tục, sân bay.

## 10. Yield giảm

1. Tách theo nhóm khách, hạng đặt chỗ và thời điểm đặt (PT 22, 25): khách đặt sớm giá thấp tăng tỷ trọng, hay giá cùng hạng giảm vì cạnh tranh.
2. Đặt cạnh trùng lặp đường bay với đối thủ (PT 06) và giá trần vé nội địa.

## 11. Chi phí điểm thưởng tăng

1. Tỷ lệ đổi, hết hạn và nghĩa vụ điểm còn lại (`diem_thuong`, PT 27). Tỷ lệ đổi tăng sau khi nới điều kiện đổi → chi phí tăng là hệ quả của thiết kế chương trình.

## 12. Mùa cao điểm thiếu năng lực

1. Đặt nhu cầu dự báo (`chi_so_mua_vu`, `sai_so_du_bao`) cạnh giới hạn slot và số tàu khả dụng; dịp Tết 2027 Vietnam Airlines và VASCO thiếu hơn 1.744 slot tại Tân Sơn Nhất (PT 04, 13).

## 13. Đường bay mới chưa có lãi

1. So đường cong tăng hệ số ghế và yield với kế hoạch khả thi (PT 05); tính NPV, hoàn vốn (`dau_tu`).
2. Khách đến từ đâu: khách mới hay chuyển từ đường bay khác của chính hãng (ăn mòn).

## 14. Liên danh, liên minh không mang lại khách

1. Doanh thu và khách nối chuyến qua đối tác, chia doanh thu (PT 38, 39); đặt cạnh lịch nối chuyến tại hub (PT 02).

## 15. Hai phòng ban báo hai con số

Kiểm theo thứ tự: khách thông qua cảng hay khách vận chuyển; có tính khách miễn phí, đổi thưởng, trẻ em dưới 2 tuổi không; đúng giờ đo lúc nào, ngưỡng nào; doanh thu thuần hay trước giảm trừ; phạm vi hãng mẹ hay gồm hãng con; tàu thuê ướt có tính vào đội tàu không. Ghi định nghĩa đã chốt vào từ điển chỉ số (`conventions.md` mục 1).
