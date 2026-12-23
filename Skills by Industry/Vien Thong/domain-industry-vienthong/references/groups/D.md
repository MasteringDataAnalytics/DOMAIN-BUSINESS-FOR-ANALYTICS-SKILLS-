# Nhóm D. Vận hành và chuỗi cung ứng

**Câu hỏi lớn**: Nhà mạng vận hành hiệu quả và bền vững đến đâu khi có sự cố?

Năm phân tích trong nhóm này trả lời câu hỏi: các dòng tiền kết nối với nhà mạng khác có sinh lời không, đội kỹ thuật hiện trường làm việc hiệu quả đến đâu, và khi có sự cố (đứt cáp, thiên tai, nhà cung cấp chậm giao hàng) nhà mạng phục hồi nhanh đến mức nào. Đây là những chỉ số ít khi lên báo cáo lãnh đạo, cho tới khi có sự cố lớn.

Phân tích trong nhóm: [PT 30 Lợi nhuận kết nối và chuyển vùng quốc tế](../pt/PT30.md) · [PT 31 Quản lý chi phí kết nối và đối tác bán buôn](../pt/PT31.md) · [PT 32 Kinh doanh liên tục và khôi phục sau sự cố](../pt/PT32.md) · [PT 33 Hiệu quả dịch vụ kỹ thuật hiện trường](../pt/PT33.md) · [PT 34 Khả năng chống chịu của chuỗi cung ứng](../pt/PT34.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Đóng góp, của vận hành
     Biên kết nối (và chuyển vùng)
        Doanh thu kết nối (PT 30)
      − Chi phí trả đối tác (PT 31)
   − Chi phí hiện trường (PT 33)
        Số lệnh công việc (PT 33)
      × Chi phí mỗi lệnh (PT 33)
   − Tổn thất gián đoạn
        Xác suất sự cố (PT 32, 34)
      × Thiệt hại mỗi lần (PT 32)
```

## Đọc cây này thế nào

Gốc của cây là **đóng góp của vận hành vào lợi nhuận**, gồm ba nhánh. **Biên kết nối và chuyển vùng** bằng doanh thu từ lưu lượng của nhà mạng khác và khách chuyển vùng (PT 30) trừ chi phí trả cho đối tác (PT 31). **Chi phí hiện trường** bằng số lệnh công việc nhân với chi phí mỗi lệnh, phụ thuộc vào tỷ lệ sửa đúng ngay lần đầu và năng suất kỹ thuật viên (PT 33). **Tổn thất do gián đoạn** bằng xác suất xảy ra sự cố nhân với mức thiệt hại mỗi lần, phụ thuộc vào kế hoạch kinh doanh liên tục (PT 32) và rủi ro từ nhà cung cấp (PT 34).

**Ví dụ truy vết (minh họa).** Chi phí vận hành mạng quý III của Nhà mạng Minh Họa vượt kế hoạch 7%. Biên kết nối gần như không đổi, nên vấn đề nằm ở nhánh hiện trường hoặc gián đoạn. Số lệnh công việc tăng 22%, chủ yếu ở băng rộng cố định, trong khi tỷ lệ sửa đúng ngay lần đầu giảm từ 81% xuống 72%. Tách tiếp, phần lệnh phải quay lại lần hai tập trung ở các ca thiếu thiết bị đầu cuối thay thế trong xe kỹ thuật. Kết luận: việc cần làm nằm ở tồn kho vật tư của đội hiện trường (PT 33, PT 34), không nằm ở tuyển thêm kỹ thuật viên.
