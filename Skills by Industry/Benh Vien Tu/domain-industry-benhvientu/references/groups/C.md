# Nhóm C. Doanh thu và nguồn chi trả

Bốn phân tích trong nhóm này tách doanh thu bệnh viện theo người trả tiền, theo ca bệnh, theo chuyên khoa và theo giá. Hai bệnh viện cùng doanh thu có thể rất khác nhau nếu một bên thu tiền ngay, bên kia chờ bảo hiểm nhiều tháng.

Phân tích trong nhóm: [PT 09 Cơ cấu doanh thu theo nguồn chi trả](../pt/PT09.md) · [PT 10 Doanh thu trên lượt khám và trên ca nội trú](../pt/PT10.md) · [PT 11 Doanh thu theo chuyên khoa](../pt/PT11.md) · [PT 12 Giá dịch vụ và phần người bệnh tự trả](../pt/PT12.md)

## Cây chỉ số

```text
Doanh thu khám chữa bệnh
   = Số lượt, số ca (nhóm A, B)
   × Doanh thu mỗi ca (PT 10)
      Cơ cấu chuyên khoa (PT 11)
      × Giá dịch vụ (PT 12)
      × Cơ cấu nguồn trả (PT 09)
```

Dấu trước mỗi nhánh cho biết cách ghép nhánh đó với nhánh liền trước cùng cấp: × nhân, + cộng, - trừ, ÷ chia. Số PT trong ngoặc là phân tích đo nhánh đó.

## Đọc cây và truy vết

Gốc của cây là **doanh thu khám chữa bệnh**. Chỉ số này bằng **số lượt, số ca nhân với doanh thu mỗi lượt, mỗi ca** (PT 10). Doanh thu mỗi ca lại phụ thuộc ba yếu tố: cơ cấu chuyên khoa và mức độ nặng (PT 11), giá dịch vụ (PT 12) và cơ cấu nguồn chi trả (PT 09), vì cùng một dịch vụ nhưng mỗi nguồn trả một mức khác nhau.

**Ví dụ truy vết (minh họa).** Doanh thu tháng của Hệ thống Bệnh viện Minh Họa tăng từ 84 tỷ lên 90 tỷ đồng. Đi xuống cây: ngoại trú tăng 3,0 tỷ, khám sức khỏe doanh nghiệp tăng 3,3 tỷ, còn nội trú giảm 0,3 tỷ. Trong nội trú, bớt 90 ca làm mất khoảng 1,7 tỷ, doanh thu mỗi ca cao hơn 0,8 triệu đồng bù lại khoảng 1,4 tỷ. Kết luận: hơn một nửa mức tăng đến từ khám sức khỏe, mảng phụ thuộc vào số hợp đồng ký được mỗi quý, trong khi doanh thu nội trú gần như đứng yên.
