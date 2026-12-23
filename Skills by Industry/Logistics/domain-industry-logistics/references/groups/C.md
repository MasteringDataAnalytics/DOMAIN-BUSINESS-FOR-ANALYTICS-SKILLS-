# Nhóm C. Công nghệ và dữ liệu

**Câu hỏi lớn**: Dữ liệu có đang chạy nhanh bằng hàng hóa, và khoản đầu tư công nghệ có thật sự tạo ra tiền không?

Năm phân tích trong nhóm này đánh giá các hệ thống mà mọi nhóm khác phụ thuộc vào: chứng từ có đi tự động không, vị trí hàng có thấy được không, báo cáo có dùng để ra quyết định không, sàn ghép hàng có giúp tìm xe nhanh hơn không và phần mềm quản lý vận tải có hoàn vốn không.

Phân tích trong nhóm: [PT 16 Tích hợp hệ thống và trao đổi dữ liệu điện tử](../pt/PT16.md) · [PT 17 Theo dõi hành trình theo thời gian thực](../pt/PT17.md) · [PT 18 Mức trưởng thành của phân tích và báo cáo](../pt/PT18.md) · [PT 19 Sàn ghép hàng và chợ vận tải số](../pt/PT19.md) · [PT 20 Triển khai hệ thống quản lý vận tải và hiệu quả đầu tư](../pt/PT20.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Giá trị ròng từ công nghệ
     Lợi ích đo được
        Giờ công tiết kiệm (PT 16)
      + Chi phí vận tải giảm (PT 19, 20)
      + Phạt tránh được (PT 17)
   − Tổng chi phí (PT 20)
        Bản quyền, triển khai
      + Dữ liệu, đào tạo

Yếu tố bao quanh: Chất lượng dữ liệu (PT 16, 18) · Mức độ dùng hệ thống (PT 18, 20)
```

## Đọc cây này thế nào

Gốc của cây là **giá trị ròng từ công nghệ**, bằng lợi ích đo được trừ tổng chi phí. Lợi ích gồm ba nguồn: giờ công tiết kiệm nhờ chứng từ tự động, chi phí vận tải giảm nhờ điều xe tốt hơn, và tiền phạt, khiếu nại tránh được nhờ thấy sớm sự cố.

Chất lượng dữ liệu và mức độ dùng hệ thống nằm ngoài công thức nhưng quyết định lợi ích có thành thật hay không. Một phần mềm chỉ 60% điều vận dùng sẽ không tạo ra 60% lợi ích, vì các quyết định ghép chuyến cần nhìn thấy toàn bộ xe.

**Ví dụ truy vết (minh họa, số giả định).** Công ty Logistics Minh Họa kỳ vọng 3,6 tỷ đồng lợi ích trong năm đầu dùng TMS mới, thực tế đạt 2,1 tỷ. Đi xuống cây, phần thiếu 1,5 tỷ gồm 1,2 tỷ ở nhánh chi phí vận tải và 0,3 tỷ ở nhánh giờ công. Tách tiếp nhánh vận tải, chỉ 58% số chuyến được lập kế hoạch trên hệ thống; phần còn lại vẫn điều qua nhóm chat. Kết luận: việc cần làm là đưa toàn bộ điều vận lên một hệ thống (PT 20), chưa cần mua thêm phân hệ.

## Nên theo dõi trước

| Chỉ số | Nhịp xem | Người phụ trách |
|---|---|---|
| Tỷ lệ chuyến lập trên hệ thống (PT 20) | Hằng tuần | Trưởng điều vận |
| Sai số giờ đến dự kiến (PT 17) | Hằng tuần | Điều vận, chăm sóc khách hàng |
| Tỷ lệ chứng từ tự động (PT 16) | Hằng tháng | Công nghệ thông tin |
| Điểm trưởng thành phân tích (PT 18) | Hai lần mỗi năm | Đội dữ liệu |

- Thống nhất định nghĩa trước, tự động hóa sau, dự báo cuối cùng.
- Lợi ích của công nghệ phải đo bằng chi phí mỗi km, giờ công và số sự cố tránh được.
- Hệ thống chỉ tạo giá trị khi gần như toàn bộ chuyến hàng được lập trên đó.
