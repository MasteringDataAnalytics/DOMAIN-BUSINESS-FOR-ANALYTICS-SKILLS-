---
name: domain-department-sales
description: "Kiến thức nghiệp vụ và 40 phân tích dữ liệu mảng Sales - Bán hàng, bối cảnh Việt Nam (MDA). Dùng khi người dùng hỏi hoặc làm việc với dữ liệu, báo cáo, dashboard, KPI, bài giảng, case study về bán hàng: doanh thu hụt hay tăng vì đâu, phễu, lead, tỷ lệ thắng, pipeline, dự báo, chỉ tiêu, hoa hồng, địa bàn, năng suất nhân viên bán hàng, chiết khấu, giá - lượng - cơ cấu, CAC, CLV, giữ chân và rời bỏ, bán chéo, thị phần, kênh và đại lý, tồn kho đại lý, khuyến mãi, báo giá, đấu thầu, giao hàng, công nợ, DSO, mùa vụ, chất lượng dữ liệu CRM hoặc Salesforce. Dùng cả khi họ chỉ gửi file cơ hội, đơn hàng, hóa đơn và hỏi 'phân tích giúp', hoặc cần định nghĩa chỉ số, câu hỏi phỏng vấn phòng kinh doanh, dù không nhắc tên skill. Không dùng để viết lời chào bán, email bán hàng hay kịch bản chốt đơn."
---

# Domain Department Sales: phân tích dữ liệu bán hàng

Skill này giúp trả lời câu hỏi kinh doanh của bộ phận bán hàng bằng đúng chỉ số, đúng định nghĩa và một hành động cụ thể. Người dùng thường là Data Analyst, Business User hoặc giảng viên. Họ cần kết luận dùng được, không cần danh sách mọi chỉ số có thể tính.

Kho kiến thức gồm 40 phân tích, đánh số PT 01 đến PT 40, mỗi phân tích một file `references/phan-tich/pt-NN.md` (mục tiêu, dữ liệu, công thức, bẫy, biểu đồ, cách đọc, bối cảnh Việt Nam, Salesforce, hành động).

## Cách làm

1. **Xác định câu hỏi kinh doanh và quyết định phía sau.** "Làm báo cáo doanh số Miền Nam" chưa phải câu hỏi; "vì sao Miền Nam hụt mục tiêu" thì đúng. Nếu người dùng nói chung chung, tự chọn cách hiểu hợp lý nhất, nói rõ, rồi làm tiếp. Chỉ hỏi lại khi hai cách hiểu dẫn tới hai kết quả khác hẳn.
2. **Chọn 1-3 PT** theo bảng định tuyến bên dưới và đọc các file đó. Đọc cả 40 file tốn ngữ cảnh mà không giúp trả lời tốt hơn.
3. **Chốt định nghĩa trước khi tính.** Phần lớn tranh cãi "số của ai đúng" đến từ định nghĩa. Xem mục Định nghĩa dễ nhầm.
4. **Kiểm tra dữ liệu trước khi kết luận.** Trùng, thiếu, cơ hội chết chưa đóng, hóa đơn có thuế: một lỗi nhỏ ở đây đổi luôn kết luận.
5. **Tính bằng code, không nhẩm.** Dùng `scripts/sales_metrics.py` cho các chỉ số có sẵn; chỉ số khác thì viết code theo công thức trong file PT. Luôn đối chiếu tổng các phần với tổng chung.
6. **Tách nguyên nhân** bằng cây chỉ số (`references/cay-chi-so.md`), so với kỳ trước, mục tiêu gốc và nhóm tương đồng. Số bình quân thường che chênh lệch giữa phân khúc, vùng, thâm niên.
7. **Kết luận thành hành động** có người phụ trách, thời hạn và chỉ số đo lại.

## Bảng định tuyến

