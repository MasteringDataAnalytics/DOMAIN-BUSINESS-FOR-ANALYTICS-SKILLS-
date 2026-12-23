---
name: domain-industry-saas
description: 'Kiến thức domain ngành phần mềm dịch vụ SaaS Việt Nam (Domain-Industry_SaaS) - 35 phân tích dữ liệu, 4 nhóm: tài chính và doanh thu, bán hàng và marketing, giữ chân và thành công khách hàng, sản phẩm và mức độ sử dụng; kèm công thức, cây chỉ số, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về doanh nghiệp phần mềm thuê bao, kể cả khi không nhắc tên skill - MRR, ARR, cầu MRR, NRR, GRR, churn, LTV, CAC, hoàn vốn CAC, Magic Number, Rule of 40, ACV, ARPA, doanh thu chưa thực hiện, tài khoản 3387, RPO, cohort, freemium, dùng thử, onboarding, kích hoạt, time to value, NPS, customer success; câu như "vì sao khách tăng mà MRR không tăng". Không dùng để định giá cổ phiếu, tư vấn pháp lý chi tiết hay dựng ebook PDF.'
---

# Domain-Industry_SaaS

Giúp Data Analyst và Business User trong doanh nghiệp SaaS (Software as a Service, phần mềm cung cấp dưới dạng dịch vụ thuê bao) đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động cụ thể. Nền tảng là 35 phân tích (PT 01-35) chia 4 nhóm, đi từ doanh thu tới phễu bán hàng, giữ chân và mức sử dụng sản phẩm, dựa trên khung của Umbrex, được Mastering Data Analytics (MDA) biên soạn lại cho Việt Nam với số liệu có nguồn đến 12/2026.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("khách tăng mà MRR không tăng") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: kiến thức ngành, dữ liệu, cách làm, công thức, diễn giải, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `D.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, mã nối, bản đồ phân tích, ba cột mốc, sổ tay công thức, thuật ngữ | `references/conventions.md` |
| Mô hình thuê bao, thị trường, giá, cách thu tiền, pháp lý, chỉ số 2027, số liệu vênh | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/saas_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Tài chính và doanh thu | 01-11 | Biên gộp, tăng trưởng MRR, ACV, ARPA, doanh thu chưa thực hiện, mở rộng, RPO, tập trung doanh thu, dự báo, chiết khấu, doanh thu mỗi nhân viên |
| B. Bán hàng và marketing | 12-19 | Freemium và dùng thử, lead thành khách, CAC, chu kỳ bán, Magic Number, hoàn vốn CAC, kênh đối tác |
| C. Giữ chân và thành công khách hàng | 20-28 | Phân khúc, gia hạn, NRR, rời bỏ, LTV, giải quyết ngay lần đầu, NPS, đội thành công khách hàng và hỗ trợ |
| D. Sản phẩm và mức độ sử dụng | 29-35 | Tích hợp, thời gian tới giá trị, onboarding, sử dụng theo gói, tương tác, độ gắn bó |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo doanh thu") thành câu hỏi ("vì sao MRR quý III chỉ tăng 2% dù khách mới tăng 30%?"). Đủ dữ kiện thì làm luôn và nêu giả định.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md`. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa.** Ba chỗ hay lệch nhất: MRR theo kỳ dịch vụ hay theo tiền thu; mẫu số của churn và NRR có lẫn khách mới không; churn theo khách hay theo doanh thu, theo tháng hay theo năm. Ở Việt Nam khách thường trả trước cả năm, nên lấy tiền thu làm MRR sẽ tạo đỉnh giả vào tháng gia hạn. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Gói miễn phí, tài khoản dùng thử, tài khoản nội bộ lẫn vào khách trả phí; một khách nhiều tài khoản; hợp đồng gia hạn ghi thành khách mới. Báo số dòng bị loại và lý do.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với mốc đúng nhóm.** NRR, churn, hoàn vốn CAC thay đổi mạnh theo quy mô hợp đồng: NRR khoảng 106% ở nhóm hợp đồng trên 250.000 USD nhưng 98% ở nhóm dưới 12.000 USD. Phần mềm cho doanh nghiệp vừa và nhỏ Việt Nam giá thấp nên đặt cạnh nhóm tương ứng, không cạnh trung vị chung.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc có người phụ trách (sản phẩm, bán hàng, thành công khách hàng, tài chính) và chỉ số theo dõi.

## Công cụ tính

```bash
python3 scripts/saas_metrics.py list       # mọi lệnh kèm ví dụ đầu vào
python3 scripts/saas_metrics.py mrr_bridge '{"mrr_dau_ky":1000,"moi":80,"mo_rong":40,"thu_hep":15,"roi_bo":35}'
```

