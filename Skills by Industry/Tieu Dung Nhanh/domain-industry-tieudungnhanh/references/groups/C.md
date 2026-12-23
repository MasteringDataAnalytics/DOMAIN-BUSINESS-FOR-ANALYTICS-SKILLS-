# Nhóm C: Vận hành và chuỗi cung ứng

**Câu hỏi lớn của nhóm:** Đưa một thùng hàng từ nguyên liệu tới kệ hàng tốn bao nhiêu, mất bao nhiêu trên đường đi, và truy ngược được tới đâu khi có sự cố?

## Tổng quan nhóm Vận hành và chuỗi cung ứng

Mười một phân tích trong nhóm này đi theo dòng hàng: danh mục SKU có quá phức tạp không, mạng lưới kho và vận tải đã tối ưu chưa, nên tự sản xuất hay thuê gia công, nguyên liệu nào đẩy giá vốn lên, sản phẩm đã có mặt ở từng vùng chưa, hàng ngắn ngày mất bao nhiêu trên đường, tồn kho quay nhanh tới đâu, nhà phân phối làm việc ra sao, và khi có sự cố chất lượng thì truy xuất, thu hồi nhanh đến đâu. Đây là nhóm quyết định giá vốn giao tận điểm bán và độ tin cậy của thương hiệu.

**Trong phần này**

1. PT 23. Cơ cấu sản phẩm và tinh gọn SKU
2. PT 24. Hiệu quả chuỗi cung ứng và mạng lưới phân phối
3. PT 25. Đánh giá gia công và đóng gói thuê
4. PT 26. Chi phí nguồn cung và nguyên liệu
5. PT 27. Mức thâm nhập thị trường theo vùng và địa phương
6. PT 28. Quản lý hạn dùng và độ tươi trong chuỗi cung ứng
7. PT 29. Truy xuất nguồn gốc và minh bạch toàn chuỗi
8. PT 30. Vòng quay tồn kho và tối ưu hạn sử dụng
9. PT 31. Hiệu quả nhà phân phối và đại lý bán sỉ
10. PT 32. Biên nhà phân phối và xung đột kênh
11. PT 33. Thu hồi sản phẩm và kiểm soát chất lượng

## Cây chỉ số của nhóm

- Giá vốn giao tận (điểm bán, mỗi thùng)
  - Giá thành sản xuất
    - Nguyên liệu, bao bì (PT 26)
    - + Gia công, chuyển đổi (PT 25)
  - + Chi phí phân phối
    - Kho, vận chuyển (PT 24)
    - + Biên nhà phân phối (PT 31, 32)
  - + Tổn thất, hủy hàng
    - Cận hạn, quá hạn (PT 28, 30)
    - + Lỗi, thu hồi (PT 33)

Chỉ số bao quanh cây (không nằm trực tiếp trong công thức nhưng kéo các nhánh lên xuống): Số SKU (PT 23); Độ phủ theo vùng (PT 27); Truy xuất lô (PT 29).

### Đọc cây chỉ số này thế nào

Gốc của cây là **giá vốn giao tận điểm bán cho mỗi thùng hàng**, tức toàn bộ chi phí để một thùng hàng từ nguyên liệu tới được kệ. Chỉ số này bằng **giá thành sản xuất + chi phí phân phối + tổn thất, hủy hàng**. Giá thành sản xuất gồm nguyên liệu, bao bì (PT 26) và chi phí gia công, chuyển đổi (PT 25). Chi phí phân phối gồm kho, vận chuyển (PT 24) và biên trả cho nhà phân phối (PT 31, 32). Tổn thất gồm hàng cận hạn, quá hạn (PT 28, 30) và hàng lỗi, thu hồi (PT 33). Ba chỉ số bao quanh cây là số SKU, độ phủ theo vùng và khả năng truy xuất lô: chúng không nằm trong công thức nhưng quyết định chi phí sẽ phình ra hay thu gọn khi doanh nghiệp mở rộng.

**Ví dụ truy vết (minh họa).** Giá vốn giao tận điểm bán của sữa chua Mây tăng từ 182 lên 191 nghìn đồng mỗi thùng trong quý III. Đi xuống cây, giá thành sản xuất tăng 3 nghìn đồng do sữa bột nguyên liệu tăng giá, chi phí phân phối tăng 2 nghìn đồng, còn tổn thất tăng 4 nghìn đồng. Tách nhánh tổn thất, phần lớn đến từ hàng cận hạn tại kho nhà phân phối miền Trung sau khi mở thêm tuyến giao mới với tần suất thấp. Kết luận: việc cần làm trước là tăng tần suất giao, giảm lượng tồn mỗi lần ở tuyến mới (PT 28, 30), không phải đàm phán lại giá sữa bột.

## Dữ liệu của nhóm nằm ở đâu

| Hệ thống, nguồn | Dùng cho |
|---|---|
| ERP, giá vốn theo SKU | PT 23, PT 25 |
| WMS, tồn kho | PT 23, PT 24, PT 29, PT 30 |
| MES, sản xuất | PT 23, PT 28, PT 29, PT 33 |
| DMS, nhà phân phối | PT 23, PT 27, PT 29, PT 31, PT 32 |
| Hồ sơ quản lý ngành hàng | PT 23 |
| TMS, WMS, kế toán | PT 24 |
| TMS, vận tải | PT 24 |
| DMS, đơn hàng | PT 24, PT 31 |
| Hồ sơ mạng lưới | PT 24 |
| ERP, hợp đồng gia công | PT 25 |
| ERP, mua hàng | PT 25, PT 26, PT 29 |
| LIMS, kiểm nghiệm | PT 25, PT 33 |
| Báo cáo của đối tác sản xuất gia công | PT 25 |
| ERP, định mức | PT 26 |
| Giá thị trường, GDT, tỷ giá | PT 26 |
| ERP, kiểm nghiệm | PT 26 |
| Hợp đồng mua hàng | PT 26 |
| Khảo sát điểm bán, NielsenIQ | PT 27 |
| Thống kê, Cục Thống kê | PT 27 |
| NielsenIQ | PT 27 |
| WMS, data logger nhiệt độ | PT 28 |
| WMS, DMS | PT 28 |
| Dữ liệu POS của nhà bán lẻ, DMS | PT 28 |
| Truy xuất, mã lô | PT 29, PT 33 |
| ERP, giá vốn | PT 30 |
| Dự báo, kế hoạch cung ứng | PT 30 |
| Hợp đồng thương mại | PT 30 |
| DMS, tồn kho | PT 31 |
| TPM, khuyến mại | PT 31 |
| ERP, hợp đồng thương mại | PT 32 |
| Khảo sát giá tại điểm bán, sàn thương mại điện tử | PT 32 |
| Báo cáo của nhà phân phối | PT 32 |
| CRM, sổ khiếu nại | PT 33 |
| Kế toán | PT 33 |
