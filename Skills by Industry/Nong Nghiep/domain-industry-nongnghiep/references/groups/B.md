# Nhóm B. Chuỗi cung ứng và sau thu hoạch

**Câu hỏi lớn**: Bao nhiêu sản lượng bị mất từ ruộng tới nhà máy, và chuỗi cung ứng đang tốn bao nhiêu cho mỗi tấn hàng?

Năm phân tích trong nhóm này đi theo dòng chảy của nông sản sau khi rời ruộng: thất thoát qua từng bước, chất lượng chuỗi lạnh, tồn kho hàng tươi, mức phụ thuộc vào nhà cung cấp vật tư và chi phí logistics. Mỗi tấn nông sản bị mất hoặc giảm cấp ở khâu này là một tấn đã chịu đủ chi phí canh tác nhưng không tạo ra doanh thu.

Phân tích trong nhóm: [PT 07 Tỷ lệ thất thoát sau thu hoạch](../pt/PT07.md) · [PT 08 Hiệu quả chuỗi lạnh](../pt/PT08.md) · [PT 09 Quản lý tồn kho nông sản tươi](../pt/PT09.md) · [PT 10 Rủi ro phụ thuộc nhà cung cấp đầu vào](../pt/PT10.md) · [PT 11 Chi phí và tối ưu logistics nông sản](../pt/PT11.md)

## Cây chỉ số

```text
Giá thành nguyên liệu tại nhà máy, mỗi tấn
     Tổng chi phí
        Thu mua (PT 10, 16)
      + Logistics (PT 11)
      + Lạnh, kho (PT 08, 09)
   ÷ Sản lượng đạt chuẩn
        Sản lượng thu hoạch (nhóm A)
      × Tỷ lệ còn lại (PT 07, 08, 09)
```

## Đọc cây này thế nào

Gốc của cây là **giá thành nguyên liệu giao tới nhà máy trên mỗi tấn đạt chuẩn**. Chỉ số này bằng **(chi phí thu mua + chi phí logistics + chi phí bảo quản) ÷ sản lượng đạt chuẩn giao tới nhà máy**. Sản lượng đạt chuẩn bằng sản lượng thu hoạch nhân với tỷ lệ còn lại sau từng bước thất thoát (PT 07, 08, 09). Chi phí logistics phụ thuộc tuyến, phương tiện và mức lấp đầy xe (PT 11), còn giá vật tư đầu vào cho vùng trồng chịu tác động của mức phụ thuộc nhà cung cấp (PT 10).

**Ví dụ truy vết (minh họa).** Giá thành sầu riêng giao tới nhà máy cấp đông của Công ty Nông nghiệp Minh Họa tăng 9% trong tháng cao điểm, dù giá thu mua chỉ tăng 3%. Đi xuống cây, sản lượng đạt chuẩn giảm vì tỷ lệ trái loại do sượng, nứt tăng từ 6% lên 11%. Tách tiếp theo tuyến, phần tăng tập trung ở hai tuyến xa phải chờ xe lạnh trên 8 giờ tại điểm tập kết. Kết luận: việc cần làm là bổ sung xe lạnh và điều độ lại lịch thu gom cho hai tuyến đó (PT 08, 11), không phải ép giá thu mua.
