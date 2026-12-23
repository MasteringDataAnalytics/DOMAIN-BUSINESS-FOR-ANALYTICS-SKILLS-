# Nhóm I. Dữ liệu thị trường và công nghệ

Ba phân tích cuối cùng nhìn vào chính năng lực dữ liệu: doanh nghiệp đã khai thác dữ liệu thị trường bên ngoài đến đâu, nền dữ liệu bên trong có đủ tốt để chạy các phân tích khác trong ebook hay chưa, và doanh nghiệp đọc chu kỳ thị trường sớm đến mức nào.

Phân tích trong nhóm: [PT 43 Dữ liệu tin đăng và tín hiệu cầu thị trường](../pt/PT43.md) · [PT 44 Năng lực dữ liệu và chuyển đổi số](../pt/PT44.md) · [PT 45 Chu kỳ thị trường và chỉ báo sớm](../pt/PT45.md)

## Bối cảnh của nhóm

Thị trường bất động sản Việt Nam đang được số hóa dần. Hệ thống thông tin về nhà ở và thị trường bất động sản được xây dựng theo Nghị định 94/2024/NĐ-CP. Bộ Xây dựng đang nghiên cứu, hoàn thiện mô hình Trung tâm giao dịch bất động sản và quyền sử dụng đất do Nhà nước quản lý[76]. Ở phía thị trường, các nền tảng tin đăng như Batdongsan.com.vn công bố định kỳ dữ liệu giá rao bán và mức độ quan tâm[42]. Bên trong doanh nghiệp, dữ liệu thường nằm rải rác ở nhiều phần mềm và bảng tính.

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm I: giá trị của dữ liệu được tạo ra thế nào?*

```text
Tốc độ và chất lượng ra quyết định
   = Dữ liệu thị trường × Nền dữ liệu bên trong
   × Dữ liệu thị trường
        Dữ liệu tin đăng, tín hiệu cầu (PT 43)
   × Nền dữ liệu bên trong
        Năng lực dữ liệu, số hóa (PT 44)
   !  (chỉ báo sớm) Đọc chu kỳ thị trường
        Chu kỳ thị trường, chỉ báo sớm (PT 45)

Liên kết ngang: Thiếu mã dự án, mã căn dùng chung (44) làm mọi phân tích của các nhóm A-H chậm và dễ sai.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Ba phân tích của nhóm I cùng phục vụ một kết quả: tốc độ và chất lượng ra quyết định dựa trên dữ liệu. Cách đọc: cây chẻ kết quả thành độ phủ dữ liệu thị trường bên ngoài, mức trưởng thành của nền dữ liệu bên trong và khả năng đọc chu kỳ thị trường.

**Ví dụ đọc cây (tình huống giả định).** Ban điều hành mất hai tuần để có số liệu tồn kho chính xác. Đi từ gốc xuống: dữ liệu bảng hàng của từng dự án nằm ở các bảng tính khác nhau, không cùng định nghĩa trạng thái căn (PT 44). Câu hỏi hành động: chuẩn hóa trạng thái căn và đưa bảng hàng về một hệ thống chung.
