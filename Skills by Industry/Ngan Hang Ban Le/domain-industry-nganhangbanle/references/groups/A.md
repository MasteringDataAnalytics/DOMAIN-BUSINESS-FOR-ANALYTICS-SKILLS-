# Nhóm A. Hành vi và mức độ gắn kết khách hàng

Mười hai phân tích trong nhóm này trả lời một câu hỏi chung: ngân hàng có đang phục vụ đúng khách hàng, bằng đúng sản phẩm, qua đúng kênh, với chi phí hợp lý hay không. Đây cũng là nhóm phụ thuộc nhiều nhất vào chất lượng dữ liệu khách hàng.

Phân tích trong nhóm: [PT 01 Phân khúc khách hàng và cơ hội thâm nhập sản phẩm](../pt/PT01.md) · [PT 02 Mức độ hài lòng và chỉ số NPS](../pt/PT02.md) · [PT 03 Hiệu quả bán chéo và bán gia tăng](../pt/PT03.md) · [PT 04 Giá trị vòng đời và chi phí có được khách hàng](../pt/PT04.md) · [PT 05 Hành trình khách hàng và tối ưu trải nghiệm](../pt/PT05.md) · [PT 06 Nhân khẩu học và hành vi tài chính của khách hàng](../pt/PT06.md) · [PT 07 Mức sử dụng công cụ quản lý tài chính cá nhân](../pt/PT07.md) · [PT 08 Sức khỏe tài chính và tỷ lệ sử dụng hạn mức tín dụng](../pt/PT08.md) · [PT 09 Lợi nhuận và rủi ro theo phân khúc khách hàng](../pt/PT09.md) · [PT 10 Giữ chân khách hàng và kích hoạt lại tài khoản ngủ đông](../pt/PT10.md) · [PT 11 Mức gắn kết với chương trình điểm thưởng thẻ](../pt/PT11.md) · [PT 12 Hiệu quả chăm sóc khách hàng và thời gian xử lý](../pt/PT12.md)

## Bối cảnh của nhóm

Bối cảnh Việt Nam giúp nhóm phân tích này có nền dữ liệu tốt hơn trước. Sau khi ngành ngân hàng đối chiếu sinh trắc học với dữ liệu dân cư, đến tháng 10/2026 đã có hơn 178 triệu hồ sơ được xác thực, phủ 100% tài khoản phát sinh giao dịch số[31]. Nhận định của tác giả: đây là điều kiện thuận lợi để xây một hồ sơ khách hàng duy nhất, loại bỏ tài khoản trùng hoặc không chính chủ trước khi phân khúc.

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm A: các chỉ số khách hàng liên kết với nhau thế nào?*

```text
Lợi nhuận từ khách hàng bán lẻ
   = Số khách hàng hoạt động × (Doanh thu − Chi phí phục vụ − Chi phí rủi ro) mỗi khách hàng
   × Số khách hàng hoạt động
        Khách hàng mới, chi phí có được (PT 04)
        Tỷ lệ giữ chân, rời bỏ (PT 10)
        Tài khoản ngủ đông kích hoạt lại (PT 10)
   + Doanh thu mỗi khách hàng
        Thâm nhập sản phẩm theo phân khúc (PT 01, 06)
        Số sản phẩm mỗi khách hàng (PT 03)
        Chi tiêu thẻ, gắn kết điểm thưởng (PT 11)
   − Chi phí phục vụ mỗi khách hàng
        Tỷ lệ dùng kênh số, rời bỏ theo bước (PT 05, 07)
        FCR, thời gian xử lý yêu cầu (PT 12)
   − Chi phí rủi ro mỗi khách hàng
        Tỷ lệ sử dụng hạn mức (PT 08)
        Tỷ lệ vỡ nợ theo phân khúc (PT 09)

Liên kết ngang: NPS (02) và CLV (04) là chỉ báo dẫn trước: NPS giảm thường báo trước giữ chân giảm.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Mười hai phân tích của nhóm A cùng phục vụ một kết quả: lợi nhuận mà tệp khách hàng bán lẻ tạo ra. Driver Tree (cây động lực chỉ số) dưới đây đặt kết quả đó ở gốc, rồi chẻ thành bốn động lực: số khách hàng hoạt động, doanh thu mỗi khách hàng, chi phí phục vụ và chi phí rủi ro mỗi khách hàng. Mỗi động lực lại được đo bằng các chỉ số con, kèm số thứ tự của phân tích tương ứng trong chương.

**Ví dụ đọc cây (tình huống giả định).** Lợi nhuận khách hàng quý này giảm. Thay vì xem lần lượt 12 báo cáo, người phân tích đi từ gốc xuống: số khách hàng hoạt động vẫn ổn, doanh thu mỗi khách hàng không đổi, nhưng chi phí rủi ro tăng. Đi tiếp xuống nhánh rủi ro thì thấy tỷ lệ sử dụng hạn mức của nhóm người mới đi làm tăng nhanh (PT 08). Câu hỏi hành động lúc này đã rất cụ thể: có nên điều chỉnh hạn mức và cảnh báo sớm cho nhóm này không.
