# Chẩn đoán theo hiện tượng

Dùng khi người dùng mô tả một hiện tượng ("doanh số tăng mà lời giảm") thay vì gọi tên phân tích. Mỗi hiện tượng có một phép thử tách nguyên nhân làm trước, rồi mới đi sâu vào các PT liên quan. Phép thử nhằm loại nhanh các giả thuyết sai, để không phân tích sâu nhầm chỗ.

## 1. Doanh thu tăng nhưng sản lượng đứng yên hoặc giảm

- **Phép thử:** dựng cầu nối giá - lượng - cơ cấu (`fmcg_metrics.py price_volume_mix`) theo SKU quy đổi về một đơn vị chung (thùng, lít, kg). Nếu phần giá chiếm gần hết mức tăng thì doanh nghiệp đang sống nhờ tăng giá, giống bức tranh chung của thị trường 2025-2026 (`vietnam-context.md` mục 1.1).
- **Đi sâu:** PT 21 (cấu trúc giá và quy cách, có thu nhỏ quy cách hay không), PT 23 (cơ cấu SKU), PT 02, 03 (số hộ mua và tần suất có đang giảm), PT 13 (khuyến mại có đang bù giá).

## 2. Bán vào nhà phân phối tăng, bán ra tới điểm bán không tăng

- **Phép thử:** `sell_in_vs_sell_out` theo từng nhà phân phối và từng tháng. Tồn kho kênh tăng liên tục hai, ba tháng là dấu hiệu ôm hàng, thường do chính sách thưởng đạt chỉ tiêu bán vào.
- **Đi sâu:** PT 31 (hiệu quả nhà phân phối, ngày tồn kho), PT 32 (biên nhà phân phối, xung đột kênh, bán phá giá sang địa bàn khác), PT 30 (tồn kho và hạn dùng), PT 28 (hàng cận date dồn ở kênh).

## 3. Doanh số giảm ở một chuỗi bán lẻ

- **Phép thử:** tách theo ba nhánh trước khi gặp chuỗi: số cửa hàng có hàng (độ phủ trong chuỗi), doanh số mỗi cửa hàng có hàng, và giá bán so với nhãn riêng hoặc đối thủ. Một nhánh thường giải thích phần lớn mức giảm.
- **Đi sâu:** PT 17 (hết hàng), PT 18 (tuân thủ trưng bày), PT 19 (không gian kệ), PT 22 (nhãn riêng), PT 14, 15 (sức mạnh đàm phán, kế hoạch kinh doanh chung), PT 43 (lợi nhuận theo nhà bán lẻ, có nên giữ mức hỗ trợ hiện tại).

## 4. Khuyến mại làm doanh số tăng nhưng lợi nhuận giảm

- **Phép thử:** tính lợi nhuận gộp tăng thêm sau khi trừ doanh số nền, phần kéo sớm và phần ăn mòn (`promo_roi`), và sản lượng hòa vốn theo mức giảm giá (`promo_depth`). Mức tăng doanh số thô hầu như luôn đẹp hơn mức tăng thật.
- **Đi sâu:** PT 13 (độ sâu giảm giá), PT 16 (hiệu quả khuyến mại thương mại), PT 42 (tổng chi phí thương mại và ROI theo hình thức), PT 35 (ăn mòn giữa các SKU).

## 5. Độ phủ cao nhưng doanh số mỗi điểm bán thấp

- **Phép thử:** so độ phủ theo số điểm bán với độ phủ có trọng số (`distribution`). Độ phủ số cao mà trọng số thấp nghĩa là có mặt ở nhiều điểm nhỏ nhưng thiếu ở điểm bán lớn. Kiểm thêm số SKU mỗi điểm bán: có mặt với một SKU khác hẳn có mặt với cả dải sản phẩm.
- **Đi sâu:** PT 27 (thâm nhập theo vùng), PT 18 (thực thi tại điểm bán), PT 21 (quy cách và giá có hợp túi tiền của vùng đó), PT 05 (phân khúc vùng miền), PT 31 (tỷ lệ điểm bán hoạt động của nhà phân phối).

## 6. Điểm bán báo hết hàng trong khi kho nhà máy vẫn đầy

- **Phép thử:** xác định hết hàng xảy ra ở khâu nào: kho nhà máy, kho nhà phân phối, đơn đặt của điểm bán, hay hàng có ở kho cửa hàng mà chưa lên kệ. Dữ liệu bán ra bằng 0 bất thường ở một SKU bán đều là cách suy ra hết hàng khi không có dữ liệu kệ.
- **Đi sâu:** PT 17 (độ sẵn có trên kệ), PT 24 (mạng lưới phân phối), PT 31 (giao đúng hạn, đủ hàng), PT 30 (phân bổ tồn kho).

