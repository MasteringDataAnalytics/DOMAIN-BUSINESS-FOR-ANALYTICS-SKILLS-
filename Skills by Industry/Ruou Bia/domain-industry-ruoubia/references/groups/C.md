# Nhóm C. Đổi mới và phát triển sản phẩm

Sáu phân tích trong nhóm này xem xét cách doanh nghiệp tạo ra sản phẩm mới: tốc độ và tỷ lệ thành công của danh mục đổi mới, thử nghiệm hương vị, sản phẩm không cồn và ít cồn, ủ trong thùng gỗ, biến động theo niên vụ và quyết định tự sản xuất hay thuê ngoài.

Phân tích trong nhóm: [PT 20 Danh mục đổi mới và chu kỳ phát triển sản phẩm](../pt/PT20.md) · [PT 21 Hiệu quả thử nghiệm hương vị mới](../pt/PT21.md) · [PT 22 Xu hướng sản phẩm không cồn và ít cồn](../pt/PT22.md) · [PT 23 Tối ưu quá trình ủ trong thùng gỗ](../pt/PT23.md) · [PT 24 Tác động của niên vụ đến thương hiệu và giá](../pt/PT24.md) · [PT 25 Tự sản xuất hay thuê ngoài](../pt/PT25.md)

## Bối cảnh của nhóm

Đổi mới trong ngành đồ uống có cồn bị ràng buộc bởi ba yếu tố: chu kỳ phát triển dài (nhất là với sản phẩm cần ủ), quy định công bố sản phẩm và nhãn, và chi phí đầu tư dây chuyền. Ở Việt Nam, đổi mới đáng chú ý nhất hiện nay là nhóm bia không cồn và ít cồn, phù hợp với áp lực từ quy định nồng độ cồn khi lái xe[2] và xu hướng tiêu dùng có kiểm soát[26]. Một số phân tích trong nhóm (ủ thùng gỗ, niên vụ) chủ yếu dành cho doanh nghiệp rượu vang và rượu mạnh.

## Cây chỉ số (Driver Tree)

*Cây chỉ số nhóm C: các chỉ số đổi mới liên kết với nhau thế nào?*

```text
Doanh thu từ sản phẩm mới
   = Số lần ra mắt × Tỷ lệ thành công × Doanh thu mỗi sản phẩm thành công
   × Số lần ra mắt
        Danh mục đổi mới, thời gian phát triển (PT 20)
        Tự sản xuất hay thuê ngoài (PT 25)
   × Tỷ lệ thành công
        Thử nghiệm hương vị, tỷ lệ mua lại (PT 21)
        Không cồn và ít cồn (PT 22)
   × Giá trị mỗi sản phẩm
        Ủ thùng gỗ, chất lượng (PT 23)
        Niên vụ và giá (PT 24)
   − Ăn mòn doanh số
        Doanh số lấy từ sản phẩm hiện có (PT 21, 22)

Liên kết ngang: Sản phẩm không cồn (22) tăng thêm doanh thu thật khi mở dịp tiêu dùng mới, không chỉ thay thế bia thường.
```

Ký hiệu: × nhân (tác động theo tỷ lệ lên toàn bộ kết quả), ÷ chia, + làm tăng, − làm giảm, ! nhánh tác động gián tiếp, chỉ báo hoặc ràng buộc. Số PT ở cuối mỗi lá là phân tích đo nhánh đó.

## Đọc cây và truy vết

Sáu phân tích của nhóm C cùng phục vụ một kết quả: doanh thu từ sản phẩm mới. Driver Tree dưới đây chẻ kết quả đó thành số sản phẩm ra mắt, tỷ lệ thành công của mỗi lần ra mắt và doanh thu bình quân của một sản phẩm thành công, cùng với chi phí phát triển bị trừ đi.

**Ví dụ đọc cây (tình huống giả định).** Doanh thu sản phẩm mới năm nay thấp hơn kế hoạch dù số lần ra mắt tăng. Đi từ gốc xuống: tỷ lệ thành công giảm vì nhiều sản phẩm ra mắt chưa qua thử nghiệm người tiêu dùng (PT 20, PT 21). Câu hỏi hành động: có nên thêm cổng thử nghiệm bắt buộc trước khi ra mắt và giảm số dự án song song không.
