# Nhóm C. Hiệu quả vận hành và quản trị rủi ro

Bảy phân tích trong nhóm này trả lời câu hỏi mà mọi ban điều hành và cơ quan quản lý đều quan tâm: ngân hàng có đang vận hành hiệu quả, tuân thủ đầy đủ và đủ vốn để đứng vững khi điều kiện xấu đi hay không.

Phân tích trong nhóm: [PT 20 Tuân thủ rủi ro trong vận hành ngân hàng bán lẻ](../pt/PT20.md) · [PT 21 Chất lượng tín dụng và trích lập dự phòng](../pt/PT21.md) · [PT 22 Hiệu quả phát hiện và ngăn chặn gian lận](../pt/PT22.md) · [PT 23 Hiệu suất khởi tạo và thẩm định khoản vay](../pt/PT23.md) · [PT 24 Hiệu quả vận hành và tỷ lệ chi phí trên thu nhập](../pt/PT24.md) · [PT 25 Chi phí tuân thủ trong ngân hàng bán lẻ](../pt/PT25.md) · [PT 26 An toàn vốn và kiểm tra sức chịu đựng](../pt/PT26.md)

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm C: hiệu quả vận hành và rủi ro gặp nhau ở đâu?*

```text
Lợi nhuận sau rủi ro trên vốn yêu cầu
   = (Thu nhập − Chi phí hoạt động − Dự phòng − Tổn thất) ÷ Vốn yêu cầu
   − Chi phí hoạt động (CIR)
        Năng suất, tự động hóa (PT 24)
        Chi phí khởi tạo khoản vay (PT 23)
        Chi phí tuân thủ (PT 25)
   − Chi phí dự phòng
        Tỷ lệ nợ xấu, LLR (PT 21)
        Chi phí rủi ro tín dụng (PT 21)
   − Tổn thất gian lận và vận hành
        Tỷ lệ phát hiện, cảnh báo sai (PT 22)
        Sự cố tuân thủ, tổn thất vận hành (PT 20)
   ÷ Vốn yêu cầu
        RWA theo loại rủi ro (PT 26)
        CET1, CAR và bộ đệm (PT 26)

Liên kết ngang: Đầu tư tuân thủ (25) làm tăng chi phí hôm nay nhưng giảm tổn thất và phạt (20, 22).
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Nhóm C nhìn ngân hàng qua lăng kính lợi nhuận sau rủi ro trên vốn yêu cầu: thu nhập trừ chi phí hoạt động, chi phí dự phòng và tổn thất gian lận, vận hành, rồi chia cho lượng vốn phải nắm giữ. Cách nhìn này giúp đặt chi phí vận hành, chất lượng tín dụng, gian lận và vốn lên cùng một mặt phẳng.

Dấu chia ở nhánh vốn yêu cầu có ý nghĩa quan trọng: cùng một mức lợi nhuận, nếu RWA tăng thì hiệu quả trên vốn giảm. Vì vậy, một khoản vay lợi suất cao chưa chắc hiệu quả nếu tiêu tốn nhiều vốn.

**Ví dụ đọc cây (tình huống giả định).** CIR giảm mạnh sau khi cắt giảm nhân sự thẩm định, nhưng lợi nhuận sau rủi ro không tăng. Đi xuống nhánh dự phòng thấy nợ xấu của các khoản vay khởi tạo sau thời điểm cắt giảm tăng lên (PT 21, PT 23). Phần tiết kiệm chi phí đã bị bù trừ bởi chi phí rủi ro.
