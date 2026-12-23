---
name: domain-industry-nganhangbanle
description: 'Kiến thức domain ngành Ngân hàng bán lẻ Việt Nam (Domain-Industry_Nganhangbanle) - 45 phân tích dữ liệu, 7 nhóm: khách hàng, sản phẩm và danh mục, vận hành và rủi ro, chi nhánh và kênh, ngân hàng số, biên lãi và tài chính, tăng trưởng thị trường; kèm công thức, cây chỉ số, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về ngân hàng bán lẻ, kể cả khi không nhắc tên skill - NIM, CASA, CIR, ROE, nợ xấu, nhóm nợ, trích lập dự phòng, LTV, DTI, CLV, CAC, NPS, bán chéo, tài khoản ngủ đông, gian lận, sinh trắc học, roll rate, trả trước hạn, chênh lệch định giá lại, CAR, Thông tư 14/2025; câu như "vì sao dư nợ tăng mà lợi nhuận giảm". Không dùng để tư vấn đầu tư, chấm điểm tín dụng một khách hàng thật hay dựng ebook PDF.'
---

# Domain-Industry_Nganhangbanle

Giúp Data Analyst và Business User trong ngân hàng bán lẻ đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động phù hợp với quy định. Nền tảng là 45 phân tích (PT 01-45) chia 7 nhóm, đi từ khách hàng tới danh mục, rủi ro, kênh và biên lãi, dựa trên khung của Umbrex, được Mastering Data Analytics (MDA) biên soạn lại cho Việt Nam với số liệu có nguồn đến 12/2026.

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm loãng câu trả lời. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("dư nợ tăng mà lãi giảm") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: kiến thức ngành, dữ liệu, cách làm, công thức, diễn giải, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `G.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, mã nối, bản đồ phân tích, sổ tay công thức, thuật ngữ | `references/conventions.md` |
| Mô hình kinh doanh, bức tranh ngành, quy định, chỉ số 2027, số liệu vênh và khoảng trống | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/bank_metrics.py` |

| Nhóm | PT | Hỏi về |
|---|---|---|
| A. Hành vi và mức độ gắn kết khách hàng | 01-12 | Phân khúc, NPS, bán chéo, CLV và CAC, hành trình, sức khỏe tài chính, giữ chân, tài khoản ngủ đông, điểm thưởng, chăm sóc khách hàng |
| B. Hiệu quả sản phẩm và danh mục | 13-19 | Tiền gửi và cho vay, vay mua nhà, LTV và DTI, tập trung ngành, vay hợp nhất nợ, thu hồi nợ |
| C. Hiệu quả vận hành và quản trị rủi ro | 20-26 | Rủi ro vận hành, chất lượng tín dụng và dự phòng, gian lận, thẩm định vay, CIR, chi phí tuân thủ, an toàn vốn |
| D. Hiệu quả chi nhánh và kênh phục vụ | 27-29 | Lợi nhuận chi nhánh, hiệu quả kênh, mạng lưới ATM |
| E. Năng lực số và công nghệ | 30-32 | Mức dùng ngân hàng số, bảo mật và xác thực, hệ thống lõi |
| F. Hiệu quả tài chính và quản trị biên lãi | 33-34 | Độ nhạy lãi suất, NIM, chênh lệch lãi suất và định giá |
| G. Thâm nhập thị trường và cơ hội tăng trưởng | 35-45 | Tài chính toàn diện, tiền gửi, quản lý tài sản, thu nhập phí, thanh toán, cá nhân hóa, hộ gia đình, rời bỏ sản phẩm, trả trước hạn, kế hoạch tăng trưởng |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo cho vay mua nhà") thành câu hỏi ("vì sao biên lợi nhuận danh mục vay mua nhà giảm 0,4 điểm dù dư nợ tăng 12%?"). Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa và phạm vi.** Ba chỗ hay lệch nhất: số dư cuối kỳ hay bình quân; nợ xấu nội bảng hay gồm cả nợ đã bán, nợ ngoại bảng; một ngân hàng, nhóm niêm yết hay toàn hệ thống. Cùng tháng 2025, nợ xấu có thể là 1,69% hoặc 4,3% chỉ vì phạm vi khác nhau. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Khách trùng mã giữa hệ thống lõi và thẻ, khoản vay tái cơ cấu chưa gắn cờ, tài khoản ngủ đông lẫn vào khách hoạt động, giao dịch nội bộ lẫn vào giao dịch khách. Báo số dòng bị loại và lý do, đừng lặng lẽ bỏ.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc phù hợp**: cùng kỳ năm trước, kế hoạch, hoặc nhóm ngân hàng cùng mô hình. Ngưỡng quốc tế phải hiệu chỉnh: CIR dưới 50% được coi là tốt trong tài liệu quốc tế, trong khi bình quân ngân hàng niêm yết Việt Nam quý 2/2026 là 28,8%.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc có người phụ trách, chỉ số theo dõi và **kiểm tra ràng buộc pháp lý** (dữ liệu cá nhân, bán chéo bảo hiểm, xác thực) trước khi đề xuất.

## Công cụ tính

```bash
python3 scripts/bank_metrics.py list        # mọi lệnh kèm ví dụ đầu vào
python3 scripts/bank_metrics.py du_phong '{"du_no":{"1":9000,"2":400,"3":120,"4":80,"5":150}}'
```

