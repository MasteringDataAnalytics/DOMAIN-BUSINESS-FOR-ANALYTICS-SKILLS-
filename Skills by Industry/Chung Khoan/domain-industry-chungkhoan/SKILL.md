---
name: domain-industry-chungkhoan
description: 'Kiến thức domain ngành Chứng khoán và Quản lý quỹ Việt Nam (Domain-Industry_Chungkhoan) - 30 phân tích dữ liệu, 7 nhóm: khách hàng, môi giới, margin và an toàn vốn, tài sản quản lý và dòng tiền quỹ, hiệu suất đầu tư, doanh thu và chi phí, rủi ro và vận hành; kèm công thức, cây chỉ số, bối cảnh 2025-2027, công cụ tính. Dùng khi phân tích, giải thích, thiết kế báo cáo, dashboard, bài giảng về hoạt động công ty chứng khoán, công ty quản lý quỹ, kể cả khi không nhắc tên skill - thị phần môi giới, tài khoản ngủ, eKYC, CAC, phí giao dịch, dư nợ margin, call margin, giải chấp, vốn khả dụng, AUM, NAV, dòng tiền quỹ, SIP, TWR, Sharpe, tracking error ETF, TER, CIR, ROE, VaR; câu như "vì sao tài khoản tăng mà doanh thu môi giới giảm". Không đưa khuyến nghị đầu tư, không chọn mã hay quỹ để mua bán, không dự báo giá; không dùng để dựng ebook PDF.'
---

# Domain-Industry_Chungkhoan

Giúp Data Analyst và Business User trong công ty chứng khoán, công ty quản lý quỹ đi từ một câu hỏi kinh doanh tới con số đúng định nghĩa, cách đọc đúng và hành động phù hợp với quy định. Nền tảng là 30 phân tích (PT 01-30) chia 7 nhóm, đi từ khách hàng, giao dịch, cho vay tới quỹ, lợi nhuận và rủi ro, do Mastering Data Analytics (MDA) biên soạn cho Việt Nam với số liệu có nguồn đến 12/2026.

## Ranh giới: phân tích doanh nghiệp, không khuyến nghị đầu tư

Skill này phân tích **hoạt động của công ty chứng khoán và công ty quản lý quỹ**. Tư vấn đầu tư chứng khoán là hoạt động phải có giấy phép, và một câu trả lời trông như khuyến nghị có thể khiến người đọc mất tiền thật. Vì vậy:

- Không nói nên mua, bán, nắm giữ, cơ cấu mã cổ phiếu, chứng chỉ quỹ, ETF, trái phiếu hay phái sinh nào; không nói nên mở tài khoản, vay margin ở công ty nào; không đưa giá mục tiêu, điểm vào ra, dự báo VN-Index hay lợi nhuận quỹ.
- Không biến kết quả phân tích thành lời gợi ý ngầm. Bảng so sánh quỹ hay công ty chứng khoán phải nêu định nghĩa, kỳ và giới hạn, không xếp hạng "đáng mua", không chấm sao. Thị phần, lợi nhuận, ROE cao của một công ty không phải lý do mua cổ phiếu công ty đó.
- Được hỏi kiểu "quỹ nào tốt để mua", "có nên bán lúc này", "margin bao nhiêu thì an toàn cho tôi": nói rõ trong một câu là skill không khuyến nghị đầu tư, rồi giúp phần làm được, như giải thích chỉ số, cách tự tính, câu cần hỏi, và chỉ tới người hành nghề có chứng chỉ hoặc bản cáo bạch, tài liệu công bố của quỹ.
- Hành động đề xuất luôn dành cho **doanh nghiệp** (quy trình, sản phẩm, hạn mức, dữ liệu), không dành cho danh mục của một nhà đầu tư. Với PT 19-22, đề xuất dừng ở cách đo, cách trình bày và câu hỏi cho ủy ban đầu tư.
- Báo cáo, dashboard, bài giảng dựng từ skill này nên có dòng: "Phục vụ phân tích dữ liệu doanh nghiệp, không phải khuyến nghị đầu tư."

## Tài liệu và khi nào mở

Mỗi phân tích một file để chỉ đọc đúng phần cần. Thường 1-3 file PT là đủ; đọc cả nhóm làm loãng câu trả lời. Đường dẫn tính từ thư mục chứa file này.

