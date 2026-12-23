# Nhóm A. Tài chính và doanh thu

Mười một phân tích trong nhóm này trả lời một câu hỏi chung: doanh thu định kỳ đang lớn lên nhờ đâu, mỗi đồng doanh thu để lại bao nhiêu lợi nhuận gộp, và doanh nghiệp có thể dự báo doanh thu tương lai chắc chắn đến mức nào.

Phân tích trong nhóm: [PT 01 Giá vốn dịch vụ và biên lợi nhuận gộp](../pt/PT01.md) · [PT 02 Tốc độ tăng trưởng MRR](../pt/PT02.md) · [PT 03 Giá trị hợp đồng năm](../pt/PT03.md) · [PT 04 Doanh thu bình quân mỗi khách hàng](../pt/PT04.md) · [PT 05 Doanh thu chưa thực hiện](../pt/PT05.md) · [PT 06 Doanh thu mở rộng](../pt/PT06.md) · [PT 07 Doanh thu đã ký chưa ghi nhận](../pt/PT07.md) · [PT 08 Mức độ tập trung doanh thu](../pt/PT08.md) · [PT 09 Độ chính xác của dự báo doanh thu](../pt/PT09.md) · [PT 10 Tác động của chiết khấu](../pt/PT10.md) · [PT 11 Doanh thu trên mỗi nhân viên](../pt/PT11.md)

## Bối cảnh của nhóm

Ở Việt Nam, nhóm phân tích này có một lợi thế và một rủi ro riêng. Lợi thế: mỗi lần thu tiền đều đi kèm hóa đơn điện tử và giao dịch ngân hàng, nên dữ liệu doanh thu thường sạch hơn dữ liệu bán hàng. Rủi ro: khách hàng hay trả trước cả năm, nên nếu nhìn vào tiền thu theo tháng, doanh thu sẽ nhảy vọt vào mùa gia hạn rồi tụt xuống, che mất xu hướng thật. Nhận định của tác giả: mọi phân tích trong nhóm A nên dùng chung một bảng thuê bao chuẩn, có ngày bắt đầu, ngày kết thúc và giá trị theo tháng của từng gói.

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm A: các chỉ số tài chính liên kết với nhau thế nào?*

```text
Lợi nhuận gộp từ doanh thu định kỳ
   = ARR × Biên lợi nhuận gộp
   × Quy mô doanh thu định kỳ (ARR)
        Tăng trưởng MRR, dòng chảy MRR (PT 02)
        Giá trị hợp đồng năm (PT 03)
        Doanh thu mỗi khách hàng (PT 04)
        Doanh thu mở rộng (PT 06)
   × Biên lợi nhuận gộp
        Giá vốn: cloud, hỗ trợ, bên thứ ba (PT 01)
        Mức chiết khấu thực tế (PT 10)
   !  (chỉ báo đi kèm) Độ chắc của doanh thu tương lai
        Doanh thu chưa thực hiện (3387) (PT 05)
        Doanh thu đã ký chưa ghi nhận (PT 07)
        Mức tập trung doanh thu (PT 08)
        Độ chính xác dự báo (PT 09)
   !  (chỉ báo hiệu quả) Hiệu quả nguồn lực
        Doanh thu trên mỗi nhân viên (PT 11)

Liên kết ngang: Chiết khấu (10) tăng quy mô ARR hôm nay nhưng làm giảm biên và có thể kéo theo khách hàng dễ rời đi.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Mười một phân tích của nhóm A cùng phục vụ một kết quả: lợi nhuận gộp mà doanh thu định kỳ tạo ra. Driver Tree (cây động lực chỉ số) dưới đây đặt kết quả đó ở gốc, rồi chẻ thành hai động lực nhân với nhau là quy mô doanh thu định kỳ và biên lợi nhuận gộp. Quy mô doanh thu lại do số khách hàng và giá trị mỗi khách hàng quyết định; biên lợi nhuận do giá vốn và mức chiết khấu quyết định. Nhánh thứ ba đo độ chắc chắn của doanh thu tương lai.

**Ví dụ đọc cây (tình huống giả định).** MRR vẫn tăng đều nhưng lợi nhuận gộp quý này giảm. Người phân tích đi từ gốc xuống: quy mô doanh thu định kỳ vẫn tăng, nhưng biên lợi nhuận gộp giảm. Đi tiếp xuống nhánh biên thì thấy hai nguyên nhân cùng lúc: chi phí cloud tăng sau khi ra mắt tính năng AI (PT 01) và tỷ lệ hợp đồng có chiết khấu sâu tăng trong đợt khuyến mãi cuối năm (PT 10). Câu hỏi hành động lúc này đã cụ thể: có nên đặt giới hạn sử dụng AI theo gói và siết quyền chiết khấu không.
