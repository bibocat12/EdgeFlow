# Backlog triển khai

Các mục dưới đây mô tả công việc hướng tới MVP với dữ liệu và hạ tầng thực; chưa mục nào được coi là hoàn thành. Đã có prototype local với dữ liệu và remote mô phỏng để kiểm tra luồng EF-05–10, nhưng chưa đáp ứng các tiêu chí về dữ liệu thật và Nosana. Ưu tiên theo thứ tự; không bắt đầu các mục phụ thuộc khi cổng trước chưa đạt. Ước lượng là ngày làm việc cho một người và có thể điều chỉnh sau khảo sát.

| ID | Ưu tiên | Công việc | Phụ thuộc | Xong khi | Ước lượng |
|---|---|---|---|---|---:|
| EF-01 | P0 | Ghi deadline, thiết bị, thành viên, giới hạn credit và điều kiện cuộc thi | — | Các thông tin biết được ghi vào quyết định; điều còn thiếu được đánh dấu | 0,5 ngày |
| EF-02 | P0 | Xác minh nguồn FLUID, giấy phép, schema, nhãn, tọa độ và split | — | Mở được mẫu và ghi bằng chứng; có phương án dữ liệu thay thế nếu không đạt | 1–2 ngày |
| EF-03 | P0 | Khảo sát Nosana: workload, gửi/nhận kết quả, giá, quota, timeout | EF-01 | Job nhỏ hoàn thành, có chi phí, queue/startup time và lệnh tái lập | 1–2 ngày |
| EF-04 | P0 | Chốt nhiệm vụ, horizon, dữ liệu, tiêu chí và phương thức remote | EF-02, EF-03 | Điền quyết định trong tài liệu; có phương án khi remote chỉ hỗ trợ batch | 0,5 ngày |
| EF-05 | P0 | Tạo adapter dữ liệu, kiểm tra đơn vị và split | EF-04 | Một cảnh phát lại được; train/validation/test không trùng cảnh hoặc khoảng thời gian | 2–3 ngày |
| EF-06 | P0 | Xây local predictor và uncertainty baseline | EF-05 | Dự đoán có thể lặp lại; sai số và cách tính uncertainty được mô tả | 1–2 ngày |
| EF-07 | P0 | Tạo remote predictor/adapter phù hợp khả năng thực tế | EF-03, EF-05 | Cùng schema với local; có smoke test thực và ghi phiên bản | 2–3 ngày |
| EF-08 | P0 | Router với bốn policy, timeout, fallback và budget guard | EF-06, EF-07 | Kiểm thử cả remote lỗi và hết ngân sách; log được quyết định | 2–3 ngày |
| EF-09 | P0 | Bộ chạy thực nghiệm và thu thập chỉ số | EF-08 | Cùng danh sách yêu cầu chạy qua bốn policy và xuất trace/summary | 2–3 ngày |
| EF-10 | P1 | Demo replay và bảng kết quả | EF-09 | Xem được một cảnh, dự đoán, route, trạng thái và chi phí; ghi rõ replay | 2–3 ngày |
| EF-11 | P0 | Chạy test cố định và viết báo cáo | EF-09 | Lưu config, kết quả, giới hạn, chênh lệch so baseline và thất bại | 2–3 ngày |
| EF-12 | P1 | Tài liệu setup, chạy lại và bàn giao | EF-10, EF-11 | Người khác có thể làm theo với dữ liệu/credential hợp lệ | 1–2 ngày |
| EF-13 | P2 | Cân nhắc detector/tracker, distillation, VLM, bản đồ | Sau MVP | Có đề xuất riêng, nguồn lực và tiêu chí trước khi bắt đầu | Chưa ước lượng |

## Thứ tự làm việc ngay

1. Hoàn tất EF-01 đến EF-03, ghi link nguồn thực tế và kết quả smoke test vào [quyết định](06-decisions.md).
2. Chốt EF-04. Với Nosana chỉ chạy batch, không thiết kế UI phụ thuộc response tương tác trực tiếp; dùng kết quả batch hoặc mô phỏng có nhãn.
3. Làm EF-05–09 trước khi mở rộng UI; chạy EF-10 và EF-11 theo nguồn lực có sẵn.

## Definition of Done cho mỗi mục

Có thay đổi được lưu, cách chạy/kiểm tra và kết quả hoặc bằng chứng được ghi lại; các giả định và lỗi còn lại được cập nhật. Đối với code, thêm kiểm thử tập trung vào hành vi quan trọng như split, policy, timeout và tính ngân sách.
