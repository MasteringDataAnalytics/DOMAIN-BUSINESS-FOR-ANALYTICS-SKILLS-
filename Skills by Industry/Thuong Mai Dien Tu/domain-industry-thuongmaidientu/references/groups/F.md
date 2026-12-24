# Nhóm F. Tồn kho và hoàn tất đơn

**Câu hỏi lớn**: Đơn được đóng gói đủ nhanh, đủ đúng và đủ rẻ chưa, và hàng có sẵn đúng lúc khách cần không?

Bốn phân tích trong nhóm này nhìn vào phần việc diễn ra sau khi khách bấm đặt hàng và trước khi đơn vị vận chuyển tới lấy: xử lý đơn nhanh hay chậm, lấy hàng, đóng gói đúng hay sai, tồn kho đủ hay thừa, và mỗi đơn tốn bao nhiêu để hoàn tất. Ở thương mại điện tử, kho không chỉ là chi phí mà còn là điều kiện để giữ điểm gian hàng và tránh hủy đơn.

Phân tích trong nhóm: [PT 21 Thời gian xử lý đơn đến khi bàn giao vận chuyển](../pt/PT21.md) · [PT 22 Độ chính xác lấy hàng và đóng gói](../pt/PT22.md) · [PT 23 Vòng quay tồn kho và hết hàng trên sàn](../pt/PT23.md) · [PT 24 Chi phí hoàn tất mỗi đơn](../pt/PT24.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Chi phí hoàn tất, mỗi đơn, PT 24
     Chi phí kho
        Lấy, đóng gói (PT 21, 24)
      + Vật tư (PT 24)
      + Lưu kho (PT 23, 24)
   + Chi phí sai sót
        Tỷ lệ lỗi (PT 22)
      × Chi phí mỗi lỗi (PT 22)

Yếu tố bao quanh: Thời gian xử lý (PT 21) · Tồn kho, hết hàng (PT 23)
```

## Đọc cây này thế nào

Gốc của cây là **chi phí hoàn tất mỗi đơn** (PT 24), gồm **chi phí kho** (nhân công lấy và đóng gói, vật tư, lưu kho) cộng **chi phí sai sót** (tỷ lệ lỗi × chi phí xử lý mỗi lỗi, PT 22). Hai yếu tố bao quanh, thời gian xử lý (PT 21) và tình trạng tồn kho (PT 23), không nằm trong công thức chi phí nhưng quyết định đơn có bị hủy vì giao trễ hoặc hết hàng hay không, tức là ảnh hưởng tới GMV và điểm gian hàng.

**Ví dụ truy vết (minh họa).** Chi phí hoàn tất mỗi đơn của Công ty Thương mại điện tử Minh Họa tháng 11 tăng từ 10.500 lên 12.800 đồng. Đi xuống cây, nhân công tăng vì thuê thời vụ dịp 11.11, nhưng phần lớn mức tăng đến từ chi phí sai sót: tỷ lệ lỗi giao sai mẫu, thiếu hàng tăng từ 1,2% lên 2,0% đơn khi nhân sự mới chưa quen kho. Kết luận: cần chuẩn hóa vị trí hàng và quét mã khi đóng gói (PT 22) trước mùa sale, không chỉ thuê thêm người.
