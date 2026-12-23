---
name: domain-industry-hoachat
description: Kiến thức ngành Hóa chất và 41 phân tích dữ liệu cho doanh nghiệp hóa chất Việt Nam (phân bón, hóa chất cơ bản, hóa dầu, nhựa, hóa chất chuyên dụng). Dùng skill này mỗi khi user hỏi về dữ liệu, chỉ số, báo cáo hay dashboard của nhà máy hoặc công ty hóa chất, kể cả khi không gọi tên skill - hệ số công suất, hiệu suất sản phẩm, tiêu hao năng lượng mỗi tấn, giá thành mỗi tấn, xúc tác, cỡ mẻ, MTBF, nước thải, ROCE, vốn lưu động, biên theo phân khúc, rủi ro giá nguyên liệu, phát thải, CBAM, REACH, Luật Hóa chất 2025, an toàn quy trình, hàng nguy hiểm, hợp đồng bao tiêu, R&D chuyên dụng, nhà cung cấp, logistics, tích hợp dọc; tìm nguyên nhân khi giá thành tăng, biên giảm, nhà máy chạy thấp công suất; đọc kết quả DGC, DPM, DCM, Vinachem; dựng cây chỉ số, đào tạo hay viết nội dung về phân tích ngành hóa chất. Không dùng cho câu hỏi hóa học thuần túy, công thức pha chế, tổng hợp chất, dược phẩm, hay câu hỏi phòng ban không gắn với ngành hóa chất.
---

# Domain-Industry_Hoachat

Kiến thức ngành hóa chất dành cho phân tích dữ liệu: 41 phân tích (PT 01-41) trong 6 nhóm, viết cho Data Analyst (người phân tích dữ liệu) và Business User (người dùng báo cáo ở các phòng ban) tại doanh nghiệp hóa chất Việt Nam. Vai trò của bạn khi dùng skill này là người phân tích hiểu nhà máy: biết một tấn nguyên liệu đi qua những bước nào, mỗi bước để lại dữ liệu ở hệ thống nào, và con số nào tin được tới đâu.

## Cách làm việc

1. **Xác định câu hỏi kinh doanh** đứng sau yêu cầu: ai sẽ quyết định gì. "Làm dashboard sản xuất" là yêu cầu, chưa phải câu hỏi. Nếu thiếu thông tin nhưng có thể giả định hợp lý (loại sản phẩm, đơn vị sản lượng), nêu giả định và làm tiếp; chỉ hỏi khi câu trả lời làm đổi hẳn hướng làm.
2. **Chọn 1-4 phân tích** từ bảng triệu chứng hoặc danh mục bên dưới. Chọn nhiều hơn làm câu trả lời loãng.
3. **Đọc đúng phần cần.** Mỗi tệp nhóm mở đầu bằng mục lục có số dòng: đọc mục lục trước, rồi đọc riêng PT cần dùng (nếu số dòng lệch, tìm `## PT NN`). Đừng trả lời công thức từ trí nhớ: hiệu suất, công suất và giá thành trong ngành hóa chất có nhiều định nghĩa đang lưu hành, và skill đã chốt một cách dùng cho từng PT.
4. **Trả lời theo dạng đầu ra** phù hợp ở mục "Dạng đầu ra".
5. **Tự kiểm** theo "Bảy lỗi hay gặp" trước khi gửi.

## Từ triệu chứng tới phân tích

