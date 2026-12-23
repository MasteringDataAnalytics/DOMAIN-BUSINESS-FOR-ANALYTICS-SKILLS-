# Nhóm F. Tài sản cho thuê và kinh doanh

Sáu phân tích trong nhóm này dành cho mảng đầu tư để cho thuê và kinh doanh tài sản: văn phòng, mặt bằng bán lẻ, khu công nghiệp, nhà xưởng, khách sạn và nghỉ dưỡng. Khác với bán nhà, giá trị ở đây đến từ dòng tiền thuê ổn định nhiều năm, nên các chỉ số trung tâm là lấp đầy, giá thuê, thời hạn hợp đồng còn lại và thu nhập hoạt động thuần.

Phân tích trong nhóm: [PT 28 Lấp đầy và giá thuê văn phòng](../pt/PT28.md) · [PT 29 Mặt bằng bán lẻ: cơ cấu khách thuê và hiệu quả](../pt/PT29.md) · [PT 30 Khu công nghiệp: quỹ đất, lấp đầy và giá thuê](../pt/PT30.md) · [PT 31 Danh mục hợp đồng thuê và rủi ro đáo hạn](../pt/PT31.md) · [PT 32 NOI, lợi suất và giá trị tài sản cho thuê](../pt/PT32.md) · [PT 33 Khách sạn và bất động sản nghỉ dưỡng](../pt/PT33.md)

## Bối cảnh của nhóm

Bức tranh cho thuê năm 2026 phân hóa theo loại tài sản. Văn phòng chịu áp lực nguồn cung mới: Knight Frank (công ty tư vấn bất động sản) ghi nhận hấp thụ ròng quý III/2026 âm khoảng 6.191 m² tại Hà Nội và Thành phố Hồ Chí Minh[58]. Mặt bằng bán lẻ ổn định hơn: Vincom Retail có tỷ lệ lấp đầy toàn hệ thống hơn 88% tại 30/9/2026[59]. Khu công nghiệp tiếp tục hút vốn đầu tư trực tiếp nước ngoài, với nhiều khu vực phía Nam lấp đầy trên 90%[72].

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm F: thu nhập từ tài sản cho thuê được tạo ra thế nào?*

```text
Thu nhập hoạt động thuần (NOI) của danh mục
   = Diện tích × Lấp đầy × Giá thuê hiệu dụng − Chi phí vận hành
   × Lấp đầy và giá thuê
        Văn phòng: lấp đầy, giá thuê (PT 28)
        Bán lẻ: cơ cấu khách thuê (PT 29)
        Khu công nghiệp (PT 30)
   + Doanh thu khách sạn
        Khách sạn, nghỉ dưỡng, RevPAR (PT 33)
   − Chi phí vận hành
        NOI, lợi suất, giá trị tài sản (PT 32)
   !  (rủi ro) Rủi ro đáo hạn hợp đồng
        Đáo hạn hợp đồng, WALE (PT 31)

Liên kết ngang: Nhiều hợp đồng hết hạn cùng năm (31) có thể làm lấp đầy (28) giảm đột ngột dù thị trường ổn định.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Sáu phân tích của nhóm F cùng phục vụ một kết quả: NOI của danh mục tài sản cho thuê. Cách đọc: cây chẻ NOI thành diện tích cho thuê, tỷ lệ lấp đầy, giá thuê hiệu dụng và chi phí vận hành, cùng nhánh rủi ro đáo hạn hợp đồng.

**Ví dụ đọc cây (tình huống giả định).** NOI của một tòa văn phòng giảm dù giá thuê niêm yết không đổi. Đi từ gốc xuống: tỷ lệ lấp đầy giảm vì hai khách thuê lớn hết hạn hợp đồng cùng quý (PT 31), và để giữ khách mới, tòa nhà phải tăng số tháng miễn tiền thuê, làm giá thuê hiệu dụng giảm (PT 28). Câu hỏi hành động: đàm phán gia hạn sớm với các khách thuê lớn còn lại.
