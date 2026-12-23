# Nhóm C. Khách hàng và trải nghiệm

**Câu hỏi lớn**: Nhà mạng đang giữ được bao nhiêu khách hàng, và mỗi khách hàng đáng giá bao nhiêu?

Sáu phân tích trong nhóm này trả lời câu hỏi: cơ sở khách hàng đang lớn lên hay thu hẹp, mỗi khách hàng mang lại bao nhiêu doanh thu, tốn bao nhiêu để có được, và trải nghiệm nào làm khách hàng ở lại hay rời đi. Đây là nhóm chỉ số được lãnh đạo nhà mạng xem thường xuyên nhất, và cũng là nhóm dễ bị đọc sai nhất vì định nghĩa thuê bao, rời mạng và ARPU khác nhau giữa các báo cáo.

Phân tích trong nhóm: [PT 24 Tỷ lệ rời mạng và giữ chân khách hàng](../pt/PT24.md) · [PT 25 Doanh thu bình quân trên thuê bao](../pt/PT25.md) · [PT 26 Tăng trưởng thuê bao và thị phần](../pt/PT26.md) · [PT 27 Chi phí thu hút khách hàng và giá trị vòng đời](../pt/PT27.md) · [PT 28 Trải nghiệm khách hàng và chỉ số NPS](../pt/PT28.md) · [PT 29 Wi-Fi trong nhà và thiết bị đầu cuối](../pt/PT29.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Giá trị cơ sở, khách hàng
     Số thuê bao (PT 26)
        Thuê bao đầu kỳ
      + Thuê bao mới (PT 26)
      − Rời mạng (PT 24)
   × Giá trị vòng đời (PT 27)
        ARPU (PT 25)
      × Biên lợi nhuận
      × Thời gian ở lại (PT 24)
      − Chi phí thu hút (PT 27)

Yếu tố bao quanh: Trải nghiệm, NPS (PT 28) · Wi-Fi, thiết bị trong nhà (PT 29)
```

## Đọc cây này thế nào

Gốc của cây là **giá trị cơ sở khách hàng**, bằng **số thuê bao × giá trị vòng đời mỗi thuê bao**. Số thuê bao cuối kỳ bằng thuê bao đầu kỳ cộng thuê bao mới trừ thuê bao rời mạng (PT 24, 26). Giá trị vòng đời phụ thuộc vào ARPU (PT 25), biên lợi nhuận và thời gian khách hàng ở lại, rồi trừ đi chi phí để có được khách hàng (PT 27). Hai nhánh bao quanh cây là trải nghiệm khách hàng (PT 28) và chất lượng mạng trong nhà (PT 29): chúng không nằm trong công thức, nhưng là nguyên nhân gốc của phần lớn quyết định rời mạng.

**Ví dụ truy vết (minh họa).** Giá trị cơ sở khách hàng trả sau của Nhà mạng Minh Họa giảm 3% trong quý. Số thuê bao gần như không đổi, nên vấn đề nằm ở giá trị vòng đời. Đi xuống cây, ARPU vẫn tăng khoảng 1%, nhưng tỷ lệ rời mạng hằng tháng tăng từ 1,10% lên 1,15%, làm thời gian sử dụng bình quân giảm khoảng 4%. Đi tiếp sang nhánh trải nghiệm, phần lớn khách hàng rời mạng có ít nhất hai khiếu nại về Wi-Fi trong nhà ở 60 ngày trước khi rời. Kết luận: việc cần làm nằm ở thiết bị Wi-Fi và quy trình xử lý khiếu nại (PT 28, PT 29), không nằm ở khuyến mãi giữ chân.
