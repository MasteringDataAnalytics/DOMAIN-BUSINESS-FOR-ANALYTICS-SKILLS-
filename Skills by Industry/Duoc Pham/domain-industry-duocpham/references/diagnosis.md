# Chẩn đoán theo triệu chứng

Dùng khi câu hỏi là một hiện tượng cần tìm nguyên nhân. Mỗi mục có **phép thử tách nguyên nhân**: con số nào phân biệt giả thuyết này với giả thuyết kia. Làm phép thử trước, đọc file PT sau, vì phần lớn thời gian lãng phí nằm ở việc phân tích sâu nhầm nhánh.

Mục lục: 1 Doanh thu kênh bệnh viện giảm · 2 Doanh thu tăng, lợi nhuận đóng góp giảm · 3 Mất thầu · 4 Thiếu hàng, hàng trả về · 5 Hồ sơ chậm cấp, sắp hết hạn · 6 Ít sản phẩm mới · 7 Sản phẩm chủ lực sắp mất doanh thu · 8 Thuốc mới không được chi trả · 9 Lô không đạt, thanh tra, thu hồi · 10 Báo cáo phản ứng có hại tăng · 11 Đội bán hàng đông mà doanh số không tăng · 12 Bán ra tại nhà thuốc chậm, tồn kênh cao · 13 Mở rộng xuất khẩu · 14 Có nên nhượng quyền, mua quyền · 15 Nghi bán vượt giá kê khai

## 1. Doanh thu kênh bệnh viện giảm dù số gói thầu trúng không đổi

1. Tách doanh thu thành **sản lượng × giá trúng thầu bình quân** theo nhóm thầu, so cùng loại đợt thầu (tập trung hay tại cơ sở).
2. Giá giảm, sản lượng giữ → cạnh tranh giá trong nhóm thầu: PT 21 (chỉ số giá tương đối), PT 31 (số đối thủ cùng hoạt chất), PT 24.
3. Giá giữ, sản lượng giảm → kiểm tra tỷ lệ thực hiện hợp đồng thầu: bệnh viện mua ít hơn số trúng (nhu cầu, phác đồ đổi) hay doanh nghiệp giao không đủ (PT 16).
4. Cả hai giữ mà doanh thu vẫn giảm → định nghĩa lệch: doanh thu theo giá trúng thầu hay giá bán cho nhà phân phối, có trừ chiết khấu không (`conventions.md` mục 3.2).

## 2. Doanh thu tăng nhưng lợi nhuận đóng góp giảm

1. Tách tăng trưởng theo kênh (bệnh viện, nhà phân phối, chuỗi, nhà thuốc bệnh viện) và tính tỷ lệ chi phí từng kênh (PT 33, hàm `channel_cost`).
2. Phần tăng dồn vào kênh có chiết khấu, phí trưng bày cao → vấn đề cơ cấu kênh, không phải giá bán: PT 33.
3. Cơ cấu kênh giữ, chi phí đội bán hàng tăng nhanh hơn doanh số → PT 32.
4. Biên gộp giảm ở cùng kênh → giá trúng thầu hoặc giá vốn: PT 21, rồi PT 16 nếu nguyên liệu nhập khẩu tăng giá.

## 3. Trúng thầu ít đi hoặc mất nhóm thầu

1. Đối chiếu từng gói mất với lý do: giá, nhóm tiêu chuẩn kỹ thuật, hồ sơ không hợp lệ, số đăng ký hết hạn.
2. Hồ sơ, số đăng ký → PT 10 (lịch gia hạn, doanh thu chịu rủi ro hết hạn).
3. Bị xếp nhóm tiêu chuẩn thấp hơn đối thủ → dây chuyền, chứng nhận: PT 12, PT 31; kiểm tra sản phẩm có trong danh mục thuốc ưu tiên sản xuất trong nước trên dây chuyền đạt tiêu chuẩn châu Âu không (`vietnam-context.md` mục 2.5).
4. Thua vì giá → PT 21; thua vì đông đối thủ → PT 31.

## 4. Thiếu hàng giao thầu, hàng bị trả về cận hạn

1. Tính tỷ lệ giao đủ, đúng hạn theo tuyến và theo sản phẩm (PT 16).
2. Thiếu ở mọi tuyến → nguồn cung: thời gian chờ nguyên liệu nhập khẩu, lô không đạt (PT 12), nhà cung cấp duy nhất (PT 05).
3. Thiếu ở vài tuyến → vận chuyển, kho trung chuyển, chuỗi lạnh (PT 16).
4. Hàng cận hạn trả về cao → dự báo nhu cầu không bám lịch thầu, đẩy hàng vào kênh (PT 33).

## 5. Hồ sơ chậm cấp số hoặc sắp hết hạn

1. Đo thời gian từ **hồ sơ hoàn chỉnh** tới khi cấp, tách phần chậm do bổ sung hồ sơ với phần chậm do thẩm định (PT 10).
2. Tỷ lệ bị yêu cầu bổ sung cao → chất lượng soạn hồ sơ, danh mục kiểm tra (PT 10).
3. Sản phẩm đã được cơ quan quản lý chặt chẽ cấp phép → xem cơ chế tham chiếu, lộ trình nhanh (PT 06).
4. Xếp số đăng ký sắp hết hạn theo doanh thu; đây là chỉ số rủi ro quan trọng hơn số hồ sơ đang chờ.

## 6. Ít sản phẩm mới, danh mục phát triển trễ

