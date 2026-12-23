# Nhóm G. Chi phí và tài chính

Năm phân tích trong nhóm này trả lời câu hỏi: mỗi ghế-km tốn bao nhiêu, phần nào hãng kiểm soát được, và rủi ro tài chính nằm ở đâu. Năm 2026 cho thấy rõ nhất vì sao: doanh thu tăng mạnh nhưng lợi nhuận vẫn giảm, vì chi phí nhiên liệu tăng nhanh hơn.

Phân tích trong nhóm: [PT 33 Chi phí nhiên liệu và chiến lược phòng ngừa giá](../pt/PT33.md) · [PT 34 Cơ cấu nợ và nghĩa vụ thuê tàu bay](../pt/PT34.md) · [PT 35 Cơ cấu chi phí theo sân bay và đường bay](../pt/PT35.md) · [PT 36 Chiến lược tra nạp nhiên liệu mang theo (tankering)](../pt/PT36.md) · [PT 37 Bảo vệ doanh thu và phát hiện gian lận vé](../pt/PT37.md)

## Bối cảnh của nhóm

9 tháng năm 2026, doanh thu thuần của Vietnam Airlines tăng 28,5% nhưng lợi nhuận sau thuế hợp nhất giảm 41,9%[19]. Riêng quý III/2026, chi phí nhiên liệu của công ty mẹ tăng 61,1%, thêm 4.360 tỷ đồng, và công ty mẹ lỗ 284 tỷ đồng[92]. Vietjet đạt doanh thu 9 tháng tăng 41% nhưng lợi nhuận sau thuế chỉ tăng khoảng 7%[20]; tỷ lệ nợ vay ròng trên vốn chủ sở hữu tại 30/9/2026 là 2,4 lần[85].

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm G: từ lợi nhuận hoạt động đến lợi nhuận ròng mất đi ở đâu?*

```text
Lợi nhuận ròng
   = Doanh thu − Chi phí hoạt động − Chi phí tài chính
   − Chi phí nhiên liệu
        Giá nhiên liệu, phòng ngừa (PT 33)
        Tra nạp mang theo (PT 36)
   − Chi phí theo sân bay, đường bay
        Cơ cấu chi phí, CASK (PT 35)
   − Chi phí nợ và thuê tàu
        Nợ vay, nghĩa vụ thuê tàu bay (PT 34)
   − Thất thoát doanh thu
        Gian lận vé, chargeback (PT 37)
   !  (rủi ro đi kèm) Tỷ giá
        Nghĩa vụ và chi phí bằng USD (PT 34, 33)

Liên kết ngang: Mỗi 1 USD/thùng làm chi phí của Vietnam Airlines đổi hơn 300 tỷ đồng/năm (33): lớn hơn nhiều khoản tiết kiệm khác.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Năm phân tích của nhóm G cùng phục vụ một kết quả: lợi nhuận ròng. Driver Tree dưới đây chẻ các khoản làm giảm lợi nhuận thành nhiên liệu, chi phí theo sân bay và đường bay, nợ và thuê tàu, thất thoát doanh thu, cùng rủi ro tỷ giá đi kèm.

**Ví dụ đọc cây (tình huống giả định).** Lợi nhuận ròng quý này giảm dù lợi nhuận hoạt động không đổi. Đi từ gốc xuống: chi phí nhiên liệu ổn định (PT 33), nhưng lỗ tỷ giá trên các khoản nợ và tiền thuê bằng USD tăng (PT 34). Câu hỏi hành động: có nên tăng tỷ trọng phòng ngừa tỷ giá cho nghĩa vụ thuê tàu của 12 tháng tới không.
