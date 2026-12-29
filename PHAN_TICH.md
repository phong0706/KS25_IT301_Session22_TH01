# Phân tích và thiết kế: tra cứu kho trang sức PNJ

## 1. Input / Output
- **Xem kho**: Không input, output danh sách `vị trí. mã | tên`.
- **Tra mã**: Input mã (string), output thông báo tìm thấy hoặc không, kèm số lần xét.
- **Thêm sản phẩm**: Input mã và tên, output xác nhận thêm thành công hoặc thông báo lỗi.

## 2. Luồng chương trình
- Khởi tạo danh sách `items`.
- Vòng lặp `while True` hiển thị menu.
- Dùng `try-except` để bắt các `ValueError` từ hàm nghiệp vụ và in ra thông báo lỗi theo định dạng yêu cầu.

## 3. Tìm kiếm nhị phân
- **Giải thuật**: 
  1. `lo = 0`, `hi = len - 1`.
  2. `while lo <= hi`:
     - `mid = (lo + hi) // 2`.
     - Nếu `items[mid] == target`, trả về `mid`.
     - Nếu `items[mid] < target`, `lo = mid + 1`.
     - Nếu `items[mid] > target`, `hi = mid - 1`.
- **Chạy tay (PNJ1020)**:
  - `[0, 6]`, `mid=3` (PNJ1017 < PNJ1020) -> `lo=4`.
  - `[4, 6]`, `mid=5` (PNJ1026 > PNJ1020) -> `hi=4`.
  - `[4, 4]`, `mid=4` (PNJ1021 > PNJ1020) -> `hi=3`.
  - `lo > hi` (4 > 3), dừng, trả về `None`.

## 4. Vì sao `lo <= hi`
- Nếu dùng `lo < hi`, vòng lặp sẽ dừng khi `lo == hi`, bỏ qua phần tử cuối cùng còn lại. Điều kiện `lo <= hi` đảm bảo kiểm tra cả trường hợp đoạn chỉ còn 1 phần tử. Vòng lặp luôn dừng vì sau mỗi bước, khoảng cách `hi - lo` giảm ít nhất một nửa.

## 5. Số lần xét và Big-O
- **Số lần xét**: Tối đa $\lceil \log_2(n) \rceil$. Với 9000 mã, $\log_2(9000) \approx 13.1$, nên tối đa 14 lần xét.
- **Big-O**:
  - Tra cứu: $O(\log n)$.
  - Thêm: $O(\log n)$ để tìm vị trí + $O(n)$ để chèn vào list (dịch chuyển phần tử).