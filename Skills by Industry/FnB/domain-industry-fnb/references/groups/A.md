# Nhóm A. Doanh thu cửa hàng

**Câu hỏi lớn**: Doanh thu của chuỗi đang tăng nhờ mở thêm cửa hàng, nhờ thêm khách hay chỉ nhờ tăng giá?

Bốn phân tích trong nhóm này tách doanh thu của chuỗi thành những phần có thể hành động được: cửa hàng cũ và cửa hàng mới, lượt khách và hóa đơn bình quân, diện tích và khung giờ. Đây là điểm bắt đầu của mọi cuộc họp vận hành.

Phân tích trong nhóm: [PT 01 Tăng trưởng doanh thu cùng cửa hàng](../pt/PT01.md) · [PT 02 Lượt khách và hóa đơn bình quân](../pt/PT02.md) · [PT 03 Doanh thu mỗi cửa hàng và mỗi m²](../pt/PT03.md) · [PT 04 Doanh thu theo khung giờ, ngày và mùa vụ](../pt/PT04.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia. Nhánh không có dấu là yếu tố đầu tiên hoặc yếu tố tác động.

```text
Doanh thu chuỗi (PT 01)
     Số cửa hàng (nhóm H)
        Mở mới, đóng cửa (PT 29, 32)
   × Doanh thu mỗi cửa hàng (PT 03)
        Lượt khách (PT 02, 04)
      × Hóa đơn bình quân (PT 02)
           Giá bán (PT 06)
         × Cơ cấu món, gọi thêm (PT 05, 07)

Yếu tố bao quanh: Khung giờ, mùa vụ (PT 04) · Kênh bán (nhóm F) · Hội viên quay lại (nhóm G)
```

## Đọc cây này thế nào

Gốc của cây là **doanh thu toàn chuỗi**, bằng **số cửa hàng × doanh thu bình quân mỗi cửa hàng**. Doanh thu mỗi cửa hàng (PT 03) bằng lượt khách nhân hóa đơn bình quân (PT 02). Hóa đơn bình quân thay đổi vì hai lý do: giá bán tăng hoặc khách gọi món khác đi, gọi nhiều món hơn. Phần nào của mức tăng đến từ cửa hàng cũ được đo ở PT 01, còn thời điểm khách tới được đo ở PT 04.

**Ví dụ truy vết (minh họa).** Doanh thu của Chuỗi F&B Minh Họa tăng 16% so với cùng kỳ. Đi xuống cây, cửa hàng mới góp 13,5 điểm, cửa hàng cũ góp 4 điểm, cửa hàng đã đóng lấy đi 1,5 điểm. Riêng cửa hàng cũ, hóa đơn bình quân tăng 5,6% còn lượt khách giảm 1,5%, nên doanh thu tăng khoảng 4%. Kết luận: lượt khách ở cửa hàng cũ đang giảm, và việc cần làm là tìm xem khách giảm ở khu vực nào, vào giờ nào (PT 02, 04), trước khi duyệt thêm mặt bằng mới.
