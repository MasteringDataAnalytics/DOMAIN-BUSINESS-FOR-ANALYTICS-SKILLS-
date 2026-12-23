Số trong mục "Ví dụ minh họa", "Hình mẫu" và "Ví dụ truy vết" là **số giả định** của Công ty Hóa chất Minh Họa, không phải mức chuẩn. Ký hiệu [n] tra ở `sources.md`.

## Mục lục (số dòng)
- Tổng quan nhóm Tài chính: dòng 16-19
- Cây chỉ số nhóm B: Tài chính: dòng 20-56
- PT 11. Hiệu quả chuỗi cung ứng, tồn kho và vốn lưu động (Supply Chain, Inventory, and Working Capital Efficiency Analysis): dòng 57-121
- PT 12. Cường độ vốn và ROI theo nhà máy (Capital Intensity and Return on Investment (ROI) by Facility): dòng 122-186
- PT 13. Chiến lược giá và biên lợi nhuận theo phân khúc hóa chất (Pricing Strategy and Margin Analysis by Chemical Segment): dòng 187-250
- PT 14. Phòng ngừa rủi ro giá nguyên liệu (Raw Material Hedging and Risk Management Strategy): dòng 251-316
- PT 15. Doanh thu phụ phẩm và chi phí quản lý chất thải (By-product Revenue and Waste Management Cost Analysis): dòng 317-378

# Nhóm B: Tài chính

**Câu hỏi của nhóm:** Mỗi đồng vốn bỏ vào nhà máy, tồn kho và nguyên liệu đang tạo ra bao nhiêu lợi nhuận, và rủi ro giá lớn tới đâu?

## Tổng quan nhóm Tài chính

Năm phân tích trong nhóm này trả lời câu hỏi: tiền bị giam bao lâu trong tồn kho và công nợ, nhà máy nào tạo ra tỷ suất sinh lời trên vốn đầu tư (ROI, Return on Investment) xứng đáng, phân khúc nào thật sự sinh lời, doanh nghiệp chịu rủi ro giá nguyên liệu tới đâu, và phụ phẩm có bù được chi phí chất thải không. Ngành hóa chất cần nhiều vốn và chịu biến động giá đầu vào lớn, nên các phân tích này quyết định doanh nghiệp có đủ sức đi qua chu kỳ hay không.

## Cây chỉ số nhóm B: Tài chính

Cây chỉ số (dấu trong ngoặc là phép tính nối với nhánh đứng trước):

- ROCE [lợi nhuận trên vốn]
  - Lợi nhuận hoạt động
    - Biên theo phân khúc [PT 13]
    - (−) Tác động giá [nguyên liệu, PT 14]
    - (+) Phụ phẩm ròng [PT 15]
  - (÷) Vốn sử dụng
    - Tài sản cố định [PT 12]
    - (+) Vốn lưu động [PT 11]

### Đọc cây chỉ số này thế nào

Gốc của cây là **tỷ suất lợi nhuận trên vốn sử dụng (ROCE, Return on Capital Employed)**, bằng **lợi nhuận hoạt động chia cho vốn sử dụng**. Lợi nhuận hoạt động bắt đầu từ biên lợi nhuận của từng phân khúc (PT 13), bị trừ đi tác động của giá nguyên liệu khi không được phòng ngừa (PT 14) và cộng thêm phần đóng góp ròng của phụ phẩm sau khi trừ chi phí chất thải (PT 15). Vốn sử dụng gồm tài sản cố định của các nhà máy (PT 12) và vốn lưu động nằm trong tồn kho, công nợ (PT 11). Muốn tăng ROCE, doanh nghiệp hoặc tăng lợi nhuận trên mỗi tấn, hoặc giảm vốn phải bỏ ra cho cùng một mức lợi nhuận.

