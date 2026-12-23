# Quy ước: định nghĩa, dữ liệu, so sánh, biểu đồ, thuật ngữ

Mục lục: 1 Định nghĩa phải chốt trước khi tính · 2 Kiểm tra dữ liệu · 3 Mã nối dữ liệu từ đơn hàng tới hóa đơn · 4 Hệ thống chứa dữ liệu · 5 Ba loại so sánh · 6 Chọn biểu đồ · 7 Cấp độ dữ liệu và lộ trình 90 ngày · 8 Chỗ đã hiệu chỉnh so với ebook · 9 Thuật ngữ

## 1. Định nghĩa phải chốt trước khi tính

Phần lớn tranh cãi "số của ai đúng" trong doanh nghiệp logistics nằm ở bảng này. Người dùng chưa chốt thì dùng cột mặc định và nói rõ trong câu trả lời.

| Khái niệm | Các cách hiểu đang tồn tại | Mặc định khi chưa chốt | Lệch thế nào nếu nhầm |
|---|---|---|---|
| Giao đúng hạn | So với giờ hẹn đầu tiên hay giờ hẹn đã dời; đúng giờ hay đúng khung giờ; có đòi hỏi đủ hàng không | Theo giờ hẹn đầu tiên, nêu rõ khung giờ (ví dụ ±30 phút); báo thêm con số theo giờ đã dời | Dời giờ hẹn rồi tính là đúng hạn làm tỷ lệ đẹp lên mà khách vẫn phàn nàn |
| Km rỗng | Có hay không tính quãng đường đi lấy hàng; kéo vỏ container rỗng là có hàng hay không | Tính mọi km không có hàng, gồm km đi lấy hàng; km kéo vỏ rỗng tách thành dòng riêng | Vùng cảng có nhiều chiều kéo vỏ rỗng, gộp hay tách cho hai kết luận khác nhau |
| Sản lượng container | Chiếc, TEU, lượt nâng hạ | TEU cho sản lượng, lượt nâng hạ cho năng suất cẩu, chiếc cho giá | Một container 40 feet là 1 chiếc, 1 lượt, 2 TEU |
| Hàng qua cảng | Chỉ cảng biển hay gồm cảng thủy nội địa; hàng trung chuyển đếm một hay hai lần | Ghi phạm vi ngay cạnh số; trung chuyển tách riêng | Năm 2025: khoảng 1,17 tỷ tấn[14] so với khoảng 960 triệu tấn[15] |
| Thị phần phương thức | Theo tấn hay theo tấn.km | Báo cả hai | Đường bộ khoảng 75% theo tấn nhưng chỉ 23,5% theo tấn.km[5] |
| Hệ số chất tải | Theo tấn hay m³; bình quân hai chiều hay từng chiều | Số lớn hơn giữa tấn và m³, tính từng chiều rồi mới gộp | Hàng nhẹ đầy thể tích khi mới đạt một nửa tải trọng |
| Năng lực kho | Thiết kế hay khai thác được | Khai thác được, đã trừ lối đi, khu đệm | Kho báo 85% theo thiết kế có thể đã kín thật |
| Giao thành công lần đầu | Mẫu số là đơn đi giao hay đơn về bưu cục; đơn khách hẹn lại có tính là thất bại | Mẫu số là đơn đã đi giao; đơn khách chủ động đổi lịch tách riêng | Hai bưu cục có cùng hiệu quả nhưng khác tỷ lệ |
| Biên hợp đồng | Biên đóng góp hay biên sau phân bổ chi phí chung | Biên đóng góp: doanh thu trừ chi phí trực tiếp | Phân bổ chi phí chung theo doanh thu làm khách lớn trông lỗ |
| Lưu container và lưu bãi | Hai khoản do hai bên thu: hãng tàu và cảng | Tách riêng, mỗi khoản có số ngày miễn phí riêng | Gộp chung thì không biết đòi ai và dừng đồng hồ nào |
| Năng suất cẩu | Gộp (tính cả giờ dừng) hay thuần; mỗi giờ cẩu hay mỗi giờ tàu | Năng suất gộp mỗi giờ cẩu; năng suất mỗi giờ tàu báo riêng | Ví dụ PT 42: 27,4 lượt mỗi giờ cẩu, 57,5 lượt mỗi giờ tàu ở cảng |
| Thời gian xe tại cảng, kho | Từ lúc xếp hàng ngoài cổng hay từ lúc qua cổng | Từ lúc bắt đầu xếp hàng ngoài cổng | Dữ liệu của cảng thường chỉ có từ cổng vào, bỏ mất phần chờ bên ngoài |
| Tỷ lệ nghỉ việc | Theo kỳ hay quy năm | Quy năm, tách theo thâm niên | 5% một quý là 20% một năm |

