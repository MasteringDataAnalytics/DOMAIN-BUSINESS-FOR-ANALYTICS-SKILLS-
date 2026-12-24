# Nhóm F. Chuỗi cung ứng, xuất xứ và thuế quan

**Câu hỏi lớn**: Nếu một nhà cung cấp ngừng giao hoặc thuế tăng ngày mai, doanh nghiệp mất gì và ở mã hàng nào?

Bốn phân tích trong nhóm này xử lý rủi ro đến từ bên ngoài nhà máy: phụ thuộc một nguồn linh kiện, nhà cung cấp giao kém, sản phẩm chưa đủ điều kiện xuất xứ và thuế nhập khẩu thay đổi. Dữ liệu cho nhóm này nằm rải ở mua hàng, thiết kế, hải quan và tài chính, nên giá trị lớn nhất của người phân tích là nối chúng theo từng mã hàng.

Phân tích trong nhóm: [PT 28 Mức độ phụ thuộc nguồn linh kiện](../pt/PT28.md) · [PT 29 Bảng điểm nhà cung cấp](../pt/PT29.md) · [PT 30 Hàm lượng giá trị khu vực và rủi ro xuất xứ](../pt/PT30.md) · [PT 31 Mô phỏng tác động của thuế quan](../pt/PT31.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng.

```text
Chi phí cung ứng mỗi sản phẩm
     Giá mua (PT 32, nhóm G)
   + Chi phí gián đoạn
        Tập trung nguồn (PT 28)
        Năng lực nhà cung cấp (PT 29)
   + Thuế nhập khẩu
        Trị giá tính thuế (PT 31)
      × Thuế suất, xuất xứ (PT 30, 31)
```

## Đọc cây này thế nào

Gốc của cây là **chi phí chuỗi cung ứng trên mỗi sản phẩm giao tới khách hàng**, gồm giá mua, chi phí gián đoạn và thuế. Giá mua được phân tích sâu ở nhóm G (PT 32). Chi phí gián đoạn bằng xác suất một nguồn gặp sự cố nhân với thiệt hại, phụ thuộc mức tập trung nguồn (PT 28) và năng lực của nhà cung cấp (PT 29). Thuế bằng trị giá tính thuế nhân với thuế suất (PT 31), và thuế suất lại phụ thuộc xuất xứ của sản phẩm (PT 30).

**Ví dụ truy vết (minh họa).** Chi phí chuỗi cung ứng của loa thông minh thuộc Công ty Điện tử Minh Họa tăng 9,3 USD trên mỗi sản phẩm giá 100 USD. Tách theo cây, giá mua linh kiện tăng 1,5 USD, vận chuyển đường không vì thiếu linh kiện tăng 0,8 USD và thuế nhập khẩu tại Hoa Kỳ thêm 7,0 USD, do 56% sản lượng giao sang Hoa Kỳ, chịu mức 12,5% (giả định loa không được miễn trừ). Thuế chiếm ba phần tư mức tăng. Kết luận: ưu tiên là đàm phán chia sẻ thuế với khách hàng và rà cơ cấu thị trường (PT 31), rồi mới tới giá linh kiện.