**Ví dụ truy vết (minh họa).** ROCE của Công ty Hóa chất Minh Họa giảm từ 13% xuống 10% trong một năm. Đi xuống cây, lợi nhuận hoạt động giảm từ 650 tỷ xuống 560 tỷ đồng, trong đó 70 tỷ đồng do giá lưu huỳnh tăng mà chỉ một phần khối lượng được khóa giá (PT 14) và 20 tỷ đồng do biên NPK thu hẹp (PT 13). Cùng lúc, vốn sử dụng tăng từ 5.000 tỷ lên 5.600 tỷ đồng vì tồn kho phân bón tăng trước vụ (PT 11). Kết luận: hai việc cần làm là mở rộng tỷ lệ khóa giá nguyên liệu và kéo ngắn số ngày tồn kho, không chỉ tăng giá bán.

### Dữ liệu của nhóm nằm ở đâu

Tên phần mềm chỉ là ví dụ phổ biến tại Việt Nam, không phải khuyến nghị sản phẩm.

| Hệ thống | Dùng cho PT | Ví dụ |
|---|---|---|
| Kế toán, tài chính | 11, 12, 13, 14, 15 | MISA, Fast Accounting, báo cáo tài chính hợp nhất |
| Hoạch định nguồn lực (ERP) | 11, 12, 13, 14 | SAP S/4HANA, Oracle, Odoo, Bravo, Fast |
| Điều hành sản xuất (MES) | 12, 14, 15 | MES nội bộ, AVEVA MES, nhật ký ca vận hành |
| Bán hàng, khách hàng (CRM) | 13, 15 | Salesforce, Dynamics 365, phần mềm bán hàng nội bộ |
| Mua hàng, nhà cung cấp | 11, 14 | module mua hàng ERP, hồ sơ đánh giá nhà cung cấp |
| Kiểm nghiệm (LIMS) | 15 | LabWare, LabVantage, LIMS nội bộ, sổ kết quả phân tích |
| Bảo trì (CMMS) | 12 | SAP PM, IBM Maximo, phần mềm bảo trì nội bộ |
| Quan trắc, chất thải, phát thải | 15 | trạm quan trắc tự động, sổ chất thải nguy hại, kiểm kê khí nhà kính |
| Hồ sơ pháp lý, SDS, chứng nhận | 15 | cơ sở dữ liệu SDS, hồ sơ khai báo hóa chất, hồ sơ chứng nhận |
| Kho, vận tải (WMS, TMS) | 11 | WMS, TMS, GPS xe bồn, phần mềm giao nhận |
| Thống kê, giá thị trường | 13 | Cục Thống kê, Cục Hải quan, báo giá Argus, ICIS |

## PT 11. Hiệu quả chuỗi cung ứng, tồn kho và vốn lưu động (Supply Chain, Inventory, and Working Capital Efficiency Analysis)

**Câu hỏi kinh doanh:** Tiền của doanh nghiệp bị giam bao nhiêu ngày trong tồn kho và công nợ?
**Ai dùng:** Giám đốc tài chính, kế toán, kế hoạch, mua hàng

### Mục tiêu phân tích

Đo số ngày tiền bị giam trong tồn kho và công nợ, từ khi trả tiền nguyên liệu tới khi thu tiền bán hàng, để biết doanh nghiệp cần bao nhiêu vốn lưu động và đâu là dư địa giải phóng tiền mặt.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Tồn kho nguyên liệu, bán thành phẩm, thành phẩm | Theo kho, tháng | ERP, WMS |
| Giá vốn hàng bán, doanh thu | Theo tháng | Kế toán |
| Phải thu khách hàng, phải trả nhà cung cấp | Theo đối tác, tháng | Kế toán |
| Thời gian giao hàng của nhà cung cấp | Theo đơn mua | Mua hàng, ERP |
| Chi phí vốn, chi phí lưu kho | Theo năm | Kế toán, ngân hàng |

### Cách tính

