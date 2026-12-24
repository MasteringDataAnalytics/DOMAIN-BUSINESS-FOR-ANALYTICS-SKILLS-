# Nhóm C. Khách hàng và giữ chân

**Câu hỏi lớn**: Khách mua một lần rồi đi, hay quay lại đủ nhiều để bù chi phí có được họ?

Bốn phân tích trong nhóm này chuyển góc nhìn từ đơn hàng sang khách hàng. Trên sàn, chi phí có thêm một người mua ngày càng cao, nên doanh nghiệp chỉ có lãi khi khách quay lại. Nhóm đo tỷ lệ giữ chân theo nhóm khách cùng tháng mua đầu, tần suất mua lại, giá trị vòng đời so với chi phí có được khách, và phân khúc khách để chăm sóc đúng người.

Phân tích trong nhóm: [PT 09 Cohort giữ chân theo tháng mua đầu](../pt/PT09.md) · [PT 10 Tần suất mua và tỷ lệ khách quay lại](../pt/PT10.md) · [PT 11 LTV và tỷ lệ LTV/CAC](../pt/PT11.md) · [PT 12 Phân khúc khách hàng RFM](../pt/PT12.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Giá trị khách hàng, LTV, PT 11
     Số khách hoạt động
        Khách mới (CAC, PT 14)
      + Khách quay lại (PT 09, 10)
   × Giá trị mỗi khách
        Tần suất mua (PT 10)
      × Giá trị đơn (nhóm B)
      × Biên đóng góp (nhóm J)

Yếu tố bao quanh: Phân khúc RFM (PT 12) · Cohort giữ chân (PT 09)
```

## Đọc cây này thế nào

Gốc của cây là **tổng giá trị khách hàng** trong một kỳ, bằng **số khách hoạt động × giá trị mỗi khách**. Số khách hoạt động gồm khách mới (chi phí có được khách mới thuộc PT 14) và khách quay lại (PT 09, 10). Giá trị mỗi khách bằng tần suất mua × giá trị đơn bình quân × biên lợi nhuận đóng góp. Hai yếu tố bao quanh, phân khúc khách (PT 12) và cohort giữ chân (PT 09), cho biết giá trị đó đang được tạo ra bởi nhóm nào và có bền hay không. Kết nối giữa hai vế là **LTV/CAC** (PT 11).

**Ví dụ truy vết (minh họa).** Doanh thu từ khách quay lại của Công ty Thương mại điện tử Minh Họa giảm 9% trong quý III dù tổng số khách tăng. Đi xuống cây, số khách mới tăng mạnh nhờ các phiên livestream giảm giá sâu, nhưng nhóm khách này có tỷ lệ quay lại sau một tháng chỉ 12%, so với 17-18% của các nhóm trước. Kết luận: việc cần làm nằm ở chất lượng nguồn khách mới và chương trình chăm sóc sau đơn đầu, không nằm ở tăng thêm khách mới.
