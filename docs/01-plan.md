# Kế hoạch dự án EdgeFlow

## Mục tiêu

Kiểm tra xem chính sách định tuyến có xét độ bất định, thời gian và ngân sách có tạo ra điểm cân bằng tốt hơn giữa chất lượng dự đoán, độ trễ và chi phí so với các chính sách đơn giản trên dữ liệu giao thông phát lại hay không. Đây là câu hỏi nghiên cứu, không phải kết luận.

## Phạm vi MVP

- **Đầu vào:** đoạn ghi sẵn có quỹ đạo và mốc thời gian; nếu có video và quyền sử dụng thì hiển thị kèm. Định dạng và annotation thực tế phải được kiểm tra trước.
- **Nhiệm vụ chính:** dự đoán vị trí tương lai của các đối tượng từ lịch sử quỹ đạo với cùng horizon cho mọi chính sách. Chỉ bổ sung dự đoán xung đột nếu dữ liệu có nhãn phù hợp hoặc định nghĩa hình học được kiểm chứng; không gọi một ngưỡng khoảng cách là nhãn an toàn đã xác thực.
- **Suy luận:** một mô hình local nhỏ và một mô hình remote chất lượng cao hơn là giả thuyết thiết kế; nếu chưa có hai mô hình khả dụng, dùng hai cấu hình dự đoán được ghi rõ và không tuyên bố đã distill.
- **Router:** local-only, remote-only, fixed-threshold và adaptive sử dụng cùng yêu cầu và dữ liệu; hết ngân sách hoặc timeout thì fallback local.
- **Demo:** phát lại cảnh, quỹ đạo thực tế và dự đoán, lựa chọn route, trạng thái remote, tổng chi phí và bảng so sánh. Giao diện đơn giản đủ dùng; bản đồ địa lý chỉ khi dữ liệu có tọa độ phù hợp.
- **Nosana:** một job GPU có thể lặp lại, kiểm tra thời gian khởi động và phương thức gửi/nhận kết quả. Không giả định job hỗ trợ endpoint tương tác hoặc độ trễ thấp.

## Ngoài MVP

Video detection/tracking thời gian thực, bản đồ địa lý đầy đủ, database PostGIS, VLM, huấn luyện Transformer nhiều tác nhân và distillation là các hướng mở rộng, chỉ thực hiện sau khi có baseline và đủ dữ liệu, thời gian, credit. Không đưa các khả năng này vào mô tả như đã hoàn thành. Demo không phải hệ thống cảnh báo an toàn giao thông đã được kiểm định.

## Lộ trình đề xuất

Ước lượng cho một người làm toàn thời gian; chưa có deadline hay năng lực phần cứng nên đây là kế hoạch tương đối, không phải cam kết lịch.

| Giai đoạn | Thời lượng | Kết quả và cổng quyết định |
|---|---:|---|
| 0. Khả thi | 2–3 ngày | Ghi giấy phép/schema/split dữ liệu; chạy job Nosana nhỏ, đo thời gian chờ và chi phí; chốt nhiệm vụ, phương thức remote. Nếu không đạt, chọn dữ liệu hoặc phương thức thực thi thay thế và ghi rõ hạn chế. |
| 1. Dữ liệu và baseline | 4–6 ngày | Chuyển một tập vào schema chung; chia train/validation/test theo cảnh hoặc thời gian không chồng lấn; chạy baseline local và remote trên cùng tập. |
| 2. Router và đo lường | 4–6 ngày | Bốn chính sách hoạt động, timeout/fallback và bộ đếm ngân sách được kiểm thử; xuất log và benchmark có thể lặp lại. |
| 3. Demo và Nosana | 4–6 ngày | Job Nosana tái lập được; replay và bảng kết quả chạy trên một kịch bản; hiển thị rõ dữ liệu ghi sẵn và trạng thái mô phỏng. |
| 4. Đánh giá và bàn giao | 3–5 ngày | Chạy thí nghiệm đã khóa, báo cáo kết quả kể cả khi giả thuyết không được hỗ trợ; hướng dẫn chạy, giới hạn và demo. |

Tổng khoảng **17–26 ngày làm việc**, có thể thay đổi sau giai đoạn khả thi. Nếu deadline ngắn, giữ giai đoạn 0–2, một demo tối giản và một lần chạy Nosana; cắt các phần ngoài MVP trước.

## Tiêu chí hoàn thành

- [ ] Có nguồn, phiên bản, giấy phép, schema và tập test cố định; không đưa dữ liệu bị hạn chế vào repository.
- [ ] Cùng tập yêu cầu chạy qua bốn chính sách; cấu hình, seed, phiên bản và kết quả được lưu.
- [ ] Đo chất lượng dự đoán, độ trễ đầu-cuối, byte và chi phí; công bố cả lỗi, timeout và fallback.
- [ ] Thử nghiệm hết ngân sách và remote lỗi cho kết quả local cùng lý do ghi log.
- [ ] Ít nhất một job Nosana thực tế hoàn tất và có hướng dẫn tái lập, hoặc ghi rõ phần Nosana chưa hoàn thành và tác động tới kết luận.
- [ ] Demo phát lại được một cảnh và trình bày kết quả đo cùng giới hạn; không gọi replay là dữ liệu trực tiếp.

## Rủi ro chính

| Rủi ro | Ứng phó |
|---|---|
| FLUID không có dữ liệu, nhãn hoặc quyền như proposal giả định | Kiểm chứng nguồn trước; thay dữ liệu phù hợp và cập nhật phạm vi. |
| Queue/job GPU không đáp ứng suy luận tương tác | Đo thực tế; dùng batch/offline và tách rõ kết quả mô phỏng khỏi Nosana thật. |
| $70 không đủ training hoặc VLM | Ưu tiên smoke test và benchmark; dùng mô hình có sẵn, bỏ training/distillation/VLM khi cần. |
| Chia dữ liệu gây rò rỉ hoặc event hiếm | Chia theo cảnh/thời gian, công bố kích thước và độ bất định; không khẳng định tính tổng quát quá mức. |