## 2. Kiểm tra dữ liệu trước khi tính

1. **Chuyến không nối được**: đếm số chuyến có lệnh điều xe mà không có định vị, hoặc ngược lại. Tỷ lệ này là thước đo đầu tiên về chất lượng dữ liệu, và mọi con số phía sau chỉ đúng cho phần nối được.
2. **Mốc thời gian**: giờ đến trước giờ đi, giờ xác nhận giao dồn vào cuối ca, giờ máy chủ khác múi giờ. Đối chiếu giờ bấm xác nhận với tọa độ lúc bấm.
3. **Đơn vị**: container và TEU lẫn trong một cột, tấn và kg, km theo đồng hồ và km theo bản đồ, USD và đồng.
4. **Giờ hẹn bị ghi đè**: hệ thống chỉ giữ giờ hẹn cuối cùng thì không tính được đúng hạn theo giờ hẹn đầu. Nói rõ giới hạn này thay vì báo một con số đẹp.
5. **Xe thuê ngoài**: thường thiếu định vị. Đừng lấy kết quả của xe nhà làm kết quả của cả mạng lưới.
6. **Trùng và thiếu hóa đơn**: một chuyến hai hóa đơn, phụ phí không gắn được vào container nào, chi phí tháng này của chuyến tháng trước.
7. **Mất dữ liệu cảm biến**: coi là chưa đạt cho tới khi chứng minh được, không tự nội suy cho đẹp.

Báo số dòng bị loại và lý do. Khi thiết kế bảng dữ liệu, giữ mỗi bảng sự kiện ở một mức chi tiết: một dòng cho một chặng của một chuyến, một dòng cho một lượt nâng hạ, một dòng cho một dòng hóa đơn.

## 3. Mã nối dữ liệu từ đơn hàng tới hóa đơn

Lợi thế không nằm ở có nhiều hệ thống mà ở nối được các dấu vết của cùng một lô hàng. Chuỗi khóa tối thiểu:

```text
Khách hàng, hợp đồng (điều khoản giá, mốc giá dầu, ngày hiệu lực)
   → Đơn hàng, mã lô hàng
      → Mã chuyến + mã chặng (xe, lái xe, rơ moóc, nhà vận tải)
      → Số container + số vận đơn (tàu, cảng, tờ khai, ngày dỡ, ngày lấy, ngày trả rỗng)
      → Phiếu nhập, phiếu xuất kho (pallet, vị trí, giờ)
         → Xác nhận giao hàng (giờ, tọa độ, chữ ký)
            → Hóa đơn thu khách, hóa đơn trả nhà vận tải, phụ phí
```

Ba chỗ đứt thường gặp: chuyến điều qua nhóm chat không có mã trong hệ thống; phụ phí nhận theo tháng không ghi số container; một chuyến gom nhiều lô hàng nhưng không ghi cách chia chi phí. Một chuyến chở nhiều lô thì chốt quy tắc phân bổ (theo tấn.km, m³ hoặc số điểm giao) trước khi tính lãi theo khách.

## 4. Hệ thống chứa dữ liệu

Ví dụ phần mềm chỉ để dễ hình dung, không phải khuyến nghị. Ở doanh nghiệp nhỏ, một số "hệ thống" vẫn là bảng tính và nhóm chat điều xe.

