# Nhóm G. Giao hàng chặng cuối và COD

**Câu hỏi lớn**: Giao một đơn tới tay khách thật sự tốn bao nhiêu, bao nhiêu đơn phải giao lại, và tiền thu hộ về chậm tới đâu?

Bốn phân tích trong nhóm này đo khâu mà cửa hàng truyền thống không có: đưa từng kiện hàng tới từng địa chỉ. Chi phí giao mỗi đơn khác nhau theo vùng và cân nặng, đơn COD có rủi ro giao thất bại cao hơn đơn trả trước, các hãng vận chuyển khác nhau về chất lượng, và tiền thu hộ cần thời gian để về tài khoản. Đây là nơi chi phí giao hàng, một trong ba chỉ số đặc trưng của thương mại điện tử, được tách tới từng đơn.

Phân tích trong nhóm: [PT 25 Chi phí giao hàng mỗi đơn](../pt/PT25.md) · [PT 26 Giao thành công lần đầu và giao thất bại](../pt/PT26.md) · [PT 27 So sánh đơn vị vận chuyển](../pt/PT27.md) · [PT 28 Rủi ro COD và đối soát tiền thu hộ](../pt/PT28.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Chi phí giao, mỗi đơn thành công
     Cước mỗi lần giao
        Vùng, cân nặng (PT 25)
      × Bảng giá hãng (PT 27)
   × Số lần giao (mỗi đơn)
        Thành công lần đầu (PT 26)
      + Hoàn do thất bại (PT 26)
   + Chi phí COD
        Phí thu hộ (PT 28)
      + Vốn chờ đối soát (PT 28)
```

## Đọc cây này thế nào

Gốc của cây là **chi phí giao hàng trên mỗi đơn giao thành công**. Chỉ số này bằng **cước mỗi lần giao × số lần giao trung bình mỗi đơn**, cộng **chi phí COD** (phí thu hộ và chi phí vốn của tiền chờ đối soát). Cước mỗi lần giao phụ thuộc vùng giao, cân nặng (PT 25) và bảng giá của hãng (PT 27). Số lần giao phụ thuộc tỷ lệ giao thành công lần đầu (PT 26): một đơn giao thất bại rồi hoàn về tốn cước hai chiều mà không có doanh thu. Chi phí COD thuộc PT 28.

**Ví dụ truy vết (minh họa).** Chi phí giao hàng trên mỗi đơn thành công của Công ty Thương mại điện tử Minh Họa quý III tăng 9% dù hãng vận chuyển giảm cước 5%. Đi xuống cây, cước mỗi lần giao đúng là giảm, nhưng tỷ lệ đơn COD tăng theo các phiên livestream, kéo tỷ lệ hoàn do giao thất bại từ 6% lên 9%. Kết luận: việc cần làm là giảm rủi ro COD (PT 26, 28), không phải tiếp tục ép cước.
