# Nhóm C. Bán hàng, giá và tồn kho

Bảy phân tích trong nhóm này đo trái tim thương mại của chủ đầu tư: sản phẩm được bán nhanh hay chậm, giá niêm yết và giá thực thu chênh nhau bao nhiêu, kênh nào bán hiệu quả, hàng tồn nằm ở đâu, và doanh số hôm nay sẽ thành doanh thu khi nào.

Phân tích trong nhóm: [PT 13 Tốc độ bán hàng và tỷ lệ hấp thụ](../pt/PT13.md) · [PT 14 Định giá và bảng giá theo căn](../pt/PT14.md) · [PT 15 Chiết khấu, chính sách thanh toán và giá thực thu](../pt/PT15.md) · [PT 16 Tồn kho và tuổi tồn kho](../pt/PT16.md) · [PT 17 Hiệu quả kênh phân phối và đại lý](../pt/PT17.md) · [PT 18 Phễu khách hàng và hiệu quả marketing dự án](../pt/PT18.md) · [PT 19 Doanh số, doanh thu ghi nhận và giá trị đã bán chưa bàn giao](../pt/PT19.md)

## Bối cảnh của nhóm

Năm 2026 là năm thanh khoản trở thành chỉ số được theo dõi nhiều nhất. VARS IRE ghi nhận tỷ lệ hấp thụ nhà ở mới cả nước giảm liên tục ba quý, còn 39,3% trong quý III[2]. Tại Hà Nội, CBRE ghi nhận số căn hộ bán được trong quý III giảm 66% so với cùng kỳ[71]. Trong bối cảnh đó, chủ đầu tư cạnh tranh bằng chiết khấu và chính sách thanh toán nhiều hơn bằng giá niêm yết, nên dữ liệu giá thực thu trở nên quan trọng hơn giá chào bán.

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm C: doanh số được tạo ra thế nào?*

```text
Doanh số bán hàng thực thu
   = Số căn bán được × Giá thực thu mỗi căn − Hợp đồng hủy
   × Số căn bán được
        Tốc độ bán, tỷ lệ hấp thụ (PT 13)
        Phễu khách hàng, marketing (PT 18)
        Kênh phân phối, đại lý (PT 17)
   × Giá thực thu mỗi căn
        Bảng giá theo căn (PT 14)
        Chiết khấu, chính sách (PT 15)
   !  (chỉ báo) Hàng tồn
        Tồn kho, tuổi tồn kho (PT 16)
   !  (thời điểm) Chuyển doanh số thành doanh thu
        Doanh số, doanh thu, backlog (PT 19)

Liên kết ngang: Chiết khấu tăng (15) có thể giữ tốc độ bán (13) nhưng làm giảm giá thực thu; luôn đọc cả hai.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Bảy phân tích của nhóm C cùng phục vụ một kết quả: doanh số bán hàng thực thu trong kỳ. Cách đọc: cây chẻ doanh số thành số căn bán được và giá thực thu mỗi căn, cùng các nhánh làm giảm doanh số.

**Ví dụ đọc cây (tình huống giả định).** Doanh số quý giảm dù số khách quan tâm vẫn cao. Đi từ gốc xuống: tỷ lệ chuyển đổi từ tham quan sang đặt cọc giảm (PT 18) và tỷ lệ hấp thụ của đợt mở bán mới thấp (PT 13), trong khi chiết khấu đã tăng (PT 15). Câu hỏi hành động: vấn đề nằm ở giá tổng mỗi căn hay ở khả năng vay của khách (PT 25).
