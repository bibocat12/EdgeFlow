# Nosana và ngân sách

## Giả định cần xác nhận

Proposal dự kiến **$70 credit** và GPU NVIDIA từ 24 GB VRAM. Số credit thực nhận, thời hạn, workload được phép, phương thức thanh toán, giá, vùng/kết nối và tài nguyên khả dụng chưa được xác nhận. Các con số dưới đây là kế hoạch, không phải số dư hay giá đã kiểm chứng. Trước khi chạy, kiểm tra tài liệu Nosana hiện hành, điều kiện credit và báo giá trên thị trường.

## Phân bổ đề xuất trong proposal

| Hạng mục | Tỷ lệ | Trần dự kiến |
|---|---:|---:|
| Training | 35% | $24,50 |
| Distillation và optimization | 25% | $17,50 |
| VLM inference | 20% | $14,00 |
| Thực nghiệm router | 15% | $10,50 |
| Demo và validation | 5% | $3,50 |
| **Tổng** | **100%** | **$70,00** |

Đây là phương án cấp cao từ proposal, không phải yêu cầu phải tiêu hết. MVP ưu tiên một job smoke test, benchmark và demo; chỉ dùng training, distillation hoặc VLM nếu đã có dữ liệu, thời gian và chi phí phù hợp. Ghi mọi điều chỉnh phân bổ trước khi chạy; tổng trần không vượt credit thực nhận và không tự giả định credit bao phủ mọi chi phí.

## Quy trình trước mỗi job

1. Ghi mục đích, container/model/version, input/output, cấu hình GPU, giá và cách tính phí, giới hạn runtime, số lần thử và người chịu trách nhiệm.
2. Ước tính `chi phí tối đa = giá theo giờ × thời gian tối đa tính phí × số job/replica`, cộng startup, mức làm tròn, retry và khoản phí khác nếu áp dụng. Đây là dự toán, không phải bảo đảm; xác nhận cách hủy và tính phí thực tế.
3. Đối chiếu số dư, hạn mức hạng mục và ngân sách còn lại; giữ giới hạn đồng thời và thời gian phù hợp với cơ chế thực tế của Nosana. Không đặt lệnh hoặc cấu hình cụ thể cho đến khi kiểm tra tài liệu hiện hành.
4. Chạy input nhỏ; ghi job ID, queue/start/end, trạng thái và chi phí. Xác nhận output tải về được, không chứa credential hay dữ liệu bị cấm.
5. Dừng mở job mới khi đạt trần hoặc không còn đủ chi phí dự kiến; ghi cả job thất bại và retry. Nếu không có hard spending cap từ nhà cung cấp, theo dõi thủ công và không coi guard ứng dụng là bảo đảm chống vượt phí.

## Nhật ký chi phí

| Ngày | Job / mục đích | Giá và đơn vị | Thời gian tính phí | Dự toán | Chi phí thực | Trạng thái | Ngân sách còn lại |
|---|---|---|---|---|---|---|---|
| Chưa chạy | — | — | — | — | — | — | Chưa xác nhận |

## Cổng kiểm chứng tích hợp

- [ ] Xác nhận tài khoản, credit, thời hạn, điều kiện và giá hiện tại.
- [ ] Xác nhận cơ chế submit, nhận output, timeout/hủy và môi trường runtime bằng tài liệu hiện hành.
- [ ] Chạy một job GPU nhỏ, ghi log, thời gian xếp hàng/khởi động, chi phí và cách tái lập.
- [ ] Kiểm tra có hỗ trợ request tương tác hay chỉ job/batch; chọn kiến trúc phù hợp với số đo.
- [ ] Chạy thử lỗi/timeout và kiểm tra việc tính phí; không gửi dữ liệu không có quyền xử lý.

Nếu không thể chạy Nosana, vẫn có thể hoàn thiện benchmark local hoặc mô phỏng để phát triển, nhưng phải báo rõ thiếu kiểm chứng trên Nosana và không coi cam kết triển khai đã hoàn tất.
