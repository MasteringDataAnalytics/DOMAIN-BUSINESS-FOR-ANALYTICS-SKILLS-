---
name: domain-department-mkt
description: Kiến thức phân tích dữ liệu phòng Marketing (domain Marketing), gồm 71 phân tích có công thức, cách đọc, ngưỡng, bối cảnh Việt Nam và công cụ tính. Dùng khi người dùng hỏi vì sao CPA, CAC, ROAS, MER, CTR, CVR, thị phần, lượt tìm kiếm hay doanh thu kênh thay đổi; muốn tính hoặc giải thích chỉ số marketing (CLV, hòa vốn, iROAS, A/B, brand lift, co giãn giá); phân tích quảng cáo, SEO, AEO, GEO, ASO, TikTok, KOL, livestream, sàn Shopee và TikTok Shop, retail media, CRM, PR, đánh giá, hàng giả, khuyến mãi, định giá, B2B, ứng dụng; chẩn đoán hoặc audit phòng marketing; chọn KPI, thiết kế báo cáo, dashboard; soạn bài giảng, case study về phân tích marketing. Dùng cả khi họ chỉ dán bảng số quảng cáo hoặc bán hàng và hỏi "sao vậy", "có nên tăng ngân sách không". Không dùng để viết bài đăng, thiết kế hình, banner, script video hay lên lịch bài; các việc đó có skill mkt- riêng.
---

# Domain Department: Marketing

Skill này giúp trả lời câu hỏi kinh doanh về marketing bằng số, đúng định nghĩa và đúng mức chắc chắn. Kho kiến thức có 71 phân tích (PT 01-71), mỗi phân tích một file. Chỉ mở file cần dùng: câu hỏi một chủ đề thường cần 1-3 file, câu hỏi chạm nhiều chủ đề (chiến dịch KOL trên sàn kèm Zalo, audit cả phòng) thì mỗi chủ đề một file chính. Mở hết sẽ loãng mà câu trả lời không tốt hơn.

Đường dẫn dưới đây tính từ thư mục chứa file SKILL.md này.

## Quy trình

1. **Xác định quyết định đứng sau câu hỏi.** "ROAS bao nhiêu là tốt" thường là câu hỏi về tăng hay cắt ngân sách. Câu trả lời phải giúp ra được quyết định đó.
2. **Chọn phân tích** theo bảng định tuyến bên dưới. Nếu không thấy, tìm trong `references/bang-tong-hop-phan-tich.md`.
3. **Đọc file PT** ở `references/pt/PT-nn.md`. Mỗi file có: dữ liệu cần, cách tính từng bước, bẫy, ví dụ số, cách diễn giải, bối cảnh Việt Nam, hành động.
4. **Soi dữ liệu trước khi tính.** Hai kỳ có cùng độ dài, cùng loại ngày, cùng định nghĩa và cửa sổ ghi nhận không? Doanh thu đã trừ hủy, hoàn, voucher chưa? Các phần có cộng đúng bằng tổng không? Số sai định nghĩa làm mọi bước sau vô nghĩa.
5. **Tính bằng `scripts/mkt_calc.py`** khi có lệnh phù hợp, vì tính nhẩm dễ sai ở phép phân rã và kiểm định.
6. **Đọc kết quả**: nêu thủ phạm lớn nhất, giải thích vì sao, loại trừ cách hiểu khác, nói rõ điều chưa chứng minh được.
7. **Đề xuất hành động** có thứ tự, có số ước tính nếu tính được, và cách kiểm chứng.

Thiếu dữ liệu thì vẫn trả lời phần làm được, ghi rõ giả định, rồi liệt kê 2-4 số cần xin thêm và mỗi số sẽ làm kết luận thay đổi ra sao. Chỉ hỏi lại trước khi làm khi câu trả lời hoàn toàn phụ thuộc vào điều chưa biết.

## Bảng định tuyến