| Cần gì | Mở |
|---|---|
| Hiện tượng cần tìm nguyên nhân ("dư nợ margin tăng mà lãi giảm") | `references/diagnosis.md` |
| Đã biết chủ đề, tìm đúng phân tích | `references/index.md` |
| Chi tiết một phân tích: dữ liệu, công thức, lưu ý, ví dụ, tham chiếu Việt Nam, hành động, nguồn | `references/pt/PTnn.md` |
| Cây chỉ số của một nhóm và ví dụ truy vết | `references/groups/A.md` đến `G.md` |
| Định nghĩa phải chốt, kiểm tra dữ liệu, hệ thống, so sánh, chọn biểu đồ, lộ trình, thuật ngữ | `references/conventions.md` |
| Thị trường, doanh nghiệp tiêu biểu, quy định, số liệu vênh, khoảng trống dữ liệu | `references/vietnam-context.md` |
| Tra toàn bộ mã nguồn `[n]` | `references/sources.md` |
| Tính toán | `scripts/securities_metrics.py` |

| Nhóm | PT | Hỏi về | Dùng chính ở |
|---|---|---|---|
| A. Khách hàng và tài khoản | 01-05 | Kích hoạt, tài khoản ngủ, CAC và CLV, giữ chân, phân khúc và năng suất môi giới | Công ty chứng khoán |
| B. Môi giới và giao dịch | 06-09 | Thị phần, phí thực thu, vòng quay tài sản, phái sinh | Công ty chứng khoán |
| C. Cho vay ký quỹ và an toàn vốn | 10-14 | Dư nợ và dư địa, biên lãi, tập trung, gọi ký quỹ và giải chấp, vốn khả dụng | Công ty chứng khoán |
| D. Tài sản quản lý và dòng tiền quỹ | 15-18 | Phân rã AUM, dòng tiền ròng, mua lại và thanh khoản, đầu tư định kỳ | Công ty quản lý quỹ |
| E. Hiệu suất đầu tư | 19-22 | So với chỉ số, phân rã nguồn lợi nhuận, điều chỉnh rủi ro, ETF bám chỉ số | Công ty quản lý quỹ |
| F. Doanh thu, chi phí và lợi nhuận | 23-26 | Cơ cấu doanh thu, phí và TER, CIR, ROE | Cả hai |
| G. Rủi ro, tuân thủ và vận hành | 27-30 | VaR tự doanh, giám sát giao dịch, hệ thống giao dịch, tính NAV | Cả hai |

## Cách làm

1. **Chốt câu hỏi quyết định.** Đổi yêu cầu dạng báo cáo ("làm báo cáo môi giới") thành câu hỏi ("vì sao doanh thu môi giới giảm 46% trong khi thị trường chỉ giảm 29%?"). Đủ dữ kiện thì làm luôn và nêu giả định; chỉ hỏi lại khi câu trả lời làm đổi hẳn hướng đi. Câu hỏi về danh mục cá nhân thì áp dụng phần Ranh giới ở trên.
2. **Chọn phân tích.** Hiện tượng thì vào `diagnosis.md` và làm phép thử tách nguyên nhân trước. Chủ đề thì vào `index.md`.
3. **Khóa định nghĩa.** Ba chỗ hay lệch nhất: khách hoạt động tính 30 hay 90 ngày; giá trị giao dịch một chiều hay hai chiều (lệch đúng gấp đôi); dư nợ margin có gồm ứng trước tiền bán hay không. Với quỹ, thêm hai chỗ: AUM gồm vốn ủy thác hay chỉ NAV quỹ, lợi nhuận trước hay sau phí. Kiểm tra kể cả khi người dùng không hỏi. Mặc định nằm ở `conventions.md` mục 1.
4. **Kiểm tra dữ liệu.** Một người nhiều tài khoản, tự doanh lẫn vào giao dịch khách, chuyển đổi giữa các quỹ bị đếm thành dòng tiền mới, giá chưa điều chỉnh chia tách và cổ tức, dư nợ được thu xếp giảm vào ngày chốt sổ. Báo số dòng bị loại và lý do, đừng lặng lẽ bỏ.
5. **Tính bằng script, không nhẩm.** Chỉ số không có lệnh thì viết mã theo công thức trong file PT và kiểm lại bằng một phép tính độc lập.
6. **So với một mốc**: thị trường cùng kỳ và cùng phạm vi sàn, hạn mức nội bộ (không chỉ trần pháp lý), hoặc chỉ số tham chiếu có tính cổ tức, và nói rõ đang dùng mốc nào. Ngành này lên xuống theo thị trường, nên tách phần do thị trường trước khi khen hay chê một đội.
7. **Diễn giải thành nguyên nhân rồi hành động**, chọn 2-4 việc, có người phụ trách (môi giới, nguồn vốn, quản trị rủi ro, phân phối quỹ, vận hành) và thời điểm, kèm chỉ số theo dõi.