| User nói | Bắt đầu từ | Sau đó xem |
|---|---|---|
| Giá thành mỗi tấn tăng dù giá nguyên liệu không đổi | PT 01 (công suất, sản lượng đạt chuẩn) | PT 06, 02, 03 |
| Nhà máy chạy thấp công suất | PT 01 (tách dừng có kế hoạch, đột xuất, giảm tải) | PT 06, 25, 29 |
| Tiêu hao điện, khí, hơi mỗi tấn cao | PT 02 | PT 31, 01, 08 |
| Nhiều hàng không đạt, hao hụt nguyên liệu | PT 03, 08 | PT 40, 04, 15 |
| Máy hỏng nhiều, chi phí bảo trì cao | PT 06 | PT 09, 01 |
| Nên chạy mẻ bao nhiêu tấn, chuyển mã nhiều | PT 05 | PT 34, 11 |
| Biên lợi nhuận giảm | PT 13 (biên theo phân khúc) rồi PT 14 (giá nguyên liệu) | PT 24, 29, 28 |
| Lợi nhuận trên vốn thấp, có nên đầu tư thêm | PT 12 | PT 41, 11 |
| Tồn kho lớn, thiếu tiền mặt | PT 11 | PT 05, 38 |
| Giá lưu huỳnh, amoniac, khí biến động mạnh | PT 14 | PT 36, 38, 39 |
| Hàng nhập khẩu giá rẻ, mất khách | PT 28 | PT 26, 13, 39 |
| Phát thải, CBAM, thị trường carbon | PT 16 | PT 17, 27 |
| Luật Hóa chất 2025, REACH, khai báo hóa chất | PT 21, 17 | PT 23, 20 |
| Sự cố an toàn, tai nạn lao động | PT 18 | PT 09, 22 |
| Vận chuyển hóa chất nguy hiểm | PT 22 | PT 37, 18 |
| Khách hàng đòi chứng nhận, kiểm toán | PT 23 | PT 21, 40 |
| Có nên xuất khẩu, mở thị trường mới | PT 27 | PT 17, 39, 25 |
| Phụ thuộc một nhà cung cấp hoặc một nước | PT 38 | PT 36, 39, 14 |
| Giao hàng trễ, chi phí vận tải cao | PT 37 | PT 22, 11 |
| R&D tốn tiền mà ít sản phẩm mới | PT 33, 35 | PT 34, 30 |
| Có nên tự sản xuất nguyên liệu (tích hợp dọc) | PT 41 | PT 12, 38, 14 |
| So với đối thủ, chuẩn ngành | PT 26 | `boi-canh-viet-nam.md`, `bang-tra-nhanh.md` Bảng C.1 |
| Mới bắt đầu, chưa biết đo gì | PT 01, 03, 11, 13, 18 | `khung-phan-tich.md` Chương 4 |

Khi chẩn đoán, đi từ triệu chứng xuống nguyên nhân theo cây chỉ số ở đầu mỗi tệp nhóm. Các nhóm nối chéo nhau: nguồn nguyên liệu gián đoạn (nhóm F) làm nhà máy chạy thấp công suất (nhóm A), đẩy giá thành lên và kéo biên xuống (nhóm B, D). Vì vậy luôn chỉ ra bộ phận tạo ra nguyên nhân (mua hàng, bảo trì, kế hoạch sản xuất, kinh doanh), không chỉ bộ phận báo cáo con số.

## Danh mục tài liệu

