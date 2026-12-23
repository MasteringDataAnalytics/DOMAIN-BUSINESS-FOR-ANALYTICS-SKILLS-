# Nhóm A. Vận hành

**Câu hỏi lớn**: Nhà máy đang mất sản lượng ở đâu, và mỗi giờ máy chạy tạo ra bao nhiêu giá trị?

Mười bảy phân tích trong nhóm này trả lời câu hỏi: nhà máy đang dùng công suất thế nào, mất sản lượng ở đâu, và dòng chảy vật tư từ kho tới thành phẩm có thông suốt không. Chúng đi từ cấp nhà máy (công suất, OEE) xuống cấp công đoạn (điểm nghẽn, WIP, thời gian chờ) và cấp kho (tồn kho, kho thành phẩm).

Phân tích trong nhóm: [PT 01 Mức sử dụng công suất](../pt/PT01.md) · [PT 02 Hiệu suất thiết bị tổng thể (OEE)](../pt/PT02.md) · [PT 03 Tối ưu chuỗi cung ứng và logistics](../pt/PT03.md) · [PT 04 Thời gian sản xuất (lead time)](../pt/PT04.md) · [PT 05 Sản xuất tinh gọn và giảm lãng phí](../pt/PT05.md) · [PT 06 Vòng quay và hiệu quả quản lý tồn kho](../pt/PT06.md) · [PT 07 Kiểm soát chất lượng và tỷ lệ lỗi](../pt/PT07.md) · [PT 08 Mở rộng công suất và mức linh hoạt](../pt/PT08.md) · [PT 09 Chiến lược bảo trì và thời gian dừng máy](../pt/PT09.md) · [PT 10 Bố trí mặt bằng và dòng chảy quy trình](../pt/PT10.md) · [PT 11 Năng lực đầu ra và điểm nghẽn](../pt/PT11.md) · [PT 12 Lập kế hoạch sản xuất theo nhu cầu](../pt/PT12.md) · [PT 13 Chuẩn hóa quy trình giữa các nhà máy](../pt/PT13.md) · [PT 14 Quản lý tồn kho bán thành phẩm (WIP)](../pt/PT14.md) · [PT 15 Vận chuyển nội bộ và xếp dỡ vật tư](../pt/PT15.md) · [PT 16 Kho thành phẩm](../pt/PT16.md) · [PT 17 Vùng đệm công suất trước biến động nhu cầu](../pt/PT17.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Sản lượng đạt chuẩn, PT 01, 02
     Công suất khả dụng (PT 01)
        Công suất thiết kế (PT 08)
      × Lịch chạy máy (PT 12, 17)
   × OEE (PT 02)
        Khả dụng (PT 09)
      × Hiệu suất (PT 11)
      × Chất lượng (PT 07)

Yếu tố bao quanh: Dòng chảy vật tư (PT 04, 05, 10, 14, 15) · Tồn kho (PT 06, 16) · Chuỗi cung ứng (PT 03, 13)
```

## Đọc cây này thế nào

Gốc của cây là **sản lượng đạt chuẩn**, tức số sản phẩm tốt nhà máy làm ra trong kỳ. Sản lượng này bằng **công suất khả dụng × OEE**. Công suất khả dụng phụ thuộc công suất thiết kế (PT 08) và lịch chạy máy theo kế hoạch (PT 12, 17). OEE tách tiếp thành ba yếu tố nhân với nhau: **khả dụng** (máy có chạy khi cần không, PT 09), **hiệu suất** (khi chạy có đúng tốc độ không, PT 11) và **chất lượng** (sản phẩm làm ra có đạt không, PT 07). Ba yếu tố bao quanh cây là dòng chảy vật tư (PT 04, 05, 10, 14, 15), tồn kho (PT 06, 16) và chuỗi cung ứng (PT 03, 13): chúng không nằm trong công thức sản lượng, nhưng quyết định nhà máy có đủ vật tư để chạy và giao hàng đúng hạn hay không.

**Ví dụ truy vết (minh họa).** Sản lượng tháng 10 của Nhà máy Minh Họa thấp hơn kế hoạch 8%. Công suất khả dụng không đổi, nên vấn đề nằm ở OEE. Đi xuống cây, OEE giảm từ 76% xuống 70%; chất lượng và hiệu suất gần như giữ nguyên, còn khả dụng giảm 7 điểm. Đi tiếp xuống nhánh khả dụng, phần lớn thời gian dừng đến từ máy ép số 2 hỏng bơm thủy lực ba lần. Kết luận: việc cần làm nằm ở bảo trì (PT 09, PT 27), không nằm ở việc tăng ca.
