# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc phân tích sâu nhầm nhánh.

Mục lục: 1 Lợi nhuận tăng, tiền giảm · 2 Doanh thu tăng, lợi nhuận không tăng · 3 ROE giảm · 4 Lợi nhuận sau thuế giảm dù EBIT giữ nguyên · 5 Tăng trưởng nhanh nhưng thiếu vốn · 6 Sắp hụt tiền · 7 Áp lực nợ vay · 8 Có nên đầu tư, mua, thuê · 9 Có nên phát hành cổ phần · 10 Cổ phiếu rẻ hay đắt · 11 Dự báo hay sai · 12 Khóa sổ chậm, số không khớp · 13 Thuế cao bất thường · 14 Tiền nhàn rỗi · 15 Tỷ giá, lãi suất, giá nguyên liệu · 16 Nghi có gian lận · 17 Dashboard không ai dùng, AI trả lời sai

## 1. Lợi nhuận tăng nhưng tiền giảm

1. Tính dòng tiền kinh doanh / lợi nhuận sau thuế, 3-5 kỳ (PT 06). Dưới 1 một kỳ là chuyện thường; giảm liên tục mới là vấn đề.
2. Tách chênh lệch theo dòng báo cáo lưu chuyển tiền tệ:
   - Phải thu, tồn kho tăng nhanh hơn doanh thu → vốn lưu động: PT 26, rồi PT 27 theo nhóm khách hàng.
   - Vốn lưu động bình thường, lợi nhuận có khoản không bằng tiền (đánh giá lại, lãi công ty liên kết, bán tài sản) → chất lượng lợi nhuận: PT 06, 35.
   - Dòng tiền kinh doanh tốt nhưng tiền vẫn giảm → chi đầu tư, trả nợ, chi cổ tức: PT 25, 14, 18, 21.
3. Tính cả FCFF và FCFE (hàm `free_cash_flow`). FCFF âm mà FCFE dương nghĩa là đang vay để đầu tư và trả cổ tức: số dư tiền trông ổn định trong khi hoạt động không tự nuôi được mình. Nêu điều này kể cả khi người dùng chỉ hỏi về lợi nhuận.
4. Loại trừ tính mùa vụ: so cùng kỳ năm trước, không so quý liền trước.

## 2. Doanh thu tăng nhưng lợi nhuận không tăng

1. Cầu nối giá, sản lượng, cơ cấu (PT 10): tăng nhờ sản phẩm biên thấp thì doanh thu lên mà biên xuống.
2. Biên gộp giảm → giá vốn, chiết khấu (PT 10, 16). Biên gộp giữ mà biên EBIT giảm → chi phí phục vụ, chi phí cố định (PT 09, 16).
3. EBIT tăng mà lợi nhuận sau thuế không tăng → mục 4.
4. So với nhóm tương đồng (PT 07) để biết đây là chuyện của ngành hay của doanh nghiệp.

## 3. ROE giảm

Phân rã năm bước (PT 08; hàm `dupont`). Nhân tố nào giảm quyết định hướng đi: gánh nặng thuế → PT 23; gánh nặng lãi vay → PT 18; biên EBIT → mục 2; vòng quay → PT 15, 26; đòn bẩy → PT 18, 21. ROE tăng chỉ nhờ đòn bẩy không phải là hiệu quả tốt lên; kiểm tra ROIC đi cùng hướng hay không.

## 4. Lợi nhuận sau thuế giảm dù EBIT giữ nguyên

Chỉ còn hai nhánh: chi phí tài trợ (PT 18, 20) và thuế (PT 23). Tách lãi vay thành thay đổi dư nợ và thay đổi lãi suất. Với tập đoàn, kiểm tra thêm phần của cổ đông không kiểm soát và loại trừ nội bộ (PT 24).

## 5. Tăng trưởng nhanh nhưng luôn thiếu vốn

1. ROIC so với WACC theo từng mảng (PT 08, 17). Mảng có ROIC thấp hơn WACC càng lớn càng tiêu tốn giá trị, thêm vốn không giải quyết được.
2. ROIC cao mà vẫn thiếu tiền → vốn lưu động và nhịp đầu tư (PT 26, 12, 15).
3. Kinh tế đơn vị (PT 03): khách hàng mới có hòa vốn trong thời gian chấp nhận được không.

## 6. Sắp hụt tiền

Ưu tiên tốc độ hơn độ chính xác. Dự báo 13 tuần (PT 25; hàm `cash_runway`), xác định tuần đầu tiên dưới mức tối thiểu và phần thiếu, rồi mới bàn nguồn: thu nợ (PT 27), hạn mức cam kết chưa rút (PT 28, 29), dời chi đầu tư (PT 14). Kiểm tra cam kết vay trước khi rút thêm (PT 18). Hỏi về khoản tiền bị hạn chế sử dụng; số dư trên báo cáo thường lớn hơn số tiền thật sự dùng được.

