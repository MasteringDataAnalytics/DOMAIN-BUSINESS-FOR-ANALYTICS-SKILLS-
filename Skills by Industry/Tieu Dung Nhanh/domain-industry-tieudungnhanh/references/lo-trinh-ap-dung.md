# Lộ trình áp dụng cho Data Analyst và Business User

Không ai cần nắm cả 43 phân tích cùng lúc. Cách hiệu quả nhất là hiểu doanh nghiệp tạo ra lợi nhuận và tiêu tốn chi phí ở đâu trên đường đi của một thùng hàng, từ nhà máy tới nhà phân phối, kệ hàng và người mua, bắt đầu từ một nhóm nhỏ chỉ số có tác động lớn, thống nhất định nghĩa với người dùng, rồi mở rộng dần theo lịch kinh doanh.

## 4.1 Đơn vị của bạn đang ở cấp độ nào?

Trước khi chọn phân tích để làm, người phân tích nên biết đơn vị mình đang ở cấp độ nào về dữ liệu, vì mỗi cấp cần một nhóm phân tích khác nhau. Doanh nghiệp hàng tiêu dùng thường có dữ liệu bán vào khá tốt trong ERP, DMS, nhưng dữ liệu bán ra, khuyến mại và tồn kho tại điểm bán lại rời rạc, nằm trong file của từng chuỗi, từng nhà phân phối.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Báo cáo doanh số bán vào bằng bảng tính; mỗi bộ phận một định nghĩa doanh số, khuyến mại, điểm bán hoạt động | PT 01, 11, 17, 23, 27, 43: danh mục thương hiệu, kênh, hết hàng, SKU, độ phủ, lợi nhuận theo khách hàng |
| 2. Chuẩn hóa | Dữ liệu bán ra của chuỗi, sàn và nhà phân phối nối được với bán vào theo mã SKU, mã điểm bán; chi phí thương mại gom về một nơi | Thêm PT 13, 16, 18, 21, 24, 30, 31, 42: khuyến mại, trưng bày, giá và quy cách, logistics, tồn kho, nhà phân phối, ROI thương mại |
| 3. Dự báo và tối ưu | Mô hình marketing mix, dự báo nhu cầu theo cửa hàng, tối ưu khuyến mại và kệ hàng, mô phỏng thuế | Thêm PT 04, 06, 10, 19, 26, 34, 39, 40: hiệu quả marketing, đổi công thức, chiến dịch, không gian kệ, nguyên liệu, sản phẩm mới, xu hướng sức khỏe |

*Bảng 4.1. Ba cấp độ trưởng thành phân tích dữ liệu doanh nghiệp hàng tiêu dùng nhanh. Nguồn: nhận định của tác giả.*

## 4.2 Kế hoạch 90 ngày để hiểu domain hàng tiêu dùng nhanh

1. **Ngày 1-30: đi theo một thùng hàng.** Đi cùng nhân viên bán hàng một ngày trên tuyến tạp hóa, đứng ở kho nhà phân phối, vào một siêu thị xem kệ hàng và một buổi livestream bán hàng. Vẽ lại cây chỉ số nhóm B và nhóm C cho chính đơn vị mình, ghi rõ mỗi con số nằm ở hệ thống nào và ai nhập.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi (thường là PT 11, 16, 17, 21, 27, 31, 42, 43), viết định nghĩa, công thức, phạm vi và kỳ so sánh, rồi xác nhận với marketing, bán hàng, chuỗi cung ứng và tài chính. Đặc biệt thống nhất doanh số tính theo bán vào hay bán ra, khuyến mại trừ vào doanh thu hay ghi vào chi phí, và thế nào là điểm bán hoạt động.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ một chương trình khuyến mại lớn vừa kết thúc hoặc tác động của thuế tiêu thụ đặc biệt năm 2027 lên một ngành hàng. Đi xuống cây chỉ số để tìm nguyên nhân, ghép dữ liệu bán ra, chi phí và biên theo SKU, trình bày kết quả và hành động đề xuất trước kỳ kế hoạch tiếp theo.

## 4.3 Vai trò của AI trong phân tích hàng tiêu dùng nhanh

Đến năm 2027, AI có thể hỗ trợ doanh nghiệp hàng tiêu dùng ở ba tầng: tự động phát hiện bất thường (hết hàng ở một nhóm cửa hàng, cảm xúc tiêu cực tăng đột biến, chi phí khuyến mại vượt kế hoạch), trả lời câu hỏi bằng ngôn ngữ tự nhiên ("Vì sao lợi nhuận ngành chăm sóc gia đình ở chuỗi A quý III giảm?") và hỗ trợ quyết định (đề xuất đơn đặt hàng cho cửa hàng, lịch khuyến mại có ROI cao nhất, phân bổ ngân sách giữa các kênh).

AI chỉ trả lời đúng khi doanh nghiệp đã có định nghĩa chỉ số thống nhất. Nếu bán hàng tính doanh số theo bán vào còn marketing tính theo bán ra, AI sẽ trả lời tự tin nhưng sai.

Nhận định của tác giả: với doanh nghiệp hàng tiêu dùng, thứ tự đúng là tư duy, mã dữ liệu chung từ SKU tới điểm bán và định nghĩa chỉ số trước, AI sau. Dữ liệu khách hàng thành viên và người mua trên sàn thuộc phạm vi Luật Bảo vệ dữ liệu cá nhân,[69] nên một AI Agent hỏi đáp dữ liệu cần được kiểm soát ai được xem dữ liệu nào và truy vết được mọi câu trả lời.

- Hiểu đường đi của một thùng hàng từ nhà máy tới người mua trước, rồi bắt đầu từ 8-10 chỉ số cốt lõi.
- Data Analyst và Business User cần thống nhất bán vào, bán ra, cách ghi nhận khuyến mại và điểm bán hoạt động trước khi làm báo cáo.
- AI hiệu quả nhất khi đứng trên nền dữ liệu đã chuẩn hóa, nối được từ SKU tới điểm bán và chương trình khuyến mại.
