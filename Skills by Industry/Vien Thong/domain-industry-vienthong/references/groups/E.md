# Nhóm E. Pháp lý và tuân thủ

**Câu hỏi lớn**: Quy định đang tạo ra chi phí và rủi ro gì, và nhà mạng đo chúng ra sao?

Sáu phân tích trong nhóm này trả lời câu hỏi: nhà mạng đang tuân thủ đến đâu, các khoản phí phổ tần và giấy phép ảnh hưởng thế nào tới lợi nhuận, nên trả bao nhiêu cho phổ tần mới, và các rủi ro pháp lý về dữ liệu, an ninh mạng, trung lập mạng có thể gây thiệt hại bao nhiêu. Với Data Analyst, đây là nhóm phân tích đặc biệt vì chính dữ liệu khách hàng mà họ dùng hằng ngày cũng là đối tượng của quy định.

Phân tích trong nhóm: [PT 35 Tuân thủ quy định và tác động của đấu giá phổ tần](../pt/PT35.md) · [PT 36 Chi phí quy định, giấy phép và lợi nhuận](../pt/PT36.md) · [PT 37 Chiến lược đấu giá và định giá phổ tần](../pt/PT37.md) · [PT 38 Rủi ro từ chính sách trung lập mạng](../pt/PT38.md) · [PT 39 Rủi ro an ninh mạng và quyền riêng tư dữ liệu](../pt/PT39.md) · [PT 40 Tuân thủ về chủ quyền và lưu trữ dữ liệu](../pt/PT40.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Chi phí và rủi ro, pháp lý
     Chi phí cố định
        Phổ tần phân bổ (PT 36, 37)
      + Giấy phép, tuân thủ (PT 35, 36)
   + Tổn thất kỳ vọng
        Xác suất vi phạm (PT 38, 39, 40)
      × Mức thiệt hại (phạt, bồi thường)
```

## Đọc cây này thế nào

Gốc của cây là **tổng chi phí và rủi ro pháp lý**, gồm hai nhánh cộng lại. **Chi phí pháp lý cố định** là những khoản chắc chắn phải trả: phí và tiền trúng đấu giá phổ tần phân bổ theo năm (PT 36, 37), phí giấy phép và chi phí duy trì tuân thủ (PT 35). **Tổn thất kỳ vọng do vi phạm** bằng **xác suất xảy ra vi phạm × mức thiệt hại mỗi lần**, gồm tiền phạt, bồi thường và doanh thu mất. Nhánh này gắn với an ninh mạng và dữ liệu cá nhân (PT 39), lưu trữ và chuyển dữ liệu ra nước ngoài (PT 40) và thay đổi chính sách về quản lý lưu lượng (PT 38).

**Ví dụ truy vết (minh họa).** Ước tính tổn thất kỳ vọng do vi phạm của Nhà mạng Minh Họa năm 2027 tăng gấp ba so với năm 2025, dù không có vụ vi phạm lớn nào. Đi xuống cây, chi phí cố định gần như không đổi. Phần tăng nằm ở nhánh dữ liệu cá nhân: mức phạt tối đa nay tính theo phần trăm doanh thu, và rà soát cho thấy 14 luồng dữ liệu khách hàng đang được chuyển cho đối tác nước ngoài mà chưa có hồ sơ đánh giá tác động. Kết luận: việc cần làm là lập bản đồ luồng dữ liệu và hoàn thiện hồ sơ (PT 40), không phải mua thêm phần mềm bảo mật.