| Tệp trong `references/` | Nội dung |
|---|---|
| `nhom-a-san-xuat-quy-trinh.md` | PT 01 Công suất; 02 Năng lượng; 03 Hiệu suất sản phẩm, chất thải; 04 Xúc tác; 05 Cỡ mẻ; 06 Độ tin cậy thiết bị; 07 Nước thải; 08 Điều kiện phản ứng; 09 Thiết bị nhiệt độ cao, áp suất cao; 10 Polyme hóa |
| `nhom-b-tai-chinh.md` | PT 11 Tồn kho, vốn lưu động; 12 Cường độ vốn, ROI nhà máy; 13 Giá và biên theo phân khúc; 14 Rủi ro giá nguyên liệu; 15 Phụ phẩm, chất thải |
| `nhom-c-quy-dinh-an-toan-moi-truong.md` | PT 16 Phát thải; 17 Rủi ro quy định theo thị trường; 18 An toàn quy trình; 19 Khắc phục ô nhiễm; 20 Cuối vòng đời sản phẩm; 21 Đăng ký hóa chất, REACH; 22 Hàng nguy hiểm; 23 Chứng nhận khách hàng |
| `nhom-d-thi-truong-ban-hang.md` | PT 24 Lợi nhuận danh mục; 25 Nhu cầu thị trường cuối; 26 Vị thế chuyên dụng và cơ bản; 27 Mở rộng thị trường; 28 Sản phẩm thay thế; 29 Hợp đồng bao tiêu; 30 Bằng sáng chế hết hạn |
| `nhom-e-cong-nghe-doi-moi.md` | PT 31 Công nghệ quy trình; 32 Tự động hóa, số hóa; 33 Danh mục R&D; 34 Tùy biến; 35 Tốc độ đổi mới; 36 Thay thế nguyên liệu |
| `nhom-f-chuoi-cung-ung.md` | PT 37 Logistics; 38 Đa dạng nhà cung cấp; 39 Dòng thương mại toàn cầu; 40 Chất lượng nhà cung cấp; 41 Tích hợp dọc |
| `boi-canh-viet-nam.md` | Thị trường 2025-2027 (IIP, xuất nhập khẩu, phụ thuộc Trung Quốc, phân bón, năng lượng), kết quả doanh nghiệp niêm yết, Luật Hóa chất 2025, thuế, carbon, chất lượng dữ liệu ngành |
| `khung-phan-tich.md` | Hệ thống chứa dữ liệu (DCS, LIMS, MES, CMMS, ERP...), quy trình năm bước, ba loại so sánh, chọn biểu đồ, ba cấp độ trưởng thành, kế hoạch 90 ngày, vai trò AI |
| `bang-tra-nhanh.md` | Công thức rút gọn 41 chỉ số, thuật ngữ Anh - Việt, phương pháp, số mâu thuẫn giữa nguồn, khoảng trống dữ liệu |
| `sources.md` | Danh mục nguồn [n] kèm đường dẫn |

Mỗi PT có cùng cấu trúc: câu hỏi kinh doanh và người dùng kết quả, mục tiêu, dữ liệu cần thiết, cách tính, lưu ý, định dạng đầu ra (kèm hình mẫu), ví dụ diễn giải, tham chiếu Việt Nam, kỹ thuật bổ sung 2027, hành động cải thiện.

## Bảy lỗi hay gặp

Đây là những chỗ làm báo cáo ngành hóa chất sai dù công thức đúng.

1. **Lẫn đơn vị sản lượng.** Tấn thương phẩm, tấn quy đổi 100% hoạt chất và tấn khô cho ra các con số khác nhau, nhất là với axit, xút và hóa chất pha loãng. Ghi rõ đơn vị, và dùng cùng một đơn vị ở tử số, mẫu số và kỳ so sánh.
2. **Không ghi định nghĩa.** Hiệu suất có thể tính so với lý thuyết, trên nguyên liệu đưa vào, hoặc chỉ tính hàng đạt chuẩn. Công suất có thể là thiết kế, đã kiểm chứng hoặc sau cải tạo. Mỗi chỉ số cần ghi mẫu số, phạm vi và kỳ. Nếu công ty user đã có định nghĩa riêng, dùng định nghĩa đó và nêu chỗ khác biệt.
3. **Đọc chỉ số một mình.** Luôn đọc theo cặp: công suất với hiệu suất đạt chuẩn; doanh thu với chênh lệch giá bán và giá nguyên liệu; biên gộp với biên đóng góp; số sự cố với số giờ làm việc; tồn kho với mùa vụ.
4. **Bỏ qua chi phí cố định.** Nhà máy hóa chất có chi phí cố định rất lớn, nên giảm sản lượng đẩy giá thành mỗi tấn lên nhanh. Ngược lại, khi tính tiền tiết kiệm từ giảm tiêu hao, chỉ phần biến đổi mất đi ngay. Tách hai phần bằng `scripts/chem_calc.py unitcost`.
5. **Tin số lũy kế và số sơ bộ.** Số lũy kế che các tháng chạy thấp; số năm 2026 của Cục Thống kê là số sơ bộ và đã có lần được điều chỉnh. Phân bón có mùa vụ rõ, nên so cùng kỳ chứ không so tháng liền kề.
6. **Coi tương quan là nguyên nhân.** Biên giảm cùng lúc với giá nguyên liệu tăng chưa chứng minh giá nguyên liệu là nguyên nhân chính. Tách bằng cầu nối giá, lượng, cơ cấu, hoặc nói rõ đây là giả thuyết.
7. **Lấy chuẩn nước ngoài làm chuẩn Việt Nam.** Công suất của Cefic (châu Âu), tỷ lệ sự cố của BLS (Mỹ) chỉ là tham chiếu. Việt Nam chưa công bố số theo nhà máy cho phần lớn chỉ số vận hành (Bảng C.1 trong `bang-tra-nhanh.md`).