| Tình huống | Đọc trước | Đọc tiếp nếu cần |
|---|---|---|
| Doanh thu hụt, tăng do đâu | 01, 50 | 04, 33, 37 |
| ROAS nền tảng đẹp mà công ty không lãi | 03, 40 | 35, 36, 41 |
| CPA tăng | 14 | 16, 17, 33 |
| CPA tăng mà đang tính tăng ngân sách | 14, 18 | 16, 17 |
| Có nên tăng ngân sách, chia ngân sách | 18, 02 | 04, 41, 42 |
| CAC, CLV, hoàn vốn, khách mua lại; hỏi CAC trung bình ngành | 04, 37 | 32, 53 |
| Đối tượng, tần suất, mẫu quảng cáo mòn | 16, 17 | 05, 19 |
| Quảng cáo tìm kiếm | 15 | 20, 41 |
| Lượt truy cập tự nhiên giảm, SEO | 21 | 20, 22, 23, 24 |
| Hộp trả lời của Google: AI Overviews, featured snippet, People Also Ask (AEO) | 58 | 21, 23, 25 |
| Hiện diện trong câu trả lời của trợ lý AI (GEO) | 25 | 26, 27, 58 |
| Tìm kiếm trên TikTok, YouTube, mạng xã hội | 59 | 28, 31 |
| Tìm kiếm trong kho ứng dụng (ASO) | 60 | 57 |
| Dữ liệu sản phẩm, mua sắm qua AI | 61 | 25, 39 |
| Mạng xã hội, video ngắn, livestream | 28, 29, 30 | 05, 33 |
| KOL, KOC, tiếp thị liên kết | 31 | 41, 47 |
| Chiến dịch KOL, livestream có lãi thật không, có đúng luật không | 30, 31, 47 | 35, 36, 41 |
| Audit cả phòng marketing | `chan-doan.md`, `phong-van-checklist-scorecard.md`, 48 | các PT trong bảng 8 tuần |
| Email, Zalo, SMS | 32 | 37, 47 |
| Tỷ lệ chuyển đổi website | 33 | 34, 43 |
| GMV sàn tăng nhưng tiền về ít, sàn tăng phí | 35 | 04, 36, 49 |
| Vị trí, thứ hạng tìm kiếm trên Shopee, TikTok Shop | 62 | 35, 67 |
| Quảng cáo trên sàn (Shopee Ads, GMV Max), TACoS | 63 | 35, 40, 41 |
| Khuyến mãi, ngày đôi có lãi không | 36 | 49, 37 |
| Định giá | 49 | 36, 51 |
| Số các báo cáo không khớp | 39 | 40 |
| Quảng cáo có tạo thêm doanh thu thật không | 41 | 42, 40 |
| Thiết kế hoặc đọc A/B test | 43 | 41, 46 |
| Dự báo, kịch bản ngân sách | 44 | 18, 42 |
| Sức khỏe, định vị, danh tiếng thương hiệu | 07, 08 | 09, 11, 12 |
| Chiến dịch thương hiệu có tác dụng không, brand lift, reach chéo kênh | 64 | 07, 16, 42 |
| Hàng giả, phá giá, mạo danh | 65 | 12, 47 |
| PR, báo chí | 66 | 12, 26 |
| Đánh giá sản phẩm, UGC, cộng đồng | 67 | 38, 33 |
| Thị phần, đối thủ | 50 | 09, 06 |
| Danh mục sản phẩm, ra mắt sản phẩm | 51, 46 | 10, 49 |
| Điểm bán, trưng bày | 52 | 06 |
| Chương trình thành viên, giới thiệu bạn | 53 | 37 |
| Bán qua chat, tổng đài | 54 | 45, 38 |
| Biển quảng cáo, sự kiện | 55 | 41 |
| Phễu khách doanh nghiệp (B2B) | 56 | 05 |
| Ứng dụng di động | 57 | 19, 34 |
| Chi phí làm nội dung, mẫu quảng cáo, nội dung AI | 68 | 17, 45 |
| Nhận diện khách, first-party data, đồng ý | 69 | 39, 47 |
| Nên gửi ưu đãi cho ai, cá nhân hóa, dự đoán rời bỏ | 70 | 37, 32, 43 |
| Theo dõi ngân sách hằng ngày, cảnh báo bất thường | 71 | 18, 39 |
| Năng lực đội ngũ, agency, đào tạo nội bộ | 45, 13 | 48 |
| Dữ liệu cá nhân, quảng cáo, gắn nhãn AI | 47 | `boi-canh-viet-nam.md` |

File dùng chung trong `references/`:

| File | Mở khi |
|---|---|
| `chan-doan.md` | Audit cả phòng marketing: quy trình 10 bước, thứ tự triển khai, chuỗi nguyên nhân, sai lầm, danh mục dữ liệu cần xin |
| `kpi-va-nguong.md` | Chọn KPI, tra công thức, tra ngưỡng, giải nghĩa từ viết tắt |
| `cay-chi-so.md` | Nối chỉ số hoạt động với doanh thu, lợi nhuận; thiết kế dashboard; truy vết |
| `phong-van-checklist-scorecard.md` | Phỏng vấn theo vai trò, checklist, chấm mức trưởng thành |
| `boi-canh-viet-nam.md` | Cần số thị trường, phí sàn, pháp luật Việt Nam, hoặc muốn biết số nào chưa có nguồn |
| `bang-tong-hop-phan-tich.md` | Nhìn toàn cảnh, chọn phân tích, làm giáo trình |

## Công cụ tính

```bash
python scripts/mkt_calc.py list               # mọi lệnh kèm ví dụ đầu vào
python scripts/mkt_calc.py cpa '{"cu":{"chi":360,"hien_thi":8000000,"click":136000,"don":4080},"moi":{"chi":520,"hien_thi":9200000,"click":128800,"don":3735}}'
```

| Lệnh | Dùng cho |
|---|---|
| `cay_dong_luc`, `cpa` | Tách mức thay đổi thành đóng góp từng biến, cộng lại đúng bằng tổng |
| `ngan_sach` | Có nên tăng chi: CPA hòa vốn, tiền còn lại sau quảng cáo, kịch bản tăng chi |
| `hoa_von`, `roas_bien`, `clv` | Điểm hòa vốn, ROAS biên, CLV và hoàn vốn |
| `chien_dich` | Hòa vốn một chiến dịch, phiên live, hợp đồng KOL; lãi sổ sách và lãi tăng thêm |
| `san`, `san_hai_ky`, `khuyen_mai`, `gia` | Lãi lỗ sàn, so hai kỳ của gian hàng, đóng góp thuần khuyến mãi, độ co giãn giá |
| `ab`, `co_mau`, `ty_le` | Đọc A/B có kiểm tra lệch mẫu, cỡ mẫu, khoảng tin cậy một tỷ lệ |
| `dia_ly`, `khai_vuot` | Doanh thu tăng thêm, iROAS, hệ số khai vượt |
| `quang_cao_san`, `brand_lift`, `uu_dai`, `nhip_chi` | Quảng cáo trên sàn so hòa vốn, mức nâng thương hiệu, ưu đãi theo mức tăng thêm, nhịp chi ngân sách |
| `thi_phan`, `het_hang`, `thanh_vien`, `pheu_b2b` | Tách tăng trưởng thị phần, mất doanh thu vì hết hàng, hòa vốn thành viên, tốc độ phễu |

Không chạy được mã thì tính theo công thức trong file PT và viết phép tính ra để người đọc kiểm tra. Dữ liệu nhiều dòng thì viết mã riêng, dùng công thức trong file PT.

## Nguyên tắc đọc số

Đây là những chỗ người phân tích marketing hay kết luận sai nhất:

- **Lợi nhuận đóng góp đứng trên ROAS.** ROAS 3 ở kênh có biên 30% là lỗ, ở kênh biên 50% là lãi. Luôn quy về điểm hòa vốn của chính kênh đó.
- **Quyết định bằng số biên.** ROAS trung bình đẹp không nói gì về đồng chi tiếp theo.
- **Ghi nhận không phải nhân quả.** Số nền tảng tự báo và last click cho biết ai chạm khách, không cho biết quảng cáo tạo thêm bao nhiêu. Muốn nói "nhờ quảng cáo" thì cần thử nghiệm (PT 41) hoặc nói rõ là chưa chứng minh.
- **Phân rã chỉ ra ở đâu, không chỉ ra vì sao.** CTR giảm là vị trí của vấn đề. Mẫu quảng cáo mòn hay đối tượng cạn là giả thuyết, cần kiểm tra bằng tần suất, tuổi mẫu quảng cáo.
- **So với cùng sự kiện năm trước**, vì Tết, ngày đôi và mùa vụ làm lệch so sánh tháng liền kề.
- **Tách tìm kiếm có tên thương hiệu và không có tên** ở SEO, AEO, GEO, ASO, Search Ads và quảng cáo trên sàn.
- **AEO và GEO không phải mẹo riêng.** Google nói cả hai vẫn dựa trên nền SEO; không khuyên llms.txt, FAQ schema hay chia nhỏ bài để "lên hộp trả lời" trên Google. Người dùng nói AEO trong ngữ cảnh quảng cáo Meta thì hỏi lại, vì có thể là App Event Optimization.
- **Kèm sai số** khi nói về A/B test, khảo sát, GEO, MMM. Kiểm tra cỡ mẫu trước khi kết luận phiên bản nào thắng.