| Hệ thống | Viết đầy đủ và vai trò | Dữ liệu điển hình | Ví dụ |
|---|---|---|---|
| TMS | Transportation Management System, quản lý vận tải | Lệnh điều xe, tuyến, cước, trạng thái chuyến | Oracle TM, SAP TM, phần mềm điều vận nội bộ |
| GPS | Global Positioning System, thiết bị giám sát hành trình | Tọa độ, tốc độ, giờ lái, điểm dừng | BA GPS, Vietmap |
| WMS | Warehouse Management System, quản lý kho | Nhập, xuất, vị trí, tồn theo mã hàng | SAP EWM, Infor WMS |
| TOS | Terminal Operating System, khai thác cảng | Lượt nâng hạ, vị trí bãi, giờ cẩu, giờ cổng | Navis N4, CATOS |
| Phần mềm giao nhận | Quản lý lô hàng quốc tế | Vận đơn, đặt chỗ, chi phí theo lô | CargoWise |
| OMS | Order Management System, quản lý đơn hàng, kết nối sàn | Đơn hàng, kênh bán, trạng thái giao, hoàn | Haravan, Sapo, cổng người bán của các sàn |
| Hải quan điện tử | Hệ thống khai báo hải quan | Tờ khai, phân luồng, thời điểm thông quan | VNACCS/VCIS, ECUS |
| EDI, API | Electronic Data Interchange, trao đổi dữ liệu điện tử | Tin nhắn trạng thái, chứng từ điện tử | Cổng kết nối của hãng tàu, cảng |
| ERP, kế toán | Enterprise Resource Planning, hoạch định nguồn lực | Doanh thu, giá vốn, công nợ, tài sản | SAP, Oracle, Odoo, Bravo, MISA |
| CRM | Customer Relationship Management, quản lý khách hàng | Hợp đồng, báo giá, khiếu nại | Salesforce, HubSpot |
| Cảm biến | Thiết bị ghi nhiệt độ, cửa thùng xe | Nhiệt độ theo phút, giờ mở cửa | Data logger |

## 5. Ba loại so sánh

| Loại so sánh | Câu hỏi trả lời | Ví dụ | Bẫy thường gặp |
|---|---|---|---|
| Với chính mình theo thời gian | Đang tốt lên hay xấu đi? | Chi phí mỗi km tháng này so với cùng tháng năm trước, quy về cùng giá dầu | So tháng Tết với tháng thường |
| Với kế hoạch hoặc cam kết | Có đạt điều đã hứa với khách? | Tỷ lệ giao đúng hạn so với cam kết trong hợp đồng | Dời giờ hẹn rồi tính là đúng hạn |
| Với nhóm tương đồng | Ở mức nào so với tuyến, đối thủ? | Năng suất cẩu so với bến cùng cỡ tàu | So bến nước sâu với bến sông |

## 6. Chọn biểu đồ theo câu hỏi

| Câu hỏi của người xem | Loại biểu đồ | Ví dụ |
|---|---|---|
| Nhóm nào cao, nhóm nào thấp? | Thanh ngang xếp hạng, có đường ngưỡng | PT 01, 15, 16, 27, 32, 36 |
| Nguyên nhân nào lớn nhất? | Pareto (cột xếp hạng kèm đường lũy kế) | PT 28, 38 |
| Thay đổi theo thời gian, quy mô thế nào? | Đường, có vùng tô hoặc đường ngưỡng | PT 17, 20, 22, 26, 30, 41 |
| Phần nào tạo ra mức tăng, giảm, mất đi qua từng bước? | Thác nước, phễu | PT 08, 14, 23, 25, 42, 44 |
| Hai chỉ số liên quan nhau ra sao? | Phân tán | PT 09, 37 |
| Cơ cấu gồm những phần nào? | Thanh xếp chồng | PT 03, 05, 13, 29, 35, 43, 45 |
| Trước và sau, hiện có và yêu cầu? | Quả tạ, khung nhỏ trước và sau | PT 04, 07, 10, 12, 18, 33, 39, 40 |
| So các nhóm trên hai chỉ số? | Cột, cột nhóm | PT 06, 11, 21, 24, 34 |
| Nhiều nhóm trên nhiều chỉ số? | Bản đồ nhiệt | PT 02, 19, 31 |

Mỗi biểu đồ một ý, tiêu đề là câu kết luận và ghi luôn thước đo (tấn, tấn.km, TEU, chuyến, đơn). Tách cao điểm khỏi bình quân: trước Tết, trước giờ cắt máng, ngày khuyến mại là lúc mất tiền nhiều nhất. Không đặt hai nguồn khác phạm vi trên cùng một trục.

## 7. Cấp độ dữ liệu và lộ trình 90 ngày

Dùng khi được hỏi "nên bắt đầu từ đâu". Phân loại này là nhận định của tác giả, không phải chuẩn ngành.

