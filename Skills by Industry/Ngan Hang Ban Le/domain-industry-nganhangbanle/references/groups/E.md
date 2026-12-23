# Nhóm E. Năng lực số và công nghệ

Ba phân tích trong nhóm này đo nền tảng mà mọi hoạt động bán lẻ hiện nay đứng lên trên: khách hàng có dùng kênh số không, kênh số có an toàn không, và hệ thống lõi có đủ sức gánh khối lượng giao dịch ngày càng lớn không.

Phân tích trong nhóm: [PT 30 Mức độ chấp nhận và sử dụng ngân hàng số](../pt/PT30.md) · [PT 31 Hiệu quả bảo mật và xác thực trên mobile banking](../pt/PT31.md) · [PT 32 Hiệu năng và khả năng mở rộng của hệ thống ngân hàng lõi](../pt/PT32.md)

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm E: giá trị của kênh số được tạo ra như thế nào?*

```text
Giá trị tạo ra từ kênh số
   = Người dùng hoạt động × Giao dịch mỗi người × Giá trị mỗi giao dịch
   × Người dùng số hoạt động
        Tỷ lệ chấp nhận ngân hàng số (PT 30)
        Tỷ lệ người dùng hoạt động 30 ngày (PT 30)
   × Mức sử dụng
        Đăng nhập, giao dịch mỗi người dùng (PT 30)
        Cơ cấu loại giao dịch (PT 30)
   điều kiện Niềm tin và an toàn
        Xác thực thành công, bật MFA (PT 31)
        Bỏ dở ở bước sinh trắc học (PT 31)
        Sự cố bảo mật (PT 31)
   điều kiện Năng lực hệ thống
        Thời gian xử lý, tỷ lệ lỗi (PT 32)
        Mức sử dụng công suất, gián đoạn (PT 32)

Liên kết ngang: Hai nhánh dưới là điều kiện: khi an toàn hoặc hệ thống gặp sự cố, mọi nhánh trên cùng giảm.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Giá trị kênh số bằng số người dùng hoạt động nhân với số giao dịch mỗi người và giá trị mỗi giao dịch. Hai nhánh còn lại, niềm tin và an toàn, năng lực hệ thống, là điều kiện nền: chúng không cộng thêm giá trị, nhưng khi có sự cố thì kéo giảm mọi nhánh phía trên.

Dấu chấm than trong vòng tròn đánh dấu nhánh điều kiện. Với ngân hàng Việt Nam, nhánh an toàn chịu tác động trực tiếp của quy định về sinh trắc học và bảo mật ứng dụng, nên cần được đo song song với mức sử dụng.

**Ví dụ đọc cây (tình huống giả định).** Số người dùng hoạt động giảm trong tháng triển khai bước xác thực mới. Đi xuống nhánh niềm tin và an toàn thấy tỷ lệ bỏ dở ở bước sinh trắc học tăng mạnh trên một dòng điện thoại (PT 31). Vấn đề không nằm ở sản phẩm mà ở trải nghiệm xác thực trên thiết bị đó.
