# Nhóm B. Sử dụng, giữ chân và giá trị khách hàng

**Câu hỏi lớn**: Khách hàng có đang ở lại, dùng thường xuyên hơn và mang lại nhiều giá trị hơn không?

Năm phân tích trong nhóm này trả lời câu hỏi: khách dùng dịch vụ thường xuyên tới đâu, nhóm khách nào đang rời đi, ví ngủ đông có đánh thức được không, khách dùng thêm sản phẩm nào và cả vòng đời của họ đáng giá bao nhiêu. Khi thị trường không còn nhiều người dùng mới, đây là nơi tạo ra tăng trưởng.

Phân tích trong nhóm: [PT 05 Mức độ hoạt động và tần suất giao dịch](../pt/PT05.md) · [PT 06 Giữ chân theo nhóm khách vào cùng kỳ](../pt/PT06.md) · [PT 07 Ví ngủ đông và tái kích hoạt](../pt/PT07.md) · [PT 08 Bán chéo và số sản phẩm mỗi khách](../pt/PT08.md) · [PT 09 Giá trị vòng đời khách hàng](../pt/PT09.md)

## Cây chỉ số

```text
Biên đóng góp của tệp khách
      Số khách hoạt động
            Khách giữ lại (PT 06)
          + Khách mới kích hoạt (nhóm A)
          + Khách tái kích hoạt (PT 07)
    × Biên mỗi khách
            Tần suất giao dịch (PT 05)
          × Biên mỗi giao dịch (nhóm C, PT 12)

Bao quanh cây: Bán chéo (PT 08); Giá trị vòng đời (PT 09)
```

Ký hiệu: × nhân, ÷ chia, + cộng, − trừ, theo quan hệ với nhánh cha. Dòng "Bao quanh cây" là chỉ số đi kèm hoặc giới hạn, không nằm trong phép tính.

## Đọc cây này thế nào

Gốc của cây là **biên đóng góp của tệp khách hàng mỗi tháng**, bằng **số khách hoạt động × biên đóng góp mỗi khách**. Số khách hoạt động gồm khách giữ lại được (PT 06), khách mới kích hoạt (nhóm A) và khách được đánh thức (PT 07). Biên mỗi khách bằng **tần suất giao dịch** (PT 05) × **biên mỗi giao dịch** (nhóm C). Bán chéo (PT 08) làm tăng biên mỗi khách, còn giá trị vòng đời (PT 09) gộp cả hai nhánh theo thời gian.

**Ví dụ truy vết (minh họa, số giả định).** Số khách hoạt động của Công ty Tài chính số Minh Họa tăng từ 1,60 lên 1,62 triệu, nhưng biên đóng góp của cả tệp giảm từ 19,2 xuống khoảng 18,5 tỷ đồng mỗi tháng. Đi xuống cây, biên mỗi giao dịch không đổi ở khoảng 968 đồng, còn tần suất giảm từ 12,4 xuống 11,8 lần mỗi tháng, kéo biên mỗi khách từ 12.000 xuống khoảng 11.400 đồng. Kết luận: khách mới đang che đi việc khách cũ dùng ít dần (PT 05, 06).
