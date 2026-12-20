# VT05 — Kiểm thử thư viện thiên hà
- Nguồn cấu trúc: [NASA/Spitzer – The Milky Way Galaxy](https://science.nasa.gov/resource/the-milky-way-galaxy/). Mô hình chọn thanh sao ở tâm và hai nhánh nổi bật, không đo vị trí nhánh.
- Nguồn tương tác: [NASA/Hubble, 2/6/2025](https://science.nasa.gov/missions/hubble/apocalypse-when-hubble-casts-doubt-on-certainty-of-galactic-collision/). Kịch bản phụ thuộc sai số đo và nhiều thiên hà, không có lời tiên đoán hợp nhất chắc chắn. SC050 và GFX005 là minh họa, không lấy mẫu phân bố hoặc nội suy các quỹ đạo thực.
- AST014, SC007, SC050, GFX005: tạo từ mã; không sao chép hình. SC007 dùng góc minh họa khác nhau để phân biệt hai đĩa, không hàm ý đây là góc quan sát từ Trái Đất. GFX005 chỉ mô tả một đường diễn tiến có thể xảy ra.
- CAM011: quay trong tọa độ 3D quanh đĩa gồm 2.920 điểm mô phỏng, đổi cao độ, khóa tiêu cự; đĩa hạt còn thưa, cần bổ sung lớp sương bụi sau.
- Xem montage ảnh nguồn 1280 × 720 và ba góc (đầu, giữa, cuối); clip QA không tiếng, 120 khung, 12 fps, giải mã toàn bộ bằng FFmpeg. Không commit clip. Cả năm mã đủ thử nghiệm hình ảnh ở 5/10, chưa phải tài sản phát hành.