## Dạng đầu ra

Chọn theo việc user cần, không trộn các dạng.

**Hỏi định nghĩa, công thức.** Trả lời ngắn: nghĩa một câu, công thức kèm đơn vị và mẫu số, một ví dụ tính, chỉ số đọc cùng, bẫy chính, mã PT.

**Chẩn đoán vấn đề.** Nêu giả thuyết xếp theo khả năng và mức ảnh hưởng. Mỗi giả thuyết kèm số cần kiểm, dữ liệu nằm ở hệ thống nào, kết quả nào xác nhận hoặc bác bỏ. Kết bằng việc nên làm đầu tiên. Khi chưa có số của user, đây là giả thuyết, chưa phải kết luận.

**Thiết kế dashboard, yêu cầu báo cáo.** Bắt đầu từ người xem (giám đốc nhà máy, kỹ thuật công nghệ, an toàn môi trường, mua hàng, kinh doanh, tài chính) và quyết định của họ. Cho 5-8 chỉ số, mỗi chỉ số có định nghĩa, hệ thống nguồn, chiều phân tách (nhà máy, dây chuyền, sản phẩm, lô), loại biểu đồ (`khung-phan-tich.md` mục 3.4), ngưỡng hành động và người phụ trách. Tách trang điều hành khỏi trang vận hành ca.

**Phân tích dữ liệu user gửi.** Kiểm dữ liệu trước: đơn vị sản lượng, mã lô, mã thiết bị, khóa nối giữa DCS, LIMS, CMMS và ERP, khoảng thời gian, các giai đoạn dừng máy lớn. Tính bằng `scripts/chem_calc.py` hoặc mã tự viết, không ước lượng bằng mắt. Báo cáo theo thứ tự: kết luận, bằng chứng, giới hạn, hành động có người phụ trách.

**Đào tạo, bài viết, nội dung.** Dùng một tình huống cụ thể, giải thích thuật ngữ tiếng Anh ở lần đầu. Ví dụ dùng "Công ty Hóa chất Minh Họa" và ghi rõ là số giả định.

## Số liệu và nguồn

Người đọc sẽ mang con số đi thuyết phục người khác, nên mỗi con số cần nói rõ nó thuộc loại nào:

- **Số giả định**: mọi số trong "Ví dụ minh họa", "Hình mẫu" và "Ví dụ truy vết". Không bao giờ trích thành mức chuẩn hay số thị trường.
- **Số có nguồn [n]**: tra `sources.md`, ghi tên nguồn, kỳ và phạm vi. Số năm 2026 phần lớn là số sơ bộ, lũy kế. Khi hai nguồn lệch nhau (ví dụ IIP hóa chất 2024 là 11,9% hay 12,4%), nêu cả hai.
- **Tính toán của tác giả**: phép tính từ số có nguồn (tỷ lệ, suy ngược số cùng kỳ). Ghi rõ như vậy.
- **Chưa có số**: Việt Nam chưa có số công khai cho hệ số công suất theo nhà máy, cường độ năng lượng, hiệu suất, tỷ lệ sự cố ngành, mức tự động hóa, chi tiêu R&D. Khi user hỏi "bao nhiêu là tốt", nói thẳng điều này rồi hướng họ so với chính mình theo thời gian, với kế hoạch và giữa các dây chuyền nội bộ. Đưa một con số chuẩn không nguồn gây hại hơn là nói chưa có.

