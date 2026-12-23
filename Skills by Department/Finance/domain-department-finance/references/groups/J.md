# Nhóm J. Công nghệ và dữ liệu

**Câu hỏi bao trùm**: Hệ thống và dữ liệu tài chính có đủ nối liền, đủ sạch và đủ an toàn để tin vào con số và mở cho AI không?

Ba phân tích cuối cùng xem phần móng của mọi con số: hệ thống tài chính có nối với nhau không, dữ liệu gốc có sạch không, và dữ liệu, dòng tiền có được bảo vệ trước tấn công không. Đây là nhóm quyết định doanh nghiệp có thể đưa AI vào phân tích tài chính một cách an toàn hay chưa.

## Cây chỉ số

```text
Giờ làm lại do lỗi dữ liệu = Số giao dịch [PT 44] × Tỷ lệ lỗi [PT 56] × Giờ xử lý mỗi lỗi [PT 55]
Bao quanh: Sẵn sàng hệ thống (PT 55) · An ninh mạng (PT 57)
```

Gốc của cây là **số giờ làm lại do lỗi dữ liệu** mỗi năm, thước đo trực tiếp nhất về cái giá của hệ thống rời rạc và dữ liệu bẩn. Chỉ số này bằng **số lỗi nhân với số giờ xử lý mỗi lỗi**. Số lỗi bằng số giao dịch nhân tỷ lệ lỗi dữ liệu (PT 56). Số giờ xử lý mỗi lỗi phụ thuộc số giao diện còn nhập tay giữa các hệ thống (PT 55). Hai chỉ số bao quanh cây là điều kiện nền: mức sẵn sàng của hệ thống (PT 55) và an ninh mạng (PT 57).

**Ví dụ truy vết (minh họa).** Tập đoàn Minh Họa xử lý 480.000 giao dịch mỗi năm với tỷ lệ lỗi dữ liệu 2,5%, tức 12.000 lỗi; mỗi lỗi mất bình quân 0,5 giờ để tìm và sửa, tổng cộng 6.000 giờ. Đi xuống cây, hơn một nửa số lỗi đến từ dữ liệu nhà cung cấp sai hoặc trùng. Nếu làm sạch dữ liệu gốc để đưa tỷ lệ lỗi về 1%, số giờ làm lại còn 2.400 giờ. Kết luận: việc cần làm trước là dữ liệu nhà cung cấp (PT 56), không phải mua thêm phần mềm.

## Phân tích trong nhóm

- [PT 55](../pt/PT55.md) Hệ thống tài chính và hạ tầng công nghệ
- [PT 56](../pt/PT56.md) Quản trị và chất lượng dữ liệu tài chính
- [PT 57](../pt/PT57.md) An ninh mạng và bảo vệ dữ liệu
