# Nhóm E. Chất lượng

**Câu hỏi lớn**: Lỗi phát sinh ở công đoạn nào, và nhà máy phát hiện trước hay khách phát hiện trước?

Trong hàng gia công, chất lượng do khách định nghĩa và khách có quyền trả cả lô. Bốn phân tích trong nhóm này đếm lỗi ngay trên chuyền, đo tỷ lệ đạt ngay lần đầu, so kết quả kiểm nội bộ với kết quả của bên thứ ba và theo dõi loại lỗi nguy hiểm nhất của giày là bong đế.

Phân tích trong nhóm: [PT 23 Số lỗi trên 100 sản phẩm (DHU)](../pt/PT23.md) · [PT 24 Tỷ lệ đạt lần đầu và chi phí sửa hàng](../pt/PT24.md) · [PT 25 Kết quả kiểm hàng cuối theo AQL](../pt/PT25.md) · [PT 26 Lỗi dán keo và bong đế giày](../pt/PT26.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Chi phí chất lượng kém
     Trong nhà máy (PT 24)
        Công sửa hàng (PT 24)
      + Hàng loại B (PT 24)
   + Sau giao hàng
        Kiểm lại, trả lô (PT 25)
      + Bồi hoàn (PT 10)

Yếu tố bao quanh: Số lỗi trên chuyền (PT 23) · Lỗi bong đế giày (PT 26)
```

## Đọc cây này thế nào

Gốc của cây là **chi phí chất lượng kém**, gồm **chi phí mất trong nhà máy cộng chi phí mất sau khi giao hàng**. Phần trong nhà máy gồm công sửa hàng và hàng loại, đo qua tỷ lệ đạt lần đầu (PT 24). Phần sau giao hàng gồm kiểm lại, trả lô và bồi hoàn, đo qua kết quả kiểm cuối (PT 25) và khoản khách trừ (PT 10). Số lỗi trên 100 sản phẩm (PT 23) và lỗi bong đế (PT 26) là chỉ báo sớm: chúng thay đổi trước khi chi phí xuất hiện.

**Ví dụ truy vết (minh họa).** Chi phí chất lượng kém quý III của Công ty May - Giày Minh Họa tăng từ 2,6 lên 3,5 tỷ đồng, tức tăng 0,9 tỷ. Đi xuống cây, chi phí sau giao hàng gần như không đổi (từ 1,0 lên 1,1 tỷ), còn chi phí trong nhà máy tăng 0,8 tỷ. Tách tiếp, công sửa hàng tăng 0,6 tỷ, hàng loại B tăng 0,2 tỷ. Phần tăng tập trung ở xưởng 3, nơi lỗi đứt chỉ và bỏ mũi tăng gấp đôi kể từ khi đổi sang loại chỉ mới. Kết luận: vấn đề nằm ở phụ liệu và cách chỉnh máy, chưa cần tăng người kiểm hàng.
