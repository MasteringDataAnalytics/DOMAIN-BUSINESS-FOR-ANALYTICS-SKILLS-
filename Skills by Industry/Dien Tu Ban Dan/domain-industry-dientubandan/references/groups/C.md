# Nhóm C. Sản xuất và công suất

**Câu hỏi lớn**: Dây chuyền đang chạy được bao nhiêu phần khả năng, và giờ nào đang bị mất?

Dây chuyền dán linh kiện bề mặt (SMT, Surface Mount Technology) là khoản đầu tư lớn nhất của nhà máy lắp ráp, và mỗi giờ máy dừng đều tốn khấu hao. Sáu phân tích trong nhóm này tìm xem thời gian bị mất ở đâu: dừng máy, đổi mã hàng, chạy chậm, chờ nhau hay đơn giản là không có đơn hàng để chạy.

Phân tích trong nhóm: [PT 11 Hiệu suất thiết bị tổng thể của dây chuyền](../pt/PT11.md) · [PT 12 Điểm nghẽn, sản lượng giờ và cân bằng chuyền](../pt/PT12.md) · [PT 13 Thời gian chuyển đổi mã hàng](../pt/PT13.md) · [PT 14 Thời gian chu kỳ sản xuất và hàng đang làm](../pt/PT14.md) · [PT 15 Mức sử dụng công suất và điểm hòa vốn](../pt/PT15.md) · [PT 16 Dừng máy và độ tin cậy thiết bị](../pt/PT16.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân.

```text
Sản lượng đạt mỗi ngày
     Thời gian kế hoạch
   × Hiệu suất thiết bị tổng thể, OEE (PT 11)
        Mức sẵn sàng (PT 13, 16)
      × Tốc độ (PT 12)
      × Chất lượng (nhóm D)
   × Tốc độ chuẩn (PT 12)

Yếu tố bao quanh: Thời gian chu kỳ sản xuất (PT 14) · Mức sử dụng công suất (PT 15)
```

## Đọc cây này thế nào

Gốc của cây là **sản lượng đạt mỗi ngày**, bằng **thời gian chạy theo kế hoạch × hiệu suất thiết bị tổng thể × tốc độ chuẩn**. Hiệu suất thiết bị tổng thể (PT 11) tách tiếp thành ba phần: mức sẵn sàng, bị giảm bởi hỏng máy (PT 16) và đổi mã hàng (PT 13); tốc độ, bị giới hạn bởi trạm chậm nhất (PT 12); và chất lượng, nối sang nhóm D. Hai chỉ số bao quanh cây là thời gian chu kỳ sản xuất (PT 14), cho biết hàng nằm chờ bao lâu, và mức sử dụng công suất (PT 15), cho biết có đủ đơn hàng để chạy hay không.

**Ví dụ truy vết (minh họa).** Dây chuyền 3 của Công ty Điện tử Minh Họa giảm từ 18.000 xuống 15.300 bo mỗi ngày, tức 15%, dù số giờ kế hoạch không đổi. Đi xuống cây, hiệu suất thiết bị giảm từ 68% xuống 57,8%; tốc độ và chất lượng giữ nguyên 90%, còn mức sẵn sàng giảm từ 84% xuống 71,4%. Tách tiếp, giờ hỏng máy không tăng, nhưng số lần đổi mã hàng tăng từ 4 lên 9 lần mỗi ngày do kế hoạch bị xé nhỏ vì thiếu linh kiện. Kết luận: việc cần làm nằm ở mức đủ bộ (PT 08) và thời gian đổi mã (PT 13), không nằm ở bảo trì.
