# Nhóm A. Mạng lưới vận tải và tuyến

**Câu hỏi lớn**: Hàng đang đi qua mạng lưới nào, trên phương tiện nào, và mỗi km chạy có đáng tiền không?

Mười phân tích trong nhóm này trả lời câu hỏi: mạng lưới xe, kho, tuyến và đối tác có đang được dùng hết khả năng không, chặng nào đắt, chặng nào chậm, và lượt về có hàng hay chạy rỗng. Đây là nhóm có tác động lớn nhất tới chi phí, vì vận tải là khoản chi trực tiếp lớn của phần lớn doanh nghiệp logistics.

Phân tích trong nhóm: [PT 01 Mạng lưới và mức sử dụng năng lực](../pt/PT01.md) · [PT 02 Lựa chọn và so sánh hiệu quả nhà vận tải](../pt/PT02.md) · [PT 03 Năng lực giao hàng chặng cuối](../pt/PT03.md) · [PT 04 Quản lý rơ moóc rời và đội rơ moóc dùng chung](../pt/PT04.md) · [PT 05 Kéo container và kết nối đường sắt, đường thủy](../pt/PT05.md) · [PT 06 Hoạch định tuyến trục chính](../pt/PT06.md) · [PT 07 Giao nhận quốc tế và khoảng trống năng lực điều phối](../pt/PT07.md) · [PT 08 Gom hàng và hợp nhất trên đường vận chuyển](../pt/PT08.md) · [PT 09 Vận tải biển và đối tác giao nhận đường biển](../pt/PT09.md) · [PT 10 Hợp tác chiều về và ghép hàng liên ngành](../pt/PT10.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Lợi nhuận gộp vận tải
     Doanh thu vận tải
        Sản lượng (PT 01, 06)
      × Cước thực thu (nhóm D)
   − Chi phí vận tải
        Km chạy × chi phí km (PT 04, 05, 06, 10)
      + Thuê ngoài (PT 02, 09)

Yếu tố bao quanh: Giao chặng cuối (PT 03) · Giao nhận, điều phối (PT 07) · Gom hàng (PT 08)
```

## Đọc cây này thế nào

Gốc của cây là **lợi nhuận gộp vận tải**, bằng doanh thu vận tải trừ chi phí vận tải. Doanh thu bằng **sản lượng vận chuyển × cước thực thu** trên mỗi đơn vị. Chi phí gồm hai nhánh: xe nhà tính bằng **tổng km chạy × chi phí mỗi km**, và phần thuê ngoài trả cho nhà vận tải, hãng tàu.

Tổng km chạy gồm cả km có hàng lẫn km rỗng, nên PT 06 và PT 10 tác động thẳng tới chi phí dù doanh thu không đổi. Chặng cuối, giao nhận quốc tế và gom hàng nằm quanh cây vì chúng thay đổi cách tổ chức chuyến, từ đó thay đổi cả ba nhánh.

**Ví dụ truy vết (minh họa, số giả định).** Lợi nhuận gộp vận tải của Công ty Logistics Minh Họa giảm từ 6,0 tỷ xuống 4,5 tỷ đồng một tháng, dù doanh thu tăng từ 48,0 lên 48,6 tỷ. Đi xuống cây, chi phí tăng 2,1 tỷ, từ 42,0 lên 44,1 tỷ: km rỗng làm tăng 1,4 tỷ, thuê ngoài tăng 0,7 tỷ. Tách tiếp nhánh km rỗng theo tuyến, phần lớn nằm ở tuyến Bắc - Nam vì hợp đồng mới chỉ có hàng một chiều. Kết luận: việc cần làm là tìm hàng chiều về cho tuyến này (PT 10), không phải ép giá nhà xe.

## Nên theo dõi trước

| Chỉ số | Nhịp xem | Người phụ trách |
|---|---|---|
| Tỷ lệ km rỗng (PT 10) | Hằng tuần | Trưởng điều vận |
| Tỷ lệ nhận chuyến, đúng giờ (PT 02) | Hằng tuần | Mua dịch vụ vận tải |
| Hệ số chất tải hai chiều (PT 06) | Hằng tuần | Trưởng điều vận |
| Mức sử dụng năng lực kho, bãi (PT 01) | Hằng tháng | Vận hành mạng lưới |

- Km rỗng và hệ số chất tải là hai chỉ số nên đo đầu tiên, vì chúng thay đổi chi phí ngay cả khi doanh thu đứng yên.
- Giá cước thấp chỉ có ý nghĩa khi nhà vận tải nhận chuyến và đến đúng giờ.
- Mọi so sánh giữa các phương án phải tính cửa tới cửa, gồm cả thời gian chờ và nâng hạ.