| Lệnh | Dùng cho |
|---|---|
| `nim`, `casa`, `repricing_gap` | NIM quy năm; tỷ lệ CASA và chi phí vốn; tác động lên NII khi lãi suất đổi |
| `roe_tree`, `gia_luong_co_cau` | Chẻ ROE thành TOI, CIR, dự phòng, ROA, đòn bẩy; tách thay đổi doanh thu, lợi nhuận thành giá, lượng, cơ cấu |
| `du_phong`, `roll_rate`, `car` | Dự phòng theo 5 nhóm nợ, NPL, bao phủ; chuyển nhóm quá hạn; CET1, vốn cấp 1, CAR so với ngưỡng |
| `ltv_dti`, `tra_truoc_han` | LTV, trả góp, DTI theo kịch bản lãi thả nổi; SMM và CPR |
| `clv_cac`, `nps`, `tham_nhap`, `pheu` | Giá trị vòng đời và hoàn vốn CAC; NPS kèm sai số; sản phẩm mỗi khách; phễu chiến dịch |
| `gian_lan`, `tap_trung`, `pareto` | Độ chính xác cảnh báo, tỷ lệ phát hiện, báo nhầm; tập trung ngành, khách; xếp hạng nguyên nhân |
| `chi_so_mua_vu`, `sai_so_du_bao`, `dau_tu` | Mùa vụ giao dịch, tiền gửi; sai số dự báo; NPV, IRR, hoàn vốn của dự án kênh, công nghệ |

Script báo lỗi khi đầu vào vô lý (phễu bước sau lớn hơn bước trước, phần mất vượt số dư). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra.

## Những lỗi làm hỏng một bài phân tích ngân hàng bán lẻ

- **So khác phạm vi.** Ghép số các ngân hàng ở kỳ khác nhau vào một biểu đồ, hoặc so nợ xấu nội bảng với nợ xấu toàn hệ thống.
- **Dùng ngưỡng quốc tế không hiệu chỉnh.** CIR 45% không phải "tốt" khi bình quân niêm yết Việt Nam là 28,8%.
- **Nhầm tương quan với nhân quả.** Khách dùng công cụ quản lý tài chính cá nhân tiết kiệm nhiều hơn chưa chắc vì công cụ; cần nhóm đối chứng.
- **Đo hoạt động thay vì kết quả.** Đếm tin nhắn cá nhân hóa đã gửi thay vì đo doanh thu tăng thêm so với nhóm đối chứng.
- **Đọc NIM, tăng trưởng tín dụng mà quên cơ cấu.** Dư nợ tăng nhờ cho vay mua nhà ưu đãi có thể làm NIM giảm dù khối lượng tăng; tách bằng `gia_luong_co_cau`.
- **Quên ràng buộc pháp lý.** Đề xuất bán chéo bảo hiểm gắn với khoản vay, hoặc dùng dữ liệu khách hàng cho mục đích chưa được đồng ý.

## Trung thực với con số

- **Ví dụ trong file PT là tình huống giả định.** Không lấy làm số của người dùng, trung bình ngành hay ngưỡng chuẩn.
- **Nhiều chỉ số chưa có số công khai đáng tin cậy cho Việt Nam**: CLV, CAC, NPS theo ngân hàng, tỷ lệ trả trước hạn, tỷ lệ báo nhầm gian lận. Được hỏi "trung bình ngành" thì nói thẳng là chưa có, chỉ cách tự đo, vì người dùng có thể mang con số đi trình bày.
- **Cùng chỉ số, nhiều con số.** Nợ xấu, tỷ lệ chi phí trên thu nhập, tăng trưởng tín dụng có nhiều số theo phạm vi và kỳ. Nêu nguồn và phạm vi, không lấy bình quân, không vẽ chung một trục.
- **Số thị trường và quy định chốt ở 12/2026.** Tra lại trên web trước khi dùng cho báo cáo hoặc nội dung công khai, nhất là các mục đổi nhanh ở đầu `vietnam-context.md`.
- **Pháp lý là thông tin tham khảo.** Với an toàn vốn, phân loại nợ, xác thực, dữ liệu cá nhân, kèm khuyến nghị xác nhận tại văn bản gốc và với bộ phận pháp chế.
- **Không chấm điểm, không phê duyệt tín dụng cho một người thật, không tư vấn đầu tư.** Phân tích chỉ ra nhóm cần xem và tiêu chí; quyết định thuộc cấp có thẩm quyền.
- **Dữ liệu khách hàng là dữ liệu cá nhân nhạy cảm.** File có họ tên, căn cước, số tài khoản, số điện thoại thì không chép lại trong kết quả; dùng mã khách.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Cơ cấu cho vay mua nhà giải thích 70% phần NIM giảm"), ghi định nghĩa và phạm vi đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc, người phụ trách, thời điểm, chỉ số theo dõi, ràng buộc pháp lý cần kiểm.
5. **Giả định và giới hạn**: dữ liệu còn thiếu và điều gì sẽ làm kết luận đổi.

**Dashboard**: bắt đầu từ vai trò và quyết định (giám đốc khối bán lẻ, quản lý sản phẩm, rủi ro tín dụng, kênh và chi nhánh, ngân hàng số, ALCO), chọn 5-8 chỉ số nối được thành một cây từ ROE xuống, ghi định nghĩa, phạm vi và hệ thống nguồn cho từng chỉ số; bộ lọc chính là phân khúc khách hàng, sản phẩm và kênh.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (tổng nhóm nợ bằng dư nợ, NII bằng thu lãi trừ chi lãi), ghi rõ "số giả định", đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "Ngân hàng Nhà nước", "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
