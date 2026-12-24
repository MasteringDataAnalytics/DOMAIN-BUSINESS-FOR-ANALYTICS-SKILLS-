# Nhóm H. Hàng không, lữ hành và điểm vui chơi

**Câu hỏi lớn**: Lịch bay, tour và khu vui chơi đang báo trước điều gì về nhu cầu phòng trong những tháng tới?

Ba phân tích trong nhóm này do MDA bổ sung vào khung ban đầu, vì khách sạn ở Việt Nam không đứng một mình: khách phải bay tới, nhiều người đi theo tour và chọn điểm đến vì khu vui chơi. Nhóm này nối ngành Du lịch - Khách sạn với dữ liệu ngành Hàng không và mở rộng khung cho công ty lữ hành, khu vui chơi.

Phân tích trong nhóm: [PT 34 Số ghế bay, giá vé và nhu cầu phòng](../pt/PT34.md) · [PT 35 Hiệu quả tour trọn gói và tỷ lệ lấp đầy tour](../pt/PT35.md) · [PT 36 Doanh thu trên mỗi khách tại khu vui chơi](../pt/PT36.md)

## Cây chỉ số

```text
Doanh thu điểm đến từ khách bay
     Số khách bay tới
        Số ghế bay mở bán (PT 34)
      × Hệ số sử dụng ghế (PT 34)
   × Chi tiêu mỗi khách
        Tiền phòng (nhóm A)
      + Tiền tour (PT 35)
      + Khu vui chơi (PT 36)
```

## Đọc cây này thế nào

Gốc của cây là **doanh thu du lịch của một điểm đến phụ thuộc đường bay**, gồm phòng, tour và vé vui chơi. Doanh thu này bằng **số khách bay tới × chi tiêu mỗi khách**. Số khách bằng số ghế bay mở bán nhân với hệ số sử dụng ghế (PT 34), hai chỉ số quen thuộc của ngành hàng không. Chi tiêu mỗi khách gồm tiền phòng (nhóm A), tiền tour (PT 35) và chi tiêu tại khu vui chơi (PT 36). Với điểm đến có nhiều khách đường bộ, cần thêm một nhánh riêng cho nhóm này.

**Ví dụ truy vết (minh họa, số giả định).** Doanh thu mùa thu tại điểm đến của Công ty Du lịch Minh Họa giảm 8% so với cùng kỳ. Đi xuống cây, chi tiêu mỗi khách gần như không đổi (giảm 0,5%). Ở nhánh lượng khách, số ghế bay giảm 12% vì một hãng cắt tần suất, hệ số sử dụng ghế tăng từ 78% lên 82% nên bù lại một phần, lượng khách giảm khoảng 7,5%. Bước tiếp theo: hướng chiến dịch sang khách lái xe được và làm việc với hãng bay (PT 34) trước khi nghĩ tới giảm giá phòng.

## Ba điều cần nhớ

- Số ghế bay có thể báo trước nhu cầu phòng, nhưng phải loại mùa vụ trước khi tin vào tương quan.
- Với tour, số khách hòa vốn cần được nhìn thấy mỗi ngày, trước hạn phạt hủy dịch vụ.
- Khi sức chứa có hạn, tăng chi tiêu bên trong quan trọng hơn thêm khách.

## Tự kiểm tra với dữ liệu của người dùng

- Bạn có biết tuần tới có bao nhiêu ghế bay đến điểm đến của mình không?
- Bao nhiêu tour sắp khởi hành đang dưới số khách hòa vốn?
- Vé vui chơi trong gói phòng được phân bổ giá theo quy tắc nào?
