# Nhóm B. Khả thi, chi phí và tài trợ dự án

Năm phân tích trong nhóm này trả lời câu hỏi "dự án có đáng làm không": tổng giá trị bán dự kiến là bao nhiêu, tiền đất và chi phí xây dựng chiếm bao nhiêu, lợi nhuận thay đổi thế nào khi giá bán, lãi suất hay tiến độ thay đổi, và vốn đến từ đâu.

Phân tích trong nhóm: [PT 08 Hiệu quả dự án: GDV, biên lợi nhuận và IRR](../pt/PT08.md) · [PT 09 Tiền sử dụng đất và chi phí quỹ đất](../pt/PT09.md) · [PT 10 Độ nhạy và kịch bản dự án](../pt/PT10.md) · [PT 11 Cấu trúc vốn dự án và chi phí vốn](../pt/PT11.md) · [PT 12 Giá trị danh mục và giá trị tài sản ròng đánh giá lại](../pt/PT12.md)

## Bối cảnh của nhóm

Bối cảnh 2026 làm nhóm phân tích này khó hơn. Chi phí đất thay đổi theo bảng giá đất mới[28][29]. Chi phí xây dựng tăng: quý I/2026, dự toán công trình dân dụng tăng khoảng 2,02% chỉ vì giá năng lượng và vật liệu[70]. Chi phí vốn cũng cao: theo Tiến sĩ Cấn Văn Lực, lãi suất cho vay bất động sản phổ biến năm 2027 có thể ở mức 11-13%/năm[38].

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm B: lợi nhuận dự án được tạo ra thế nào?*

```text
Lợi nhuận và IRR của dự án
   = GDV − Chi phí đất − Chi phí xây dựng − Chi phí vốn
   + Giá trị phát triển (GDV)
        Hiệu quả dự án, GDV, IRR (PT 08)
   − Chi phí đất
        Tiền sử dụng đất, chi phí đất (PT 09)
   − Chi phí vốn
        Cấu trúc vốn dự án (PT 11)
   !  (độ nhạy) Rủi ro giả định
        Độ nhạy và kịch bản (PT 10)
        Giá trị danh mục, RNAV (PT 12)

Liên kết ngang: Chậm pháp lý một năm (40) làm chi phí vốn (11) tăng và IRR (08) giảm dù giá bán không đổi.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Năm phân tích của nhóm B cùng phục vụ một kết quả: lợi nhuận và tỷ suất sinh lời của dự án. Cách đọc: cây chẻ lợi nhuận thành giá trị bán, ba nhóm chi phí lớn và thời gian dự án.

**Ví dụ đọc cây (tình huống giả định).** IRR (Internal Rate of Return, tỷ suất hoàn vốn nội bộ) của một dự án giảm mạnh sau khi cập nhật mô hình. Đi từ gốc xuống: tiền sử dụng đất tính theo bảng giá mới cao hơn giả định (PT 09), đồng thời thời gian pháp lý kéo dài thêm một năm làm chi phí lãi vay tăng (PT 11). Câu hỏi hành động: điều chỉnh cơ cấu sản phẩm để tăng GDV hay đàm phán lại cấu trúc vốn.
