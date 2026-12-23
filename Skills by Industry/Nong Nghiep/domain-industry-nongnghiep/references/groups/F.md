# Nhóm F. Vận hành chế biến

**Câu hỏi lớn**: Mỗi tấn nguyên liệu vào nhà máy cho ra bao nhiêu thành phẩm đạt chuẩn, với chi phí bao nhiêu?

Sáu phân tích trong nhóm này đi vào bên trong nhà máy: tỷ lệ thu hồi thành phẩm từ nguyên liệu, hiệu suất thiết bị tổng thể, chất lượng và hàng trả về, tiêu hao năng lượng và nước, phụ phẩm và chất thải, và giá thành theo từng mã sản phẩm. Với nhà máy chế biến nông sản, nguyên liệu thường chiếm phần lớn giá thành, nên mỗi điểm phần trăm thu hồi có giá trị lớn hơn hầu hết các cải tiến khác.

Phân tích trong nhóm: [PT 25 Tỷ lệ thu hồi nguyên liệu](../pt/PT25.md) · [PT 26 Hiệu suất thiết bị tổng thể (OEE)](../pt/PT26.md) · [PT 27 Chất lượng, phế phẩm và hàng trả về](../pt/PT27.md) · [PT 28 Năng lượng và nước trong chế biến](../pt/PT28.md) · [PT 29 Giảm chất thải và khai thác phụ phẩm](../pt/PT29.md) · [PT 30 Giá thành sản xuất theo mã sản phẩm](../pt/PT30.md)

## Cây chỉ số

```text
Giá thành mỗi tấn thành phẩm, PT 30
     Nguyên liệu mỗi tấn
        Giá nguyên liệu (nhóm B)
      ÷ Tỷ lệ thu hồi (PT 25)
      − Thu từ phụ phẩm (PT 29)
   + Chuyển đổi mỗi tấn
        Năng lượng, nước (PT 28)
      + Nhân công, khấu hao
      ÷ Sản lượng đạt chuẩn (PT 26, 27)
```

## Đọc cây này thế nào

Gốc của cây là **giá thành trên mỗi tấn thành phẩm đạt chuẩn** (PT 30). Chỉ số này bằng **(chi phí nguyên liệu + chi phí chuyển đổi) ÷ sản lượng thành phẩm đạt chuẩn**. Chi phí nguyên liệu trên tấn thành phẩm phụ thuộc giá nguyên liệu và tỷ lệ thu hồi (PT 25), trừ đi phần thu từ phụ phẩm (PT 29). Chi phí chuyển đổi gồm năng lượng, nước (PT 28), nhân công và khấu hao, chia cho sản lượng; sản lượng lại phụ thuộc hiệu suất thiết bị (PT 26) và tỷ lệ đạt chất lượng (PT 27).

**Ví dụ truy vết (minh họa).** Giá thành gạo thơm đóng túi của Công ty Nông nghiệp Minh Họa tăng 7% trong quý. Đi xuống cây, giá lúa nguyên liệu chỉ tăng 2%, nhưng tỷ lệ thu hồi gạo nguyên giảm từ 50% xuống 47% vì lúa vụ Hè Thu có độ ẩm cao và sấy không đều. Phần còn lại đến từ máy xát dừng nhiều hơn do thay sàng. Kết luận: nguyên nhân chính nằm ở chất lượng nguyên liệu đầu vào (PT 07, 25) chứ không ở khâu đóng gói.
