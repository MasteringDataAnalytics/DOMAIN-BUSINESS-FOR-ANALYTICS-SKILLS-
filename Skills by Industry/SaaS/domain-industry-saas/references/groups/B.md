# Nhóm B. Bán hàng và marketing

Tám phân tích trong nhóm này đo hiệu quả của bộ máy tăng trưởng: từ người dùng thử đến khách hàng trả phí, từ lead đến hợp đồng, từ chi phí bán hàng và marketing đến doanh thu định kỳ mới, và thời gian để thu lại khoản chi đó.

Phân tích trong nhóm: [PT 12 Tỷ lệ chuyển đổi từ miễn phí sang trả phí](../pt/PT12.md) · [PT 13 Tỷ lệ lead thành khách hàng](../pt/PT13.md) · [PT 14 Chi phí có một khách hàng mới](../pt/PT14.md) · [PT 15 Độ dài chu kỳ bán hàng](../pt/PT15.md) · [PT 16 Hiệu quả bán hàng (Magic Number)](../pt/PT16.md) · [PT 17 Thời gian hoàn vốn CAC](../pt/PT17.md) · [PT 18 Tỷ lệ chuyển đổi từ người dùng tích cực sang thuê bao](../pt/PT18.md) · [PT 19 Đóng góp của hệ sinh thái đối tác](../pt/PT19.md)

## Bối cảnh của nhóm

Bộ máy tăng trưởng của SaaS Việt Nam có ba đặc điểm. Thứ nhất, khách hàng tiềm năng đến nhiều qua Zalo, Facebook và giới thiệu truyền miệng, nên dữ liệu nguồn lead thường thiếu hoặc ghi tay. Thứ hai, dùng thử miễn phí có thời hạn là cách phổ biến, nhưng quyết định mua vẫn hay đi qua một cuộc tư vấn. Thứ ba, đối tác đóng vai trò lớn: đại lý, công ty dịch vụ kế toán[10] và cả ngân hàng tích hợp dịch vụ trên nền tảng SaaS[11]. Nhận định của tác giả: muốn đo đúng nhóm B, việc đầu tiên là gắn được nguồn và mã đối tác cho từng khách hàng ngay từ lúc đăng ký.

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm B: các chỉ số tăng trưởng liên kết với nhau thế nào?*

```text
ARR mới trên mỗi đồng chi tăng trưởng
   = ARR mới ÷ Chi phí bán hàng và marketing
   × Số khách hàng mới
        Chuyển đổi miễn phí sang trả phí (PT 12)
        Lead thành khách hàng (PT 13)
        Người dùng tích cực sang thuê bao (PT 18)
        Khách hàng qua đối tác (PT 19)
   × Giá trị mỗi khách hàng mới
        ACV, ARPU của khách hàng mới (PT 03, 04)
        Chu kỳ bán hàng (PT 15)
   ÷ Chi phí có khách hàng
        CAC theo kênh (PT 14)
        Hoa hồng và chi phí đối tác (PT 19)
   = Hiệu quả tổng hợp
        Magic Number (PT 16)
        Thời gian hoàn vốn CAC (PT 17)

Liên kết ngang: Hoàn vốn CAC (17) nối nhánh chi phí với nhóm A: biên lợi nhuận gộp thấp làm thời gian hoàn vốn dài ra.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Tám phân tích của nhóm B cùng phục vụ một kết quả: ARR mới tạo ra trên mỗi đồng chi cho bán hàng và marketing. Driver Tree dưới đây chẻ kết quả đó thành ba động lực: lượng khách hàng mới (do phễu chuyển đổi quyết định) nhân với giá trị mỗi khách hàng mới, rồi chia cho chi phí để có khách hàng. Thời gian hoàn vốn CAC là chỉ số kết nối nhánh chi phí với nhánh giá trị.

**Ví dụ đọc cây (tình huống giả định).** Magic Number quý này giảm dù ngân sách quảng cáo tăng. Đi từ gốc xuống: số lead tăng nhưng tỷ lệ lead thành khách hàng giảm (PT 13), trong khi chu kỳ bán hàng dài thêm (PT 15). Tách theo nguồn thì thấy lead từ chiến dịch quảng cáo mới có tỷ lệ chuyển đổi thấp hơn hẳn lead từ đối tác kế toán (PT 19). Câu hỏi hành động trở nên cụ thể: chuyển bớt ngân sách sang chương trình đối tác, hay siết tiêu chí lead của chiến dịch.