## 7. Áp lực nợ vay

Phân biệt ba câu hỏi hay bị gộp làm một:
- Vay có quá nhiều không → đòn bẩy, khả năng trả lãi (PT 18, 34).
- Trả được khi đến hạn không → lịch đáo hạn so với dòng tiền tự do (PT 18), thanh khoản (PT 28).
- Có vi phạm cam kết không → khoảng đệm theo kịch bản, tính đúng định nghĩa trong hợp đồng (PT 18, 13).

Tỷ số đẹp vẫn có thể đi cùng rủi ro tái cấp vốn.

## 8. Có nên đầu tư, mua lại, thuê hay mua

- Dự án: NPV theo WACC của đúng mảng (PT 14, 17; hàm `npv`), rồi độ nhạy (PT 13).
- Mua doanh nghiệp: giá trị tạo ra cho bên mua sau khi trả phần cộng hưởng (PT 22; hàm `acquisition`).
- Thuê hay mua: PT 20 và PT 42.
- Trước khi mở rộng công suất, kiểm tra nơi khác còn trống không (PT 15).

## 9. Có nên phát hành cổ phần

So với vay thêm và bán tài sản trên cùng một bảng. Câu hỏi quyết định là giá phát hành cao hay thấp hơn giá trị nội tại, không phải EPS giảm bao nhiêu (PT 19, 31; hàm `dilution`).

## 10. Cổ phiếu rẻ hay đắt

Định giá bằng ít nhất hai cách (PT 31; hàm `dcf`, `dcf_grid`) và trình bày khoảng, không trình bày một điểm. Báo tỷ trọng giá trị cuối kỳ: khi phần này chiếm quá 70-75%, kết luận dựa vào g và WACC hơn là vào dự báo. Đối chiếu kỳ vọng thị trường (PT 33). Không đưa khuyến nghị mua hoặc bán.

## 11. Dự báo hay sai

Tách độ chệch khỏi độ lớn (PT 11; hàm `forecast_error`). Sai một chiều là do động cơ hoặc giả định, cần đổi cách lập; sai hai chiều là do biến động, cần kịch bản (PT 13). Sai số bù trừ giữa các đơn vị làm tổng trông đẹp, nên luôn xem ở cấp thấp hơn.

## 12. Khóa sổ chậm, số không khớp

PT 05 để tìm khâu chậm, PT 47 để tìm loại bút toán điều chỉnh lặp lại, PT 24 nếu lệch nằm ở nội bộ, PT 55 và 56 nếu gốc là giao diện nhập tay hoặc dữ liệu danh mục. Khi "số của hai phòng khác nhau", so định nghĩa trước khi so dữ liệu (`conventions.md`, phần Công thức dễ tính khác nhau).

## 13. Thuế cao bất thường

Lập cầu nối từ thuế suất phổ thông tới thuế suất thực tế (PT 23; hàm `etr_bridge`). So thêm thuế suất theo tiền nộp. Có giao dịch liên kết thì xem PT 24. Quy định thay đổi nhanh, luôn tra văn bản gốc.

## 14. Tiền nhàn rỗi nên để đâu

Tách tiền thành lớp thanh khoản, dự phòng, dài hạn trước (PT 28, 36). Rồi xét hạn mức đối tác (PT 36), lợi suất tăng thêm trên rủi ro tăng thêm (PT 37). Với tiền vốn lưu động, an toàn và đúng hạn đứng trước lợi suất.

## 15. Lo ngại tỷ giá, lãi suất, giá nguyên liệu

Đo tác động lên lợi nhuận của từng biến và xếp hạng (PT 13; hàm `tornado`) trước khi bàn công cụ. Biến được nói tới nhiều nhất thường không phải biến lớn nhất. Sau đó: vị thế ròng và tỷ lệ phòng ngừa (PT 30), VaR (PT 38), hiệu quả phòng ngừa (PT 39). Khi so hai rủi ro, quy về cùng khung thời gian.

## 16. Nghi có gian lận hoặc kiểm soát lỏng

PT 52 để chọn giao dịch cần kiểm tra, PT 51 để xem hàng rào nào hỏng, PT 02 để xem ai được duyệt gì. Kết quả lọc là "cần kiểm tra", không phải kết luận; không nêu tên cá nhân trong báo cáo phân tích, và giới hạn người nhận.

## 17. Dashboard không ai dùng, AI trả lời sai

PT 46 để xem báo cáo nào có người dùng và phục vụ quyết định nào, PT 56 cho chất lượng dữ liệu, PT 55 cho nguồn. Nguyên nhân thường gặp là chỉ số chưa có định nghĩa thống nhất, nên sửa định nghĩa trước khi sửa công cụ.
