# Nhóm H. Tối ưu chi phí và hiệu quả

**Câu hỏi lớn**: Tiền vận chuyển đang rò rỉ ở phương thức, ở hóa đơn, ở phụ phí hay ở những km không có hàng?

Bốn phân tích trong nhóm này tìm tiền trong chi phí vận tải: chọn đúng phương thức, trả đúng hóa đơn, kiểm soát phụ phí và nối chuyến để xe ít chạy rỗng. Phần lớn khoản tiết kiệm ở đây không cần đầu tư lớn, chỉ cần đối chiếu đủ kỹ.

Phân tích trong nhóm: [PT 37 Cơ cấu phương thức và chi phí vận tải](../pt/PT37.md) · [PT 38 Kiểm tra và thanh toán hóa đơn cước](../pt/PT38.md) · [PT 39 Phụ phí và phí phát sinh](../pt/PT39.md) · [PT 40 Chuyến nối liên tục và vòng xe khép kín](../pt/PT40.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Tổng chi phí vận tải
     Cước chính
        Tấn.km (PT 37)
      × Chi phí mỗi tấn.km (PT 37, 40)
   + Phụ phí ròng
        Phụ phí phát sinh (PT 39)
      − Thu lại từ khách (PT 39)
   + Sai lệch hóa đơn (PT 38)
```

## Đọc cây này thế nào

Gốc của cây là **tổng chi phí vận tải**, bằng cước chính cộng phụ phí cộng sai lệch hóa đơn. Cước chính bằng khối lượng luân chuyển (tấn.km) nhân chi phí mỗi tấn.km. Chi phí mỗi tấn.km phụ thuộc vào cơ cấu phương thức và tỷ lệ km rỗng.

Ba nhánh có ba chủ khác nhau: cước chính thuộc điều vận, phụ phí thuộc cả khách hàng và nhà vận tải, sai lệch hóa đơn thuộc kế toán. Đọc tổng chi phí mà không tách nhánh sẽ không biết giao việc cho ai.

**Ví dụ truy vết (minh họa, số giả định).** Tổng chi phí vận tải tháng 10 của Công ty Logistics Minh Họa tăng từ 9,6 tỷ lên 10,4 tỷ đồng với sản lượng gần như không đổi. Đi xuống cây, phần tăng 0,8 tỷ gồm 0,50 tỷ cước chính, 0,25 tỷ phụ phí và 0,05 tỷ sai lệch hóa đơn. Tách nhánh phụ phí, phần lớn là lưu container ở hai khách hàng mở kho chậm. Kết luận: cần thu hồi phụ phí từ hai khách này (PT 39) và rà lại km rỗng (PT 40).

## Nên theo dõi trước

| Chỉ số | Nhịp xem | Người phụ trách |
|---|---|---|
| Tỷ lệ thu lại phụ phí (PT 39) | Hằng tháng | Kế toán, kinh doanh |
| Tỷ lệ sai lệch hóa đơn (PT 38) | Hằng tháng | Kế toán |
| Doanh thu mỗi xe mỗi ngày (PT 40) | Hằng tuần | Trưởng điều vận |
| Tỷ trọng hàng có thể chuyển phương thức (PT 37) | Hằng quý | Ban vận hành |

- Mỗi nhánh chi phí cần một người chịu trách nhiệm: cước chính, phụ phí và hóa đơn.
- Phụ phí không có bằng chứng thời gian gần như không thu lại được.
- Chuyển phương thức nên bắt đầu từ lô hàng có nhiều ngày dư trước hạn giao.
