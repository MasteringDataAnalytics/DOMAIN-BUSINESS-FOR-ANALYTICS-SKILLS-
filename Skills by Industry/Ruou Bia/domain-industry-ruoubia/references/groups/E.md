# Nhóm E. Sản xuất và kiểm soát chất lượng

Năm phân tích trong nhóm này đánh giá nhà máy và chất lượng: hiệu suất và khả năng mở rộng, dây chuyền chiết rót, chi phí lưu kho sản phẩm cao cấp, độ ổn định cảm quan và rủi ro thu hồi sản phẩm.

Phân tích trong nhóm: [PT 32 Hiệu suất nhà máy và khả năng mở rộng](../pt/PT32.md) · [PT 33 Hiệu suất chiết rót và rủi ro nhiễm khuẩn](../pt/PT33.md) · [PT 34 Chi phí ủ và lưu kho sản phẩm cao cấp](../pt/PT34.md) · [PT 35 Độ ổn định cảm quan qua hội đồng thử nếm](../pt/PT35.md) · [PT 36 Rủi ro thu hồi sản phẩm và đảm bảo chất lượng](../pt/PT36.md)

## Bối cảnh của nhóm

Ngành bia Việt Nam đang ở trạng thái dư công suất. Sabeco có công suất khoảng 3,1 tỷ lít mỗi năm[3], trong khi sản lượng bán năm 2025 khoảng 1,25 tỷ lít theo một nguồn thứ cấp[5]. Heineken Việt Nam tạm dừng nhà máy Quảng Nam (khoảng 220 triệu lít) từ tháng 6/2024 và vận hành năm nhà máy còn lại[12][13]. Vì vậy, các phân tích hiệu suất nhà máy giai đoạn này thường xoay quanh câu hỏi tối ưu và gom công suất, không phải mở rộng.

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm E: các chỉ số sản xuất liên kết với nhau thế nào?*

```text
Chi phí sản xuất mỗi lít đạt chuẩn
   = Chi phí cố định ÷ Sản lượng + Chi phí biến đổi + Chi phí chất lượng
   ÷ Mức sử dụng công suất
        Hiệu suất nhà máy, OEE (PT 32)
   + Chi phí biến đổi và hao hụt
        Chiết rót, lỗi, dừng máy (PT 33)
        Ủ và lưu kho sản phẩm cao cấp (PT 34)
   + Chi phí sự cố chất lượng
        Độ ổn định cảm quan (PT 35)
        Thu hồi sản phẩm, truy xuất (PT 36)

Liên kết ngang: Sản lượng giảm làm mức sử dụng công suất (32) giảm: chi phí cố định chia cho ít lít hơn dù vận hành không đổi.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Năm phân tích của nhóm E cùng phục vụ một kết quả: chi phí sản xuất trên mỗi lít đạt chuẩn chất lượng. Driver Tree dưới đây chẻ kết quả đó thành chi phí cố định chia cho sản lượng (phụ thuộc mức sử dụng công suất), chi phí biến đổi mỗi lít, hao hụt và chi phí của các sự cố chất lượng.

**Ví dụ đọc cây (tình huống giả định).** Chi phí mỗi lít ở một nhà máy tăng dù giá nguyên liệu ổn định. Đi từ gốc xuống: sản lượng giảm làm mức sử dụng công suất giảm, chi phí cố định chia cho ít lít hơn (PT 32); thời gian dừng máy ở dây chuyền lon tăng (PT 33). Câu hỏi hành động: có nên chuyển sản lượng sang nhà máy khác để dồn công suất không.
