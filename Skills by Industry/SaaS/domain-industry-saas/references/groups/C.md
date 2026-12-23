# Nhóm C. Giữ chân và thành công khách hàng

Chín phân tích trong nhóm này đo sức khỏe của nền khách hàng hiện có: ai ở lại, ai rời đi, doanh thu giữ lại được bao nhiêu, khách hàng hài lòng đến đâu và đội ngũ phục vụ họ có hiệu quả không. Với mô hình thuê bao, đây là nhóm quyết định doanh nghiệp có tăng trưởng bền vững hay không.

Phân tích trong nhóm: [PT 20 Phân khúc khách hàng](../pt/PT20.md) · [PT 21 Tỷ lệ gia hạn hợp đồng](../pt/PT21.md) · [PT 22 Tỷ lệ giữ chân doanh thu ròng (NRR)](../pt/PT22.md) · [PT 23 Tỷ lệ rời bỏ](../pt/PT23.md) · [PT 24 Giá trị vòng đời khách hàng](../pt/PT24.md) · [PT 25 Tỷ lệ giải quyết ngay lần đầu](../pt/PT25.md) · [PT 26 Chỉ số sẵn lòng giới thiệu (NPS)](../pt/PT26.md) · [PT 27 Hiệu quả đội thành công khách hàng](../pt/PT27.md) · [PT 28 Hiệu quả đội hỗ trợ khách hàng](../pt/PT28.md)

## Bối cảnh của nhóm

Đặc điểm giữ chân của SaaS Việt Nam gắn chặt với cách thu tiền. Vì phần lớn khách hàng trả theo năm bằng chuyển khoản, quyết định ở lại hay ra đi dồn vào thời điểm gia hạn, thay vì diễn ra rải rác từng tháng như khi trừ thẻ tự động. Nhận định của tác giả: rời bỏ vì thanh toán thất bại (involuntary churn) thường thấp, còn rời bỏ vì "quên" hoặc "chưa kịp" gia hạn lại cao hơn. Chất lượng hậu mãi cũng ảnh hưởng mạnh tới uy tín: báo chí từng ghi nhận lời kêu gọi tẩy chay một nhà cung cấp phần mềm lớn vì hậu mãi kém[56]. Nhận định của tác giả: với SaaS Việt Nam, nên đo giữ chân theo đợt hết hạn hợp đồng và đưa dữ liệu hỗ trợ khách hàng vào cùng bảng với dữ liệu gia hạn.

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm C: các chỉ số giữ chân liên kết với nhau thế nào?*

```text
Giữ chân doanh thu ròng (NRR)
   = (Đầu kỳ + Mở rộng − Giảm gói − Rời bỏ) ÷ Đầu kỳ
   + Doanh thu mở rộng
        Nâng gói, mua thêm (PT 06)
        Bán thêm theo phân khúc (PT 20)
   − Giảm gói và rời bỏ
        Tỷ lệ gia hạn hợp đồng (PT 21)
        Tỷ lệ rời bỏ khách hàng, doanh thu (PT 23)
   !  (động lực gián tiếp) Trải nghiệm và hài lòng
        Giải quyết ngay lần đầu (PT 25)
        NPS (PT 26)
        Ticket mỗi khách hàng, thời gian xử lý (PT 28)
   !  (động lực gián tiếp) Nguồn lực chăm sóc
        Khách hàng, ARR mỗi CSM (PT 27)
   = Giá trị tiền tệ
        Giá trị vòng đời khách hàng (PT 24)

Liên kết ngang: Rời bỏ ở nhóm C thường bắt đầu từ nhóm D: khách hàng không kích hoạt hiếm khi gia hạn.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Chín phân tích của nhóm C cùng phục vụ một kết quả: NRR, tức phần doanh thu giữ lại được từ khách hàng hiện có. Driver Tree dưới đây chẻ NRR thành phần cộng (doanh thu mở rộng) và các phần trừ (giảm gói, rời bỏ). Rời bỏ lại do mức độ hài lòng, chất lượng hỗ trợ và hiệu quả của đội thành công khách hàng quyết định. CLV là chỉ số tổng hợp, chuyển NRR và tỷ lệ rời bỏ thành giá trị tiền.

**Ví dụ đọc cây (tình huống giả định).** NRR năm nay giảm dưới 100%. Đi từ gốc xuống: doanh thu mở rộng không đổi, nhưng doanh thu rời bỏ tăng. Tách theo phân khúc (PT 20) thì thấy rời bỏ tập trung ở nhóm hộ kinh doanh mới ký năm ngoái. Đi tiếp xuống nhánh hỗ trợ thì thấy nhóm này mở nhiều ticket nhưng tỷ lệ giải quyết ngay lần đầu thấp (PT 25, PT 28). Câu hỏi hành động: có nên thiết kế quy trình onboarding và hỗ trợ riêng cho hộ kinh doanh không.
