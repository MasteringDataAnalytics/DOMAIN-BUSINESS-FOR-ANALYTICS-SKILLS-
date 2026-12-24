# Nhóm D. Chất lượng và tỷ lệ đạt

**Câu hỏi lớn**: Lỗi sinh ra ở đâu, có lọt tới khách hàng không, và mỗi lỗi tốn bao nhiêu tiền?

Chất lượng trong điện tử được đo bằng phần triệu, và một lỗi hàn nhỏ có thể khiến cả lô hàng bị trả về. Sáu phân tích trong nhóm này đi từ nơi lỗi sinh ra, qua lưới kiểm tra, tới khách hàng, rồi quy tất cả thành tiền. Đây cũng là nhóm có nhiều dữ liệu nhất và nhiều cơ hội nhất cho người làm phân tích.

Phân tích trong nhóm: [PT 17 Tỷ lệ đạt lần đầu và tỷ lệ đạt suốt chuỗi](../pt/PT17.md) · [PT 18 Phân loại lỗi và số lỗi trên một triệu cơ hội](../pt/PT18.md) · [PT 19 Năng lực quá trình và kiểm soát thống kê](../pt/PT19.md) · [PT 20 Lỗi tới khách hàng và hàng trả về](../pt/PT20.md) · [PT 21 Chi phí chất lượng kém](../pt/PT21.md) · [PT 22 Hiệu quả của lưới kiểm tra](../pt/PT22.md)

## Cây chỉ số

Ký hiệu trên nhánh: + cộng. Các nhánh con là yếu tố tác động.

```text
Chi phí chất lượng kém (PT 21)
     Lỗi trong nhà máy
        Tỷ lệ đạt lần đầu (PT 17)
        Loại lỗi (PT 18)
        Năng lực quá trình (PT 19)
   + Lỗi tới khách hàng (PT 20)
        Hiệu quả kiểm tra (PT 22)
        Hàng trả về (PT 20)
```

## Đọc cây này thế nào

Gốc của cây là **chi phí chất lượng kém** (PT 21), cộng từ hai nhánh: lỗi phát hiện trong nhà máy và lỗi lọt tới khách hàng. Nhánh trong nhà máy phụ thuộc vào tỷ lệ đạt lần đầu (PT 17), loại lỗi (PT 18) và năng lực của quá trình (PT 19). Nhánh khách hàng phụ thuộc vào hiệu quả của lưới kiểm tra (PT 22) và được đo bằng số lỗi trên một triệu sản phẩm đã giao (PT 20). Cùng một lỗi, phát hiện càng muộn thì chi phí xử lý càng lớn.

**Ví dụ truy vết (minh họa).** Chi phí chất lượng kém của Công ty Điện tử Minh Họa tăng từ 4,2 lên 5,8 tỷ đồng mỗi tháng, tương ứng từ 2,1% lên 2,9% doanh thu. Trong mức tăng 1,6 tỷ, sửa chữa tăng 0,5 tỷ, phế phẩm tăng 0,3 tỷ và hàng trả về tăng 0,8 tỷ. Một nửa mức tăng nằm ở khách hàng, nên đội phân tích đi xuống nhánh kiểm tra trước: phần lớn hàng trả về đi qua máy kiểm tra quang học số 3, và chạy bo mẫu có lỗi biết trước xác nhận máy này bỏ sót lỗi thiếu thiếc sau khi đổi chương trình. Kết luận: việc cần làm là sửa chương trình của máy số 3 và lọc lại hàng đã giao (PT 20, 22), song song với chỉnh máy in kem hàn (PT 19).
