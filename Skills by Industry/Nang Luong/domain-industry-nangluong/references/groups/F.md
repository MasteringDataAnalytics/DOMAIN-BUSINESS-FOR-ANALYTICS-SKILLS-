# Nhóm F. Thăm dò, khai thác dầu khí

**Câu hỏi lớn**: Mỏ còn bao nhiêu, đang cạn nhanh thế nào, và mỗi thùng dầu lấy lên tốn bao nhiêu?

Năm phân tích trong nhóm này trả lời câu hỏi: trữ lượng chắc chắn tới đâu, có bù được lượng đã khai thác không, sản lượng suy giảm nhanh thế nào, chi phí mỗi thùng là bao nhiêu và đồng vốn tiếp theo nên đặt vào đâu. Khác với nhà máy điện, tài sản của khâu này hao mòn theo từng thùng bán ra, nên mọi phân tích đều phải nhìn cả hiện tại lẫn phần còn lại dưới lòng đất.

Phân tích trong nhóm: [PT 23 Trữ lượng và cơ sở tài nguyên](../pt/PT23.md) · [PT 24 Hệ số bù trữ lượng và hiệu quả thăm dò](../pt/PT24.md) · [PT 25 Sản lượng và tốc độ suy giảm](../pt/PT25.md) · [PT 26 Chi phí khai thác mỗi thùng](../pt/PT26.md) · [PT 27 Phân bổ vốn và kinh tế giếng](../pt/PT27.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Dòng tiền mỗi thùng dầu
     Giá bán thực hiện
        Giá dầu Brent
      + Chênh lệch chất lượng (có thể âm)
   − Chi phí mỗi thùng
        Chi phí khai thác (PT 26)
      + Vốn đầu tư phân bổ (PT 27)
      + Thuế, phần nước chủ nhà

Yếu tố bao quanh: Trữ lượng (PT 23) · Bù trữ lượng (PT 24) · Tốc độ suy giảm (PT 25)
```

## Đọc cây này thế nào

Gốc của cây là **dòng tiền trên mỗi thùng dầu**, bằng **giá bán thực hiện trừ chi phí mỗi thùng**. Giá bán thực hiện gồm giá dầu Brent và chênh lệch theo chất lượng dầu của từng mỏ. Chi phí mỗi thùng gồm chi phí khai thác (PT 26), vốn đầu tư phân bổ (PT 27), thuế và phần chia cho nước chủ nhà theo hợp đồng dầu khí. Trữ lượng, hệ số bù và tốc độ suy giảm bao quanh cây: chúng quyết định dòng tiền này kéo dài được bao lâu.

**Ví dụ truy vết (minh họa, số giả định).** Khi giá bán tăng từ 70 lên 96 USD/thùng, dòng tiền mỗi thùng của Tập đoàn Năng lượng Minh Họa chỉ tăng từ 18,4 lên 28,5 USD. Trong 26 USD tăng thêm, thuế và phần nước chủ nhà lấy 13 USD, vốn đầu tư phân bổ tăng 1,5 USD, chi phí khai thác tăng 1,4 USD, doanh nghiệp giữ lại 10,1 USD. Kết luận: khoảng 39% mức tăng giá về tới doanh nghiệp, nên mô hình lợi nhuận phải tính cơ chế chia theo hợp đồng, không nhân thẳng giá dầu với sản lượng.

## Nên theo dõi trước

| Chỉ số | Nhịp xem | Người phụ trách |
|---|---|---|
| Sản lượng nền và phần giữ lại (PT 25) | Hằng ngày, tổng hợp tháng | Khai thác |
| Chi phí mỗi thùng, tách phần do sản lượng (PT 26) | Hằng tháng | Tài chính |
| Hệ số bù bình quân ba năm (PT 24) | Hằng năm | Thăm dò |
| Giá hòa vốn của danh mục (PT 27) | Hằng quý | Đầu tư |

- Chỉ trữ lượng xác minh mới chắc; không cộng 3P như một con số cố định.
- Mỏ già đi làm chi phí mỗi thùng tăng dù không ai chi nhiều hơn.
- Chọn danh mục đứng vững ở giá thận trọng, không ở giá hôm nay.

## Bài thử trong một tuần

| Việc làm thử trong một tuần | Dữ liệu tối thiểu | Xem lại |
|---|---|---|
| Khớp đường suy giảm cho 10 giếng lớn nhất | Sản lượng ngày, ngày ngừng giếng | PT 25 |
| Tách mức tăng chi phí mỗi thùng do sản lượng và do chi phí | Chi phí vận hành, sản lượng hai năm | PT 26 |
| Xếp hạng dự án theo giá dầu hòa vốn | Hồ sơ đầu tư, dự báo sản lượng | PT 27 |
