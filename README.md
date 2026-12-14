# EdgeFlow

**EdgeFlow** là prototype thử nghiệm điều phối suy luận giữa thiết bị edge và GPU, với bài toán giao thông làm ứng dụng đầu tiên. Bản hiện tại chạy hoàn toàn tại máy, dùng quỹ đạo nhân tạo và mô phỏng remote. Chưa kết nối Nosana hoặc kiểm chứng trên dữ liệu giao thông thực.

## Chạy bản demo

Cần Python 3.10 trở lên, không cần cài thư viện ngoài. Trong thư mục dự án:

```bash
python3 -m edgeflow benchmark
python3 -m edgeflow serve
```

Mở <http://127.0.0.1:8000/dashboard/>. Dừng server bằng `Ctrl+C`. Dashboard hiển thị từng yêu cầu và bảng so sánh; kết quả được ghi vào `results/benchmark.json` (không đưa vào Git). Dữ liệu mẫu là [dữ liệu nhân tạo](data/README.md).

Để thử remote lỗi hoặc vượt deadline:

```bash
python3 -m edgeflow benchmark --failure-rate 0.5 --budget 0.02 --seed 42
python3 -m edgeflow benchmark --remote-ms 200 --deadline-ms 100
python3 -m unittest discover -s tests -v
```

Xem các tùy chọn bằng `python3 -m edgeflow benchmark --help`. Thay dữ liệu bằng `--data duong-dan.csv` theo schema trong [data/README.md](data/README.md). Số tiền, byte và thời gian là mô hình giả lập/ước tính; chi phí kể cả request remote giả lập lỗi hoặc timeout. Latency local được giả định bằng 0, không phải phép đo; mô hình chưa tính overhead thực tế. Bốn policy dùng cùng request, ngân sách và failure pattern cố định theo seed. Dự đoán local dùng vận tốc không đổi; remote giả lập dùng gia tốc giới hạn, không bảo đảm chính xác hơn. Không dùng kết quả này để tuyên bố hiệu năng thực tế hoặc an toàn giao thông.

Dashboard đọc file mặc định `results/benchmark.json`; nếu dùng tùy chọn `--output` khác, hãy chạy lại với đường dẫn mặc định để xem trên dashboard. Phần mềm được phát hành theo [giấy phép MIT](LICENSE).

## Bắt đầu từ đây

1. [Kế hoạch và phạm vi MVP](docs/01-plan.md) — mục tiêu, các giai đoạn và tiêu chí hoàn thành.
2. [Kiến trúc kỹ thuật](docs/02-architecture.md) — luồng dữ liệu, hợp đồng giữa các thành phần và phương án dự phòng.
3. [Backlog triển khai](docs/03-backlog.md) — công việc theo thứ tự ưu tiên, phụ thuộc và kết quả cần có.
4. [Kế hoạch thực nghiệm](docs/04-evaluation.md) — baseline, chỉ số và cách so sánh công bằng.
5. [Ngân sách và vận hành Nosana](docs/05-nosana-budget.md) — kiểm soát chi phí, kiểm chứng khả năng triển khai.
6. [Quyết định và giả định](docs/06-decisions.md) — các điểm cần xác minh và quyết định còn mở.
7. [Dataset giao thông Việt Nam](docs/07-vietnam-datasets.md) — VnTraffic, UIT-VehPredTraj và cách chọn dữ liệu.

## Đích MVP

Phát lại một đoạn dữ liệu giao thông được phép sử dụng; tạo các yêu cầu phân tích từ quỹ đạo; chạy cùng tập yêu cầu qua local-only, remote-only, fixed-threshold và adaptive; ghi kết quả, thời gian, lưu lượng và chi phí. Prototype hiện hỗ trợ luồng này với dữ liệu nhân tạo và remote mô phỏng; các phép đo thực tế, dữ liệu được cấp phép và tích hợp Nosana vẫn cần thực hiện. Khi remote lỗi hoặc hết ngân sách mô phỏng, hệ thống trả về kết quả cục bộ và ghi rõ lý do.

Đây là kế hoạch đề xuất dựa trên nội dung người dùng cung cấp. Tính khả dụng, giấy phép và nội dung FLUID, khả năng chạy workload trên Nosana, giá thực tế và quyền sử dụng credit đều cần được xác minh trước khi cam kết. Không diễn giải các mục tiêu hay ngưỡng đề xuất như kết quả đã đạt được.

## Việc nên làm đầu tiên

- Xác nhận deadline, số người tham gia, thiết bị hiện có và điều kiện credit.
- Kiểm tra nguồn, quyền sử dụng và một mẫu FLUID; chọn tập thay thế nếu không khả dụng.
- Kiểm tra loại workload và thời gian chờ thực tế trên Nosana bằng một job nhỏ có giới hạn chi phí.
- Sau hai bước kiểm chứng, chốt dữ liệu, nhiệm vụ dự đoán và phương thức remote trước khi xây dựng hệ thống.

Tài liệu nguồn: nội dung proposal do người dùng cung cấp ngày 13/12/2026; [form Nosana Credit Claim](https://decentralizeai.tech/claim/nosana#claim). Thông tin của form và các công nghệ chưa được kiểm chứng độc lập trong bộ tài liệu này.
