# Nhóm C. Doanh thu và hiệu quả thanh toán

**Câu hỏi lớn**: Mỗi giao dịch thanh toán đang để lại bao nhiêu tiền sau khi trừ đủ chi phí?

Năm phân tích trong nhóm này trả lời câu hỏi: giá trị thanh toán tăng vì đâu, doanh thu đến từ dịch vụ nào, mỗi giao dịch lời hay lỗ, khuyến mại có tạo ra thói quen thật không, và mạng lưới cửa hàng có đang hoạt động không. Thanh toán là mảng có quy mô lớn nhưng biên rất mỏng, nên sai lệch nhỏ trên mỗi giao dịch cũng thành số tiền lớn.

Phân tích trong nhóm: [PT 10 Giá trị thanh toán và giá trị giao dịch bình quân](../pt/PT10.md) · [PT 11 Tỷ lệ thu phí và cơ cấu doanh thu](../pt/PT11.md) · [PT 12 Biên đóng góp trên mỗi giao dịch](../pt/PT12.md) · [PT 13 Hiệu quả khuyến mại và hoàn tiền](../pt/PT13.md) · [PT 14 Mạng lưới đơn vị chấp nhận thanh toán](../pt/PT14.md)

## Cây chỉ số

```text
Biên đóng góp thanh toán (PT 12)
      Doanh thu
            Giá trị thanh toán (PT 10)
          × Tỷ lệ thu phí (PT 11)
    − Chi phí biến đổi
            Phí hạ tầng (PT 12)
          + Khuyến mại (PT 13)
          + Tổn thất gian lận (nhóm F, PT 25)

Bao quanh cây: Mạng lưới đơn vị chấp nhận (PT 14); Tỷ lệ giao dịch thành công (nhóm F, PT 27)
```

Ký hiệu: × nhân, ÷ chia, + cộng, − trừ, theo quan hệ với nhánh cha. Dòng "Bao quanh cây" là chỉ số đi kèm hoặc giới hạn, không nằm trong phép tính.

## Đọc cây này thế nào

Gốc của cây là **biên đóng góp của mảng thanh toán**, bằng **doanh thu trừ chi phí biến đổi** (PT 12). Doanh thu bằng **giá trị thanh toán × tỷ lệ thu phí** (PT 10, 11). Chi phí biến đổi gồm phí hạ tầng trả cho ngân hàng và đơn vị chuyển mạch, khuyến mại (PT 13) và tổn thất gian lận (PT 25). Mạng lưới đơn vị chấp nhận (PT 14) bao quanh cây, vì quyết định khách dùng ví được ở đâu.

**Ví dụ truy vết (minh họa, số giả định).** Giá trị thanh toán quý của Công ty Tài chính số Minh Họa tăng 6,7%, từ 48.000 lên 51.200 tỷ đồng, nhưng doanh thu đứng yên ở 230,4 tỷ đồng vì tỷ lệ thu phí giảm từ 0,48% xuống 0,45%. Cùng lúc, chi phí biến đổi tăng từ 176 lên 188 tỷ đồng, trong đó khuyến mại tăng 9 tỷ và phí hạ tầng tăng 3 tỷ. Biên đóng góp vì vậy giảm 12 tỷ, từ 54,4 xuống 42,4 tỷ đồng. Kết luận: phần giao dịch tăng thêm là chuyển tiền miễn phí (PT 11), không phải thanh toán có thu phí.