## 7. Hàng cận hạn, hàng hủy, hàng trả về tăng

- **Phép thử:** tách theo SKU và theo kênh, rồi xem phần hạn dùng còn lại khi giao (`remaining_shelf_life`). Thường do một nhóm nhỏ SKU bán chậm hoặc một kênh có vòng quay thấp.
- **Đi sâu:** PT 28 (quản lý hạn dùng), PT 30 (vòng quay tồn kho), PT 23 (tinh gọn SKU), PT 36 (sản phẩm đang ở giai đoạn suy thoái).

## 8. Biên lợi nhuận gộp giảm

- **Phép thử:** tách biên gộp thành giá bán ròng (sau chiết khấu, khuyến mại), giá thành sản xuất và cơ cấu sản phẩm. Với giá thành, tính tác động của từng nguyên liệu theo tỷ trọng (`input_cost_impact`).
- **Đi sâu:** PT 26 (chi phí nguyên liệu), PT 40 (nguồn cung nguyên liệu phổ thông), PT 06 (đổi công thức), PT 25 (gia công thuê), PT 21 (giá và quy cách), PT 42 (chi phí thương mại ăn vào giá bán ròng).

## 9. Thương hiệu mất người mua hoặc mất thị phần

- **Phép thử:** tách doanh thu thương hiệu thành số hộ mua × tần suất × giá trị mỗi lần mua (`tree_change`). Mất hộ mua, giảm tần suất và giảm giá trị lần mua dẫn tới ba hướng xử lý khác nhau.
- **Đi sâu:** PT 01 (danh mục thương hiệu), PT 02, 03 (phân khúc, lòng trung thành), PT 07 (cảm nhận, giới thiệu), PT 09 (sự cố trên mạng xã hội), PT 22 (nhãn riêng), PT 41 (thương hiệu bị pha loãng do mở rộng).

## 10. Sản phẩm mới bán tốt lúc đầu rồi tụt

- **Phép thử:** tách người mua thử và người mua lại. Mua thử cao, mua lại thấp là vấn đề sản phẩm; mua thử thấp là vấn đề độ phủ hoặc truyền thông. Tính tiếp phần doanh số lấy từ sản phẩm cũ (`cannibalization`).
- **Đi sâu:** PT 34 (danh mục đổi mới), PT 35 (ăn mòn, bán chéo), PT 20 (dùng thử tại điểm bán), PT 36 (vòng đời sản phẩm), PT 41 (rủi ro pha loãng thương hiệu).

## 11. Kênh thương mại điện tử tăng nhanh nhưng không có lãi

- **Phép thử:** tính lợi nhuận đóng góp theo kênh sau phí sàn, phí vận chuyển, voucher do người bán chịu, phí quảng cáo trên sàn và chi phí hàng hoàn. So với lợi nhuận cùng SKU ở kênh truyền thống.
- **Đi sâu:** PT 12 (kênh bán trực tiếp đến người tiêu dùng), PT 11 (chiến lược kênh), PT 43 (lợi nhuận dòng sản phẩm theo nhà bán lẻ), PT 32 (xung đột giá giữa sàn và kênh truyền thống).

## 12. Sự cố chất lượng, khiếu nại hoặc nguy cơ thu hồi

- **Phép thử:** khoanh vùng lô, dây chuyền, nhà cung cấp và thời gian sản xuất; đo thời gian truy ra toàn bộ lô bị ảnh hưởng.
- **Đi sâu:** PT 33 (thu hồi và kiểm soát chất lượng), PT 29 (truy xuất nguồn gốc), PT 37 (tuân thủ nhãn, Nghị định 37/2026/NĐ-CP), PT 09 (lan truyền trên mạng xã hội).

## 13. Chi phí phân phối mỗi thùng tăng

- **Phép thử:** tách chi phí kho, vận chuyển và biên trả cho các tầng phân phối; tính chuỗi giá qua từng tầng (`channel_price_chain`) để thấy phần nhà máy giữ lại.
- **Đi sâu:** PT 24 (mạng lưới phân phối), PT 31, 32 (nhà phân phối), PT 11 (cơ cấu kênh).

## 14. Quy định mới hoặc xu hướng sức khỏe đe dọa một dòng sản phẩm

- **Phép thử:** lượng hóa phần doanh thu và lợi nhuận chịu ảnh hưởng (ví dụ nước ngọt có đường chịu thuế tiêu thụ đặc biệt từ 2027, bia theo lộ trình thuế mới), rồi mô phỏng các phương án giá, đổi công thức, đổi quy cách.
- **Đi sâu:** PT 39 (xu hướng sức khỏe), PT 06 (đổi công thức), PT 21 (giá và quy cách), PT 37, 38 (nhãn, bao bì). Số thuế và hiệu lực phải tra lại văn bản gốc trước khi dùng.
