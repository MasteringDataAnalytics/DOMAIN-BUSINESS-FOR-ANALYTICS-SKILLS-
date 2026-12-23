# Nhóm E. Phát triển sản phẩm và quy trình

**Câu hỏi lớn**: Làm sản phẩm theo yêu cầu khách đến mức nào thì vẫn có lãi?

Năm phân tích trong nhóm này trả lời câu hỏi: nên cho khách tùy chỉnh sản phẩm tới đâu, đưa sản phẩm mới ra thị trường nhanh thế nào, sản xuất theo yêu cầu hay sản xuất hàng loạt, bao nhiêu vật tư bị hao hụt, và nên sản xuất trước để tồn kho hay chỉ sản xuất khi có đơn.

Phân tích trong nhóm: [PT 36 Tùy chỉnh sản phẩm và thiết kế mô-đun](../pt/PT36.md) · [PT 37 Ra mắt sản phẩm mới (NPI) và thời gian đưa ra thị trường](../pt/PT37.md) · [PT 38 Sản xuất theo yêu cầu và sản xuất hàng loạt](../pt/PT38.md) · [PT 39 Hiệu suất thu hồi và tỷ lệ phế phẩm](../pt/PT39.md) · [PT 40 Sản xuất để tồn kho (MTS) hay theo đơn hàng (MTO)](../pt/PT40.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Lợi nhuận danh mục
     Doanh thu sản phẩm
        Sản phẩm mới đúng hạn (PT 37)
      + Giá cho phần tùy chỉnh (PT 36, 38)
   − Chi phí đáp ứng
        Chi phí độ phức tạp (PT 36, 38)
      + Phế phẩm, hao hụt (PT 39)
      + Tồn kho theo chiến lược (PT 40)
```

## Đọc cây này thế nào

Gốc của cây là **lợi nhuận của danh mục sản phẩm**, bằng **doanh thu sản phẩm trừ chi phí đáp ứng**. Doanh thu phụ thuộc việc ra mắt sản phẩm mới đúng hạn (PT 37) và mức giá khách sẵn sàng trả cho phần tùy chỉnh (PT 36, 38). Chi phí đáp ứng gồm chi phí của độ phức tạp, tức càng nhiều biến thể thì càng nhiều lần đổi khuôn, linh kiện riêng và lô nhỏ (PT 36, 38); chi phí phế phẩm, hao hụt (PT 39); và chi phí tồn kho do chiến lược sản xuất để tồn kho hay theo đơn (PT 40).

**Ví dụ truy vết (minh họa).** Nhà máy Minh Họa tăng số biến thể quạt từ 60 lên 80 để đáp ứng khách xuất khẩu; doanh thu tăng 12% nhưng lợi nhuận gần như không đổi. Đi xuống nhánh chi phí, số lần đổi khuôn tăng gấp rưỡi và tồn kho linh kiện riêng tăng mạnh. Kết luận: cần thiết kế mô-đun để các biến thể dùng chung linh kiện (PT 36) và xem lại biến thể nào nên làm theo đơn (PT 40).
