# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | ChatGPT | Điền link cuộc trò chuyện thực tế | FR-05, FR-06, FR-07 |
| 2 | ChatGPT | Điền link cuộc trò chuyện thực tế | FR-08, FR-09, FR-10 |
| 3 | ChatGPT | Điền link cuộc trò chuyện thực tế | FR-11, PHAN_TICH.md |

## 2. Giữ – sửa – loại bỏ

| Hàm | Quyết định | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | kWh: 10, 20, 30 → tổng 60 | Kết quả đúng, duyệt một lần |
| ai_bo_phien_xong | Loại bỏ bản gốc, thay bằng bản sửa | Hai phiên liên tiếp có trạng thái xong | Xóa phần tử khi đang duyệt có thể bỏ sót phần tử |
| ai_dem_luot | Giữ nếu dữ liệu hợp lệ, cân nhắc tối ưu | 51K-111.11 xuất hiện 2 lần, 51K-222.22 xuất hiện 1 lần | Kết quả đúng nhưng độ phức tạp O(n²) |

## 3. Kiểm chứng mã AI

Trường hợp kiểm chứng hàm ai_bo_phien_xong:

Dữ liệu đầu vào:

- Phiên 1: trạng thái xong.
- Phiên 2: trạng thái xong.
- Phiên 3: trạng thái dang_sac.

Kết quả mong muốn: chỉ còn phiên 3.

Lỗi phát hiện: hàm ban đầu sử dụng remove() ngay trong lúc duyệt danh sách. Khi xóa một phần tử, vị trí các phần tử phía sau thay đổi, dẫn đến có thể bỏ qua phần tử tiếp theo.

Cách sửa: tạo danh sách mới, duyệt danh sách ban đầu một lần và chỉ thêm những phiên có trạng thái khác xong.