```
Số ngày tồn kho (DIO, Days Inventory Outstanding) = Tồn kho bình quân / Giá vốn hàng bán × 365
Số ngày thu tiền (DSO, Days Sales Outstanding) = Phải thu bình quân / Doanh thu × 365
Số ngày trả tiền (DPO, Days Payable Outstanding) = Phải trả bình quân / Giá vốn hàng bán × 365
Chu kỳ chuyển đổi tiền mặt (CCC, Cash Conversion Cycle) = DIO + DSO − DPO
```

Tính chi phí lưu kho bằng tồn kho bình quân nhân với tỷ lệ chi phí lưu kho của chính doanh nghiệp (chi phí vốn, kho bãi, bảo hiểm, hao hụt). Sau đó tách DIO theo loại tồn kho để biết tiền nằm ở đâu.

### Lưu ý khi phân tích

- **Phân bón có tính mùa vụ**: tồn kho trước vụ cao là có kế hoạch; so cùng tháng năm trước, không so với bình quân năm.
- **Tồn kho bình quân** nên tính theo tháng, không chỉ lấy đầu kỳ và cuối kỳ.
- **Tồn kho an toàn** của nguyên liệu nhập khẩu xa (lưu huỳnh, amoniac) cao hơn là hợp lý khi tuyến vận chuyển rủi ro (PT 39).
- **Kéo dài DPO** bằng cách trả chậm có thể làm giảm uy tín với nhà cung cấp và mất chiết khấu.

### Định dạng kết quả đầu ra

Biểu đồ thác nước từ số ngày tồn kho, cộng số ngày thu tiền, trừ số ngày trả tiền, ra chu kỳ chuyển đổi tiền mặt, giúp thấy thành phần nào lớn nhất. Kèm bảng xu hướng theo tháng và chi phí lưu kho.

**Hình mẫu (số giả định):** Chu kỳ tiền mặt 86 ngày, tồn kho là phần lớn nhất.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, số giả định): số ngày tồn kho 73 ngày, số ngày thu tiền 48 ngày, số ngày trả tiền 35 ngày, nên chu kỳ chuyển đổi tiền mặt là 86 ngày. Với tồn kho bình quân 1.000 tỷ đồng và tỷ lệ chi phí lưu kho nội bộ 12% mỗi năm, chi phí lưu kho khoảng 120 tỷ đồng mỗi năm.

Tồn kho là phần lớn nhất của chu kỳ, nên giảm 10 ngày tồn kho có tác động lớn hơn kéo dài 10 ngày trả tiền mà không làm xấu quan hệ với nhà cung cấp. Chu kỳ dài ra trong khi doanh thu không tăng là tín hiệu tồn kho chậm luân chuyển hoặc khách hàng trả chậm.

### Tham chiếu và bối cảnh Việt Nam

- Chưa có số liệu công khai về vòng quay tồn kho, chu kỳ chuyển đổi tiền mặt bình quân ngành hóa chất Việt Nam; có thể tự tính từ báo cáo tài chính của các doanh nghiệp niêm yết.
- Tổng tài sản của DGC tại 30/09/2026 là 16.513,9 tỷ đồng, giảm 15,5% theo công bố của doanh nghiệp.[33]

### Bổ sung kỹ thuật 2027

Dự báo nhu cầu theo tháng bằng mô hình chuỗi thời gian có yếu tố mùa vụ, rồi tính mức tồn kho an toàn theo độ biến động của nhu cầu và thời gian giao hàng. Mô phỏng nhu cầu vốn lưu động theo kịch bản giá nguyên liệu.

### Hành động cải thiện chỉ số

1. Đặt mức tồn kho mục tiêu theo từng nguyên liệu, từng thành phẩm, có tính mùa vụ.
2. Rút ngắn số ngày thu tiền bằng chính sách tín dụng theo xếp hạng khách hàng.
3. Đàm phán điều khoản thanh toán với nhà cung cấp lớn gắn với cam kết khối lượng.
4. Theo dõi tồn kho chậm luân chuyển hằng tháng và xử lý sớm.

## PT 12. Cường độ vốn và ROI theo nhà máy (Capital Intensity and Return on Investment (ROI) by Facility)

