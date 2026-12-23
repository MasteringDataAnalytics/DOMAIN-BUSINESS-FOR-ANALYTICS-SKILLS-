# Nhóm D. Sản phẩm và mức độ sử dụng

Bảy phân tích trong nhóm này đo điều xảy ra bên trong sản phẩm: khách hàng mất bao lâu để thấy giá trị, onboarding có trơn tru không, họ dùng tính năng nào, dùng thường xuyên đến đâu và sản phẩm đã gắn vào hệ thống của họ sâu chừng nào. Đây là các chỉ báo dẫn trước của gia hạn và rời bỏ.

Phân tích trong nhóm: [PT 29 Tích hợp nền tảng và hệ sinh thái](../pt/PT29.md) · [PT 30 Thời gian tới giá trị đầu tiên](../pt/PT30.md) · [PT 31 Hiệu quả onboarding người dùng](../pt/PT31.md) · [PT 32 Mức sử dụng sản phẩm theo gói](../pt/PT32.md) · [PT 33 Chỉ số sử dụng và tương tác](../pt/PT33.md) · [PT 34 Độ gắn bó sản phẩm và tỷ lệ giữ chân](../pt/PT34.md) · [PT 35 Thời gian tới giá trị cốt lõi](../pt/PT35.md)

## Bối cảnh của nhóm

Dữ liệu sản phẩm là mảng mà nhiều doanh nghiệp SaaS Việt Nam còn thu thập rời rạc: nhật ký hệ thống có, nhưng sự kiện người dùng chưa được đặt tên và đo một cách thống nhất. Đồng thời, Luật Bảo vệ dữ liệu cá nhân 2025 có hiệu lực từ 1/1/2026 khiến việc gửi dữ liệu hành vi người dùng sang công cụ phân tích đặt ở nước ngoài cần được thiết kế cẩn thận[38][40]. Nhận định của tác giả: nên bắt đầu bằng một kế hoạch theo dõi sự kiện (tracking plan) ngắn, gồm 15-30 sự kiện gắn với giá trị, dùng mã người dùng đã ẩn danh, thay vì thu thập mọi thao tác.

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm D: các chỉ số sản phẩm liên kết với nhau thế nào?*

```text
Giá trị khách hàng nhận được
   ≈ Tỷ lệ người dùng còn hoạt động sau n tháng
   + Tốc độ đến được giá trị
        Thời gian tới giá trị đầu tiên (PT 30)
        Hiệu quả onboarding (PT 31)
        Thời gian tới giá trị cốt lõi (PT 35)
   + Độ sâu sử dụng
        Mức dùng tính năng theo gói (PT 32)
        DAU/MAU, phiên, tính năng chính (PT 33)
   + Độ gắn kết với hệ thống khách hàng
        Số tích hợp, độ ổn định tích hợp (PT 29)
   = Kết quả
        Độ gắn bó và tỷ lệ giữ chân (PT 34)

Liên kết ngang: Khách hàng gói thấp dùng gần hết giới hạn (32) là tín hiệu mở rộng cho NRR ở nhóm C.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Bảy phân tích của nhóm D cùng phục vụ một kết quả: giá trị mà khách hàng nhận được từ sản phẩm, thể hiện bằng tỷ lệ người dùng còn hoạt động sau một thời gian. Driver Tree dưới đây chẻ kết quả đó thành ba động lực: tốc độ đến được giá trị (onboarding, thời gian tới giá trị), độ sâu sử dụng (tính năng theo gói, tần suất) và độ gắn kết với hệ thống của khách hàng (tích hợp).

**Ví dụ đọc cây (tình huống giả định).** Tỷ lệ người dùng còn hoạt động sau 90 ngày của đợt đăng ký mới giảm. Đi từ gốc xuống: tần suất sử dụng của người đã kích hoạt không đổi, nhưng tỷ lệ hoàn tất onboarding giảm (PT 31) và thời gian tới giá trị đầu tiên dài ra (PT 30). Xem phễu onboarding theo từng bước thì thấy nhiều người dừng ở bước kết nối tài khoản ngân hàng, một bước mới được thêm vào. Câu hỏi hành động: có nên cho phép bỏ qua bước này và nhắc lại sau không.
