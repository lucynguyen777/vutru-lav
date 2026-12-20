# VT11 · QA minh họa hố đen khối lượng sao và camera

Hai mã ở mức **5/10 prototype**; không phải phim hay ảnh quan sát. Dựng hoàn toàn bằng mã, không sao chép ảnh nguồn và không gọi API. Bằng chứng `qa/VT11-stellar-hole.jpg`: AST028 ở trên; ba thời điểm clip thử CAM016 bên dưới, đọc từ trái sang phải.

| ID | Điểm | Dấu hiệu kiểm tra và giới hạn |
|---|---:|---|
| AST028 | 5 | Đĩa bồi tụ có hoa văn thủ tục; góc nhìn xiên phân biệt vùng tối, vành phía trước che khuất hợp lý và cung từ mặt sau. Không gán khối lượng cụ thể hoặc danh tính một hệ thật, không tái tạo ảnh quan trắc, không cho thấy bên trong chân trời sự kiện. |
| CAM016 | 5 | Quỹ đạo lướt từ xa đến gần rồi ra phía đối diện với tiêu cự cố định, near/far được truyền vào renderer. Cảnh qua ngoài đĩa; camera không đi vào hố đen. Bài kiểm quét 33 pose × 48 điểm trên mép đĩa, bảo đảm mọi điểm được lấy mẫu trong vùng hình và giới hạn chiều sâu. |

**Kỹ thuật:** Giao tia Euclid với mặt phẳng đĩa, kiểm thứ tự độ sâu bằng mặt khuất hình cầu, cộng vệt sáng cong minh họa. Bán kính bộ che chỉ là tham số mỹ thuật, không đồng nhất bóng nhìn thấy với chân trời sự kiện. Không dùng mô hình tương đối rộng, không thể định lượng dịch Doppler hoặc suy ra phổ/khối lượng.

Nguồn kiểm ngữ cảnh:
- [NASA Science: Anatomy of a Black Hole](https://science.nasa.gov/universe/black-holes/anatomy/), đặc điểm đĩa bồi tụ và hình dạng biểu kiến khi ánh sáng bị bẻ cong.
- [NASA Science: Black Hole With Accretion Disk Visualization](https://science.nasa.gov/svs/black-hole-with-accretion-disk-visualization/), tham khảo nguyên lý vệt sáng phía sau, không tái sử dụng điểm ảnh.
- [NASA Science: Black Holes](https://science.nasa.gov/universe/black-holes/), phân loại hố đen theo khối lượng; không suy từ hình ảnh minh họa.

Đã mở ảnh gốc 720p và ba khung clip sau giải mã. Clip QA không có âm thanh và không được commit/phát hành.

Clip kiểm thử CAM016: 1280×720, 24 fps, H.264, 72 khung / 3,000 giây, 255.582 byte. Render và mã hóa 21,281 giây, Python RSS đỉnh 314.100 KiB; FFmpeg giải mã toàn bộ không lỗi. Đã mở khung 0, 36 và 71: chủ thể nằm trong vùng hình, chuyển động phối cảnh có thật, nhãn không cắt.

Kiểm thử toàn repo sau thay đổi: `python -m unittest discover -s tests -v`, 36/36 đạt (39,832 giây).