**Câu hỏi kinh doanh:** Nhà máy nào đang tạo ra lợi nhuận xứng với số vốn đã bỏ vào?
**Ai dùng:** Ban điều hành, hội đồng quản trị, tài chính

### Mục tiêu phân tích

Đo lượng vốn cần cho mỗi tấn công suất và ROI của từng nhà máy, để biết nhà máy nào dùng vốn hiệu quả và nhà máy nào cần cải thiện, tái cơ cấu hoặc thoái vốn.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Vốn đầu tư ban đầu và đầu tư bổ sung | Theo nhà máy | Kế toán, dự án đầu tư |
| Doanh thu, chi phí vận hành, khấu hao | Theo nhà máy, năm | Kế toán |
| Công suất thiết kế và sản lượng | Theo nhà máy | MES, hồ sơ kỹ thuật |
| Chi phí bảo trì lớn, cải tạo | Theo nhà máy | CMMS, kế toán |
| Giá chuyển giao nội bộ giữa các nhà máy | Theo sản phẩm | Kế toán |

### Cách tính

```
Cường độ vốn = Tổng vốn đầu tư / Công suất thiết kế (đồng mỗi tấn công suất)
ROI (%) = (Doanh thu − Chi phí vận hành − Khấu hao) / Tổng vốn đầu tư × 100
Chi phí vận hành mỗi tấn = Chi phí vận hành / Sản lượng
```

Đặt các nhà máy lên ma trận cường độ vốn và ROI; nhà máy thâm dụng vốn nhưng ROI thấp cần được xem xét trước.

### Lưu ý khi phân tích

- **Giá chuyển giao nội bộ** (ví dụ axit cấp cho nhà máy phân bón) quyết định lợi nhuận từng nhà máy; thống nhất nguyên tắc trước khi so sánh.
- **Vốn đầu tư** nên tính theo giá trị đã điều chỉnh hoặc giá trị thay thế, vì nhà máy cũ đã khấu hao gần hết sẽ có ROI cao giả tạo.
- **Một năm** chưa đủ; ngành hóa chất có chu kỳ, nên xem bình quân nhiều năm.
- **Chi phí chung** phân bổ sai có thể làm nhà máy nhỏ trông kém hiệu quả.

### Định dạng kết quả đầu ra

Biểu đồ phân tán đặt từng nhà máy theo cường độ vốn và ROI, kích thước điểm là doanh thu, giúp thấy nhà máy nào nhiều vốn mà lời thấp. Kèm bảng xu hướng ROI nhiều năm và chi phí vận hành mỗi tấn.

**Hình mẫu (số giả định):** Xút - clo thâm dụng vốn nhưng ROI chỉ 4%.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, số giả định): dây chuyền xút - clo có cường độ vốn 12 triệu đồng mỗi tấn công suất nhưng ROI chỉ 4%. Phụ gia chuyên dụng có cường độ vốn cao nhất, 18 triệu đồng, nhưng ROI 17%. Urê có ROI 14%, axit sunfuric 11%, NPK 6%.

Xút - clo nằm trong ô "nhiều vốn, lời thấp": cần xem giá chuyển giao nội bộ có định giá thấp sản phẩm clo hay không, và tiêu hao điện có cao hơn định mức không (PT 02). NPK ít vốn nhưng lời thấp, vấn đề nằm ở biên và công suất (PT 01, 13) hơn là ở vốn.

### Tham chiếu và bối cảnh Việt Nam

- Tổ hợp Hóa dầu Long Sơn có vốn đầu tư hơn 5 tỷ USD cho công suất 1,35 triệu tấn olefin mỗi năm;[43] kế hoạch cải tạo để dùng thêm ethane cần bổ sung khoảng 500 triệu USD.[45]
- Vinachem đặt kế hoạch năm 2026 tăng giá trị đầu tư xây dựng 98%.[56]
- Chưa có số liệu công khai về ROI theo nhà máy trong ngành hóa chất Việt Nam.

### Bổ sung kỹ thuật 2027

