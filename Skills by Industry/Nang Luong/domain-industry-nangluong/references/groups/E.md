# Nhóm E. Năng lượng tái tạo và lưu trữ

**Câu hỏi lớn**: Nắng gió có nhiều, vậy bao nhiêu điện thật sự bán được và vào giờ nào?

Ba phân tích trong nhóm này trả lời câu hỏi: nhà máy gió, mặt trời mất bao nhiêu sản lượng vì bị cắt giảm, công suất thay đổi nhanh và khó đoán tới đâu, và pin lưu trữ có đáng đầu tư không. Đây là nhóm có doanh thu phụ thuộc nhiều nhất vào những thứ nhà máy không kiểm soát được: thời tiết và lưới điện.

Phân tích trong nhóm: [PT 20 Cắt giảm công suất năng lượng tái tạo](../pt/PT20.md) · [PT 21 Biến động công suất gió, mặt trời](../pt/PT21.md) · [PT 22 Hiệu quả đầu tư pin lưu trữ](../pt/PT22.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Doanh thu mỗi MW gió, mặt trời
     Sản lượng bán được của mỗi MW
        Sản lượng khả phát (PT 20, 21)
      − Sản lượng cắt giảm (PT 20)
      + Điện dời giờ nhờ pin (PT 22)
   × Giá bán bình quân
        Giá hợp đồng (PT 10)
        Giá theo giờ phát (PT 11, 22)

Yếu tố bao quanh: Sai số dự báo (PT 21) · Giới hạn lưới (PT 17)
```

## Đọc cây này thế nào

Gốc của cây là **doanh thu trên mỗi MW**, bằng **sản lượng bán được của mỗi MW nhân giá bán bình quân**. Sản lượng bán được bằng sản lượng khả phát trừ phần bị cắt giảm, cộng phần điện được pin dời sang giờ khác. Giá bán bình quân gồm giá theo hợp đồng và, với phần tham gia thị trường, giá theo giờ phát. Sai số dự báo và giới hạn lưới bao quanh cây: chúng quyết định phần cắt giảm và phạt sai lệch.

**Ví dụ truy vết (minh họa, số giả định).** Sáu tháng đầu năm, cụm gió và mặt trời 200 MW của Tập đoàn Năng lượng Minh Họa bán 177,8 triệu kWh, thấp hơn 189 triệu kWh cùng kỳ, dù khả phát tăng từ 195 lên 203 triệu kWh. Phần cắt giảm tăng từ 6 lên 25,2 triệu kWh, làm mất nhiều hơn phần gió nắng tốt mang lại. Với giá bình quân 1.750 đồng/kWh, doanh thu giảm khoảng 19,6 tỷ đồng. Kết luận: khả năng phát tốt hơn năm trước nhưng phần bị cắt tăng hơn bốn lần, nên bước tiếp theo là xem khả năng giải tỏa của lưới (PT 17) và phương án lưu trữ (PT 22).

## Nên theo dõi trước

| Chỉ số | Nhịp xem | Người phụ trách |
|---|---|---|
| Tỷ lệ cắt giảm theo giờ và nguyên nhân (PT 20) | Hằng tuần | Vận hành nhà máy tái tạo |
| Sai số dự báo theo tầm nhìn (PT 21) | Hằng ngày | Dự báo, chào giá |
| Hiệu suất sạc xả, dung lượng còn lại (PT 22) | Hằng tháng | Kỹ thuật |

- Ghi lại mọi lệnh giới hạn cùng mốc giờ, vì đó là bằng chứng khi làm việc với điều độ.
- Biến động 5-15 phút quan trọng hơn bình quân giờ.
- Pin lưu trữ sống nhờ chênh lệch giá, nên cần ít nhất một nguồn thu dài hạn.

## Bài thử trong một tuần

| Việc làm thử trong một tuần | Dữ liệu tối thiểu | Xem lại |
|---|---|---|
| Tách sản lượng mất của một tháng thành cắt giảm và hỏng thiết bị | Lệnh giới hạn, bức xạ, công suất phát | PT 20 |
| Tính sai số dự báo ngày tới, loại giờ bị giới hạn | Bản dự báo đã gửi, công suất thực | PT 21 |
| Lập thác nước dòng tiền cho một phương án pin 50 MW | Giá theo giờ, sản lượng bị cắt | PT 22 |
