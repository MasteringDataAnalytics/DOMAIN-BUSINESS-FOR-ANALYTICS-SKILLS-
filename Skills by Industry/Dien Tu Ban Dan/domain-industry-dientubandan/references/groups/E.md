# Nhóm E. Thiết kế, đóng gói và kiểm thử chip

**Câu hỏi lớn**: Mỗi tấm wafer cho bao nhiêu chip bán được, và mất bao lâu để đạt tới mức đó?

Năm phân tích trong nhóm này dành cho doanh nghiệp thiết kế chip, đóng gói và kiểm thử, cũng như người muốn bước vào ngành. Kinh tế của bán dẫn xoay quanh một phép chia: tổng chi phí của tấm wafer và các khâu phía sau, chia cho số chip đạt. Tấm wafer là đĩa silicon tròn, trên đó hàng trăm tới hàng nghìn chip (gọi là die khi chưa đóng gói) được chế tạo cùng lúc.

Phân tích trong nhóm: [PT 23 Tỷ lệ đạt trên wafer và mật độ lỗi](../pt/PT23.md) · [PT 24 Tỷ lệ đạt sau đóng gói và phân loại chip](../pt/PT24.md) · [PT 25 Thời gian và chi phí kiểm thử mỗi chip](../pt/PT25.md) · [PT 26 Đường tăng tỷ lệ đạt của sản phẩm mới](../pt/PT26.md) · [PT 27 Tiến độ dự án thiết kế chip](../pt/PT27.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, ÷ chia.

```text
Chi phí mỗi chip đạt
     Tổng chi phí
        Wafer, đóng gói (PT 23, 24)
      + Kiểm thử (PT 25)
   ÷ Số chip đạt
        Số die mỗi wafer (PT 23)
      × Tỷ lệ đạt trên wafer (PT 23)
      × Tỷ lệ đạt sau đóng gói (PT 24)

Yếu tố bao quanh: Thời gian đạt tỷ lệ mục tiêu (PT 26) · Tiến độ thiết kế (PT 27)
```

## Đọc cây này thế nào

Gốc của cây là **chi phí mỗi chip đạt**, bằng **tổng chi phí chia cho số chip đạt**. Tổng chi phí gồm wafer, đóng gói và kiểm thử (PT 25). Số chip đạt bằng số die trên mỗi wafer nhân với tỷ lệ đạt ở mức wafer (PT 23) và tỷ lệ đạt sau đóng gói (PT 24). Hai chỉ số thời gian bao quanh cây: mất bao lâu để tỷ lệ đạt lên tới mức ổn định (PT 26) và dự án thiết kế có đúng mốc không (PT 27). Chậm một quý có thể làm mất cả cửa sổ thị trường.

**Ví dụ truy vết (minh họa).** Chi phí mỗi chip đạt của xưởng đóng gói, kiểm thử thuộc Công ty Điện tử Minh Họa tăng từ 0,250 lên 0,270 USD, tức 8%. Đi xuống cây, tỷ lệ đạt sau đóng gói giảm từ 95% xuống 90%, và chi phí trên mỗi chip đưa vào tăng nhẹ từ 0,2375 lên 0,2430 USD vì phải kiểm thử lại. Phần lớn mức tăng đến từ tỷ lệ đạt. Tách theo lô, lỗi hở mạch tập trung ở các lô dùng một máy nối dây, và mẫu cắt kiểm tra xác nhận mối nối yếu. Kết luận: việc cần làm là chỉnh máy đó (PT 24) trước khi bàn tới cắt thời gian kiểm thử (PT 25).