| Cấp độ | Đặc điểm | Phân tích nên ưu tiên |
|---|---|---|
| 1. Nền tảng | Điều xe qua nhóm chat, bảng tính; mỗi bộ phận một định nghĩa giao đúng hạn | PT 01, 06, 10, 11, 21, 38: năng lực, chất tải, km rỗng, giờ chờ, biên hợp đồng, sai hóa đơn |
| 2. Chuẩn hóa | Mã lô hàng, mã chuyến nối từ đơn hàng tới hóa đơn; định nghĩa thống nhất; báo cáo theo tuần | Thêm PT 02, 03, 12, 17, 29, 36, 39, 43: nhà vận tải, chặng cuối, vị trí kho, giờ đến, hải quan, lái xe, phụ phí, quay vòng xe |
| 3. Dự báo và tối ưu | Dự báo nhu cầu, tối ưu tuyến, mô phỏng giá cước và gián đoạn | Thêm PT 09, 22, 27, 34, 37, 40, 41, 45: danh mục cước, mô hình kho, gộp khách, chống chịu, phương thức, nối chuyến, cầu bến, cơ cấu hàng |

1. **Ngày 1-30: đi theo một container.** Ngồi cùng điều vận một buổi sáng, theo xe vào cảng, đứng ở cửa kho giờ cao điểm, xem một tờ khai được mở và một hóa đơn cước được duyệt. Vẽ lại cây chỉ số nhóm A và nhóm H cho chính đơn vị mình, ghi rõ mỗi con số nằm ở hệ thống nào và ai ghi.
2. **Ngày 31-60: thống nhất định nghĩa.** Chọn 8-10 chỉ số cốt lõi (thường là PT 01, 02, 06, 10, 11, 21, 38, 39), viết định nghĩa, công thức, phạm vi và kỳ so sánh, rồi xác nhận với điều vận, kho và kế toán. Đặc biệt thống nhất cách tính giao đúng hạn, km rỗng và cách phân bổ chi phí chung cho khách hàng.
3. **Ngày 61-90: trả lời một câu hỏi thật.** Chọn một vấn đề đang được quan tâm, ví dụ một khách hàng lớn có doanh thu tăng nhưng lợi nhuận giảm. Đi xuống cây chỉ số để tìm nguyên nhân, ghép dữ liệu chuyến xe, kho và hóa đơn theo mã lô hàng, trình bày kết quả và hành động đề xuất trước kỳ gia hạn hợp đồng.

**AI trong phân tích logistics.** AI hỗ trợ được ba tầng: phát hiện bất thường (container sắp hết hạn miễn phí, nhiệt độ thùng xe tăng, hóa đơn khác thường), trả lời câu hỏi bằng ngôn ngữ tự nhiên, và gợi ý quyết định (nhà vận tải, ghép chuyến, giờ đến). Nếu điều vận tính giao đúng hạn theo giờ hẹn đã dời còn khách tính theo giờ hẹn đầu, AI sẽ trả lời tự tin nhưng sai. Giá cước và dữ liệu khách hàng là thông tin nhạy cảm, cần kiểm soát ai xem được gì và truy vết được câu trả lời.

## 8. Chỗ đã hiệu chỉnh so với ebook

Sáu chỗ dưới đây trong ebook chưa khớp với chính số liệu hoặc định nghĩa của nó, nên các file ở đây đã sửa. Người dùng đối chiếu với bản PDF sẽ thấy khác.

| Vị trí | Ebook ghi | Đã sửa thành | Vì sao |
|---|---|---|---|
| PT 03 | 16% số đơn vùng xa phải đi giao từ hai lần trở lên | 16% chỉ giao được ở lần sau; cộng 13% hoàn về là 29% không thành công ở lần đầu | Ví dụ ghi giao được lần đầu 71%, và đơn hoàn cũng đã đi giao |
| PT 20 | So chi phí mỗi km có hàng là loại được ảnh hưởng giá dầu | Phải quy thêm hai kỳ về cùng một mức giá dầu | Chi phí mỗi km vẫn chứa nhiên liệu |
| PT 21, nhóm D | Tỷ lệ chuyển giá | Tỷ lệ thu hồi nhiên liệu từ khách | "Chuyển giá" dễ hiểu nhầm sang giao dịch liên kết trong thuế |
| PT 39 | Một công thức số ngày vượt miễn phí | Hai công thức: lưu container và lưu bãi | Hai khoản do hai bên thu, bắt đầu và kết thúc ở mốc khác nhau |
| PT 42 | So 27,4 lượt mỗi giờ cẩu với 57,5 lượt mỗi giờ tàu | Thêm mốc cùng đơn vị: 82,1 lượt mỗi giờ cho cả ba cẩu | Hai mẫu số khác nhau nên không so trực tiếp được |
| Cây nhóm B | Năng lực cửa kho × tốc độ luân chuyển | Hai khâu cùng giới hạn, khâu chậm hơn quyết định | Hai khâu nối tiếp không nhân với nhau |

