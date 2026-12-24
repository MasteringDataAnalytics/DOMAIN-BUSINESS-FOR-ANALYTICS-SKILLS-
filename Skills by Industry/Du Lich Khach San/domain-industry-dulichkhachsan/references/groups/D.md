# Nhóm D. Vận hành và ẩm thực

**Câu hỏi lớn**: Mỗi giờ công và mỗi đồng nguyên liệu trong khách sạn đang tạo ra giá trị gì cho khách và cho lợi nhuận?

Bảy phân tích trong nhóm này đi vào phần khách nhìn thấy mỗi ngày: phòng có sạch và sẵn sàng đúng giờ không, nhà hàng có đông mà vẫn lỗ không, quầy lưu niệm bán gì. Đây cũng là nơi dùng nhiều nhân công nhất, nên cần tính trước tác động của lương tối thiểu tăng từ năm 2027.

Phân tích trong nhóm: [PT 17 Hiệu quả buồng phòng và thời gian dọn phòng](../pt/PT17.md) · [PT 18 Gia hạn lưu trú, nhận phòng sớm và trả phòng muộn](../pt/PT18.md) · [PT 19 Thiết kế thực đơn và kiểm soát chi phí ẩm thực](../pt/PT19.md) · [PT 20 Hiệu quả và lợi nhuận từng điểm bán ẩm thực](../pt/PT20.md) · [PT 21 Cơ cấu hàng bán tại cửa hàng lưu niệm](../pt/PT21.md) · [PT 22 Phục vụ ăn uống tại phòng](../pt/PT22.md) · [PT 23 Nhà hàng đặc trưng và nhà hàng chuyên đề](../pt/PT23.md)

## Cây chỉ số

```text
Lợi nhuận vận hành các bộ phận phục vụ
     Doanh thu ẩm thực
        Số khách (PT 20, 22, 23)
      × Chi tiêu mỗi khách (PT 19, 20)
   + Thu thêm khác
        Nhận sớm, trả muộn (PT 18)
      + Cửa hàng lưu niệm (PT 21)
   − Chi phí vận hành
        Giờ công buồng phòng (PT 17)
      + Chi phí thực phẩm (PT 19)
      + Nhân công phục vụ (PT 20, 22)
```

## Đọc cây này thế nào

Gốc của cây là **lợi nhuận vận hành** của các bộ phận phục vụ khách. Nhánh doanh thu ẩm thực bằng **số khách × chi tiêu mỗi khách** (PT 19, 20, 22, 23). Nhánh thu thêm gồm phí nhận phòng sớm, trả phòng muộn (PT 18) và cửa hàng lưu niệm (PT 21). Nhánh chi phí gồm giờ công buồng phòng (PT 17), chi phí thực phẩm (PT 19) và nhân công phục vụ (PT 20, 22). Doanh thu phòng không nằm ở đây vì đã thuộc nhóm A.

**Ví dụ truy vết (minh họa, số giả định).** Lợi nhuận ẩm thực của khu nghỉ dưỡng thuộc Công ty Du lịch Minh Họa giảm 307 triệu đồng trong tháng dù doanh thu tăng từ 4.200 lên 4.250 triệu đồng. Đi xuống nhánh chi phí, tỷ lệ chi phí thực phẩm tăng từ 33% lên 37%, làm chi phí tăng 187 triệu đồng; nhân công phục vụ tăng 170 triệu đồng. Cộng với 50 triệu đồng doanh thu tăng thêm, kết quả là giảm 307 triệu đồng. Kết luận: việc cần làm nằm ở định lượng món và lịch ca (PT 19, 20), không nằm ở việc kéo thêm khách.

## Ba điều cần nhớ

- Thời gian dọn phòng phải tách theo loại phòng và đọc cùng tỷ lệ dọn lại.
- Lợi nhuận góp tính bằng tiền trên mỗi phần ăn quan trọng hơn tỷ lệ chi phí nguyên liệu.
- Điểm hòa vốn theo giờ công cho biết khung giờ nào nên thu hẹp dịch vụ.

## Tự kiểm tra với dữ liệu của người dùng

- Khi lương tăng, bộ phận nào chịu tác động đầu tiên và tăng bao nhiêu mỗi đêm phòng?
- Định lượng món ăn được cập nhật lần cuối khi nào?
- Bao nhiêu yêu cầu trả phòng muộn đang được cho miễn phí mà không ai ghi lại?