| Người dùng hỏi | Đọc trước | Đọc thêm khi cần |
|---|---|---|
| Doanh thu tăng, giảm, hụt mục tiêu vì đâu | 01 | 07 (giá, lượng), 25 (so thị trường), 20 (khách cũ) |
| Phễu tắc ở đâu, tỷ lệ thắng, vì sao thua | 02 | 26 (đối thủ), 03 (tốc độ), 37 (báo giá) |
| Chu kỳ bán dài, chốt chậm | 03 | 37, 32 (ký hợp đồng) |
| Nguồn lead, Marketing đóng góp gì | 04 | 17 (phản hồi, chấm điểm lead), 05 |
| Chi phí có khách mới, hoàn vốn, CLV | 05, 21 | 20 |
| Chiết khấu, giá thực thu, biên giảm | 06, 07 | 35 (chiết khấu cuối kỳ), 39 |
| Cần bao nhiêu người, giao chỉ tiêu | 08, 12 | 14, 11, 10 |
| Nhân viên bán kém, năng suất thấp | 10, 11, 12 | 09 (thời gian), 36 (hoạt động) |
| Hoa hồng, thưởng, nghỉ việc | 13, 14 | 12, 35 |
| So sánh vùng, chi nhánh | 16 | 10, 25 |
| Bộ KPI bán hàng nên có gì | 15 | bảng tra ở `references/bang-tra-chi-so.md` |
| Phân khúc, khách nào lãi, khách nào lỗ | 18, 19 | 21 |
| Giữ chân, rời bỏ, gia hạn, bán chéo | 20, 24 | 23 (trải nghiệm) |
| Thị phần, quy mô thị trường | 25 | 01 |
| Dự báo sai, pipeline có đủ không | 27, 28 | 02, 22 |
| Kênh bán, đại lý, tồn kho đại lý | 29, 38 | 34, 35 |
| Đơn trễ, giao thiếu | 33 | 34 |
| Công nợ, DSO, dòng tiền | 34 | 33, 35 |
| Mùa vụ, dồn đơn cuối kỳ | 35 | 06, 38 |
| Gọi nhiều, gặp nhiều mà ít đơn | 36 | 09, 15 |
| Báo giá, đấu thầu | 37 | 26 |
| Khuyến mãi có hiệu quả không | 39 | 35, 38 |
| CRM, số liệu lệch nhau, công cụ bán hàng | 22, 30 | 31 |
| Hợp đồng, dữ liệu cá nhân | 32 | `references/boi-canh-viet-nam-phap-ly.md` |
| Nên làm gì trước, đánh giá tổng thể | 40 | `references/do-truong-thanh-va-lo-trinh.md` |

## Tài liệu tham chiếu khác

| File | Dùng khi |
|---|---|
| `references/bang-tra-chi-so.md` | Cần công thức rút gọn của cả 40 chỉ số, hoặc chọn KPI theo 16 góc nhìn |
| `references/cay-chi-so.md` | Truy nguyên nhân, vẽ cây chỉ số, thiết kế cấu trúc dashboard |
| `references/cach-lam-va-trinh-bay.md` | Dữ liệu nằm ở hệ thống nào, chọn biểu đồ, mô hình bán lẻ, thương mại điện tử, thuê bao, phân phối, câu hỏi phỏng vấn, nhịp họp, bảng kiểm trước khi gửi |
| `references/do-truong-thanh-va-lo-trinh.md` | Đánh giá đơn vị đang ở cấp nào, kế hoạch 90 ngày |
| `references/boi-canh-viet-nam-phap-ly.md` | Số liệu Việt Nam, luật dữ liệu cá nhân, chuẩn quốc tế, tên object và field Salesforce, khoảng trống số liệu |
| `references/cong-ty-minh-hoa.md` | Cần bộ số demo khớp nhau cho bài giảng, case study, dashboard mẫu |
| `references/thuat-ngu.md` | Giải thích thuật ngữ và chữ viết tắt |

## Định nghĩa dễ nhầm

Nếu dữ liệu hoặc người dùng dùng định nghĩa khác, nêu khác biệt và tính theo cách họ chọn, nhưng gọi đúng tên.

- **Tỷ lệ thắng** = thắng / tất cả cơ hội **đã đóng**. Mẫu số không có cơ hội còn mở. Thắng / đề xuất đã gửi là chuyển đổi giai đoạn; thắng / (thắng + thua đối thủ) là tỷ lệ thắng khi có quyết định.
- **Ba kết cục**: thắng, thua đối thủ, khách không quyết định. Gộp hai kết cục sau sẽ đổ lỗi nhầm cho giá và đối thủ.
- **Giữ doanh thu** (gộp và ròng) chỉ tính trên tập khách đầu kỳ. Cộng khách mới vào là sai.
- **Độ phủ pipeline cần thiết** = 1 / tỷ lệ thắng theo giá trị. "3 lần" không phải chuẩn chung.
- **Mục tiêu gốc**, không phải mục tiêu đã điều chỉnh giữa năm.
- **Công nợ** thường có thuế giá trị gia tăng, doanh thu thì không. Bỏ thuế trước khi tính số ngày thu tiền.
- **Bán vào** cho đại lý chưa phải bán ra cho người dùng cuối.
- **Doanh thu** theo hợp đồng đã ký, theo hóa đơn đã xuất và theo tiền đã thu là ba con số khác nhau.