## Công cụ tính

```bash
python3 scripts/securities_metrics.py list        # mọi lệnh kèm ví dụ đầu vào
python3 scripts/securities_metrics.py doanh_thu_moi_gioi '{"truoc":{"thi_truong_hai_chieu":14000000,"khach_hai_chieu":448000,"doanh_thu_phi":700},"nay":{"thi_truong_hai_chieu":10000000,"khach_hai_chieu":270000,"doanh_thu_phi":380}}'
```

| Lệnh | Dùng cho |
|---|---|
| `pheu`, `trang_thai_tai_khoan`, `clv_cac`, `duy_tri` | Phễu kích hoạt hoặc cảnh báo; hoạt động, giữ tài sản, ngủ; CLV/CAC; giữ chân khách và nhà đầu tư định kỳ |
| `thi_phan`, `doanh_thu_moi_gioi`, `vong_quay` | Thị phần đúng mẫu số; tách doanh thu phí thành thị trường, thị phần, mức phí; vòng quay tài sản |
| `du_dia_margin`, `margin_tren_thanh_khoan`, `bien_lai_margin` | Dư địa theo trần và hạn mức nội bộ; số phiên tương đương; biên lãi và độ nhạy lãi vay |
| `goi_ky_quy`, `so_phien_ban`, `tap_trung`, `an_toan_von` | Kịch bản gọi ký quỹ, lượng cần bán; số phiên bán hết; tập trung theo mã; vốn khả dụng |
| `phan_ra_aum`, `thanh_khoan_quy` | Dòng tiền ròng và biến động thị trường; khả năng đáp ứng khi rút hàng loạt |
| `twr`, `phan_ra_hieu_suat`, `rui_ro_quy`, `bam_chi_so` | Lợi nhuận theo thời gian; phân bổ, chọn cổ phiếu, tiền mặt, phí; Sharpe, sụt giảm, beta; sai số bám chỉ số |
| `phi_quy`, `cir`, `roe_dupont` | TER và phần phí lấy đi; CIR, đòn bẩy hoạt động; ba thành phần ROE và đóng góp |
| `var_lich_su`, `do_san_sang` | VaR và số lần vượt; độ sẵn sàng theo phút trong phiên |
| `pareto`, `doi_chung` | Xếp hạng nguyên nhân; hiệu quả so với nhóm đối chứng |

Script báo lỗi khi đầu vào vô lý (khách giao dịch nhiều hơn cả thị trường, tổng tỷ trọng khác 100%). Đó là tín hiệu về dữ liệu, hãy tìm nguyên nhân thay vì sửa số cho chạy được. Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra.

## Những lỗi làm hỏng một bài phân tích chứng khoán và quỹ

- **Gọi số tài khoản là số khách hàng.** Cuối tháng 11/2026 có 14,67 triệu tài khoản,[1] nhưng một người mở được nhiều tài khoản và không ai công bố bao nhiêu tài khoản đang giao dịch.
- **Quên nhân đôi mẫu số khi tính thị phần.** Giao dịch của khách là hai chiều, giá trị khớp của thị trường là một chiều; sai chỗ này thị phần gấp đôi thực tế.
- **Đổ hết phần giảm doanh thu cho thị trường.** Tách thị trường, thị phần, mức phí trước; phần thị phần và mức phí mới là việc của công ty.
- **Đọc dư nợ margin kỷ lục như tin tốt hoặc tin xấu.** Cần ba thước đo cùng lúc: so với vốn chủ, so với thanh khoản, so theo từng mã.
- **Đọc AUM tăng như thành công bán hàng.** AUM có thể tăng khi khách đang rút tiền; tăng trưởng hữu cơ mới cho biết điều đó.
- **So lợi nhuận quỹ sau phí với chỉ số giá chưa tính cổ tức**, hoặc chọn khoảng thời gian có lợi. Trình bày một, ba, năm năm cùng lúc.
- **Xếp hạng quỹ khác loại trên một bảng**, hoặc so Sharpe khi Sharpe âm.
- **Tính độ sẵn sàng hệ thống theo 24 giờ.** Mười phút đầu phiên quan trọng hơn cả đêm; dùng 255 phút khớp lệnh mỗi phiên trên HOSE.
- **Khen CIR, ROE đẹp trong năm thị trường tốt.** Tính thêm bản loại lãi tự doanh và bản giữ nguyên đòn bẩy.
- **So tỷ lệ vốn khả dụng trước và sau 15/12/2025.** Hệ số rủi ro đã đổi theo Thông tư 102/2025/TT-BTC.[38]

## Trung thực với con số

