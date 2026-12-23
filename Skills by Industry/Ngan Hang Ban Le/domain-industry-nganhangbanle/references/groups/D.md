# Nhóm D. Hiệu quả chi nhánh và kênh phục vụ

Khi phần lớn giao dịch đã chuyển lên ứng dụng, câu hỏi về chi nhánh không còn là "có nên đóng hay không", mà là mỗi điểm giao dịch nên đóng vai trò gì và tạo ra bao nhiêu giá trị so với chi phí của nó.

Phân tích trong nhóm: [PT 27 Hiệu quả và lợi nhuận của mạng lưới chi nhánh](../pt/PT27.md) · [PT 28 Hiệu quả các kênh phục vụ](../pt/PT28.md) · [PT 29 Tối ưu mạng lưới ATM và phân tích chi phí, lợi ích](../pt/PT29.md)

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm D: mạng lưới kênh tạo ra lợi nhuận hay chỉ tạo ra chi phí?*

```text
Lợi nhuận ròng của mạng lưới kênh
   = Tổng theo từng kênh (Doanh thu kênh − Chi phí kênh)
   + Chi nhánh
        Lợi nhuận, CIR từng chi nhánh (PT 27)
        Doanh số tư vấn trên nhân viên (PT 27)
   + ATM
        Tỷ lệ sử dụng mỗi máy (PT 29)
        Lợi nhuận mỗi máy, gián đoạn (PT 29)
   + Kênh số và tổng đài
        Chi phí phục vụ mỗi giao dịch (PT 28)
        Tỷ trọng doanh thu kênh (PT 28)
   × Cơ cấu giao dịch theo kênh
        Tỷ lệ giao dịch kênh số (PT 28, 30)
        Dịch chuyển từ chi nhánh sang số (PT 28)

Liên kết ngang: Đóng chi nhánh giảm chi phí ở nhánh 1 nhưng có thể giảm doanh số tư vấn nếu kênh số chưa thay thế.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Kết quả chung của nhóm D là lợi nhuận ròng của toàn bộ mạng lưới kênh, bằng tổng doanh thu trừ chi phí của từng kênh: chi nhánh, ATM, kênh số và tổng đài. Động lực thứ tư, cơ cấu giao dịch theo kênh, nhân lên toàn bộ kết quả vì nó quyết định giao dịch nằm ở kênh đắt hay kênh rẻ.

Khi đọc cây này, cần nhớ khách hàng dùng nhiều kênh cùng lúc. Một chi nhánh có thể lỗ trên sổ sách nhưng tạo ra phần lớn doanh số tư vấn được ghi nhận ở kênh số sau đó.

**Ví dụ đọc cây (tình huống giả định).** Sau khi đóng một loạt phòng giao dịch, chi phí nhánh chi nhánh giảm như kế hoạch, nhưng doanh số vay mua nhà của khu vực đó cũng giảm. Đi sang nhánh cơ cấu giao dịch thấy tỷ lệ giao dịch số đã cao, nhưng nhu cầu tư vấn khoản vay lớn chưa có kênh thay thế (PT 27, PT 28).
