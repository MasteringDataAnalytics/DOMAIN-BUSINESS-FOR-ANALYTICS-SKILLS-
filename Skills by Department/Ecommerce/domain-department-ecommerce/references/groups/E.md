# Nhóm E. Đa sàn và phí sàn

**Câu hỏi lớn**: Mỗi sàn đang lấy đi bao nhiêu trên một đồng doanh thu, và bán ở đâu thì thực sự có lãi?

Bốn phân tích trong nhóm này giúp người bán quản trị mối quan hệ với các sàn: đo tổng phí thực tế mỗi sàn lấy đi, so lãi giữa các sàn và kênh riêng, mô phỏng tác động mỗi khi sàn đổi biểu phí, và theo dõi điểm sức khỏe gian hàng, thứ quyết định khả năng hiển thị. Trong thị trường mà hai sàn chiếm khoảng 98% thị phần, đây là nhóm quyết định biên lợi nhuận của người bán.

Phân tích trong nhóm: [PT 17 Take rate thực tế theo sàn](../pt/PT17.md) · [PT 18 So sánh lãi theo sàn và kênh riêng](../pt/PT18.md) · [PT 19 Mô phỏng tác động thay đổi biểu phí](../pt/PT19.md) · [PT 20 Điểm sức khỏe gian hàng](../pt/PT20.md)

## Cây chỉ số

Ký hiệu trên nhánh: × nhân, + cộng, − trừ, ÷ chia.

```text
Lãi đóng góp, theo sàn, PT 18
     Doanh thu ròng (trên sàn)
        GMV trên sàn (nhóm B)
      × 1 − take rate (PT 17)
   − Giá vốn, giao, kho (nhóm F, G, J)

Yếu tố bao quanh: Thay đổi biểu phí (PT 19) · Sức khỏe gian hàng (PT 20: hiển thị, phạt)
```

## Đọc cây này thế nào

Gốc của cây là **lãi đóng góp theo sàn** (PT 18). Chỉ số này bằng **doanh thu ròng trên sàn − giá vốn và chi phí vận hành**. Doanh thu ròng trên sàn bằng **GMV trên sàn × (1 − take rate)**, trong đó take rate là tổng phí sàn, quảng cáo và hoa hồng chia cho GMV (PT 17). Hai yếu tố bao quanh là thay đổi biểu phí (PT 19), thứ làm take rate nhảy bậc, và sức khỏe gian hàng (PT 20), thứ quyết định GMV có được sàn hiển thị hay không.

**Ví dụ truy vết (minh họa).** Lãi đóng góp trên TikTok Shop của Công ty Thương mại điện tử Minh Họa tháng 6 giảm 0,4 tỷ đồng dù GMV tăng 10%. Đi xuống cây, take rate tăng từ 28% lên 32% sau đợt điều chỉnh phí giao dịch và hoa hồng tháng 5. Phần còn lại do điểm vi phạm tăng làm gian hàng mất một số suất hiển thị miễn phí, buộc tăng quảng cáo. Kết luận: cần mô phỏng biểu phí mới cho từng ngành hàng (PT 19) và xử lý điểm vi phạm (PT 20) trước khi đổ thêm ngân sách.