## 9. Thuật ngữ

| Thuật ngữ | Tên đầy đủ | Giải thích |
|---|---|---|
| 3PL, 4PL | Third-Party, Fourth-Party Logistics | Logistics thuê ngoài; điều phối logistics thay khách hàng |
| AEO | Authorized Economic Operator | Doanh nghiệp ưu tiên hải quan |
| AIS | Automatic Identification System | Hệ thống nhận dạng, định vị tàu tự động |
| API | Application Programming Interface | Giao diện lập trình ứng dụng |
| CPPI | Container Port Performance Index | Chỉ số hiệu suất cảng container |
| C-TPAT | Customs-Trade Partnership Against Terrorism | Chương trình đối tác hải quan, thương mại chống khủng bố của Hoa Kỳ |
| Cắt máng | Cut-off time | Hạn chót container phải vào cảng để kịp chuyến tàu |
| Dời chuyến | Rollover | Container đã xác nhận chỗ nhưng bị đẩy sang tàu sau |
| Đảo container | Rehandle | Dời container khác để lấy container cần giao |
| ETA | Estimated Time of Arrival | Giờ đến dự kiến |
| GDP | Gross Domestic Product | Tổng sản phẩm trong nước |
| JIT | Just-In-Time | Giao hàng đúng thời điểm sản xuất cần |
| LPI | Logistics Performance Index | Chỉ số hiệu quả logistics của Ngân hàng Thế giới |
| Lưu bãi | Demurrage, storage | Phí khi container nằm trong cảng quá số ngày miễn phí |
| Lưu container | Detention | Phí khi giữ vỏ container của hãng tàu ngoài cảng quá số ngày miễn phí |
| NMFC | National Motor Freight Classification | Bảng phân hạng hàng hóa đường bộ của Hoa Kỳ |
| NVOCC | Non-Vessel Operating Common Carrier | Bên bán cước đường biển không sở hữu tàu |
| Pallet dùng chung | Pallet pooling | Nhiều doanh nghiệp thuê, dùng chung một đội pallet |
| RFID | Radio Frequency Identification | Nhận dạng bằng tần số vô tuyến |
| ROI | Return on Investment | Tỷ suất lợi nhuận trên vốn đầu tư |
| SKU | Stock Keeping Unit | Mã hàng, đơn vị lưu kho |
| TEU | Twenty-foot Equivalent Unit | Đơn vị quy đổi tương đương container 20 feet |
| WCI | World Container Index | Chỉ số cước container thế giới của Drewry |

Cách gọi "lưu bãi", "lưu container" và tên tiếng Anh khác nhau giữa các hãng tàu và cảng; luôn đọc định nghĩa trong hợp đồng hoặc biểu phí trước khi đối chiếu.

## Nguồn

- [5] [Bộ Công Thương: Báo cáo Logistics Việt Nam 2025 (bản lưu tại Proship)](https://proship.vn/wp-content/uploads/2026/03/Bao-cao-Logistics-Viet-Nam-2025.pdf)
- [14] [Báo Chính phủ: Hàng hóa qua cảng biển tăng mạnh năm 2025](https://baochinhphu.vn/hang-hoa-qua-cang-bien-tang-manh-100-thu-tuc-hanh-chinh-duoc-lam-online-102251224220645014.htm)
- [15] [Dân Việt: Hàng hóa qua cảng biển tăng vọt](https://danviet.vn/hang-hoa-qua-cang-bien-tang-vot-viet-nam-co-toc-do-tang-truong-cao-trong-khu-vuc-d1428674.html)