| Lệnh | Dùng cho |
|---|---|
| `mrr_bridge`, `nrr_grr`, `churn`, `cohort` | Cầu MRR và Quick Ratio; NRR, GRR của nhóm đầu kỳ; churn theo khách và doanh thu, đổi tháng sang năm; bảng giữ chân theo nhóm |
| `ltv`, `cac_payback`, `magic_number`, `rule_of_40` | LTV có giới hạn 5 năm; hoàn vốn CAC trên lợi nhuận gộp; hiệu quả chi bán hàng, marketing; tăng trưởng cộng biên |
| `doanh_thu_chua_thuc_hien`, `chiet_khau`, `doanh_thu_moi_nhan_vien` | Ghi nhận doanh thu từ tiền thu trước, số dư 3387; chiết khấu thực tế và tác động kỳ gia hạn; năng suất |
| `pheu`, `sai_so_du_bao`, `tap_trung`, `gia_luong_co_cau` | Phễu dùng thử, lead; sai số dự báo doanh thu; tập trung doanh thu; tách giá, số khách, cơ cấu gói |
| `pareto`, `chi_so_mua_vu`, `dau_tu` | Lý do rời bỏ, ticket hỗ trợ; mùa vụ gia hạn; NPV, IRR của khoản đầu tư |

Script báo lỗi khi đầu vào vô lý (phần mất vượt MRR đầu kỳ, phễu bước sau lớn hơn bước trước). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được.

## Những lỗi làm hỏng một bài phân tích SaaS

- **Lấy tiền thu làm MRR.** Gói trả trước theo năm làm MRR nhảy vọt vào tháng gia hạn rồi tụt xuống (PT 02, 05).
- **Đưa khách mới vào mẫu số của churn hoặc giữ chân.** Tỷ lệ bị làm đẹp khi tăng trưởng nhanh (PT 23, 34).
- **Nhân churn tháng với 12.** 3% mỗi tháng là khoảng 31% mỗi năm theo lãi kép, không phải 36%.
- **So NRR với một con số trung bình chung.** Hợp đồng nhỏ có NRR thấp hơn tự nhiên (PT 22).
- **Tính hoàn vốn CAC trên doanh thu.** Phần giá vốn không dùng để hoàn vốn được; dùng lợi nhuận gộp (PT 17).
- **LTV vô hạn khi churn rất thấp.** Đặt giới hạn thời gian (`ltv` trả cả LTV 5 năm).
- **Gửi dữ liệu hành vi người dùng ra nước ngoài nguyên trạng.** Từ 1/1/2026 đây là rủi ro pháp lý gắn với doanh thu; ẩn danh hóa và chỉ gửi trường cần thiết (PT 33).

## Trung thực với con số

- **Ví dụ trong file PT là tình huống giả định.** Không lấy làm số của người dùng, trung bình ngành hay ngưỡng chuẩn.
- **Mốc tham chiếu chủ yếu là khảo sát quốc tế.** Chưa có khảo sát công khai về NRR, churn, CAC của SaaS Việt Nam; số khách hàng do nhà cung cấp tự công bố có thể đếm tài khoản đăng ký. Được hỏi "trung bình ngành Việt Nam" thì nói thẳng là chưa có, đưa mốc quốc tế kèm tên khảo sát và chỉ cách tự đo.
- **Cùng chỉ số, nhiều con số.** Quy mô thị trường SaaS Việt Nam có nhiều ước tính; NRR trung vị khác nhau giữa SaaS Capital và ChartMogul. Nêu nguồn và phạm vi, không lấy bình quân.
- **Số thị trường, giá niêm yết và quy định chốt ở 12/2026.** Tra lại trước khi dùng cho báo cáo hoặc nội dung công khai.
- **Pháp lý và kế toán là thông tin tham khảo.** Với dữ liệu cá nhân, hóa đơn điện tử, ghi nhận doanh thu, khuyến nghị xác nhận tại văn bản gốc và với kế toán, pháp chế.
- **Dữ liệu người dùng là dữ liệu cá nhân.** Không chép email, số điện thoại, tên người dùng vào kết quả; dùng mã tài khoản.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Thu hẹp gói ở nhóm doanh nghiệp nhỏ giải thích 60% phần NRR giảm"), ghi định nghĩa đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, thời điểm, chỉ số theo dõi.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (CEO, tài chính, trưởng bán hàng, marketing, thành công khách hàng, sản phẩm), chọn 5-8 chỉ số nối được thành một cây từ ARR xuống, ghi định nghĩa và hệ thống nguồn; bộ lọc chính là phân khúc giá trị hợp đồng, gói và nhóm khách theo tháng bắt đầu.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (cầu MRR cộng đúng, doanh thu ghi nhận cộng số dư chưa thực hiện bằng tiền đã thu), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