Tính ROI điều chỉnh rủi ro và giá trị kinh tế gia tăng (EVA, Economic Value Added) theo nhà máy, dùng chi phí vốn bình quân của doanh nghiệp. Mô phỏng ROI theo kịch bản giá đầu vào và giá bán.

### Hành động cải thiện chỉ số

1. Thống nhất nguyên tắc giá chuyển giao nội bộ theo giá thị trường tham chiếu.
2. Ưu tiên vốn cải tạo cho nhà máy có ROI biên cao nhất.
3. Rà soát nhà máy ROI thấp kéo dài: cải thiện vận hành, đổi sản phẩm hoặc thoái vốn.
4. Theo dõi ROI theo quý, so với kế hoạch đầu tư ban đầu.

## PT 13. Chiến lược giá và biên lợi nhuận theo phân khúc hóa chất (Pricing Strategy and Margin Analysis by Chemical Segment)

**Câu hỏi kinh doanh:** Phân khúc nào thật sự sinh lời, và giá bán đang được định theo chi phí hay theo giá trị?
**Ai dùng:** Giám đốc kinh doanh, tài chính, ban điều hành

### Mục tiêu phân tích

Đo biên lợi nhuận gộp và biên đóng góp của từng phân khúc (phân bón, hóa chất cơ bản, hóa chất chuyên dụng), đánh giá cách định giá đang dùng (theo chi phí, theo giá trị hay theo thị trường) và độ nhạy của khách hàng với giá, để biết nên điều chỉnh giá ở đâu.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Doanh thu, sản lượng bán | Theo phân khúc, sản phẩm, khách hàng | CRM, kế toán |
| Giá vốn, chi phí biến đổi | Theo sản phẩm | ERP, kế toán |
| Lịch sử giá bán và chiết khấu | Theo hóa đơn | CRM, ERP |
| Giá thị trường, giá đối thủ, giá nhập khẩu | Theo tháng | Giá thị trường, hải quan |
| Phản ứng của khối lượng khi đổi giá | Theo đợt điều chỉnh | CRM |

### Cách tính

```
Biên lợi nhuận gộp (%) = (Doanh thu − Giá vốn) / Doanh thu × 100
Biên đóng góp (%) = (Doanh thu − Chi phí biến đổi) / Doanh thu × 100
Độ co giãn theo giá = % thay đổi khối lượng / % thay đổi giá
```

Biên đóng góp cho biết mỗi đồng doanh thu còn lại bao nhiêu để bù chi phí cố định; với nhà máy hóa chất có chi phí cố định lớn, đây là căn cứ quyết định nhận đơn hàng giá thấp hay không.

### Lưu ý khi phân tích

- **Phân khúc** phải được định nghĩa thống nhất; một sản phẩm có thể bán cho nhiều phân khúc khác nhau.
- **Giá bán theo công thức** (gắn với giá nguyên liệu) làm biên ổn định hơn giá cố định; tách hai loại hợp đồng.
- **Chiết khấu, hỗ trợ vận chuyển** thường nằm ngoài hóa đơn; cần đưa về giá thực thu.
- **Độ co giãn** chỉ đo được khi có đủ đợt điều chỉnh giá; với hàng cơ bản, giá thị trường thường quyết định hơn giá của doanh nghiệp.

### Định dạng kết quả đầu ra

Biểu đồ cột nhóm so biên gộp và biên đóng góp theo phân khúc, giúp thấy phân khúc nào sinh lời và phân khúc nào chỉ đóng góp vào chi phí cố định. Kèm bảng cách định giá và vị thế giá so với thị trường.

**Hình mẫu (số giả định):** Phụ gia chuyên dụng có biên gộp gấp hơn bốn lần NPK.

### Cách diễn giải kết quả

**Ví dụ minh họa** (Công ty Hóa chất Minh Họa, số giả định): phụ gia chuyên dụng có biên gộp 38% và biên đóng góp 46%; phân urê 24% và 31%; hóa chất cơ bản 15% và 22%; NPK chỉ 9% và 14%.

