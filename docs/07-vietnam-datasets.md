# Dataset giao thông Việt Nam cho EdgeFlow

Có dataset tại Việt Nam, nhưng chưa có một bộ duy nhất khớp toàn bộ mục tiêu của FLUID (video, quỹ đạo, bản đồ, tín hiệu và nhãn xung đột). Hai lựa chọn dưới đây phù hợp nhất cho giai đoạn đầu; cần tải mẫu và kiểm tra schema trước khi đưa vào benchmark.

## 1. VnTraffic — lựa chọn tốt nhất cho tracking

- **Nguồn:** [Vehicle Tracking Dataset trên Zenodo](https://zenodo.org/records/18195750), DOI [10.5281/zenodo.18195750](https://doi.org/10.5281/zenodo.18195750).
- **Bối cảnh:** video từ kênh YouTube chính thức của HTV, mô tả điều kiện giao thông Việt Nam có nhiều xe máy; record ghi rõ các xe hơi và xe máy được gán nhãn.
- **Nhãn:** frame ID, track ID và bounding box cho các phương tiện. Có thể suy ra tâm bounding box để tạo chuỗi quỹ đạo.
- **Kích thước bản ghi hiện tại:** `Vehicle_Tracking.zip`, 39.5 MB theo Zenodo record.
- **Giấy phép hiển thị trên record:** CC BY 4.0. Vẫn cần giữ attribution, kiểm tra điều kiện của video nguồn và lưu thông tin phiên bản/hash.
- **Phù hợp:** detection/tracking, replay, kiểm tra bộ router và tạo trajectory từ track ID.
- **Thiếu cho EdgeFlow:** record không công bố sẵn nhãn dự đoán tương lai, bản đồ giao lộ, tín hiệu đèn hoặc conflict annotation. Vì vậy không được gọi dữ liệu này là ground truth xung đột; cần tự định nghĩa nhiệm vụ trajectory từ track hoặc chỉ dùng cho tracking.

## 2. UIT-VehPredTraj — lựa chọn sát nhất cho trajectory prediction

- **Nguồn dataset:** [UIT-VehPredTraj trên Kaggle](https://www.kaggle.com/datasets/tonchow/uit-vehpredtraj-dataset).
- **Nguồn mô tả và mã:** [Vehicle-Trajectory-Prediction-in-Ho-Chi-Minh-city-streets](https://github.com/TomatoFT/Vehicle-Trajectory-Prediction-in-Ho-Chi-Minh-city-streets).
- **Bối cảnh:** dự án mô tả đường phố khu vực Thủ Đức, TP.HCM và pipeline YOLOv7 + DeepSORT + CNN-LSTM/CNN-GRU. Dataset Kaggle được mô tả là dữ liệu thô sau bước tự động hóa YOLOv7 + DeepSORT.
- **Trường được hiển thị trên Kaggle:** `Track_ID`, `Class_name`, `X_min`, `X_max`, `Y_min`, `Y_max`; có ba file dữ liệu.
- **Phù hợp:** khởi tạo bài toán trajectory prediction và thử pipeline theo track ID, đặc biệt với xe máy và xe hơi.
- **Hạn chế:** Kaggle hiện hiển thị license là **Unknown**; cần xin/xác minh quyền sử dụng trước khi đưa vào repo công khai hoặc gửi lên GPU bên ngoài. Schema hiển thị không cho thấy `scene_id` hay timestamp/frame ID trong các cột chính, nên phải kiểm tra file thực tế trước khi suy ra thứ tự thời gian. Không dùng nguyên trạng cho benchmark EdgeFlow nếu chưa khôi phục được trục thời gian và split theo scene.

## 3. Dataset chỉ phù hợp cho detection hoặc biển báo

- [Vietnam Road Signs / VNTS trên Kaggle](https://www.kaggle.com/search?q=Vietnam%20traffic%20signs): phù hợp nhận diện biển báo, không thay thế dataset trajectory.
- [Traffic-sign-detection-VietNam trên Hugging Face](https://huggingface.co/datasets/star092304/Traffic-sign-detection-VietNam): phù hợp detection biển báo; cần kiểm tra license/version trước khi dùng.
- Các bộ ảnh vehicle trên Roboflow Universe có thể giúp smoke test detector, nhưng thường nhỏ và không có track ID/timestamp; không dùng để đánh giá router trajectory.

## Khuyến nghị cho EdgeFlow

1. Dùng **VnTraffic** để kiểm tra adapter tracking và tạo một tập trajectory theo track ID.
2. Dùng **UIT-VehPredTraj** để kiểm tra ý tưởng dự đoán quỹ đạo nếu xác minh được timestamp và license.
3. Giữ hai dataset thành hai benchmark riêng; không gộp chúng nếu khác camera, sampling, đơn vị hoặc điều kiện thu thập.
4. Chia train/validation/test theo video/cảnh, không chia ngẫu nhiên từng dòng. Tính tâm box `(x=(X_min+X_max)/2, y=(Y_min+Y_max)/2)` chỉ sau khi xác minh quy ước tọa độ và frame order.
5. Không tải video hay dữ liệu hạn chế lên GitHub. Chỉ đưa script tải/chuẩn hóa, manifest, hash và hướng dẫn; lưu credential ngoài mã nguồn.

## Cổng kiểm chứng trước khi dùng

- [ ] Tải đúng phiên bản và lưu URL, ngày truy cập, hash file.
- [ ] Đọc license/điều kiện redistribution và quyền gửi dữ liệu tới remote GPU.
- [ ] Kiểm tra có frame/timestamp, frame rate, camera/scene ID và track ID ổn định.
- [ ] Kiểm tra track bị mất, ID switch, box ngoài khung và sampling không đều.
- [ ] Tạo manifest split theo scene/video, không commit dữ liệu gốc nếu license không cho phép.
- [ ] Ghi rõ dataset nào thật và dataset nào mô phỏng trong từng `run_id`.

## Kết luận cho bản MVP

Nếu cần bắt đầu ngay, **VnTraffic là lựa chọn thực tế hơn** vì record công khai có tracking labels và license rõ ràng. Nó vẫn không tự cung cấp ground truth cho dự đoán tương lai; mục tiêu MVP nên bắt đầu bằng tracking → center trajectory → dự đoán vị trí với nhãn tương lai được tạo từ các frame kế tiếp. **UIT-VehPredTraj** là lựa chọn bổ sung cho HCMC nhưng cần xử lý license và trục thời gian trước.
