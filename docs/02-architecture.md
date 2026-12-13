# Kiến trúc kỹ thuật dự kiến

```mermaid
flowchart LR
  D[Dữ liệu giao thông ghi sẵn] --> R[Replay và chuẩn hóa]
  R --> L[Inference local]
  L --> Q[Router: chất lượng, deadline, ngân sách]
  Q -->|local hoặc fallback| O[Kết quả và log]
  Q -->|yêu cầu remote phù hợp| G[Adapter remote / job Nosana]
  G --> O
  O --> E[Benchmark và dashboard]
```

## Các thành phần

1. **Dataset adapter:** đọc dữ liệu hợp lệ, chuẩn hóa hệ tọa độ, timestamp, ID và các khoảng lịch sử. Lưu nguồn, giấy phép, đơn vị, frame rate và phép chuyển đổi.
2. **Replay:** lần lượt tạo yêu cầu từ cùng một danh sách cố định; điều kiện mạng giả lập có seed và được ghi lại. Mỗi chính sách nhận cùng yêu cầu và cùng thông tin có sẵn tại thời điểm ra quyết định.
3. **Local predictor:** nhận lịch sử quan sát, dự đoán vị trí tương lai và độ bất định được định nghĩa rõ. Bắt đầu với baseline đơn giản có thể lặp lại trước khi chọn mô hình học sâu.
4. **Router:** so sánh độ bất định, ước tính thời gian hoàn thành và chi phí với ngưỡng và ngân sách còn lại; chọn local hoặc remote. Tham số được chọn trên validation, khóa trước test.
5. **Remote adapter:** đóng gói payload tối thiểu và ánh xạ kết quả về schema chung. Kiểm chứng trước xem Nosana hỗ trợ batch job, endpoint hay hình thức khác. Nếu chỉ có batch, đo throughput và thời gian hoàn tất job; mô phỏng độ trễ request riêng và không mô tả là số đo Nosana trực tiếp.
6. **Recorder và dashboard:** lưu cả quyết định, dự đoán, sai số, byte, thời gian, chi phí và lỗi; dashboard đọc kết quả đã lưu. Chọn FastAPI và giao diện web nhẹ khi bắt đầu triển khai; Next.js, MapLibre và PostGIS chỉ thêm khi có nhu cầu cụ thể.

## Hợp đồng dữ liệu đề xuất

Đây là schema thiết kế, không khẳng định dataset gốc có các trường tương ứng.

| Đối tượng | Trường tối thiểu |
|---|---|
| Observation | `scene_id`, `timestamp_ms`, `agent_id`, `x`, `y`, `coordinate_system`, `unit` |
| Request | `request_id`, `scene_id`, `observations`, `prediction_horizon`, `deadline_ms`, `policy_id` |
| Prediction | `request_id`, `route`, `predicted_positions`, `uncertainty`, `model_version`, `status`, `fallback_reason` |
| Trace | `request_id`, `timestamps`, `payload_bytes`, `estimated_cost`, `actual_cost_if_available`, `error`, `run_id` |

ID phải ổn định giữa các chính sách. Ghi rõ tọa độ pixel hay mét; chỉ tính chỉ số theo mét khi chuyển đổi có căn cứ. Tách timestamp đồng hồ dùng để đo duration khỏi timestamp của dữ liệu.

## Luồng quyết định MVP

1. Tính dự đoán local và độ bất định từ lịch sử hiện có.
2. Nếu policy là local-only, trả local. Với remote-only, thử remote nếu thực sự khả dụng và ghi fallback khi lỗi/hết ngân sách.
3. Với fixed-threshold, chọn remote khi độ bất định vượt ngưỡng đã khóa và còn điều kiện thực thi. Với adaptive, chọn remote khi độ bất định cao, thời gian hoàn thành ước tính phù hợp deadline và chi phí dự kiến nằm trong ngân sách; ngược lại trả local. Chi tiết hàm và ước lượng phải được ghi vào cấu hình.
4. Đặt timeout; khi remote lỗi hoặc quá hạn trả local, ghi thời gian đã chờ, chi phí đã phát sinh và lý do. Không tính một lần fallback là remote thành công.

Để so sánh công bằng, mọi chính sách đều dùng cùng local predictor, remote predictor, deadline, khối lượng yêu cầu và cơ chế fallback; phân biệt chi phí tính local, chi phí remote và thời gian hàng đợi khi đo được. Nếu remote-only không chạy local trước, tính cả chi phí local khi cần fallback.

## Dữ liệu và quyền riêng tư

Mặc định remote chỉ nhận lịch sử quỹ đạo và metadata cần thiết; không gửi video thô trong MVP. Kiểm tra quyền truy cập dataset, điều kiện sử dụng và phạm vi dữ liệu trước khi gửi ra ngoài. Quỹ đạo không mặc nhiên là dữ liệu ẩn danh. Lưu credential ngoài mã nguồn và không ghi vào log.

## Cấu trúc mã đề xuất khi bắt đầu

```text
edgeflow/        # dataset, predictor, router, adapter, metrics
configs/         # tham số và cấu hình thí nghiệm
scripts/         # chuẩn bị dữ liệu, chạy benchmark
tests/           # kiểm tra schema, router, fallback
dashboard/       # giao diện replay
docs/            # tài liệu
```

Các thư mục mã này là kế hoạch, chưa được tạo hay triển khai.
