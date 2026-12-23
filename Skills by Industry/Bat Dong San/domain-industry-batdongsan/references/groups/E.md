# Nhóm E. Khách hàng, vay mua nhà và thu tiền

Bốn phân tích trong nhóm này nhìn từ phía khách hàng: khách có trả tiền đúng hạn không, có đủ khả năng vay và trả nợ không, vì sao khách hủy hợp đồng, và cư dân có hài lòng sau khi nhận nhà không. Doanh số chỉ có giá trị khi thành tiền thật.

Phân tích trong nhóm: [PT 24 Thu tiền theo tiến độ và công nợ khách hàng](../pt/PT24.md) · [PT 25 Khả năng chi trả và vay mua nhà của khách hàng](../pt/PT25.md) · [PT 26 Hủy hợp đồng và chuyển nhượng](../pt/PT26.md) · [PT 27 Trải nghiệm cư dân và quản lý vận hành](../pt/PT27.md)

## Bối cảnh của nhóm

Sức mua của khách hàng năm 2026 bị kẹp giữa giá cao và lãi suất cao. Dư nợ cho vay mua nhà để ở chỉ tăng 1,02% đến cuối tháng 8/2026[18]. Lãi suất ưu đãi ban đầu của nhiều ngân hàng thấp, nhưng lãi suất thả nổi sau ưu đãi cao hơn nhiều (Hình 8.1). Nợ xấu cho vay bất động sản để tự sử dụng cuối tháng 6/2026 khoảng 73.900 tỷ đồng[18].

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm E: tiền thu từ khách được tạo ra thế nào?*

```text
Tiền thực thu từ khách hàng
   = Tiền đến hạn × Tỷ lệ thu đúng hạn − Phần mất do hủy
   × Thu đúng hạn
        Thu tiền, công nợ theo tuổi (PT 24)
   − Hủy và chuyển nhượng
        Hủy hợp đồng, chuyển nhượng (PT 26)
   !  (ràng buộc) Khả năng chi trả
        Khả năng chi trả, vay mua nhà (PT 25)
   !  (gián tiếp) Uy tín sau bàn giao
        Trải nghiệm cư dân, vận hành (PT 27)

Liên kết ngang: Khoản vay hết ưu đãi lãi suất (25) thường đi trước quá hạn (24) và hủy hợp đồng (26) vài tháng.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Bốn phân tích của nhóm E cùng phục vụ một kết quả: tiền thực thu từ khách hàng so với lịch thanh toán. Cách đọc: cây chẻ tiền thực thu thành tiền phải thu theo hợp đồng, tỷ lệ thu đúng hạn, phần mất do hủy hợp đồng, cùng nhánh khả năng chi trả là ràng buộc của khách.

**Ví dụ đọc cây (tình huống giả định).** Tiền thu từ khách thấp hơn kế hoạch dù không có hợp đồng mới bị hủy. Đi từ gốc xuống: tỷ lệ quá hạn tăng ở nhóm khách vay ngân hàng (PT 24), đúng thời điểm nhiều khoản vay hết ưu đãi lãi suất (PT 25). Câu hỏi hành động: gia hạn hỗ trợ lãi suất có chọn lọc hay tái cơ cấu lịch thanh toán cho nhóm khách này.
