# Nhóm B. Chuỗi cung ứng và mua hàng

**Câu hỏi lớn**: Mỗi đồng nguyên vật liệu được mua với giá, chất lượng và rủi ro thế nào?

Sáu phân tích trong nhóm này trả lời câu hỏi: sản phẩm được tạo thành từ những gì, mỗi thành phần tốn bao nhiêu, mua từ ai, rủi ro ra sao, và phần nào nên tự làm hay thuê ngoài. Với phần lớn nhà máy, nguyên vật liệu là khoản chi lớn nhất trong giá thành.

Phân tích trong nhóm: [PT 18 Định mức nguyên vật liệu (BOM) và cơ cấu chi phí](../pt/PT18.md) · [PT 19 Rủi ro và mức phụ thuộc nhà cung cấp](../pt/PT19.md) · [PT 20 Quản lý chất lượng nhà cung cấp](../pt/PT20.md) · [PT 21 Hiệu quả tìm nguồn và mua nguyên vật liệu](../pt/PT21.md) · [PT 22 Đánh giá chương trình nhà cung cấp quản lý tồn kho (VMI)](../pt/PT22.md) · [PT 23 Tự sản xuất hay thuê ngoài](../pt/PT23.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Chi phí NVL mỗi sản phẩm
     Định mức tiêu hao
        Thiết kế, BOM (PT 18)
      + Hao hụt sản xuất (PT 39)
   × Giá mua toàn phần
        Giá mua (PT 21)
      + Vận chuyển, thuế, bốc xếp (PT 03, 21)
   + Chất lượng và rủi ro NCC
        Lỗi nhà cung cấp (PT 20)
      + Gián đoạn nguồn cung (PT 19)

Yếu tố bao quanh: Tồn kho NVL, VMI (PT 22) · Tự làm hay thuê ngoài (PT 23)
```

## Đọc cây này thế nào

Gốc của cây là **chi phí nguyên vật liệu trên mỗi sản phẩm**. Chi phí này bằng **định mức tiêu hao × giá mua toàn phần**, cộng thêm **chi phí do chất lượng và rủi ro của nhà cung cấp**. Định mức tiêu hao đến từ thiết kế sản phẩm (PT 18) và hao hụt trong sản xuất (PT 39). Giá mua toàn phần gồm giá mua (PT 21) cộng vận chuyển, thuế, bốc xếp (PT 03, PT 21). Chi phí chất lượng và rủi ro gồm lỗi từ nhà cung cấp (PT 20) và gián đoạn nguồn cung (PT 19). Hai yếu tố bao quanh là tồn kho nguyên vật liệu, nơi chương trình VMI có thể giúp (PT 22), và quyết định tự làm hay thuê ngoài (PT 23), vốn thay đổi cả cấu trúc cây.

**Ví dụ truy vết (minh họa).** Giá thành quạt điện của Nhà máy Minh Họa tăng 4% trong quý. Định mức và giá mua linh kiện gần như không đổi. Đi xuống nhánh chất lượng và rủi ro, lô động cơ của nhà cung cấp B có tỷ lệ lỗi tăng, buộc nhà máy mua gấp từ nguồn khác với giá cao hơn và vận chuyển bằng đường hàng không. Kết luận: vấn đề nằm ở quản lý chất lượng nhà cung cấp (PT 20) và mức phụ thuộc (PT 19), không nằm ở đàm phán giá.
