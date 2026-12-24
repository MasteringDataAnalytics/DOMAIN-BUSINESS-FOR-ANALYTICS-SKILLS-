# Nhóm A. Cung cầu và cân đối hệ thống điện

**Câu hỏi lớn**: Khi nhu cầu lên cao nhất, ở đúng vùng và đúng giờ đó, hệ thống còn đủ điện không?

Năm phân tích trong nhóm này trả lời câu hỏi: nhu cầu sắp tới là bao nhiêu, nguồn nào đáp ứng được vào giờ cao điểm, mùa khô thiếu ở đâu và có thể dời bao nhiêu nhu cầu. Đây là nhóm mở đầu, vì mọi quyết định về sửa chữa, mua nhiên liệu và chào giá phía sau đều dựa trên bức tranh cung cầu.

Phân tích trong nhóm: [PT 01 Dự báo phụ tải và cân đối cung cầu](../pt/PT01.md) · [PT 02 Biên dự phòng công suất](../pt/PT02.md) · [PT 03 Mức đủ nguồn theo mùa](../pt/PT03.md) · [PT 04 Điều chỉnh và dịch chuyển phụ tải](../pt/PT04.md) · [PT 05 Cơ cấu nguồn và mức đa dạng nhiên liệu](../pt/PT05.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Mức đáp ứng nhu cầu điện (PT 02)
     Công suất khả dụng
        Công suất theo nguồn (PT 05)
      × Hệ số theo mùa (PT 03)
      − Ngừng sửa chữa, sự cố (PT 07)
   ÷ Nhu cầu giờ cao điểm
        Phụ tải dự báo (PT 01)
      − Phụ tải dịch chuyển (PT 04)

Yếu tố bao quanh: Mức đa dạng nguồn (PT 05) · Giới hạn truyền tải (PT 17)
```

## Đọc cây này thế nào

Gốc của cây là **mức đáp ứng nhu cầu điện**, bằng **công suất khả dụng chia cho nhu cầu giờ cao điểm**. Công suất khả dụng không phải công suất ghi trên nhãn máy: phải nhân với hệ số theo mùa (nước hồ, gió, nắng) rồi trừ phần đang ngừng sửa chữa hoặc sự cố. Nhu cầu giờ cao điểm bằng phụ tải dự báo trừ phần khách hàng đồng ý dời giờ. Mức đa dạng nguồn và giới hạn truyền tải không nằm trong công thức nhưng quyết định hệ thống chịu được cú sốc tới đâu.

**Ví dụ truy vết (minh họa, số giả định).** Ở một hệ thống giả định, mức đáp ứng của miền Bắc giảm từ 113% xuống 104%. Nhu cầu cao điểm tăng 1,9 GW, từ 26,1 lên 28,0 GW: tăng tự nhiên 2,1 GW, dời giờ giảm được 0,2 GW. Công suất khả dụng giảm 0,3 GW, từ 29,4 xuống 29,1 GW: nguồn mới thêm 1,2 GW nhưng thủy điện hụt 1,1 GW vì thiếu nước và sự cố làm mất 0,4 GW. Kết luận: xây thêm nguồn đã bù gần đủ phần mất đi, nên khoảng cách còn lại chủ yếu do nhu cầu tăng, và đòn bẩy nhanh nhất trong 12 tháng là dời phụ tải (PT 04) và giảm sự cố (PT 07).

## Nên theo dõi trước

| Chỉ số | Nhịp xem | Người phụ trách |
|---|---|---|
| Biên dự phòng theo vùng, giờ cao điểm tối (PT 02) | Hằng ngày trong mùa khô | Điều độ |
| Sai số dự báo phụ tải, có dấu (PT 01) | Hằng tuần | Kế hoạch |
| Mực nước hồ, tồn kho than so với mốc mùa khô (PT 03) | Hằng tuần | Kế hoạch, mua nhiên liệu |
| MW dời được trên MW cam kết (PT 04) | Sau mỗi sự kiện | Kinh doanh điện |

- Luôn đọc cung cầu theo vùng và theo giờ; con số cả nước che mất điểm yếu thật.
- Dùng công suất khả dụng theo mùa, không dùng công suất đặt.
- Dời phụ tải là đòn bẩy nhanh nhất trong 12 tháng, nhanh hơn xây nguồn mới.

## Bài thử trong một tuần

| Việc làm thử trong một tuần | Dữ liệu tối thiểu | Xem lại |
|---|---|---|
| So dự báo phụ tải ba tháng gần nhất với thực tế, tính MAPE theo vùng | Bản dự báo đã phát hành, sản lượng tháng | PT 01 |
| Tính biên dự phòng của vùng mình vào đúng giờ cao điểm tối | Công suất khả dụng theo tổ máy, phụ tải giờ | PT 02 |
| Tính HHI theo loại nguồn của năm nay và năm trước | Sản lượng theo nhà máy | PT 05 |
