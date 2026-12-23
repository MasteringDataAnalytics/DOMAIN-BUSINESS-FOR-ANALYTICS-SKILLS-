# Nhóm A. Công nghệ và hạ tầng

**Câu hỏi lớn**: Mạng lưới đang phục vụ khách hàng tốt đến đâu, và mỗi đồng đầu tư hạ tầng tạo ra bao nhiêu giá trị?

Mười lăm phân tích trong nhóm này trả lời câu hỏi: mạng lưới phủ tới đâu, chạy tốt đến mức nào, dùng phổ tần và vốn đầu tư có hiệu quả không, và hạ tầng mới (5G, cáp quang, điện toán biên, vệ tinh, cáp quang biển) nên được đầu tư theo thứ tự nào. Chúng đi từ cấp mạng truy nhập (vùng phủ, tốc độ, phổ tần) lên cấp lưu lượng (dữ liệu, nội dung, kết nối quốc tế) và cấp dịch vụ mới.

Phân tích trong nhóm: [PT 01 Chất lượng và vùng phủ mạng](../pt/PT01.md) · [PT 02 Danh mục và mức sử dụng phổ tần](../pt/PT02.md) · [PT 03 Triển khai và mức chấp nhận 5G](../pt/PT03.md) · [PT 04 Hiệu quả chi đầu tư và nâng cấp mạng](../pt/PT04.md) · [PT 05 Đo chuẩn tốc độ, độ trễ và độ tin cậy](../pt/PT05.md) · [PT 06 Mức thâm nhập cáp quang và băng rộng](../pt/PT06.md) · [PT 07 Tăng trưởng dữ liệu và quản lý lưu lượng](../pt/PT07.md) · [PT 08 Chiến lược mạng phân phối nội dung](../pt/PT08.md) · [PT 09 Chia sẻ hạ tầng và thuê ngoài](../pt/PT09.md) · [PT 10 Làm dày mạng và trạm phát sóng nhỏ](../pt/PT10.md) · [PT 11 Vệ tinh và vùng phủ nông thôn](../pt/PT11.md) · [PT 12 Dịch vụ đám mây và điện toán biên](../pt/PT12.md) · [PT 13 Triển khai điện toán biên đa truy nhập](../pt/PT13.md) · [PT 14 Đầu tư cáp quang biển](../pt/PT14.md) · [PT 15 Phân lát mạng 5G](../pt/PT15.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Chi phí mạng, mỗi GB, PT 04, 07
     Tổng chi phí mạng
        Khấu hao đầu tư (PT 04, 09, 14)
      + Thuê trạm, điện (PT 09)
   ÷ Lưu lượng phục vụ
        Thuê bao dữ liệu (PT 03, 06)
      × GB mỗi thuê bao (PT 07)

Yếu tố bao quanh: Chất lượng mạng (PT 01, 05, 10) · Phổ tần (PT 02) · Nội dung, quốc tế (PT 08, 14) · Dịch vụ mới (PT 11, 12, 13, 15)
```

## Đọc cây này thế nào

Gốc của cây là **chi phí mạng trên mỗi GB phục vụ**, một chỉ số gom cả hiệu quả đầu tư lẫn hiệu quả khai thác. Chỉ số này bằng **tổng chi phí mạng ÷ lưu lượng phục vụ**. Tổng chi phí mạng gồm khấu hao các khoản đầu tư (PT 04, 09, 14) và chi phí vận hành mạng như thuê trạm, điện, bảo trì (PT 09). Lưu lượng phục vụ bằng **số thuê bao dữ liệu × lưu lượng bình quân mỗi thuê bao** (PT 03, 06, 07). Bốn nhóm bao quanh cây là chất lượng mạng (PT 01, 05, 10), phổ tần (PT 02), kết nối nội dung và quốc tế (PT 08, 14) và dịch vụ mới (PT 11, 12, 13, 15): chúng không nằm trực tiếp trong công thức, nhưng quyết định khách hàng có ở lại và dùng nhiều hơn hay không.

**Ví dụ truy vết (minh họa).** Chi phí mạng trên mỗi GB của Nhà mạng Minh Họa quý III không giảm như kế hoạch dù lưu lượng tăng 15%. Đi xuống cây, tổng chi phí tăng 18%, nhanh hơn lưu lượng. Tách tiếp nhánh chi phí, phần tăng chủ yếu nằm ở điện năng và thuê vị trí cho 1.200 trạm 5G mới; trong khi đó lưu lượng 5G tại các trạm này mới bằng 40% kỳ vọng vì tỷ lệ thuê bao có thiết bị 5G ở khu vực đó thấp. Kết luận: việc cần làm nằm ở thúc đẩy thiết bị và gói cước 5G tại các vùng mới phủ (PT 03, PT 18), không nằm ở việc lắp thêm trạm.