Phụ gia có biên gộp gấp hơn bốn lần NPK, nên tăng tỷ trọng phụ gia trong cơ cấu bán hàng có tác động lớn tới lợi nhuận. NPK vẫn có biên đóng góp dương, nên giữ lại để dùng hết công suất là hợp lý, nhưng cần định giá theo công thức gắn với giá nguyên liệu để không bị ép biên khi giá đầu vào tăng.

### Tham chiếu và bối cảnh Việt Nam

- Biên lợi nhuận gộp quý III/2026 của DGC giảm từ 31,1% xuống 20,5%,[34] của DPM từ 19,3% xuống 14,1%.[37] Theo Vietcap, biên gộp mảng urê của DPM quý III/2026 là 16,8%.[38]
- Năm 2025, biên lợi nhuận gộp hợp nhất của Vinachem khoảng 16,5% (tính toán của tác giả từ doanh thu thuần 60.647 tỷ đồng và lợi nhuận gộp 10.037 tỷ đồng).[41]

### Bổ sung kỹ thuật 2027

Dùng mô hình định giá theo công thức (cost-plus có điều chỉnh theo chỉ số giá nguyên liệu) cho hợp đồng dài hạn. Ước lượng độ co giãn theo giá bằng hồi quy trên dữ liệu hóa đơn, có kiểm soát mùa vụ và giá đối thủ.

### Hành động cải thiện chỉ số

1. Đưa toàn bộ chiết khấu, hỗ trợ ngoài hóa đơn về giá thực thu theo khách hàng.
2. Áp dụng giá theo công thức gắn với giá nguyên liệu cho phân khúc biên mỏng.
3. Định giá theo giá trị cho sản phẩm chuyên dụng có hỗ trợ kỹ thuật.
4. Rà soát khách hàng có biên đóng góp âm sau chiết khấu.

## PT 14. Phòng ngừa rủi ro giá nguyên liệu (Raw Material Hedging and Risk Management Strategy)

**Câu hỏi kinh doanh:** Nếu giá nguyên liệu tăng hoặc giảm 10-20%, lợi nhuận thay đổi bao nhiêu, và đã khóa giá đủ chưa?
**Ai dùng:** Giám đốc tài chính, mua hàng, ban điều hành

### Mục tiêu phân tích

Đo mức lợi nhuận phụ thuộc vào giá các nguyên liệu chính (khí, lưu huỳnh, amoniac, muối, monome), và đánh giá các cách giảm rủi ro như hợp đồng giá cố định, giá trần, hợp đồng tương lai, đa dạng nhà cung cấp, để quyết định khóa giá bao nhiêu khối lượng, trong bao lâu.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Lịch sử giá nguyên liệu | Theo tháng | Giá thị trường, mua hàng |
| Khối lượng tiêu thụ dự báo | Theo nguyên liệu, tháng | Kế hoạch sản xuất, ERP |
| Hợp đồng mua hiện có, điều khoản giá | Theo hợp đồng | Hợp đồng, mua hàng |
| Cơ cấu giá vốn theo nguyên liệu | Theo sản phẩm | ERP, kế toán |
| Chi phí của các công cụ phòng ngừa | Theo phương án | Ngân hàng, tài chính |

### Cách tính

```
Mức phơi nhiễm (%) = Chi phí nguyên liệu / Tổng giá thành sản xuất × 100
Tác động lợi nhuận = Khối lượng chưa khóa giá × Giá nguyên liệu × % thay đổi giá
Tỷ lệ phòng ngừa (%) = Khối lượng đã khóa giá / Khối lượng dự kiến tiêu thụ × 100
```

Đo độ biến động giá bằng độ lệch chuẩn của % thay đổi giá theo tháng. Nguyên liệu vừa chiếm tỷ trọng chi phí lớn vừa biến động mạnh là ưu tiên phòng ngừa.

### Lưu ý khi phân tích

