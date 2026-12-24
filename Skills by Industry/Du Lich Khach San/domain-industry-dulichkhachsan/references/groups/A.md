# Nhóm A. Doanh thu phòng, giá và kênh đặt

**Câu hỏi lớn**: Mỗi đêm phòng đang được bán cho ai, giá bao nhiêu, qua kênh nào, và khách sạn giữ lại được bao nhiêu?

Bảy phân tích trong nhóm này trả lời câu hỏi cốt lõi của mọi khách sạn: đêm nay bán được bao nhiêu phòng, giá nào, cho ai và qua đâu. Đây là nhóm nền tảng, vì doanh thu phòng thường là phần lớn nhất trong doanh thu và cũng là phần quyết định các bộ phận còn lại có khách để phục vụ hay không.

Phân tích trong nhóm: [PT 01 Công suất phòng và giá phòng bình quân](../pt/PT01.md) · [PT 02 Xu hướng doanh thu trên mỗi phòng sẵn có](../pt/PT02.md) · [PT 03 Cơ cấu kênh phân phối và nguồn đặt phòng](../pt/PT03.md) · [PT 04 Cơ cấu khách đoàn và khách lẻ](../pt/PT04.md) · [PT 05 Thời gian lưu trú và tối ưu giá](../pt/PT05.md) · [PT 06 Thời gian đặt trước và nhịp đặt phòng](../pt/PT06.md) · [PT 07 Tỷ lệ xem trên đặt và bỏ dở đặt phòng trực tuyến](../pt/PT07.md)

## Cây chỉ số

```text
RevPAR ròng, sau chi phí kênh
     RevPAR (PT 02)
        Công suất phòng (PT 01, 06)
      × Giá phòng ADR (PT 01, 04, 05)
   − Chi phí kênh mỗi phòng (PT 03)
        Doanh thu kênh thu phí (PT 03, 07)
      × Mức hoa hồng (PT 03)
```

## Đọc cây này thế nào

Gốc của cây là **doanh thu phòng ròng trên mỗi phòng sẵn có**, tức số tiền còn lại sau khi trả chi phí kênh bán. Nhánh trên là doanh thu trên mỗi phòng sẵn có (RevPAR, Revenue per Available Room), bằng **công suất phòng × giá phòng bình quân** (ADR, Average Daily Rate). Công suất phụ thuộc nhịp đặt phòng (PT 06), giá phòng phụ thuộc cơ cấu khách và thời gian lưu trú (PT 04, 05). Nhánh dưới là chi phí kênh, bằng **doanh thu qua kênh thu phí × mức hoa hồng** (PT 03). Kênh trực tiếp mạnh hay yếu được quyết định trên website (PT 07).

**Ví dụ truy vết (minh họa, số giả định).** RevPAR của khu nghỉ dưỡng thuộc Công ty Du lịch Minh Họa giữ nguyên 1.340 nghìn đồng, nhưng phần giữ lại sau chi phí kênh giảm. Đi xuống cây, công suất và giá không đổi. Ở nhánh kênh, tỷ trọng doanh thu qua OTA tăng từ 45% lên 58% và hoa hồng bình quân tăng từ 18% lên 20%, nên chi phí kênh tăng từ khoảng 109 lên 155 nghìn đồng mỗi phòng mỗi đêm. Với 300 phòng, mức hụt khoảng 420 triệu đồng mỗi tháng. Kết luận: việc cần làm nằm ở kênh bán (PT 03, 07), không nằm ở giá phòng.

## Ba điều cần nhớ

- Đọc công suất, giá phòng và chi phí kênh cùng lúc; tách riêng từng chỉ số dễ dẫn tới giảm giá sai chỗ.
- Nhịp đặt phòng là chỉ số duy nhất trong nhóm cho bạn thời gian để hành động trước khi đêm đó trôi qua.
- Phần doanh thu giữ lại sau hoa hồng mới là con số để so các kênh.

## Tự kiểm tra với dữ liệu của người dùng

- Phòng sẵn có trong báo cáo của bạn có trừ phòng hỏng không, và ai quyết định điều đó?
- Bạn có ảnh chụp số phòng đã đặt của ngày này năm trước không?
- Tổng chi phí của kênh lớn nhất là bao nhiêu phần trăm, tính cả các chương trình đi kèm?
