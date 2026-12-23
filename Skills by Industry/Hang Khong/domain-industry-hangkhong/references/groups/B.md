# Nhóm B. Đội tàu bay và tài sản

Tàu bay là tài sản đắt nhất của hãng, động cơ là bộ phận đắt nhất của tàu bay, và phi công là nguồn lực khó thay thế nhất. Năm phân tích trong nhóm này trả lời câu hỏi: tài sản và con người có được khai thác đủ, đúng và an toàn không.

Phân tích trong nhóm: [PT 08 Khai thác và hiệu quả đội tàu bay](../pt/PT08.md) · [PT 09 Chiến lược thuê tàu bay: mua hay thuê](../pt/PT09.md) · [PT 10 Hiệu quả nhiên liệu theo loại tàu bay](../pt/PT10.md) · [PT 11 Kế hoạch bảo dưỡng và giảm thời gian nằm đất](../pt/PT11.md) · [PT 12 Huấn luyện phi công và khai thác buồng lái mô phỏng](../pt/PT12.md)

## Bối cảnh của nhóm

Đội tàu bay mang quốc tịch Việt Nam đạt 261 chiếc tại ngày 15/10/2026, trong đó Vietjet 107 chiếc và Vietnam Airlines 94 chiếc[69][66]. Hai năm 2025-2026, sự cố động cơ Pratt & Whitney trên dòng A321neo khiến nhiều tàu bay phải nằm đất dài hạn, buộc các hãng thuê ướt tàu bay nước ngoài vào cao điểm[41][52]. Đây là bối cảnh thực tế để đọc mọi chỉ số về khai thác đội bay.

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm B: năng lực đội bay được tạo ra thế nào?*

```text
Ghế-km đội bay khai thác được
   = Tàu sẵn sàng × Giờ bay mỗi tàu × Ghế-km mỗi giờ
   × Số tàu bay sẵn sàng
        Mua, thuê, thuê ướt (PT 09)
        Bảo dưỡng, thời gian nằm đất (PT 11)
   × Giờ khai thác mỗi tàu
        Khai thác và hiệu quả đội bay (PT 08)
        Phi công, buồng lái mô phỏng (PT 12)
   !  (chỉ báo chi phí) Chi phí nhiên liệu mỗi ghế-km
        Nhiên liệu theo loại tàu bay (PT 10)

Liên kết ngang: Tàu nằm đất vì động cơ (11) làm giảm tàu sẵn sàng, buộc hãng thuê ướt (09) để giữ lịch bay cao điểm.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Năm phân tích của nhóm B cùng phục vụ một kết quả: số ghế-km đội bay thực sự tạo ra được. Driver Tree dưới đây chẻ kết quả đó thành số tàu bay sẵn sàng, số giờ khai thác mỗi tàu và năng lực trên mỗi giờ bay, cùng chi phí nhiên liệu đi kèm.

**Ví dụ đọc cây (tình huống giả định).** Số ghế-km quý này thấp hơn kế hoạch dù đội bay không giảm. Đi từ gốc xuống: số tàu sẵn sàng giảm vì động cơ phải chờ đại tu (PT 11), giờ khai thác mỗi tàu còn lại đã ở mức cao (PT 08). Câu hỏi hành động: có nên thuê ướt ngắn hạn (PT 09) hay giảm tần suất ở đường bay kém hiệu quả.
