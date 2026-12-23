# Nhóm C. Công nghệ và tự động hóa

**Câu hỏi lớn**: Đầu tư công nghệ nào thực sự làm máy chạy nhiều hơn, nhanh hơn và tốn ít năng lượng hơn?

Bảy phân tích trong nhóm này trả lời câu hỏi: nên tự động hóa ở đâu, máy móc và robot đang được dùng hiệu quả đến đâu, thời gian đổi khuôn và dừng máy có thể giảm bao nhiêu, và năng lượng đang tiêu tốn vào đâu.

Phân tích trong nhóm: [PT 24 Tích hợp tự động hóa và công nghệ](../pt/PT24.md) · [PT 25 Mức độ tự động hóa và hiệu quả dùng robot](../pt/PT25.md) · [PT 26 Thời gian đổi khuôn, cài đặt máy](../pt/PT26.md) · [PT 27 Theo dõi dừng máy và phân tích nguyên nhân gốc](../pt/PT27.md) · [PT 28 Quản lý phụ tùng và bảo trì dự đoán](../pt/PT28.md) · [PT 29 Rút ngắn thời gian chu kỳ sản xuất](../pt/PT29.md) · [PT 30 Tiêu thụ và hiệu quả năng lượng](../pt/PT30.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Chi phí chuyển đổi, mỗi sản phẩm
     Tổng chi phí chuyển đổi
        Nhân công (PT 24, 25)
      + Năng lượng (PT 30)
      + Bảo trì, phụ tùng (PT 28)
   ÷ Sản lượng
        Thời gian máy chạy (PT 26, 27, 28)
      ÷ Thời gian chu kỳ (PT 29)
```

## Đọc cây này thế nào

Gốc của cây là **chi phí chuyển đổi trên mỗi sản phẩm**, tức chi phí biến nguyên vật liệu thành sản phẩm (không tính bản thân nguyên vật liệu). Chi phí này bằng **tổng chi phí chuyển đổi ÷ sản lượng**. Tử số gồm nhân công (giảm nhờ tự động hóa, PT 24, 25), năng lượng (PT 30) và bảo trì, phụ tùng (PT 28). Mẫu số, tức sản lượng, bằng **thời gian máy chạy ÷ thời gian chu kỳ**: thời gian chạy tăng khi giảm đổi khuôn và dừng máy (PT 26, 27, 28), còn thời gian chu kỳ giảm nhờ cải tiến quy trình (PT 29).

**Ví dụ truy vết (minh họa).** Chi phí chuyển đổi mỗi sản phẩm của dây chuyền 2 tăng 9% sau khi lắp robot hàn. Nhân công giảm đúng kế hoạch, nhưng sản lượng không tăng như kỳ vọng. Đi xuống nhánh sản lượng, thời gian chu kỳ đã giảm, còn thời gian máy chạy lại giảm do robot dừng vì lỗi cảm biến và thiếu phụ tùng thay thế. Kết luận: dự án tự động hóa cần đi kèm kế hoạch bảo trì và phụ tùng (PT 27, PT 28), nếu không lợi ích sẽ bị triệt tiêu.
