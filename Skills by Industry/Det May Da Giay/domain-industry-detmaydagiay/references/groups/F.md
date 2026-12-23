# Nhóm F. Giao hàng, hải quan và xuất xứ

**Câu hỏi lớn**: Hàng có rời cảng đúng ngày, đủ số lượng và đủ hồ sơ để hưởng thuế ưu đãi hay không?

Với hàng gia công, sản phẩm chỉ hoàn thành khi đã lên tàu cùng bộ hồ sơ hợp lệ. Năm phân tích trong nhóm này đo khả năng giao đúng hạn, số lượng thất thoát từ bàn cắt tới thùng hàng, chi phí đưa hàng ra cảng, độ khớp của số liệu hải quan và phần ưu đãi thuế đang bỏ lỡ.

Phân tích trong nhóm: [PT 27 Giao đúng hạn, đủ số lượng (OTIF)](../pt/PT27.md) · [PT 28 Tỷ lệ cắt - xuất và đặt - xuất](../pt/PT28.md) · [PT 29 Chi phí logistics trên giá trị hàng](../pt/PT29.md) · [PT 30 Đối chiếu định mức và quyết toán hải quan](../pt/PT30.md) · [PT 31 Hồ sơ xuất xứ và tận dụng ưu đãi thuế](../pt/PT31.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Giá trị giao trọn vẹn
     Giá trị đơn hàng
   × Tỷ lệ giao trọn vẹn
        Đúng hạn (PT 27)
      × Đủ số lượng (PT 28)
      × Đủ hồ sơ (PT 30, 31)

Yếu tố bao quanh: Chi phí logistics (PT 29)
```

## Đọc cây này thế nào

Gốc của cây là **giá trị giao hàng trọn vẹn**: phần doanh thu giao đúng hạn, đủ số lượng và đủ hồ sơ. Gốc bằng **giá trị đơn hàng × tỷ lệ giao trọn vẹn**, và tỷ lệ này là tích của ba điều kiện: đúng hạn (PT 27), đủ lượng (PT 28) và đủ hồ sơ hải quan, xuất xứ (PT 30, 31). Để phép nhân đúng, mỗi tỷ lệ phải tính trên số lô đã đạt điều kiện trước đó. Chỉ một điều kiện yếu đủ kéo cả kết quả xuống. Chi phí logistics (PT 29) nằm bên cạnh, cho biết giao trọn vẹn với giá bao nhiêu.

**Ví dụ truy vết (minh họa).** Quý IV/2026, tỷ lệ giao trọn vẹn của Công ty May - Giày Minh Họa là 81%, thấp hơn mục tiêu 90%. Đi xuống cây: 89% lô đúng hạn, 97% lô đủ số lượng, 94% lô đủ hồ sơ, nhân lại được khoảng 81%. So với quý I/2025, hai điều kiện sau giữ nguyên, chỉ tỷ lệ đúng hạn giảm từ 96% xuống 89%. Tách tiếp theo nguyên nhân, phần lớn lô trễ thuộc khách A và đều có phụ liệu chỉ định về muộn (PT 12). Kết luận: cải thiện kho và chứng từ lúc này không giúp được nhiều, việc cần làm là xử lý nguồn phụ liệu của khách A.
