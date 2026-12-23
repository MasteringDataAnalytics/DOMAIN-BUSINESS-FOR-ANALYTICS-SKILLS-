# Nhóm D. Kế hoạch, năng lực và năng suất chuyền

**Câu hỏi lớn**: Mỗi phút công nhân có mặt trên chuyền đang tạo ra bao nhiêu phút sản phẩm bán được?

Chuyền may và chuyền giày là nơi nhà máy biến giờ công thành tiền. Bảy phân tích trong nhóm này đo năng lực đã bán được bao nhiêu, hiệu suất từng chuyền, công đoạn nào thắt cổ chai, mất bao lâu để quen mã mới, hàng nằm chờ ở đâu và xưởng gia công ngoài có đáng tin hay không.

Phân tích trong nhóm: [PT 16 Năng lực và mức lấp đầy đơn hàng](../pt/PT16.md) · [PT 17 Hiệu suất chuyền may](../pt/PT17.md) · [PT 18 Cân bằng chuyền và công đoạn thắt cổ chai](../pt/PT18.md) · [PT 19 Đường cong học việc khi đổi mã hàng](../pt/PT19.md) · [PT 20 Bán thành phẩm và thời gian xuyên suốt](../pt/PT20.md) · [PT 21 Năng suất chuyền giày (PPH)](../pt/PT21.md) · [PT 22 Hiệu quả gia công ngoài](../pt/PT22.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia. Ba nhánh dưới "Hiệu suất" là yếu tố tác động, không phải phép tính.

```text
Phút chuẩn làm ra (PT 16)
     Phút có mặt
        Số công nhân (nhóm G)
      × Giờ làm việc (PT 34)
   × Hiệu suất (PT 17, 21)
        Mức cân bằng chuyền (PT 18)
      − Học việc khi đổi mã (PT 19)
      − Chờ bán thành phẩm (PT 20)

Yếu tố bao quanh: Mức lấp đầy đơn hàng (PT 16) · Gia công ngoài (PT 22)
```

## Đọc cây này thế nào

Gốc của cây là **số phút chuẩn làm ra**, bằng **phút có mặt × hiệu suất**. Phút có mặt bằng số công nhân nhân thời gian làm việc, chịu ảnh hưởng của vắng mặt và làm thêm giờ (nhóm G). Hiệu suất (PT 17) được quyết định bởi mức cân bằng giữa các công đoạn (PT 18), số ngày học việc khi đổi mã (PT 19) và thời gian chờ việc do thiếu bán thành phẩm (PT 20). Chuyền giày dùng thước đo riêng là đôi trên người mỗi giờ (PT 21). So số phút làm ra với số phút đã nhận đơn cho mức lấp đầy (PT 16); phần thiếu được bù bằng gia công ngoài (PT 22).

**Ví dụ truy vết (minh họa).** Tháng 11, số phút chuẩn làm ra của Công ty May - Giày Minh Họa giảm từ 13,0 xuống 12,0 triệu phút. Đi xuống cây, phút có mặt giữ nguyên 24,96 triệu, nên toàn bộ phần giảm nằm ở hiệu suất: từ 52% xuống 48%. Tách tiếp theo chuyền, các chuyền chạy mã lặp lại vẫn đạt 55%, còn 14 trên 40 chuyền vừa đổi sang mã mới chỉ đạt khoảng 35%. Kết luận: nguyên nhân nằm ở việc đổi mã dồn dập trong cùng hai tuần (PT 19), cần rải lịch đổi mã thay vì thúc ép mọi chuyền làm nhanh hơn.
