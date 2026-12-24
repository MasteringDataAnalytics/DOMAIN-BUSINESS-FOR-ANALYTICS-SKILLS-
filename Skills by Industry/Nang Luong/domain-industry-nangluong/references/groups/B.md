# Nhóm B. Vận hành nhà máy điện

**Câu hỏi lớn**: Nhà máy đang chạy hết khả năng chưa, và mỗi kWh tốn bao nhiêu nhiên liệu?

Bốn phân tích trong nhóm này trả lời câu hỏi: nhà máy phát được bao nhiêu so với khả năng, ngừng máy vì lý do gì, mỗi kWh tốn bao nhiêu nhiệt và nhiên liệu có về đúng hạn, đúng chất lượng không. Đây là nơi dữ liệu dày nhất, vì hệ thống điều khiển ghi hàng nghìn thông số mỗi giây, nhưng cũng là nơi dữ liệu ít được chuyển thành tiền nhất.

Phân tích trong nhóm: [PT 06 Công suất và hệ số công suất](../pt/PT06.md) · [PT 07 Độ khả dụng và ngừng máy sự cố](../pt/PT07.md) · [PT 08 Suất hao nhiệt](../pt/PT08.md) · [PT 09 Chuỗi cung ứng nhiên liệu](../pt/PT09.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Lợi nhuận gộp phát điện
     Sản lượng điện
        Công suất đặt × số giờ (PT 06)
      × Độ khả dụng (PT 07)
      × Mức huy động (PT 06)
   × Biên mỗi kWh
        Giá điện (nhóm C)
      − Suất hao nhiệt (PT 08) × Giá nhiên liệu trên đơn vị nhiệt (PT 09)
```

## Đọc cây này thế nào

Gốc của cây là **lợi nhuận gộp phát điện**, bằng **sản lượng nhân biên mỗi kWh**. Sản lượng phụ thuộc công suất đặt, độ khả dụng (máy có sẵn sàng không, PT 07) và mức huy động (hệ thống có gọi máy chạy không, PT 06). Biên mỗi kWh bằng giá điện trừ chi phí nhiên liệu, mà chi phí nhiên liệu bằng suất hao nhiệt (PT 08) nhân giá nhiên liệu (PT 09). Tách như vậy để phân biệt phần nhà máy kiểm soát được với phần do thị trường quyết định.

**Ví dụ truy vết (minh họa, số giả định).** Lợi nhuận gộp nhà máy than của Tập đoàn Năng lượng Minh Họa giảm từ 2.100 xuống 1.780 tỷ đồng dù sản lượng tăng từ 6,31 lên 6,94 tỷ kWh. Sản lượng tăng góp thêm 210 tỷ đồng, nhưng biên mỗi kWh giảm từ 333 xuống 257 đồng làm mất 530 tỷ đồng. Trong 76 đồng biên mất đi, giá than tăng chiếm 52 đồng, suất hao nhiệt xấu đi chiếm 22 đồng, giá điện giảm chiếm 2 đồng. Kết luận: phần nhà máy tự xử lý được nằm ở suất hao nhiệt (PT 08), tương đương khoảng 153 tỷ đồng mỗi năm.

## Nên theo dõi trước

| Chỉ số | Nhịp xem | Người phụ trách |
|---|---|---|
| Giờ ngừng sự cố, theo nguyên nhân (PT 07) | Hằng ngày | Giám đốc nhà máy |
| Suất hao nhiệt đã hiệu chỉnh tải (PT 08) | Hằng ngày | Kỹ thuật |
| Số ngày tồn kho nhiên liệu thấp nhất (PT 09) | Hằng ngày | Mua nhiên liệu |
| Sản lượng mất theo ba nguyên nhân (PT 06) | Hằng tháng | Kế hoạch |

- Hệ số công suất thấp có ba lý do khác nhau; phải tách trước khi quy trách nhiệm.
- Vài phần trăm suất hao nhiệt có thể đáng giá hơn trăm tỷ đồng mỗi năm.
- Đánh giá nhà cung cấp nhiên liệu theo tổng chi phí trên đơn vị nhiệt.

## Bài thử trong một tuần

| Việc làm thử trong một tuần | Dữ liệu tối thiểu | Xem lại |
|---|---|---|
| Lập Pareto giờ ngừng sự cố của một tổ máy trong 12 tháng | Nhật ký ngừng máy, mã nguyên nhân | PT 07 |
| Vẽ suất hao nhiệt theo tháng và quy phần vượt ra tiền | Lượng than, nhiệt trị, sản lượng tinh | PT 08 |
| So chi phí thực trên đơn vị nhiệt của hai nguồn than | Hợp đồng, giám định, phạt tàu chờ | PT 09 |
