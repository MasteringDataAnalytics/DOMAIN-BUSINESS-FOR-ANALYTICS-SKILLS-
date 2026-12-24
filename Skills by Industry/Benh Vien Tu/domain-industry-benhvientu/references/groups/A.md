# Nhóm A. Tiếp nhận và nhu cầu khám chữa bệnh

Bốn phân tích trong nhóm này trả lời câu hỏi đầu tiên của mọi bệnh viện: ai đang đến khám, bao nhiêu người đã hẹn mà không đến, họ phải chờ ở đâu và bao nhiêu người cần điều trị nội trú thực sự ở lại. Đây là đầu nguồn của doanh thu, công suất giường và cả trải nghiệm người bệnh.

Phân tích trong nhóm: [PT 01 Lượt khám và cơ cấu nhu cầu theo chuyên khoa](../pt/PT01.md) · [PT 02 Đặt hẹn và tỷ lệ không đến khám](../pt/PT02.md) · [PT 03 Thời gian chờ và hành trình khám ngoại trú](../pt/PT03.md) · [PT 04 Tỷ lệ chuyển từ ngoại trú sang nội trú](../pt/PT04.md)

## Cây chỉ số

```text
Lượt và ca phục vụ mỗi tháng
   = Lượt khám ngoại trú
      Nhu cầu đến khám (PT 01)
      × Tỷ lệ đến khám (PT 02)
   + Ca nội trú
      Lượt khám (PT 01)
      × Tỷ lệ chuyển nội trú (PT 04)

Tác động gián tiếp: Thời gian chờ (PT 03).
```

Dấu trước mỗi nhánh cho biết cách ghép nhánh đó với nhánh liền trước cùng cấp: × nhân, + cộng, - trừ, ÷ chia. Số PT trong ngoặc là phân tích đo nhánh đó.

## Đọc cây và truy vết

Gốc của cây là **số lượt và số ca hệ thống phục vụ được mỗi tháng**. Con số này gồm **lượt khám ngoại trú** cộng **ca nội trú**. Lượt khám bằng nhu cầu đặt hẹn và tự đến (PT 01) nhân tỷ lệ đến khám (PT 02). Ca nội trú bằng số lượt khám nhân tỷ lệ chuyển sang nội trú (PT 04). Thời gian chờ (PT 03) không nằm trong công thức nhưng tác động tới cả hai nhánh: chờ lâu làm người bệnh bỏ về hôm nay và không đặt hẹn lần sau.

**Ví dụ truy vết (minh họa).** Số ca nội trú tháng này của Hệ thống Bệnh viện Minh Họa giảm từ 1.890 xuống 1.800 so với bình quân tháng của quý trước, dù lượt khám tăng từ 58.365 lên 60.000. Đi xuống cây, phần tăng của lượt khám đáng lẽ mang thêm khoảng 53 ca, nhưng tỷ lệ chuyển nội trú giảm từ 3,24% xuống 3,0% làm mất khoảng 143 ca, cộng lại thành 90 ca giảm. Kết luận: cần xem tiếp vì sao tỷ lệ chuyển nội trú giảm (PT 04), trước khi tìm cách kéo thêm lượt khám. Để đơn giản, ví dụ coi mọi ca nội trú đều đi qua khám ngoại trú; thực tế phải tách ca cấp cứu.
