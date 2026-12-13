# Quyết định, giả định và câu hỏi mở

## Đã chọn cho bản kế hoạch

| Chủ đề | Quyết định hiện tại | Lý do |
|---|---|---|
| Định vị | Framework adaptive edge + GPU phi tập trung, traffic là ứng dụng đầu tiên | Theo proposal được cung cấp |
| Phạm vi ban đầu | Replay quỹ đạo và dự đoán vị trí tương lai | Có thể xây baseline và benchmark mà không phụ thuộc full video pipeline |
| Chính sách | Local-only, remote-only, fixed-threshold, adaptive | So sánh câu hỏi chính với baseline rõ ràng |
| Remote lỗi/hết budget | Fallback local và ghi lý do, thời gian, chi phí | Giữ chức năng local và phản ánh thất bại |
| Quyền riêng tư | Mặc định không gửi video thô; kiểm tra quyền gửi quỹ đạo | Hạn chế dữ liệu truyền, không mặc định dữ liệu đã ẩn danh |
| Phần mở rộng | Detection/tracking video, VLM, distillation và bản đồ sau MVP | Giảm phụ thuộc và rủi ro compute |

## Cần xác minh trước khi triển khai

| Câu hỏi | Trạng thái | Bằng chứng / quyết định |
|---|---|---|
| Deadline cuộc thi, yêu cầu nộp và quy mô team? | Chưa biết | — |
| Edge device, CPU/GPU, RAM, hệ điều hành và network có sẵn? | Chưa biết | — |
| FLUID chính xác là bản nào, link chính thức, giấy phép và cách truy cập? | Chưa kiểm chứng | — |
| FLUID thực tế có quỹ đạo, video, bản đồ, tín hiệu và nhãn xung đột nào? | Chưa kiểm chứng | — |
| Nếu FLUID không phù hợp, dataset thay thế và giấy phép là gì? | Chưa chọn | — |
| Credit Nosana có được duyệt, giá trị, thời hạn và điều kiện sử dụng? | Chưa xác nhận | — |
| Nosana hỗ trợ dạng job/endpoint nào, queue/startup, giá và GPU thực tế? | Chưa đo | — |
| Local/remote predictor cụ thể, uncertainty, horizon, deadline, policy threshold và mức budget? | Chưa chốt | Chọn theo dữ liệu, thiết bị và validation |
| Có thể đo chi phí, byte và GPU utilization chính xác đến mức nào? | Chưa xác minh | — |

## Nhật ký quyết định

Khi chốt một lựa chọn, ghi ngày, người quyết định, lựa chọn, bằng chứng, phương án thay thế và tác động; cập nhật những tài liệu liên quan. Không đưa thông tin cá nhân hay khóa truy cập vào repository.

| Ngày | Quyết định | Bằng chứng / lý do | Tác động |
|---|---|---|---|
| 13/12/2026 | Khởi tạo kế hoạch MVP dựa trên proposal được cung cấp | Chưa có mã, dữ liệu hay kết quả trong workspace | Cần hoàn tất các bước xác minh trước khi triển khai |
| 13/12/2026 | Xây prototype local với dữ liệu và remote mô phỏng | Chưa có deadline, cấu hình máy hoặc credit Nosana | Có thể kiểm tra luồng demo; chưa chứng minh hiệu quả thực tế hoặc hoàn tất tích hợp Nosana |
