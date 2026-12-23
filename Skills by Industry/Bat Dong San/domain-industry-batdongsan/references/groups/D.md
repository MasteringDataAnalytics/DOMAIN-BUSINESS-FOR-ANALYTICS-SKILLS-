# Nhóm D. Thi công và chi phí xây dựng

Bốn phân tích trong nhóm này theo dõi giai đoạn tốn nhiều tiền nhất của dự án: xây dựng. Tiến độ thi công quyết định khi nào được bán, khi nào được thu tiền và khi nào được ghi nhận doanh thu; chi phí xây dựng quyết định biên lợi nhuận; chất lượng bàn giao quyết định uy tín cho dự án sau.

Phân tích trong nhóm: [PT 20 Tiến độ thi công và mốc đủ điều kiện bán hàng](../pt/PT20.md) · [PT 21 Kiểm soát dự toán và chi phí xây dựng](../pt/PT21.md) · [PT 22 Biến động giá vật liệu và hợp đồng thi công](../pt/PT22.md) · [PT 23 Chất lượng bàn giao và bảo hành](../pt/PT23.md)

## Bối cảnh của nhóm

Năm 2026, chi phí xây dựng chịu một cú sốc rõ. Theo Viện Kinh tế xây dựng thuộc Bộ Xây dựng, đến cuối tháng 3/2026, giá xi măng tăng khoảng 7,2% và nhựa đường tăng gần 32% so với tháng 2[35]. Dự toán công trình tăng từ 1,91% đến 8,09% tùy loại công trình[70]. Cuối năm, giá vật liệu vẫn neo cao và được dự báo tiếp tục tăng nhẹ[54].

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm D: chi phí và tiến độ thi công liên kết với nhau thế nào?*

```text
Chi phí xây dựng thực tế so với dự toán
   = Khối lượng × Đơn giá + Chi phí do chậm + Chi phí sửa lỗi
   + Tiến độ
        Tiến độ, mốc đủ điều kiện bán (PT 20)
   + Khối lượng và dự toán
        Kiểm soát dự toán (PT 21)
   + Đơn giá
        Giá vật liệu, hợp đồng thầu (PT 22)
   + Chi phí sau bàn giao
        Chất lượng bàn giao, bảo hành (PT 23)

Liên kết ngang: Chậm tiến độ (20) làm chậm thu tiền khách (24) và kéo dài thời gian chịu biến động giá vật liệu (22).
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Bốn phân tích của nhóm D cùng phục vụ một kết quả: chi phí xây dựng thực tế của dự án so với dự toán. Cách đọc: cây chẻ chi phí thành khối lượng, đơn giá và chi phí do chậm tiến độ, cùng chi phí sửa lỗi sau bàn giao.

**Ví dụ đọc cây (tình huống giả định).** Chi phí xây dựng của một dự án vượt dự toán dù khối lượng không đổi. Đi từ gốc xuống: đơn giá vật liệu tăng sau khi hợp đồng thi công dùng cơ chế điều chỉnh giá (PT 22), đồng thời tiến độ chậm hai tháng làm tăng chi phí quản lý và lãi vay (PT 20). Câu hỏi hành động: chốt giá vật liệu cho phần còn lại hay điều chỉnh thiết kế hoàn thiện.
