# Nhóm C. Hiệu quả vận hành

Chín phân tích trong nhóm này đi vào từng chuyến bay: ghế có được lấp đầy không, tàu có cất cánh đúng giờ không, mỗi vòng quay mặt đất mất bao lâu, tổ bay và nguồn lực sân bay có được dùng hiệu quả không. Đây là nhóm có nhiều dữ liệu chi tiết nhất và cũng là nơi lỗi định nghĩa dễ xảy ra nhất.

Phân tích trong nhóm: [PT 13 Hệ số sử dụng ghế và quản trị năng lực cung ứng](../pt/PT13.md) · [PT 14 Chi phí bảo dưỡng, sửa chữa và đại tu (MRO)](../pt/PT14.md) · [PT 15 Đúng giờ và độ tin cậy khai thác](../pt/PT15.md) · [PT 16 Tối ưu nguồn lực và chi phí tại sân bay](../pt/PT16.md) · [PT 17 Xếp lịch tổ bay và chi phí nhân công](../pt/PT17.md) · [PT 18 Cấu hình khoang và mật độ ghế](../pt/PT18.md) · [PT 19 Hiệu quả khai thác mặt đất](../pt/PT19.md) · [PT 20 Chi phí sân bay và phục vụ mặt đất](../pt/PT20.md) · [PT 21 Luồng hành khách và quy trình lên tàu bay](../pt/PT21.md)

## Bối cảnh của nhóm

Ở Việt Nam, nhóm phân tích này có ba đặc thù. Thứ nhất, CAAV công bố số liệu đúng giờ và hủy chuyến hằng tháng theo từng hãng, tạo ra bộ dữ liệu công khai hiếm có để đối chiếu[45][63]. Thứ hai, chậm chuyến chủ yếu mang tính dây chuyền: tháng 2/2026, "tàu bay về muộn" chiếm 72,2% số chuyến chậm[2]. Thứ ba, hạ tầng hai sân bay lớn chịu tải cao, nên các giải pháp điều phối như cơ chế ra quyết định phối hợp tại sân bay (Airport Collaborative Decision Making) có tác động đo được[67].

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm C: mỗi chuyến bay tạo ra lợi nhuận và tổn thất ở đâu?*

```text
Lợi nhuận khai thác mỗi chuyến bay
   = Doanh thu ghế bán − Chi phí vận hành − Chi phí gián đoạn
   × Ghế bán được
        Load factor, năng lực cung ứng (PT 13)
        Cấu hình khoang, mật độ ghế (PT 18)
   − Chi phí kỹ thuật
        Chi phí MRO (PT 14)
   − Chi phí sân bay và mặt đất
        Nguồn lực, chi phí tại sân bay (PT 16)
        Phí sân bay, phục vụ mặt đất (PT 20)
   − Chi phí tổ bay
        Xếp lịch tổ bay, nhân công (PT 17)
   − Chi phí gián đoạn
        Đúng giờ, độ tin cậy (PT 15)
        Quay đầu, khai thác mặt đất (PT 19)
        Luồng khách, lên tàu bay (PT 21)

Liên kết ngang: Quay đầu chậm (19) tạo 'tàu về muộn' cho chuyến sau, nguyên nhân lớn nhất của chậm chuyến (15).
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Chín phân tích của nhóm C cùng phục vụ một kết quả: lợi nhuận khai thác của mỗi chuyến bay. Driver Tree dưới đây chẻ kết quả đó thành ghế bán được và bốn nhóm chi phí, trong đó chi phí gián đoạn thường bị đánh giá thấp nhất.

**Ví dụ đọc cây (tình huống giả định).** Chi phí khai thác mỗi chuyến tháng này tăng ở sân bay A. Đi từ gốc xuống: phí sân bay không đổi, chi phí tổ bay tăng vì làm thêm giờ (PT 17), nguyên nhân là thời gian quay đầu tại sân bay A kéo dài (PT 19) gây chậm dây chuyền (PT 15). Câu hỏi hành động: nên tăng nhân lực phục vụ mặt đất ở sân bay A hay nới thời gian quay đầu trong lịch bay.
