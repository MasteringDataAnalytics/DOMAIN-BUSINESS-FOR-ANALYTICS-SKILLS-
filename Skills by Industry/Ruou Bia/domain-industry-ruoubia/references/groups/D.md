# Nhóm D. Chuỗi cung ứng và nguồn nguyên liệu

Sáu phân tích trong nhóm này đánh giá độ ổn định của đầu vào và đầu ra: nguồn nguyên liệu, nhà phân phối, thùng gỗ, dự báo thu hoạch, vi khí hậu và biến đổi khí hậu.

Phân tích trong nhóm: [PT 26 Độ ổn định của chuỗi cung ứng và nguồn nguyên liệu](../pt/PT26.md) · [PT 27 Sức khỏe quan hệ và rủi ro phụ thuộc nhà phân phối](../pt/PT27.md) · [PT 28 Nguồn thùng gỗ sồi và tác động đến chất lượng](../pt/PT28.md) · [PT 29 Dự báo sản lượng thu hoạch và kế hoạch sản xuất](../pt/PT29.md) · [PT 30 Vi khí hậu, chất lượng nguyên liệu và độ ổn định sản phẩm](../pt/PT30.md) · [PT 31 Tác động của biến đổi khí hậu đến độ ổn định sản lượng](../pt/PT31.md)

## Bối cảnh của nhóm

Với ngành bia Việt Nam, rủi ro chuỗi cung ứng tập trung ở nguyên liệu nhập khẩu. Việt Nam nhập khoảng 406.000 tấn malt năm 2024, giá bình quân khoảng 578 USD mỗi tấn[42]; Úc cung cấp khoảng 71% lúa mạch nhập khẩu[43]. Ở Sabeco, nguyên vật liệu nhập khẩu chiếm khoảng 40% giá vốn và doanh nghiệp mua trước từ 6 đến 9 tháng[3]. Ở đầu ra, kênh phân phối truyền thống và nhà phân phối là mắt xích quan trọng nhất.

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm D: các chỉ số chuỗi cung ứng liên kết với nhau thế nào?*

```text
Chi phí nguyên liệu và phân phối mỗi lít
   = Giá nguyên liệu + Chi phí phân phối + Chi phí rủi ro
   + Giá nguyên liệu và bao bì
        Malt, lúa mạch, nhôm, tỷ giá (PT 26)
        Thùng gỗ sồi (PT 28)
   + Chi phí và độ tin cậy phân phối
        Sức khỏe, phụ thuộc nhà phân phối (PT 27)
   + Rủi ro nguồn cung
        Dự báo thu hoạch (PT 29)
        Vi khí hậu, độ ổn định chất lượng (PT 30)
        Biến đổi khí hậu (PT 31)
   !  (chỉ báo rủi ro) Mức tập trung nguồn cung
        Tỷ trọng nguồn cung lớn nhất (PT 26)

Liên kết ngang: Vụ lúa mạch kém ở nước cung cấp chính (29, 31) đi thẳng vào giá malt nhập khẩu (26) sau vài tháng.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Sáu phân tích của nhóm D cùng phục vụ một kết quả: chi phí nguyên liệu và phân phối trên mỗi lít, trong điều kiện vẫn đảm bảo nguồn cung. Driver Tree dưới đây chẻ kết quả đó thành giá nguyên liệu, tỷ giá và mức độ tập trung nguồn cung, chi phí và độ tin cậy của nhà phân phối, và các rủi ro do khí hậu.

**Ví dụ đọc cây (tình huống giả định).** Giá vốn mỗi lít tăng trong khi giá malt thế giới ổn định. Đi từ gốc xuống: tỷ giá tăng và giá nhôm lon tăng (PT 26), cộng với một vụ lúa mạch kém ở nước cung cấp chính (PT 29, PT 31). Câu hỏi hành động: có nên tăng tỷ lệ mua kỳ hạn và đa dạng hóa nguồn lúa mạch không.