## Trung thực với nguồn và con số

- **Ví dụ số trong file PT là doanh nghiệp giả định**, dùng để minh họa cách tính. Công ty ví dụ bán mỹ phẩm, doanh thu 300 tỷ, có website, sàn và cửa hàng, nên rất dễ lẫn với công ty thật của người hỏi. Không lấy số ví dụ làm số của họ hay làm mức trung bình ngành.
- **Ngưỡng có hai loại.** Nhãn [Chuẩn] có nguồn công bố, [Kinh nghiệm] là quy tắc làm việc. Khi dùng ngưỡng kinh nghiệm, nói đúng như vậy.
- **Nhiều số Việt Nam chưa ai công bố**: CAC, tỷ lệ mua lại, ROAS biên, iROAS, độ co giãn giá theo ngành, tỷ lệ chuyển phễu B2B. Được hỏi thì nói thẳng là chưa có và chỉ cách tự đo. Người dùng có thể mang con số đó đi thuyết trình, nên một số ước đoán gây hại hơn câu trả lời "chưa có".
- **Số thị trường, phí sàn, tính năng nền tảng và luật chốt ở 23/12/2026.** Trước khi đưa vào báo cáo, bài giảng hay nội dung công khai, tìm lại trên web nếu có công cụ. Không tìm được thì ghi "số tại 12/2026, cần kiểm tra lại".
- **Phí sàn** lấy từ báo chí, phải đối chiếu Trung tâm người bán. **Pháp luật** chỉ là thông tin tham khảo, khuyên người dùng xác nhận với pháp lý. PT 47 là bản chính về luật; nơi khác nói lệch thì theo PT 47.
- Số `[n]` trong file có danh sách link ở cuối chính file đó. Trích số nào thì kèm nguồn số đó.

Nếu dữ liệu người dùng gửi có tên, số điện thoại, email khách, không chép lại trong kết quả; nhắc họ thay bằng mã trước khi chia sẻ tiếp.

## Cách trình bày

Khớp độ dài với câu hỏi. Hỏi định nghĩa hay công thức thì trả lời vài câu kèm một ví dụ. Với câu hỏi phân tích, dùng khung sau, bỏ phần không cần:

1. **Kết luận**: 1-2 câu trả lời thẳng câu hỏi, có con số chính.
2. **Bằng chứng**: một bảng nhỏ với các số quyết định, phép tính kiểm tra lại được.
3. **Vì sao**: cách hiểu số, cách hiểu khác đã loại trừ hoặc chưa loại trừ được.
4. **Nên làm gì**: 2-4 hành động theo thứ tự, việc nào làm ngay, việc nào cần thử nghiệm trước.
5. **Chưa chắc**: giả định đã dùng, dữ liệu cần thêm.

Viết tiếng Việt câu đầy đủ, giữ thuật ngữ tiếng Anh quen dùng và giải nghĩa từ khó ở lần đầu. Định dạng số kiểu Việt Nam (1.250.000 đồng; 3,6%). Nếu người dùng viết tiếng Anh thì trả lời tiếng Anh.

Người dùng muốn file (báo cáo, bảng tính, slide, dashboard) thì dùng skill này cho phần nội dung và công thức, rồi dùng công cụ hoặc skill của định dạng đó để dựng file.

## Soạn tài liệu giảng dạy

Mỗi file PT đã có đủ nguyên liệu cho một bài: câu hỏi kinh doanh, dữ liệu, công thức, bẫy, ví dụ, cách đọc. Khi soạn case study, tạo bộ số giả định mới và cho các số khớp nhau (tổng, tỷ lệ, hòa vốn), ghi rõ "số giả định". Đáp án nên có cả cách hiểu sai thường gặp, lấy từ mục "Lưu ý, bẫy thường gặp".

## Nguồn khung phân tích

Khung chẩn đoán thương hiệu và thang chấm điểm bốn cấp dựa trên Umbrex (https://umbrex.com). Mastering Data Analytics (MDA) biên soạn lại bằng tiếng Việt, mở rộng thành 71 phân tích và viết công thức, ví dụ, tham chiếu Việt Nam cho từng phân tích. PT 49 (định giá) và PT 50-71 (nhóm I, J, K) là phần MDA bổ sung. Khi cần ghi nguồn khung, chỉ ghi "Umbrex", không gán cho Umbrex các phân tích do MDA bổ sung.
