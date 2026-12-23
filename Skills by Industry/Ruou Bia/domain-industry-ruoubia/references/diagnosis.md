# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau. Tên trong ngoặc như `gia_luong_co_cau` là lệnh của `scripts/beverage_metrics.py`.

Mục lục: 1 Doanh thu giữ, lợi nhuận giảm · 2 Sản lượng quý giảm mạnh · 3 Sell-in tăng mà thị trường yếu · 4 Biên gộp giảm · 5 Giá bán lẻ tăng, sản lượng giảm · 6 Kênh tại chỗ đi xuống · 7 Thương hiệu cao cấp không tăng · 8 Chiến dịch tốn mà không thấy kết quả · 9 Sản phẩm mới không trụ được · 10 Dây chuyền chiết rót không đạt sản lượng · 11 Lỗi cảm quan, nguy cơ thu hồi · 12 Hàng ủ, tồn kho cao cấp ăn vốn · 13 Phụ thuộc một nhà phân phối, nhà cung cấp · 14 Chi phí bao bì, EPR tăng · 15 Hai phòng ban báo hai con số

## 1. Doanh thu giữ hoặc tăng nhưng lợi nhuận giảm

1. Tách doanh thu trước và sau thuế tiêu thụ đặc biệt. Thuế tăng mà giá chưa chuyển hết sang người mua thì biên giảm dù giá vốn không đổi (`gia_ban_thue`, PT 40).
2. Tách thay đổi thành **giá, sản lượng, cơ cấu** (`gia_luong_co_cau`) trên doanh thu rồi trên lợi nhuận gộp. Cơ cấu âm → thương hiệu phổ thông tăng tỷ trọng (PT 10, 12).
3. Lợi nhuận gộp giữ, lợi nhuận đóng góp giảm → chi phí kênh, trưng bày, khuyến mãi (`bien_kenh`, PT 43, 44).

## 2. Sản lượng quý giảm mạnh so với cùng kỳ

1. Kiểm Tết âm lịch: so tổng quý 4 và quý 1, hoặc so theo tuần tính từ Tết (`chi_so_mua_vu`, PT 06).
2. Kiểm thước đo: sell-in hay sell-out, sản lượng sản xuất hay bán. Sell-in giảm mà sell-out giữ → nhà phân phối xả tồn (PT 27).
3. Giảm thật ở mọi vùng → nhu cầu, quy định (PT 01, 37, 38); giảm ở vài vùng → cạnh tranh, phân phối (PT 11, 44).

## 3. Sell-in tăng nhưng thị trường có vẻ yếu

1. Tính tồn kho nhà phân phối = tồn đầu + sell-in − sell-out; số ngày tồn tăng là dấu hiệu nhồi hàng (PT 27).
2. Đặt cạnh chương trình chiết khấu cuối kỳ và tuổi lô hàng tại điểm bán.

## 4. Biên lợi nhuận gộp giảm

1. Tách giá vốn: malt, hoa bia, nhôm, thủy tinh và tỷ giá. Nguyên liệu nhập khẩu như malt, hoa bia, nhôm chiếm khoảng 40% giá vốn của Sabeco (PT 26, 41).
2. Giá nguyên liệu giữ mà giá vốn tăng → hiệu suất nhà máy, hao hụt (`oee`, PT 32, 33).
3. So biên giữa các năm khi phạm vi hợp nhất thay đổi thì tách riêng phần do kế toán.

## 5. Giá bán lẻ tăng, sản lượng giảm

1. Mô phỏng lộ trình thuế (`lo_trinh_ttdb`) với độ co giãn đo từ dữ liệu của chính doanh nghiệp (`co_dan_gia`).
2. So sản lượng theo phân khúc giá: người tiêu dùng chuyển xuống thương hiệu rẻ hơn khác với bỏ uống.

## 6. Kênh tiêu dùng tại chỗ đi xuống

1. Tách sản lượng tại chỗ và mang về theo vùng (PT 05). Tại chỗ giảm mà mang về tăng → chuyển kênh, không phải mất nhu cầu.
2. Đặt cạnh mốc thay đổi quy định nồng độ cồn khi lái xe và mức phạt từ 1/1/2025.

## 7. Thương hiệu cao cấp không tăng

1. Đo tỷ lệ phân phối và trưng bày tại điểm bán của thương hiệu cao cấp (PT 19) trước khi kết luận về nhu cầu.
2. Giá chênh với thương hiệu phổ thông có tăng lên vì thuế không (`gia_ban_thue`, PT 12).

## 8. Chiến dịch marketing tốn mà không thấy kết quả

1. Đo ROI trên lợi nhuận gộp tăng thêm so với vùng hoặc kỳ đối chứng (`roi_marketing`, PT 13, 43), không trên lượt xem.
2. Kiểm ràng buộc quảng cáo: kênh, khung giờ, loại đồ uống được phép.

## 9. Sản phẩm mới không trụ được

1. Tách lần mua đầu và mua lại (PT 20, 21). Mua đầu cao, mua lại thấp → sản phẩm; mua đầu thấp → phân phối, nhận biết.
2. Không cồn, ít cồn: đo riêng theo dịp tiêu dùng (PT 22).

## 10. Dây chuyền chiết rót không đạt sản lượng

1. Tính OEE (`oee`, PT 32, 33): khả dụng thấp → dừng máy, chuyển đổi; hiệu suất thấp → tốc độ; chất lượng thấp → chai lỗi, nhiễm khuẩn.
2. Xếp nguyên nhân dừng máy (`pareto`).

## 11. Lỗi cảm quan, nguy cơ thu hồi

1. Đặt điểm hội đồng thử nếm cạnh lô nguyên liệu, nhiệt độ lên men và dây chuyền (PT 35).
2. Truy vết lô bị ảnh hưởng và phạm vi thu hồi (PT 36).

## 12. Hàng ủ, tồn kho cao cấp ăn vốn

1. Tính giá vốn mỗi lít còn lại gồm hao hụt bay hơi, lưu kho và chi phí vốn (`u_thung`, PT 23, 34).
2. So với giá bán kỳ vọng theo tuổi ủ để quyết định giữ lâu hơn hay bán sớm.

## 13. Phụ thuộc một nhà phân phối hoặc nhà cung cấp

1. Tỷ trọng lớn nhất và HHI (`tap_trung`, PT 26, 27); đặt cạnh điều khoản hợp đồng và độ phủ giao hàng trực tiếp.

## 14. Chi phí bao bì, nghĩa vụ EPR tăng

1. Tính khối lượng phải tái chế theo loại bao bì (`epr`, PT 47) và so phương án tự tái chế với đóng góp tài chính.

## 15. Hai phòng ban báo hai con số

Kiểm theo thứ tự: sản xuất, sell-in hay sell-out; đơn vị (lít, hectolit, két, thùng); trước hay sau thuế tiêu thụ đặc biệt và VAT; có tính hàng khuyến mãi, hàng trả về không; kỳ theo dương lịch hay âm lịch; phạm vi pháp nhân. Ghi định nghĩa đã chốt vào từ điển chỉ số (`conventions.md` mục 1).
