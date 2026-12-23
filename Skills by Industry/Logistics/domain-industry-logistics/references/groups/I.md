# Nhóm I. Khai thác cảng biển và tàu

**Câu hỏi lớn**: Mỗi giờ cầu bến, mỗi lượt cẩu và mỗi chỗ trên tàu đang tạo ra bao nhiêu tiền?

Khung 40 phân tích của Umbrex viết cho doanh nghiệp logistics thuê ngoài, không có phần khai thác cảng và tàu. MDA biên soạn thêm năm phân tích trong nhóm này vì cảng biển là cửa ngõ của xuất nhập khẩu Việt Nam. Các phân tích dùng cùng cấu trúc để người đọc nối được cầu bến, bãi, cổng và tàu với phần còn lại của chuỗi.

Phân tích trong nhóm: [PT 41 Mức sử dụng cầu bến](../pt/PT41.md) · [PT 42 Năng suất xếp dỡ và thời gian tàu ở cảng](../pt/PT42.md) · [PT 43 Thời gian quay vòng xe tại cổng và bãi](../pt/PT43.md) · [PT 44 Hiệu quả khai thác tàu container](../pt/PT44.md) · [PT 45 Doanh thu và cơ cấu hàng trên mỗi TEU qua cảng](../pt/PT45.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Lợi nhuận khai thác cảng
     Sản lượng TEU
        Giờ cầu có tàu (PT 41)
      × Năng suất xếp dỡ (PT 42)
   × Lợi nhuận mỗi TEU
        Doanh thu mỗi TEU (PT 45)
      − Chi phí mỗi TEU

Yếu tố bao quanh: Bãi và cổng (PT 43) · Hiệu quả tàu (PT 44)
```

## Đọc cây này thế nào

Gốc của cây là **lợi nhuận khai thác cảng**, bằng sản lượng TEU nhân lợi nhuận mỗi TEU. Sản lượng bị giới hạn bởi **giờ cầu bến có tàu**, **năng suất xếp dỡ** và khả năng giải phóng bãi, cổng. Lợi nhuận mỗi TEU bằng doanh thu mỗi TEU trừ chi phí mỗi TEU.

Cầu bến, bãi và cổng là ba khâu nối tiếp. Khâu chậm nhất quyết định sản lượng của cả cảng, nên thêm cẩu bờ không giúp gì khi bãi đã đầy hoặc xe xếp hàng ngoài cổng.

**Ví dụ truy vết (minh họa, số giả định).** Lợi nhuận khai thác bến Hải Phòng của Công ty Logistics Minh Họa giảm từ 38,1 tỷ xuống khoảng 36,4 tỷ đồng một tháng, dù sản lượng tăng từ 60.000 lên 63.000 TEU. Đi xuống cây, chi phí mỗi TEU giảm nhẹ từ 640 xuống 632 nghìn đồng, nhưng doanh thu mỗi TEU giảm từ 1.275 xuống 1.209 nghìn. Tách theo loại hàng, phần sản lượng tăng thêm chủ yếu là hàng trung chuyển có giá thấp. Kết luận: cần xem lại cơ cấu hàng và giá trung chuyển (PT 45), không phải ép thêm năng suất.

## Nên theo dõi trước

| Chỉ số | Nhịp xem | Người phụ trách |
|---|---|---|
| Tỷ lệ chiếm dụng cầu bến (PT 41) | Hằng ngày | Kế hoạch cầu bến |
| Số lượt mỗi giờ cẩu, giờ tàu ở cảng (PT 42) | Từng lượt tàu | Điều độ |
| Thời gian quay vòng xe (PT 43) | Hằng ngày | Khai thác bãi |
| Doanh thu mỗi TEU theo loại hàng (PT 45) | Hằng tháng | Kinh doanh cảng |

- Khâu chậm nhất trong chuỗi cầu bến, bãi, cổng quyết định sản lượng của cả cảng.
- Thời gian không làm hàng thường dễ cắt hơn là tăng tốc độ cẩu.
- Đọc sản lượng luôn kèm doanh thu mỗi TEU để thấy thay đổi cơ cấu hàng.