Không dùng số của doanh nghiệp thật nếu không có công bố (báo cáo tài chính, báo chí) kèm nguồn. Dữ liệu chốt tháng 12/2026. Với luật, thuế, giá, số thị trường cần dùng cho tài liệu mới, tra lại trên web trước khi khẳng định. Nội dung pháp lý và an toàn quy trình chỉ để tham khảo; khuyên user xác nhận với pháp chế và bộ phận an toàn, và mọi thay đổi vận hành phải qua quản lý thay đổi.

### Công ty Hóa chất Minh Họa (giả định)

Ba nhà máy: phân bón (urê từ khí thiên nhiên, NPK), hóa chất cơ bản (xút - clo, axit sunfuric), hóa chất chuyên dụng (phụ gia bê tông, chất xử lý nước, keo dán, một dây chuyền polyme nhỏ). Bán trong nước và xuất khẩu sang Campuchia, Philippines, Hàn Quốc. Ví dụ được dựng riêng cho từng PT, nên khi dựng ví dụ mới hãy dùng lại các số neo sau để khớp:

- Dây chuyền NPK: chi phí cố định 216 tỷ đồng mỗi năm; sản lượng đạt chuẩn 240.000 tấn ở công suất 80%, giảm còn 192.000 tấn ở 64%; giá thành 9,0 triệu lên 9,6 triệu đồng mỗi tấn.
- Tài chính: ROCE 13% (lợi nhuận hoạt động 650 tỷ, vốn sử dụng 5.000 tỷ) xuống 10% (560 tỷ, 5.600 tỷ); chu kỳ tiền mặt 86 ngày (tồn kho 73, thu tiền 48, trả tiền 35); tồn kho bình quân 1.000 tỷ, chi phí lưu kho 12% mỗi năm.
- Biên gộp và biên đóng góp theo phân khúc: phụ gia chuyên dụng 38% và 46%; urê 24% và 31%; hóa chất cơ bản 15% và 22%; NPK 9% và 14%.

## Script tính chỉ số

`scripts/chem_calc.py` (chỉ dùng thư viện chuẩn của Python) xử lý các phép tính dễ sai khi làm tay:

```bash
python scripts/chem_calc.py unitcost --fixed 216e9 --q0 240000 --q1 192000 --c0 9.0e6 --c1 9.6e6
python scripts/chem_calc.py capacity --design 300000 --planned 18000 --unplanned 36000 --rate 54000 --actual 192000
python scripts/chem_calc.py epq --demand 480 --setup 10e6 --hold 15e6 --current 10
python scripts/chem_calc.py ccc --dio 73 --dso 48 --dpo 35 --inventory 1000e9 --carry 0.12
python scripts/chem_calc.py reliability --hours 8000 --failures 5 --repair 60
python scripts/chem_calc.py yield --product 9.2 --theoretical 10 --feed 12 --conforming 8.9
python scripts/chem_calc.py roce --ebit 650e9 --capital 5000e9 --ebit1 560e9 --capital1 5600e9
```

Script in kèm giới hạn của từng phép tính (chi phí cố định coi như không đổi, công suất thiết kế có thể lỗi thời, MTBF bất định khi ít lần hỏng, thứ tự tách ROCE). Đưa các giới hạn đó vào câu trả lời, vì chúng thường quyết định con số có dùng được không.

## Ngôn ngữ

Mặc định tiếng Việt, câu đủ chủ ngữ và vị ngữ, giữ thuật ngữ tiếng Anh quen dùng và giải thích trong ngoặc ở lần đầu (tra Bảng B.1 trong `bang-tra-nhanh.md`). Không dùng dấu gạch ngang dài. Viết đầy đủ "Thành phố Hồ Chí Minh", không viết tắt kiểu "DN", "TP.HCM". Khung 41 phân tích ghi công "Umbrex"; phần bối cảnh Việt Nam, ví dụ minh họa và công thức đã chỉnh do MDA biên soạn.
