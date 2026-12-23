# Nhóm A. Khách hàng và tài khoản

**Câu hỏi lớn**: Trong số tài khoản đang có, bao nhiêu là khách hàng thật, và mỗi khách mang lại bao nhiêu giá trị?

Năm phân tích trong nhóm này đi theo vòng đời của một khách hàng chứng khoán: mở tài khoản, giao dịch lần đầu, hoạt động đều, được chăm sóc và có thể rời đi. Đây là nhóm nền tảng, vì doanh thu môi giới, cho vay và phân phối quỹ đều bắt đầu từ số khách đang thật sự hoạt động.

Phân tích trong nhóm: [PT 01 Mở mới và kích hoạt tài khoản](../pt/PT01.md) · [PT 02 Tài khoản hoạt động và tài khoản ngủ](../pt/PT02.md) · [PT 03 Chi phí có được khách hàng và giá trị vòng đời](../pt/PT03.md) · [PT 04 Giữ chân và rời bỏ](../pt/PT04.md) · [PT 05 Phân khúc khách, năng suất môi giới](../pt/PT05.md)

## Cây chỉ số

```text
Doanh thu từ khách hàng
     Khách hoạt động
           Khách đầu kỳ (PT 02)
         + Khách mới kích hoạt (PT 01)
         − Khách ngừng, rời bỏ (PT 02, 04)
   × Doanh thu mỗi khách
           Tài sản mỗi khách (PT 05)
         × Doanh thu trên tài sản (PT 05, 07)

Bao quanh cây: Chi phí có khách, CLV (PT 03); Năng suất môi giới (PT 05)
```

Ký hiệu: × nhân, ÷ chia, + làm tăng, − làm giảm. Dòng "Bao quanh cây" là giới hạn hoặc chỉ số đi kèm, không nằm trong phép tính.

## Đọc cây này thế nào

Gốc của cây là **doanh thu từ khách hàng**, bằng **số khách hoạt động × doanh thu trên mỗi khách**. Số khách hoạt động bằng khách đầu kỳ cộng khách mới được kích hoạt (PT 01) trừ khách ngừng giao dịch (PT 02, 04). Doanh thu trên mỗi khách phụ thuộc tài sản họ để tại công ty và cách họ được phục vụ (PT 05). Chi phí có được khách (PT 03) không nằm trong công thức doanh thu nhưng quyết định tăng trưởng có đáng tiền hay không.

**Ví dụ truy vết (minh họa).** Doanh thu từ khách hàng (phí môi giới và lãi margin) của Chứng khoán Minh Họa giảm từ 1.400 tỷ xuống 1.280 tỷ đồng, tức 8,6%, dù số tài khoản tăng từ 500.000 lên 600.000. Đi xuống cây, số khách hoạt động giảm từ 120.000 xuống 108.000 (10%), còn doanh thu trên mỗi khách nhích từ 11,7 lên 11,9 triệu đồng. Tách tiếp nhánh khách hoạt động: 100.000 tài khoản mới chỉ mang về 25.000 khách giao dịch, trong khi 37.000 khách cũ ngừng giao dịch (120.000 + 25.000 − 37.000 = 108.000). Kết luận: việc cần làm là kích hoạt và giữ khách, không phải mở thêm tài khoản.