1. Tính số sản phẩm kỳ vọng theo giai đoạn và xác suất (PT 01, hàm `expected_launches`).
2. Số dự án đủ nhưng xác suất thấp → tỷ lệ loại bỏ và lý do (PT 05), chất lượng công thức và tương đương sinh học (PT 03, 04).
3. Đủ sản phẩm nhưng dồn vào hoạt chất đông đối thủ → doanh thu kỳ vọng thấp dù số lượng nhiều (PT 01, 31).
4. Danh mục nội bộ mỏng → nhượng quyền, mua quyền (PT 29, 30).

## 7. Sản phẩm chủ lực sắp mất doanh thu

1. Lập lịch hết bảo hộ: ngày muộn nhất giữa hết bằng sáng chế và hết độc quyền dữ liệu (PT 34, 35).
2. Thuốc sinh học → dựng hai kịch bản có và không có thuốc sinh học tương tự (PT 17, hàm `revenue_loss_scenario`).
3. Đo khoảng trống doanh thu cần lấp và đối chiếu với danh mục phát triển (PT 01) và ứng viên nhượng quyền (PT 30).
4. Không suy thời hạn bảo hộ ở Việt Nam từ thời hạn ở Mỹ hay EU.

## 8. Thuốc mới đắt không được bảo hiểm chi trả hoặc chỉ được chi trả có điều kiện

1. Tính ICER và tác động ngân sách (PT 22, 36). Việt Nam chưa công bố ngưỡng chi trả chính thức: ngưỡng so sánh phải ghi là giả định.
2. ICER cao ở toàn bộ người bệnh → xét chọn người bệnh bằng xét nghiệm (PT 07) hoặc đề nghị chi trả cho chỉ định có ICER thấp trước.
3. ICER chấp nhận được nhưng tổng chi lớn → tác động ngân sách là rào cản; chuẩn bị kịch bản số người bệnh và điều kiện thanh toán.

## 9. Lô không đạt, bị thanh tra hoặc thu hồi

1. Xếp sai lệch, lô không đạt theo dây chuyền, nguyên liệu, nhà cung cấp; tách lỗi tại nhà máy với lỗi đầu vào (PT 12).
2. Theo dõi CAPA đóng đúng hạn và tỷ lệ tái diễn; đóng đúng hạn mà lặp lại là CAPA chưa hiệu quả.
3. Kiểm tra khả năng truy xuất từ nguyên liệu tới lô thành phẩm và điểm bán (PT 16).
4. Ước tính doanh thu chịu rủi ro tuân thủ theo cây nhóm B (`groups/B.md`).

## 10. Báo cáo phản ứng có hại tăng hoặc có tín hiệu an toàn

1. Chuẩn hóa theo doanh số hoặc số người bệnh trước khi so sánh; số báo cáo tăng có thể là hệ thống cảnh giác dược hoạt động tốt hơn.
2. Tách theo sản phẩm, nhóm tuổi, thuốc dùng kèm → tương tác thuốc (PT 37).
3. Nhiều báo cáo ở chỉ định chưa được duyệt → rà hoạt động thông tin thuốc (PT 11).
4. Đánh giá mức nghiêm trọng là việc của chuyên gia y khoa; người phân tích tổng hợp và cảnh báo.

## 11. Đội trình dược viên đông mà doanh số không tăng

1. So doanh số mỗi trình dược viên với **tiềm năng địa bàn**, không chỉ so giữa người với người (PT 32).
2. So tỷ trọng lượt tiếp xúc với tỷ trọng doanh số theo nhóm nhân viên y tế (PT 28): nỗ lực dồn vào nơi danh mục do đấu thầu quyết định là lãng phí.
3. Doanh số kênh bệnh viện tách thành phần đến từ thầu đã có và phần mới; chỉ phần mới phản ánh công sức bán hàng.

## 12. Bán ra tại nhà thuốc chậm, tồn trong kênh cao

1. Ghép bán vào nhà phân phối, bán ra tại chuỗi và nhà thuốc, tồn kênh để tính số ngày tồn trong kênh (PT 33).
2. Bán ra đều nhưng bán vào dồn cuối kỳ → đẩy hàng để đạt chỉ tiêu.
3. Người bệnh bỏ điều trị sớm → tuân thủ điều trị, dạng bào chế (PT 18, 23).

## 13. Muốn mở rộng xuất khẩu

1. Lập ma trận mức sẵn sàng theo thị trường và nhóm yêu cầu có bằng chứng (PT 13).
2. Chọn trình tự ra mắt theo thời gian đăng ký, quy mô và rủi ro tham chiếu giá (PT 25, 27).
3. Quy định ở các nước ASEAN chưa có trong bộ tài liệu: tra văn bản gốc, không đoán.

## 14. Có nên ký nhượng quyền hoặc mua quyền một sản phẩm

1. Tính giá trị ròng thỏa thuận và rNPV theo xác suất từng mốc (PT 29, 30; hàm `deal_net_value`, `rnpv`).
2. Đối chiếu với nhóm điều trị trọng tâm (PT 24) và năng lực thương mại hóa; chi phí bán hàng và đăng ký thường quyết định thỏa thuận có lãi.
3. Sản phẩm có chỉ định ưu tiên ở nước ngoài → lợi ích ra thị trường sớm (PT 09).

## 15. Nghi bán vượt giá kê khai hoặc giá trúng thầu

1. Tính biên an toàn giá theo sản phẩm, cùng đơn vị tính và quy cách đóng gói (PT 14, hàm `price_safety_margin`).
2. Biên âm ở nhóm vừa tăng giá theo chi phí nguyên liệu → kê khai lại trước khi điều chỉnh, không chờ bị phát hiện.
3. Đối chiếu từng hóa đơn kênh bệnh viện với giá trúng thầu đang hiệu lực.
