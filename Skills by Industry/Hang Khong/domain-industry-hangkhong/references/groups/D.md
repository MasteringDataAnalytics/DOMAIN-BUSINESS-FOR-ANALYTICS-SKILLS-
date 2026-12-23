# Nhóm D. Doanh thu và lợi suất

Sáu phân tích trong nhóm này trả lời câu hỏi thương mại cốt lõi: mỗi ghế-km tạo ra bao nhiêu doanh thu, từ vé, từ dịch vụ phụ trợ, từ hàng hóa và từ khách hàng thân thiết. Đây là nhóm mà định nghĩa mẫu số quyết định kết luận.

Phân tích trong nhóm: [PT 22 Doanh thu dịch vụ cốt lõi và định giá động](../pt/PT22.md) · [PT 23 Doanh thu phụ trợ](../pt/PT23.md) · [PT 24 Doanh thu hàng hóa và khai thác tải](../pt/PT24.md) · [PT 25 Lợi suất hành khách theo nhóm khách](../pt/PT25.md) · [PT 26 Dịch vụ trên chuyến bay và khác biệt sản phẩm](../pt/PT26.md) · [PT 27 Chi phí đổi thưởng và tỷ lệ điểm không sử dụng](../pt/PT27.md)

## Bối cảnh của nhóm

Ở Việt Nam, nhóm phân tích này có ba đặc thù. Thứ nhất, giá vé nội địa hạng phổ thông cơ bản có trần theo nhóm cự ly, tối đa 4 triệu đồng mỗi vé một chiều[31]. Thứ hai, mô hình chi phí thấp với doanh thu phụ trợ lớn đã định hình thị trường. Thứ ba, hàng hóa quốc tế đến và đi từ Việt Nam chủ yếu do hãng nước ngoài chuyên chở, với hơn 80% thị phần[72].

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm D: doanh thu trên mỗi ghế-km đến từ đâu?*

```text
Doanh thu mỗi ghế-km (RASK)
   = Load factor × Yield + Doanh thu ngoài vé ÷ ASK
   × Yield hành khách
        Định giá động, hạng đặt chỗ (PT 22)
        Lợi suất theo nhóm khách (PT 25)
   + Doanh thu phụ trợ
        Hành lý, chỗ ngồi, gói dịch vụ (PT 23)
        Dịch vụ trên chuyến bay (PT 26)
   + Doanh thu hàng hóa
        Hàng hóa, tải khoang bụng (PT 24)
   − Chi phí đổi thưởng
        Đổi thưởng, điểm không sử dụng (PT 27)

Liên kết ngang: Phụ trợ (23) bù cho giá vé cơ bản thấp; so tỷ trọng phụ trợ chỉ có nghĩa khi cùng mẫu số.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Sáu phân tích của nhóm D cùng phục vụ một kết quả: RASK. Driver Tree dưới đây chẻ RASK thành lợi suất và load factor của vé, cộng doanh thu phụ trợ và hàng hóa, trừ chi phí đổi thưởng của chương trình hội viên.

**Ví dụ đọc cây (tình huống giả định).** RASK quý này giảm dù load factor tăng. Đi từ gốc xuống: yield giảm vì tỷ trọng vé hạng thấp tăng (PT 22), trong khi doanh thu phụ trợ mỗi khách không đổi (PT 23). Câu hỏi hành động: có nên đóng bớt hạng đặt chỗ giá thấp sớm hơn ở các chuyến cao điểm không.
