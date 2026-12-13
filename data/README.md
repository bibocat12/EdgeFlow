# Dữ liệu demo

`synthetic.csv` là dữ liệu tọa độ nhân tạo được tạo cho dự án; không phải FLUID, video giao thông hoặc dữ liệu phương tiện thật. Đơn vị tọa độ là đơn vị giả lập. Các cảnh và quỹ đạo chỉ nhằm kiểm tra luồng xử lý, không phù hợp để đưa ra kết luận nghiên cứu.

Để sử dụng dữ liệu khác, cung cấp CSV UTF-8 gồm `scene_id,agent_id,timestamp_ms,x,y`, một hàng cho mỗi đối tượng và timestamp. Mỗi track cần timestamp duy nhất và khoảng lấy mẫu đều; tất cả các điểm trong một track phải dùng cùng hệ tọa độ và đơn vị. Tự xác minh giấy phép và giữ nguồn, phép chuyển đổi, metadata và split. Đo lường hiện tại giả định khoảng thời gian giữa các điểm là đều và không chuyển đổi đơn vị.
