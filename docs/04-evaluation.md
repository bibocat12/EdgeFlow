# Kế hoạch thực nghiệm

## Câu hỏi và giả thuyết

Trên các yêu cầu dự đoán quỹ đạo phát lại, router adaptive có thể giảm chi phí hoặc dữ liệu truyền so với remote-only, đồng thời giữ chất lượng gần remote-only và cải thiện so với local-only trong một số điều kiện hay không? Không giả định trước kết quả; fixed-threshold là baseline bắt buộc. So sánh theo nhiều mức ngân sách và mạng để thấy trade-off, không chỉ chọn một điểm có lợi.

## Thiết kế

1. Chốt dataset và quyền sử dụng; chia theo cảnh hoặc khoảng thời gian không chồng lấn để tránh cùng quỹ đạo xuất hiện ở nhiều split. Lưu danh sách scene, số lượng và hash manifest. Nếu có split chính thức phù hợp, ưu tiên dùng và mô tả.
2. Xây một danh sách request test cố định với lịch sử và horizon giống nhau. Tính ground truth chỉ sau khi dự đoán; không để router nhìn tương lai.
3. Chọn ngưỡng uncertainty, ước lượng latency/cost và tham số policy bằng train/validation; khóa trước khi xem test. Dùng cùng mô hình, request, điều kiện và budget giữa các policy; ghi rõ remote-only bị giới hạn bởi cùng budget như thế nào.
4. Chạy **local-only**, **remote-only** (có fallback), **fixed-threshold**, **adaptive**. Báo cả số lần thử remote, thành công, timeout, lỗi và fallback để không che thất bại.
5. So sánh theo ít nhất hai mức ngân sách và hai điều kiện mạng/khả dụng phù hợp sau khi khảo sát. Với điều kiện mô phỏng, lưu cấu hình và seed; với đo thực, lưu timestamp và điều kiện vận hành. Lặp theo seed và/hoặc scene khi khả thi, báo số lần lặp và độ phân tán.
6. Báo cáo theo scene và tổng hợp; so sánh ghép cặp cùng request, khoảng tin cậy hoặc độ phân tán theo scene nếu đủ mẫu. Phân biệt kết quả thật trên Nosana với remote giả lập hoặc chạy ở nơi khác.

## Chỉ số và cách tính

| Nhóm | Chỉ số / cách tính |
|---|---|
| Chất lượng | ADE = trung bình khoảng cách giữa vị trí dự đoán và thực tế qua các bước; FDE = khoảng cách ở bước cuối. Nêu đơn vị, horizon, số agent và cách xử lý track thiếu. |
| Event, nếu đủ nhãn | Precision, recall và false alarm rate theo định nghĩa event và đơn vị mẫu đã chốt; ghi số event, không tính nếu không có ground truth phù hợp. |
| Thời gian | Từ lúc request sẵn sàng đến khi kết quả cuối được trả, gồm local, truyền, queue, remote và fallback khi có; báo p50/p95, số mẫu và tỷ lệ timeout. Batch phải báo thời gian chờ job và throughput riêng, không gán nó là latency dịch vụ tương tác. |
| Dữ liệu | Tổng byte request/response remote theo cách đo được, bao gồm retry; báo cả byte/request và tổng, phân biệt giá trị đo hoặc ước lượng. |
| Chi phí | Chi phí GPU thực tế từ hóa đơn/job khi có; nếu không thì giá × thời gian tính phí, nêu đơn vị, giá, làm tròn và nguồn. Báo chi phí toàn run và mỗi request thành công; bao gồm startup, retry và job thất bại khi bị tính phí. |
| Tài nguyên | GPU utilization chỉ khi có telemetry đáng tin; ghi cách lấy mẫu, nếu không có thì đánh dấu không đo. |

Không đoán nhãn xung đột, tỷ lệ sự kiện hoặc giá GPU. Nếu dữ liệu chỉ có tọa độ pixel, dùng pixel và không so sánh trực tiếp với kết quả theo mét.

## Ma trận kết quả cần điền

| Policy | Điều kiện / budget | ADE / FDE | p50 / p95 | Bytes | Chi phí | Remote thành công / thử | Fallback |
|---|---|---|---|---|---|---|---|
| Local-only | Chưa chạy | — | — | — | — | — | — |
| Remote-only | Chưa chạy | — | — | — | — | — | — |
| Fixed-threshold | Chưa chạy | — | — | — | — | — | — |
| Adaptive | Chưa chạy | — | — | — | — | — | — |

## Hồ sơ mỗi lần chạy

Lưu `run_id`, thời gian, commit/version, nguồn dữ liệu và split, model/version, policy và tham số, seed, thiết bị, container/dependencies, network profile, budget, số request, trạng thái job, trace thô và summary. Không lưu khóa truy cập. Kết quả thực nghiệm là bằng chứng cho đúng dataset và điều kiện đã nêu, không tự động chứng minh hiệu quả triển khai thực tế.