- **Khóa giá quá nhiều** khi nhu cầu giảm sẽ buộc doanh nghiệp mua nguyên liệu đắt hơn thị trường.
- **Giá bán theo công thức** đã chuyển một phần rủi ro sang khách hàng; chỉ phòng ngừa phần còn lại.
- **Tỷ giá** là rủi ro đi kèm với nguyên liệu nhập khẩu tính bằng USD.
- **Công cụ phái sinh** cần tuân thủ quy định về ngoại hối và kế toán; đây là việc của tài chính, không phải của người phân tích.

### Định dạng kết quả đầu ra

Biểu đồ thanh hai chiều cho thay đổi lợi nhuận theo các kịch bản giá giảm, tăng 10-20%, so giữa không khóa giá và có khóa giá, giúp thấy rủi ro được thu hẹp bao nhiêu. Kèm bảng mức phơi nhiễm và độ biến động theo nguyên liệu.

**Hình mẫu (số giả định):** Khóa giá 60% khối lượng giảm mức thiệt khi giá tăng 20% từ 38 xuống khoảng 15 tỷ đồng.

### Cách diễn giải kết quả

**Ví dụ minh họa** (lưu huỳnh cho nhà máy axit, số giả định): doanh nghiệp dùng 76.000 tấn lưu huỳnh mỗi năm, giá bình quân 2,5 triệu đồng mỗi tấn, tổng chi 190 tỷ đồng. Nếu giá tăng 20% và không khóa giá, lợi nhuận giảm 38 tỷ đồng. Nếu khóa giá cố định cho 60% khối lượng, mức giảm chỉ còn khoảng 15,2 tỷ đồng.

Đổi lại, khi giá giảm 20%, doanh nghiệp cũng chỉ hưởng 15,2 tỷ đồng thay vì 38 tỷ đồng. Phòng ngừa không nhằm kiếm lời mà nhằm giữ lợi nhuận ổn định; tỷ lệ phù hợp phụ thuộc vào biên lợi nhuận và khả năng chịu biến động của doanh nghiệp.

### Tham chiếu và bối cảnh Việt Nam

- Giá urê giao tới cảng Brazil (CFR, gồm tiền hàng và cước) khoảng 476-488 USD/tấn ngày 26/10/2026, giá phân bón thế giới neo cao do gián đoạn nguồn cung qua eo biển Hormuz.[47]
- Giá dầu giảm mạnh nhất kể từ tháng 6/2026 trong tháng 11/2026.[48]
- Theo Vietcap, giá khí đầu vào của DPM tăng 18% trong quý III/2026;[38] DGC giải trình chi phí lưu huỳnh, amoniac tăng mạnh.[35]
- Chưa có số liệu công khai về tỷ lệ doanh nghiệp hóa chất Việt Nam sử dụng công cụ phòng ngừa giá.

### Bổ sung kỹ thuật 2027

Dùng mô phỏng Monte Carlo để ước tính phân phối lợi nhuận theo biến động giá nhiều nguyên liệu cùng lúc, tính giá trị chịu rủi ro (VaR, Value at Risk) của lợi nhuận. Theo dõi tương quan giữa giá nguyên liệu và giá bán để xác định phần rủi ro tự triệt tiêu.

### Hành động cải thiện chỉ số

1. Xếp hạng nguyên liệu theo tỷ trọng chi phí và độ biến động để chọn đối tượng phòng ngừa.
2. Đặt chính sách tỷ lệ khóa giá theo kỳ hạn (ví dụ cao cho 3 tháng tới, thấp hơn cho 12 tháng).
3. Đàm phán giá trần, giá sàn trong hợp đồng dài hạn với nhà cung cấp chính.
4. Cập nhật kịch bản giá hằng tháng và báo cáo cho ban điều hành.

## PT 15. Doanh thu phụ phẩm và chi phí quản lý chất thải (By-product Revenue and Waste Management Cost Analysis)

