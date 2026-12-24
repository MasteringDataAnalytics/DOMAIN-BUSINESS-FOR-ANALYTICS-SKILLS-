# Nhóm B. Kế hoạch, tồn kho và linh kiện

**Câu hỏi lớn**: Có đủ linh kiện để chạy tuần tới không, và bao nhiêu tiền đang nằm trong kho?

Một bo mạch có thể cần hàng trăm mã linh kiện, và chỉ thiếu một mã là không lắp được. Năm phân tích trong nhóm này trả lời hai câu hỏi trái chiều nhau: có đủ linh kiện để giao hàng không, và có đang giữ quá nhiều linh kiện không. Dự báo của khách hàng, thời gian giao linh kiện và vòng đời linh kiện là ba nguồn gây sai lệch lớn nhất.

Phân tích trong nhóm: [PT 06 Độ chính xác và độ lệch của dự báo khách hàng](../pt/PT06.md) · [PT 07 Số ngày tồn kho theo tầng](../pt/PT07.md) · [PT 08 Mức đủ bộ linh kiện cho kế hoạch sản xuất](../pt/PT08.md) · [PT 09 Linh kiện dư thừa, lỗi thời và sắp ngừng sản xuất](../pt/PT09.md) · [PT 10 Giao hàng đúng hạn và thời gian đáp ứng đơn hàng](../pt/PT10.md)

## Cây chỉ số

Ký hiệu trên nhánh: + cộng. Ba nhánh dưới "Nguyên vật liệu" là nguyên nhân làm tồn phình ra.

```text
Số ngày tồn kho (PT 07)
     Nguyên vật liệu
        Dự báo lệch (PT 06)
        Bộ thiếu mã, nằm chờ (PT 08)
        Dư thừa, lỗi thời (PT 09)
   + Hàng đang làm (PT 14)
   + Thành phẩm (PT 10)

Yếu tố bao quanh: Giao hàng đúng hạn (PT 10) · Thời gian giao linh kiện (PT 08, 28)
```

## Đọc cây này thế nào

Gốc của cây là **số ngày tồn kho**, cộng từ ba tầng: nguyên vật liệu, hàng đang làm và thành phẩm. Tồn nguyên vật liệu phình ra khi dự báo của khách hàng lệch (PT 06), khi mua thừa hoặc linh kiện hết vòng đời (PT 09), và khi có đủ 99 mã nhưng thiếu mã thứ 100 (PT 08). Hàng đang làm phụ thuộc thời gian chu kỳ sản xuất (PT 14, nhóm C). Thành phẩm phụ thuộc lịch giao và khả năng giao đúng hạn (PT 10). Tỷ lệ giao đúng hạn bao quanh cây: giảm tồn kho mà giao trễ thì chưa phải cải thiện.

**Ví dụ truy vết (minh họa).** Số ngày tồn kho của Công ty Điện tử Minh Họa tăng từ 78 lên 92 ngày. Tách theo tầng, nguyên vật liệu tăng 11 ngày, hàng đang làm tăng 1 ngày và thành phẩm tăng 2 ngày. Đi tiếp xuống nhánh nguyên vật liệu, phần tăng nằm ở linh kiện của khách B: dự báo 12 tuần của khách lệch 41%, trong khi hai mã vi điều khiển thiếu khiến các linh kiện còn lại của bộ nằm chờ. Kết luận: việc cần làm là chốt lại dự báo với khách B và xử lý hai mã đang thiếu (PT 06, 08), thay vì ra lệnh cắt tồn kho đồng loạt.
