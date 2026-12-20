# Thư viện bối cảnh và camera

`scenes/manifest.csv` có 90 SC và 30 CAM. `scenes/sets.py` cho phép ghép prop, bảng khoa học, địa hình và nền ánh sáng từ cùng engine. Tọa độ là đơn vị sân khấu. Môi trường gồm không gian, nước, băng, Sao Hỏa, địa hình sinh học, lab, bảng và nền khí quyển màu hổ phách.

Khung hình mặc định lưu ảnh 448 × 252. Các bối cảnh có vật thể động nhận tham số thời gian chuẩn hóa từ 0 đến 1. Shot khai thác bối cảnh tĩnh hoặc bảng có thể chọn điểm nhìn và thời lượng ở layer dựng.

Camera có vị trí, điểm nhìn, FOV, vector hướng lên và phạm vi clipping. Easing dùng smoothstep. MP4 kiểm thử 6–12 giây, 12 fps, có ba mốc xem lại. Các preset ghép khung chia, làm nét và chuyển ảnh tổng hợp được xử lý sau khi vẽ cảnh. Điểm QA nằm ở `MASTER_ASSET_QA.csv`.

`scenes/episodes.tsv` liên kết từng VT01–VT50 với ID có thể dùng. Thứ tự nâng chất lượng bắt đầu từ M87*, Andromeda, Europa, S2, tương tác hai thiên hà và Enceladus trong VT01–VT06. Bảng đối chiếu giữ tiêu đề, thời lượng, nội dung và SEO nguyên gốc trong Excel.