**Câu hỏi kinh doanh:** Phụ phẩm đang mang về bao nhiêu tiền so với chi phí xử lý chất thải?
**Ai dùng:** Giám đốc nhà máy, kinh doanh, phòng môi trường

### Mục tiêu phân tích

Đo doanh thu từ phụ phẩm và chi phí xử lý, vận chuyển chất thải, tính đóng góp ròng, để biết phụ phẩm đang là nguồn thu hay gánh nặng, và đâu là cơ hội biến chất thải thành sản phẩm.

### Dữ liệu cần thiết

| Dữ liệu | Mức chi tiết | Nguồn thường gặp |
|---|---|---|
| Khối lượng phụ phẩm, chất thải theo loại | Theo tháng | MES, sổ chất thải nguy hại |
| Giá bán phụ phẩm, khách hàng mua | Theo hợp đồng | CRM, hợp đồng |
| Chi phí xử lý, vận chuyển chất thải | Theo chuyến, hợp đồng | Kế toán, hợp đồng |
| Chất lượng phụ phẩm | Theo lô | LIMS |
| Quy định về chất thải, phụ phẩm | Theo loại | Hồ sơ pháp lý |

### Cách tính

```
Doanh thu phụ phẩm = Σ (Khối lượng phụ phẩm bán × Giá bán)
Chi phí chất thải = Chi phí xử lý + Chi phí vận chuyển + Phí liên quan
Đóng góp ròng = Doanh thu phụ phẩm − Chi phí chất thải
```

Tính theo từng dòng phụ phẩm, chất thải, rồi tổng hợp theo nhà máy.

### Lưu ý khi phân tích

- **Phụ phẩm tồn kho lâu** (ví dụ bãi chứa thạch cao) là nghĩa vụ tiềm ẩn, nên tính chi phí lưu giữ và rủi ro môi trường (PT 19).
- **Giá bán phụ phẩm** thường thấp và biến động; ghi nhận theo giá thực thu sau vận chuyển.
- **Chất thải nguy hại** chỉ được giao cho đơn vị có giấy phép xử lý.

### Định dạng kết quả đầu ra

Biểu đồ thác nước từ doanh thu các phụ phẩm, trừ chi phí xử lý và vận chuyển chất thải, ra đóng góp ròng, giúp thấy phụ phẩm có bù được chi phí hay không. Kèm danh sách thị trường tiềm năng cho từng phụ phẩm.

**Hình mẫu (số giả định):** Phụ phẩm chỉ bù được chi phí chất thải với phần dư mỏng 1,8 tỷ đồng.

### Cách diễn giải kết quả

**Ví dụ minh họa** (nhà máy phân bón, số giả định): bán thạch cao phospho thu 6,4 tỷ đồng và axit loãng thu 2,1 tỷ đồng mỗi năm; chi phí xử lý chất thải 5,3 tỷ đồng và vận chuyển 1,4 tỷ đồng. Đóng góp ròng chỉ 1,8 tỷ đồng.

Phần dư mỏng nên chỉ cần giá phụ phẩm giảm là đóng góp chuyển sang âm; dư địa lớn nhất là nâng chất lượng thạch cao để bán giá cao hơn và giảm chất thải (PT 03).

### Tham chiếu và bối cảnh Việt Nam

- Chưa có số liệu công khai về doanh thu phụ phẩm và chi phí chất thải của doanh nghiệp hóa chất Việt Nam.
- Mức phạt tối đa với tổ chức vi phạm về chất thải có thể lên tới 2 tỷ đồng.[32]

### Bổ sung kỹ thuật 2027

Theo dõi phụ phẩm, chất thải theo mã lô từ nơi phát sinh tới nơi bán hoặc xử lý để có số liệu khối lượng tin cậy.

### Hành động cải thiện chỉ số

1. Lập sổ theo dõi phụ phẩm, chất thải theo mã lô và theo đơn vị nhận.
2. Nâng chất lượng phụ phẩm để vào thị trường có giá cao hơn.
3. Tìm đối tác công nghiệp dùng phụ phẩm làm nguyên liệu.
