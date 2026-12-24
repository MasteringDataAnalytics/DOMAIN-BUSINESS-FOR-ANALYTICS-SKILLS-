# Nhóm I. Giá, khuyến mãi và mùa sale

**Câu hỏi lớn**: Giảm giá, voucher và ngày siêu sale đang tạo thêm đơn có lãi, hay chỉ dời đơn và tặng tiền cho người vốn sẽ mua?

Bốn phân tích trong nhóm này đo hiệu quả của các công cụ giá: khách phản ứng với giá ra sao, voucher tạo thêm bao nhiêu đơn thật, ngày siêu sale bán thêm bao nhiêu sau khi trừ phần nhu cầu bị kéo lùi, và dự báo nhu cầu mùa sale có đủ chính xác để chuẩn bị hàng. Trên sàn, lịch khuyến mãi dày đặc theo các ngày đôi, nên đây là nhóm phân tích lặp lại nhiều nhất trong năm.

Phân tích trong nhóm: [PT 33 Độ co giãn giá và chỉ số giá so với đối thủ](../pt/PT33.md) · [PT 34 Hiệu quả voucher và mã giảm giá](../pt/PT34.md) · [PT 35 Hậu kiểm chiến dịch ngày đôi](../pt/PT35.md) · [PT 36 Dự báo nhu cầu mùa sale](../pt/PT36.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Lãi tăng thêm, từ khuyến mãi
     Đơn tăng thêm thật
        Độ nhạy giá (PT 33)
      × Mức ưu đãi (PT 34)
   × Lãi mỗi đơn (sau giảm, nhóm J)
   − Chi phí khuyến mãi
        Giảm cho đơn vốn có (PT 34)
      + Nhu cầu kéo lùi (PT 35)

Yếu tố bao quanh: Dự báo nhu cầu, tồn kho (PT 36)
```

## Đọc cây này thế nào

Gốc của cây là **lãi tăng thêm từ khuyến mãi**. Chỉ số này bằng **số đơn tăng thêm thật × lãi mỗi đơn sau giảm giá − chi phí khuyến mãi**. Đơn tăng thêm phụ thuộc vào độ nhạy giá của khách (PT 33) và mức ưu đãi (PT 34). Chi phí khuyến mãi gồm phần giảm giá tặng cho các đơn vốn sẽ có (PT 34) và phần nhu cầu bị kéo lùi: khách chờ ngày sale nên không mua trước đó (PT 35). Yếu tố bao quanh là dự báo nhu cầu (PT 36), quyết định có đủ hàng để bán hay không.

**Ví dụ truy vết (minh họa).** Chiến dịch 11.11 của Công ty Thương mại điện tử Minh Họa có GMV ngày gấp hơn 5 lần ngày thường nhưng lãi cả tháng 11 chỉ tăng 6%. Đi xuống cây, ba ngày trước sale bán thấp hơn ngày thường 15-20% vì khách chờ; voucher giảm 10% được dùng chủ yếu bởi khách cũ vốn sẽ mua. Kết luận: cần đo đơn tăng thêm thật (PT 34, 35) và thiết kế voucher nhắm khách mới, khách ngủ đông thay vì voucher chung.
