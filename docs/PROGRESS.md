# Tiến độ phim trường

## CP00 · Kiểm kê

Nhánh `foundation-410` xuất phát từ `b0e91bf`. Kho gốc có AGENTS.md, README và Excel. Đã đọc hướng dẫn và nhập đủ năm sheet, kiểm thứ tự VT01–VT50 ở ba bảng theo tập. Bốn đợt có 96, 179, 322 và 996 phút, tổng 1.593 phút. Bộ nhập đối chiếu đủ 410 ID gốc. Kiểm tra bằng `python -m pipeline.inventory`.

Máy Cloud có 5 luồng logic, khoảng 17 GiB RAM, Blender 4.3.2, FFmpeg, Python, NumPy và Pillow. Tại checkpoint này, 410 ID đang chờ dựng và chấm QA.

## Lô 1 · Engine CPU và 250 tài sản thủ tục

Các nhóm PL, AST, EQ, BIO, GEO, GFX và FX có hàm dựng hoặc công thức riêng chạy qua cùng entry point. Ảnh thử 448 × 252, seed cố định, có bảng ảnh đối chiếu theo nhóm trong `qa/`. QA xem hình phát hiện mặt cắt bị che, màu vật liệu đá nhiễu và một số bề mặt chưa phân biệt rõ, đã sửa và xuất lại. Cảnh tái dựng, bề mặt ngoại hành tinh và các đồ thị giả lập được gắn nhãn minh họa.

Lệnh lô `python -m pipeline.studio batch PL AST EQ BIO GEO GFX FX --sheets qa`. Giữ tệp riêng và thông số kỹ thuật ở `build/foundation/`. Bằng chứng tổng hợp lên GitHub ở `qa/`. Mức chất lượng và giới hạn của từng ID sẽ được ghi trong bảng QA tổng.

## Lô 2 · 90 bối cảnh

Đã cấu hình và render 90/90 mã SC. Mỗi cảnh kết hợp đạo cụ theo ID, bố trí tọa độ, thang dựng, ánh sáng và môi trường, hoặc bố cục bảng khoa học. Đã xem cả năm bảng ảnh và sửa cảnh quỹ đạo bị lặp đối tượng, bối cảnh Sao Mộc có mặt đất, băng Trái Đất và sinh cảnh rừng dương xỉ. Bằng chứng ở `qa/SC-01.jpg` đến `qa/SC-05.jpg`.

Lệnh `python -m pipeline.studio batch SC --sheets qa`. Ánh xạ cho VT01–VT50 nằm ở `scenes/episodes.tsv`, giữ nguyên Excel. Chưa dựng shot sản xuất dài.
