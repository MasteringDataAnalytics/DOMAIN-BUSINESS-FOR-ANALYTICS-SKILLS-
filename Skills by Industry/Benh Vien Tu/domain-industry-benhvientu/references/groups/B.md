# Nhóm B. Công suất và dòng người bệnh

Bốn phân tích trong nhóm này đo cách bệnh viện sử dụng những nguồn lực đắt nhất: giường bệnh, thời gian nằm viện, phòng mổ và máy chẩn đoán. Chi phí của chúng gần như không đổi dù có người bệnh hay không, nên mỗi giờ trống là chi phí không thu lại được.

Phân tích trong nhóm: [PT 05 Công suất sử dụng giường bệnh](../pt/PT05.md) · [PT 06 Ngày điều trị trung bình và vòng quay giường](../pt/PT06.md) · [PT 07 Hiệu suất phòng mổ](../pt/PT07.md) · [PT 08 Hiệu suất máy chẩn đoán](../pt/PT08.md)

## Cây chỉ số

```text
Số ca nội trú phục vụ được
   = Giường-ngày sử dụng
      Số giường, số ngày
      × Công suất giường (PT 05)
   ÷ Ngày điều trị trung bình (PT 06)

Tác động gián tiếp: Hiệu suất phòng mổ (PT 07); Hiệu suất máy chẩn đoán (PT 08).
```

Dấu trước mỗi nhánh cho biết cách ghép nhánh đó với nhánh liền trước cùng cấp: × nhân, + cộng, - trừ, ÷ chia. Số PT trong ngoặc là phân tích đo nhánh đó.

## Đọc cây và truy vết

Gốc của cây là **số ca nội trú phục vụ được**. Con số này bằng **số giường-ngày sử dụng chia cho ngày điều trị trung bình**. Giường-ngày sử dụng bằng số giường nhân số ngày nhân công suất (PT 05). Ngày điều trị trung bình (PT 06) nằm ở mẫu số: rút ngắn hợp lý thì cùng số giường phục vụ thêm nhiều ca. Phòng mổ (PT 07) và máy chẩn đoán (PT 08) bao quanh cây vì chúng thường là lý do khiến người bệnh phải nằm chờ.

**Ví dụ truy vết (minh họa).** Hệ thống Bệnh viện Minh Họa phục vụ 1.800 ca nội trú, thấp hơn kế hoạch 1.980 ca. Kế hoạch dựa trên 7.326 giường-ngày và 3,7 ngày mỗi ca; thực tế là 6.900 giường-ngày và 3,83 ngày mỗi ca. Đi xuống cây, thiếu giường-ngày làm mất khoảng 115 ca, nằm lâu hơn làm mất khoảng 65 ca. Phần thiếu giường-ngày nằm gần hết ở cơ sở 2, phần nằm lâu nằm ở nhóm chờ mổ tại cơ sở 1. Kết luận: hai cơ sở cần hai việc khác nhau, một bên lấp giường, một bên rút ngắn thời gian chờ mổ.