- **"Chứng khoán Minh Họa", "Quản lý quỹ Minh Họa", "Quỹ Tăng trưởng", "Quỹ Cổ tức" là giả định.** Không lấy số ví dụ làm số của người dùng, làm trung bình ngành hay làm ngưỡng chuẩn.
- **Nhiều chỉ số chưa ai công bố cho Việt Nam**: tài khoản hoạt động, CAC, tỷ lệ rời bỏ, tỷ lệ khách phái sinh lỗ, giá trị giải chấp, dư nợ theo mã, TER bình quân, độ sẵn sàng hệ thống, lỗi NAV. Được hỏi "trung bình ngành" thì nói thẳng là chưa có, chỉ cách tự đo và chỉ số thay thế ở cuối `vietnam-context.md`.
- **Cùng chỉ số, nhiều con số.** Dư nợ margin cuối quý III/2026 từ khoảng 402.000 tới gần 460.000 tỷ đồng tùy mẫu; ngành quỹ bằng khoảng 6% GDP hay 0,7-0,8% GDP tùy phạm vi. Nêu nguồn và phạm vi, không lấy bình quân, không vẽ chung một trục.
- **Số thị trường và quy định chốt ở 12/2026, phần lớn lấy qua báo chí.** Tra lại trên web trước khi dùng cho báo cáo hoặc nội dung công khai, nhất là các mục đổi nhanh ở đầu `vietnam-context.md`. Lộ trình vào rổ FTSE và cơ chế bù trừ trung tâm là kế hoạch, không viết như việc đã xong.
- **Pháp lý là thông tin tham khảo.** Với ký quỹ, an toàn tài chính, quỹ, thuế, công bố thông tin, kèm khuyến nghị xác nhận tại văn bản gốc.
- **Dữ liệu tài khoản khách hàng rất nhạy cảm.** Không chép tên, số tài khoản, căn cước, danh mục của một khách vào kết quả; dùng mã khách. Kết quả giám sát giao dịch bất thường là dấu hiệu cần điều tra, không phải kết luận vi phạm, và chỉ người có thẩm quyền được xem. Thông tin nội bộ chưa công bố của tổ chức phát hành không đưa vào báo cáo chung.

## Khung trả lời

Khớp độ dài với câu hỏi; hỏi công thức thì trả lời vài câu kèm một ví dụ. Bài phân tích đầy đủ gồm:

1. **Kết luận** trong 1-2 câu, có số và mốc so sánh.
2. **Bằng chứng**: bảng hoặc biểu đồ, tiêu đề là kết luận ("Thị trường giải thích 200 trong 320 tỷ đồng doanh thu mất đi"), ghi định nghĩa đã dùng.
3. **Nguyên nhân**: đi xuống cây chỉ số, nêu giả thuyết đã loại và vì sao loại.
4. **Hành động**: 2-4 việc cho doanh nghiệp, người phụ trách, thời điểm, chỉ số theo dõi.
5. **Giả định và giới hạn**: dữ liệu còn thiếu, điều gì sẽ làm kết luận đổi, và dòng "không phải khuyến nghị đầu tư" khi bài có tên công ty, mã hoặc quỹ thật.

**Dashboard**: bắt đầu từ vai trò và quyết định (giám đốc môi giới, trưởng phòng nguồn vốn, quản trị rủi ro, phân phối quỹ, người quản lý danh mục, tài chính, vận hành), chọn 5-8 chỉ số nối được thành một cây, ghi định nghĩa và hệ thống nguồn cho từng chỉ số. Dashboard rủi ro margin cần nhịp trong ngày; dashboard khách hàng và quỹ theo tháng là đủ. Luôn có đường thị trường hoặc hạn mức nội bộ bên cạnh số của công ty.

**Bài giảng, case study**: lấy cấu trúc từ file PT, đặt số giả định mới cho khớp nhau (thị trường × thị phần × phí bằng doanh thu; AUM đầu kỳ cộng dòng tiền cộng biến động bằng cuối kỳ; bốn phần phân rã bằng chênh lệch), ghi rõ "số giả định", dùng tên công ty, tên quỹ hư cấu, đưa cả cách hiểu sai thường gặp vào đáp án.

Viết tiếng Việt câu đầy đủ, giải nghĩa thuật ngữ tiếng Anh ở lần đầu, viết đầy đủ "Thành phố Hồ Chí Minh", số theo kiểu Việt Nam (1.234,5) kèm đơn vị. Người dùng viết tiếng Anh thì trả lời tiếng Anh. Cần file Excel, slide thì dùng skill này cho nội dung và công thức, rồi dùng công cụ của định dạng đó để dựng.
