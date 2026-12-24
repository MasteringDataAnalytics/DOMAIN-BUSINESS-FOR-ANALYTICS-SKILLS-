# Nhóm D. Lưới điện và khách hàng

**Câu hỏi lớn**: Từ trạm biến áp tới công tơ của khách hàng, điện mất ở đâu, đứt ở đâu và tiền về có đủ không?

Năm phân tích trong nhóm này trả lời câu hỏi: bao nhiêu điện bị tổn thất, khách hàng mất điện bao lâu và vì sao, đường dây nào sắp quá tải, khách hàng dùng điện theo giờ ra sao và tiền điện có thu đủ không. Đây là nhóm có dữ liệu nội bộ sẵn nhất tại Việt Nam, nhờ công tơ điện tử đọc từ xa, nên thường cho kết quả nhanh nhất.

Phân tích trong nhóm: [PT 15 Tổn thất điện năng](../pt/PT15.md) · [PT 16 Độ tin cậy cung cấp điện](../pt/PT16.md) · [PT 17 Mức mang tải và nghẽn lưới](../pt/PT17.md) · [PT 18 Phân tích dữ liệu công tơ và biểu đồ phụ tải](../pt/PT18.md) · [PT 19 Thu tiền điện và công nợ](../pt/PT19.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Doanh thu thực thu trên mỗi kWh điện nhận
     Tỷ lệ điện bán được = 1 − tổng tổn thất
        Tổn thất kỹ thuật (PT 15, 17)
      + Tổn thất phi kỹ thuật (PT 15, 18)
   × Giá bán bình quân
        Cơ cấu khách hàng (PT 18)
        Giờ sử dụng điện (PT 18)
   × Tỷ lệ thu tiền (PT 19)

Yếu tố bao quanh: Độ tin cậy cung cấp (PT 16) · Mức mang tải lưới (PT 17)
```

## Đọc cây này thế nào

Gốc của cây là **doanh thu thực thu trên mỗi kWh điện nhận**, bằng **tỷ lệ điện bán được × giá bán bình quân × tỷ lệ thu tiền**. Tỷ lệ điện bán được bằng 1 trừ tổng tổn thất, gồm tổn thất kỹ thuật và phi kỹ thuật (PT 15). Giá bán bình quân phụ thuộc cơ cấu khách hàng và giờ dùng điện (PT 18). Tỷ lệ thu tiền nằm ở PT 19. Độ tin cậy (PT 16) và mức mang tải (PT 17) bao quanh cây: chúng không vào công thức nhưng quyết định lượng điện bán được và chi phí đầu tư.

**Ví dụ truy vết (minh họa, số giả định).** Công ty điện lực thuộc Tập đoàn Năng lượng Minh Họa giảm tổn thất từ 5,4% xuống 5,0% và giá bán bình quân tăng từ 2.100 lên 2.150 đồng/kWh. Nếu tỷ lệ thu tiền giữ ở 99,9% thì doanh thu thực thu phải đạt khoảng 2.040 đồng trên mỗi kWh nhận, nhưng thực tế chỉ khoảng 2.012 đồng. Đi xuống cây, tỷ lệ thu tiền giảm còn 98,5% vì khối cơ quan và chiếu sáng công cộng trả chậm. Trên 5.600 triệu kWh điện nhận, khoản chênh này khoảng 160 tỷ đồng, lớn hơn lợi ích của việc giảm tổn thất.

## Nên theo dõi trước

| Chỉ số | Nhịp xem | Người phụ trách |
|---|---|---|
| Tổn thất theo trạm biến áp (PT 15) | Hằng tháng | Kỹ thuật lưới |
| Số phút mất điện theo nguyên nhân (PT 16) | Hằng tuần | Vận hành lưới |
| Số giờ vượt ngưỡng mang tải (PT 17) | Hằng tuần, hằng ngày khi nắng nóng | Điều độ |
| Tỷ lệ thu tiền và tuổi nợ (PT 19) | Hằng tuần | Kế toán, kinh doanh điện |

- Sơ đồ quan hệ trạm và khách hàng đúng là điều kiện để tổn thất có ý nghĩa.
- Tổng SAIDI theo nguyên nhân phải bằng SAIDI chung; nhờ đó biết mỗi biện pháp giảm được mấy phút.
- Dữ liệu công tơ là dữ liệu cá nhân: giới hạn người xem và mục đích sử dụng.
- Lợi ích của giảm tổn thất có thể mất hết nếu tiền điện thu chậm.

## Bài thử trong một tuần

| Việc làm thử trong một tuần | Dữ liệu tối thiểu | Xem lại |
|---|---|---|
| Cân bằng điện năng 10 trạm biến áp có tổn thất cao nhất | Điện nhận tại trạm, chỉ số công tơ | PT 15 |
| Tách SAIDI quý trước theo nguyên nhân và cộng lại cho khớp | Nhật ký mất điện, số khách hàng | PT 16 |
| Phân nhóm 500 khách hàng lớn theo hình dáng phụ tải | Dữ liệu công tơ 30 phút | PT 18 |
| Lập bảng tuổi nợ theo nhóm khách hàng | Hóa đơn, ngày thanh toán | PT 19 |
