# Nhóm B. Kho bãi và hoàn tất đơn hàng

**Câu hỏi lớn**: Mỗi pallet, mỗi dòng hàng đi qua kho tốn bao nhiêu giờ công và bao nhiêu mét vuông?

Năm phân tích trong nhóm này nhìn vào bên trong kho: xe chờ ở cửa bao lâu, người lấy hàng đi bao xa, hàng nằm lại mấy ngày, công đoạn đóng gói lãi hay lỗ và pallet có quay về đủ không. Chi phí kho thường tăng âm thầm, vì mỗi khâu chỉ chậm đi một chút.

Phân tích trong nhóm: [PT 11 Xếp dỡ tại cửa kho và đặt lịch hẹn](../pt/PT11.md) · [PT 12 Vị trí hàng và sơ đồ kho](../pt/PT12.md) · [PT 13 Trung chuyển thẳng không lưu kho](../pt/PT13.md) · [PT 14 Đóng gói, dán nhãn và ghép bộ](../pt/PT14.md) · [PT 15 Pallet và container dùng chung](../pt/PT15.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia. Ký hiệu & nghĩa là cùng giới hạn: khâu chậm hơn quyết định số pallet, hai khâu không nhân với nhau.

```text
Chi phí kho mỗi pallet xử lý
     Tổng chi phí kho
        Nhân công (PT 12, 14)
      + Mặt bằng (PT 01, 27)
      + Vật tư, pallet (PT 14, 15)
   ÷ Số pallet qua kho
        Năng lực cửa kho (PT 11)
      & Tốc độ luân chuyển (PT 12, 13)
```

## Đọc cây này thế nào

Gốc của cây là **chi phí kho trên mỗi pallet xử lý**, bằng tổng chi phí kho chia cho số pallet qua kho. Tử số gồm nhân công, mặt bằng và vật tư, thiết bị. Mẫu số phụ thuộc vào **năng lực cửa kho** và **tốc độ xử lý bên trong**.

Cây cho thấy một nghịch lý quen thuộc: cửa nhận hàng tắc sẽ làm giảm số pallet qua kho, đồng thời làm tăng giờ tăng ca. Cả tử số và mẫu số cùng xấu đi từ một nguyên nhân duy nhất.

**Ví dụ truy vết (minh họa, số giả định).** Chi phí kho của Công ty Logistics Minh Họa tăng từ 52.000 lên 58.000 đồng mỗi pallet. Đi xuống cây, số pallet qua kho giảm từ 40.000 xuống 38.000 mỗi tháng, trong khi tổng chi phí tăng từ 2.080 lên 2.204 triệu đồng. Phần tăng 124 triệu gần như toàn bộ là tiền tăng ca. Tách theo giờ, tăng ca tập trung ở ca chiều vì xe dồn vào hai khung giờ buổi sáng. Kết luận: việc cần làm là đặt lịch hẹn cửa kho (PT 11), chưa cần thuê thêm người.

## Nên theo dõi trước

| Chỉ số | Nhịp xem | Người phụ trách |
|---|---|---|
| Thời gian xe tại kho theo khung giờ (PT 11) | Hằng ngày | Quản lý kho |
| Dòng hàng mỗi giờ công (PT 12) | Hằng tuần | Tổ trưởng lấy hàng |
| Tỷ lệ ra trong 12 giờ (PT 13) | Hằng ngày | Điều phối trung chuyển |
| Công nợ pallet (PT 15) | Hằng tháng | Quản lý kho, kế toán |

- Cửa kho tắc vào buổi sáng làm tăng chi phí của cả ngày; san đều lượt xe trước khi thuê thêm người.
- Đổi vị trí nhóm hàng hay lấy là cách tăng năng suất ít tốn vốn nhất.
- Dịch vụ đóng gói và pallet cần được tính lãi, lỗ riêng, không gộp vào chi phí kho chung.