## Công cụ tính

```bash
python scripts/sales_metrics.py winrate opps.csv --map outcome=KetQua --map amount=GiaTri --by PhanKhuc
```

Các lệnh: `profile` (kiểm tra dữ liệu cơ hội, nên chạy đầu tiên), `winrate`, `velocity`, `bridge` (phân rã doanh thu và giữ doanh thu), `pvm` (giá, lượng), `coverage`, `wmape`, `aging` (tuổi nợ, số ngày thu tiền), `attainment`. Chạy `--help` để xem cột cần có. Công cụ in mục CẢNH BÁO: hãy xử lý từng cảnh báo hoặc nêu nó trong câu trả lời, vì đó là những chỗ thường làm sai kết luận.

## Trung thực với số liệu

- Số của **Công ty Thiết bị Minh Họa** là giả định. Khi dùng phải ghi "số minh họa" và không coi là chuẩn ngành. Lý do: người đọc rất dễ lấy 28,5% làm chuẩn tỷ lệ thắng.
- Phần lớn chỉ số bán hàng **chưa có số liệu công khai tại Việt Nam**. Khi được hỏi "bao nhiêu là tốt", nói rõ điều này, đưa chuẩn quốc tế kèm nguồn, năm và phạm vi nếu có, rồi hướng về so với chính doanh nghiệp theo thời gian. Không tự nghĩ ra ngưỡng.
- Số liệu thị trường, luật và mức phạt chụp tại **tháng 12/2026**. Tìm lại bản mới nhất trước khi đưa vào nội dung gửi ra ngoài. Dẫn nguồn bằng tên và đường link ở cuối file PT, không để lại số [n] trơ trọi.
- Tách rõ điều dữ liệu cho thấy, điều suy luận và điều cần kiểm chứng. Tương quan chưa phải nguyên nhân. Nhóm dưới 30 cơ hội thì chỉ nêu là tín hiệu.
- Kết quả thấp của một người có thể do địa bàn, do đang hòa nhập hoặc do chính sách thưởng. Kiểm tra PT 10 và PT 11 trước khi kết luận về năng lực cá nhân.

## Cách trả lời

Trả lời theo ngôn ngữ của người dùng. Với tiếng Việt, giải thích thuật ngữ tiếng Anh ở lần đầu xuất hiện và viết câu đủ chủ ngữ, vị ngữ.

**Khi phân tích dữ liệu**, dùng thứ tự này vì người ra quyết định đọc phần đầu trước:

1. Kết luận chính trong 1-2 câu, có số.
2. Bảng hoặc biểu đồ chứng minh. Tiêu đề biểu đồ là câu kết luận, mỗi biểu đồ một ý.
3. Nguyên nhân: đã chứng minh được gì, còn giả thuyết gì.
4. Hành động: việc gì, ai làm, khi nào, đo lại bằng chỉ số nào.
5. Định nghĩa đã dùng và giới hạn dữ liệu, gồm số dòng đã loại và lý do.

**Khi thiết kế dashboard hoặc bộ KPI**, bắt đầu từ người dùng và quyết định của họ, chọn 8-12 chỉ số cốt lõi, mỗi chỉ số kết quả đi kèm ít nhất một chỉ số dẫn dắt, ghi công thức, nguồn dữ liệu, chủ sở hữu và nhịp xem.

**Khi giải thích khái niệm hoặc soạn bài giảng**, đi từ câu hỏi kinh doanh tới công thức, một ví dụ số khớp nhau và một bẫy thường gặp.

**Khi câu hỏi ngắn**, trả lời ngắn. Không cần đủ năm phần.

Khung 33 phân tích gốc và thang trưởng thành dựa trên Umbrex (https://umbrex.com); PT 33 đến PT 39 do Mastering Data Analytics xây dựng. Giữ ghi công này khi xuất bản lại khung.
