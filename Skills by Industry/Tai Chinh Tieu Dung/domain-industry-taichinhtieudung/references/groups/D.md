# Nhóm D. Cho vay và chất lượng tín dụng

**Câu hỏi lớn**: Khoản vay giải ngân hôm nay sẽ trở thành lợi nhuận hay nợ xấu của năm sau?

Sáu phân tích trong nhóm này đi theo vòng đời khoản vay: hồ sơ được duyệt ra sao, điểm tín dụng có phân biệt được khách tốt và xấu không, nợ quá hạn trượt thế nào, đợt giải ngân nào đang xấu đi, thu hồi có hiệu quả không, và dự phòng đã đủ chưa. Đây là nhóm quyết định lợi nhuận của mảng cho vay.

Phân tích trong nhóm: [PT 15 Phễu phê duyệt và giải ngân](../pt/PT15.md) · [PT 16 Chấm điểm tín dụng và khả năng phân biệt rủi ro](../pt/PT16.md) · [PT 17 Nợ quá hạn và dịch chuyển nhóm nợ](../pt/PT17.md) · [PT 18 Tổn thất theo tháng giải ngân](../pt/PT18.md) · [PT 19 Hiệu quả thu hồi nợ](../pt/PT19.md) · [PT 20 Dự phòng và chi phí tín dụng](../pt/PT20.md)

## Cây chỉ số

```text
Chi phí tín dụng trong năm (PT 20)
      Dư nợ bình quân
            Số khoản giải ngân (PT 15)
          × Quy mô, kỳ hạn (PT 15)
    × Tỷ lệ tổn thất
            Tỷ lệ thành nợ xấu (PT 17, 18)
          × Phần không thu hồi (PT 19)

Bao quanh cây: Chấm điểm tín dụng (PT 16); Mức dự phòng (PT 20)
```

Ký hiệu: × nhân, ÷ chia, + cộng, − trừ, theo quan hệ với nhánh cha. Dòng "Bao quanh cây" là chỉ số đi kèm hoặc giới hạn, không nằm trong phép tính.

## Đọc cây này thế nào

Gốc của cây là **chi phí tín dụng trong năm** (PT 20), bằng **dư nợ bình quân × tỷ lệ tổn thất**. Dư nợ đến từ số hồ sơ, tỷ lệ phê duyệt và quy mô khoản vay (PT 15). Tỷ lệ tổn thất bằng **tỷ lệ khoản vay thành nợ xấu × phần không thu hồi được**: vế đầu đọc từ dịch chuyển nhóm nợ và đường tổn thất (PT 17, 18), vế sau đọc từ thu hồi nợ (PT 19). Chấm điểm tín dụng (PT 16) nằm ở đầu nguồn, ảnh hưởng tới cả hai nhánh.

**Ví dụ truy vết (minh họa, số giả định).** Chi phí tín dụng của Công ty Tài chính số Minh Họa tăng từ 1.200 lên khoảng 1.434 tỷ đồng. Đi xuống cây, dư nợ bình quân tăng từ 10.000 lên 10.600 tỷ, chỉ giải thích được 72 tỷ. Phần còn lại, khoảng 162 tỷ, đến từ tỷ lệ tổn thất tăng từ 12,0% lên 13,5%: tỷ lệ thành nợ xấu tăng từ 15% lên 16,5%, phần không thu hồi được tăng từ 80% lên 82%. Kết luận: phải xem lại chính sách duyệt vay của các đợt giải ngân gần nhất (PT 16, 18) trước khi đẩy thêm nhân sự thu hồi.
