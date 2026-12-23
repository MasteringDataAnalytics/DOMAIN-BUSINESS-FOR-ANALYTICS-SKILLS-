# Nhóm A. Mạng đường bay và thị trường

Bảy phân tích trong nhóm này trả lời câu hỏi chiến lược đầu tiên của mọi hãng bay: bay đến đâu, qua hub nào, với tần suất bao nhiêu, cạnh tranh với ai và được phép bay những đường nào. Mạng bay quyết định phần lớn doanh thu và chi phí của các năm sau.

Phân tích trong nhóm: [PT 01 Mạng đường bay và tối ưu hub](../pt/PT01.md) · [PT 02 Kết nối hub và phát triển đường bay vệ tinh](../pt/PT02.md) · [PT 03 Lợi nhuận đường bay và thị phần](../pt/PT03.md) · [PT 04 Nhu cầu theo mùa và độ linh hoạt mạng bay](../pt/PT04.md) · [PT 05 Khả thi khi mở thị trường và đường bay mới](../pt/PT05.md) · [PT 06 Trùng lặp đường bay với đối thủ và mức thâm nhập thị trường](../pt/PT06.md) · [PT 07 Quyền vận chuyển và tác động của bầu trời mở](../pt/PT07.md)

## Bối cảnh của nhóm

Ở Việt Nam, nhóm phân tích này có ba đặc thù. Thứ nhất, mạng nội địa tập trung quanh hai hub Nội Bài và Tân Sơn Nhất, với đường bay Hà Nội - Thành phố Hồ Chí Minh thuộc nhóm bận rộn nhất thế giới[30]. Thứ hai, năng lực slot tại các sân bay lớn là giới hạn cứng[3]. Thứ ba, mùa vụ Tết, hè và mùa du lịch quốc tế tạo ra các đỉnh nhu cầu rất rõ, có chiều đi gần kín chỗ trong khi chiều ngược lại còn nhiều ghế trống.

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm A: các chỉ số mạng bay liên kết với nhau thế nào?*

```text
Lợi nhuận toàn mạng đường bay
   = Tổng theo đường bay của (Doanh thu − Chi phí)
   × Cấu trúc mạng và hub
        Mạng bay, vị trí hub (PT 01)
        Kết nối hub, đường bay vệ tinh (PT 02)
   × Lợi nhuận từng đường bay
        Lợi nhuận đường bay, thị phần (PT 03)
        Mùa vụ, chiều bay, linh hoạt (PT 04)
   + Tăng trưởng mạng bay
        Đường bay, thị trường mới (PT 05)
   − Áp lực cạnh tranh
        Trùng lặp đường bay với đối thủ (PT 06)
   !  (ràng buộc) Quyền vận chuyển và slot
        Hiệp định, bầu trời mở, slot (PT 07)

Liên kết ngang: Thiếu slot tại hub (07) giới hạn mọi kịch bản mở rộng mạng bay (01) và mở đường bay mới (05).
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Bảy phân tích của nhóm A cùng phục vụ một kết quả: lợi nhuận của toàn mạng bay.

**Ví dụ đọc cây (tình huống giả định).** Lợi nhuận mạng bay giảm dù số khách tăng. Đi từ gốc xuống: một đường bay trục có thêm đối thủ tăng tần suất (PT 06), kéo lợi suất xuống (PT 03). Câu hỏi hành động: giữ tần suất hay chuyển bớt tàu sang đường bay vệ tinh.
