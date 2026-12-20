# VT27 · QA hệ đôi hố đen và sóng hấp dẫn

Bốn prototype **5/10**. Mỗi ảnh gốc 1280×720 đã mở kiểm trực quan; bảng gộp `qa/VT27-merger.jpg` đã mở lại sau nén. Ảnh và đồ thị đều tạo từ mã nguồn, không lấy ảnh hoặc chuỗi đo của NASA/LIGO.

| Mã | Điểm | Đã kiểm và giới hạn |
|---|---:|---|
| AST009 | 5 | Hai vùng tối có viền minh họa và nền từng phần biến dạng; viền không phải đĩa bồi tụ hay phát xạ từ hố đen. Phép biến dạng nền thủ tục không phải bẻ tia tương đối rộng hoặc phép đo. |
| SC004 | 5 | Tách ba giai đoạn tiến gần, hợp nhất và ổn định, với ba bố cục hình học khác nhau; gợn màu minh họa sóng chứ không phải ánh sáng nhìn thấy. Vùng tối không định lượng hình dạng chân trời hay khối lượng. |
| CAM015 | 5 | Máy quay đi ngang trái sang phải với điểm ngắm cố định và tiêu cự không đổi. Mốc thế giới có thị sai rõ, không dán vào màn hình; hai chủ thể nằm trọn vùng ảnh ở các mốc mở kiểm. |
| GFX017 | 5 | Sóng minh họa tăng tần số/biên độ rồi dao động tắt dần; trục không có đơn vị thật và có nhãn giả lập. Không fit dữ liệu GW150914, không suy khối lượng/khoảng cách từ đồ thị. |

Nguồn sơ cấp:
- [NASA SVS: Black Hole Binary Creates Gravity Waves](https://science.nasa.gov/svs/black-hole-binary-creates-gravity-waves/) và [NASA SVS: Merging Black Holes](https://science.nasa.gov/svs/merging-black-holes/), thứ tự tiến gần/hợp nhất và ý tưởng nền bị biến dạng; không lấy video hay điểm ảnh.
- [LIGO/GWOSC: GW150914](https://gwosc.org/s/events/GW150914/GW150914.html), phát hiện sóng hấp dẫn, chuỗi quan sát và waveform tham chiếu. Đây là nguồn hướng dẫn tham khảo, không phải nội dung đồ thị dựng.

`python -m unittest discover -s tests -p test_merger_vt27_qa.py -v`: 3/3 đạt. Kiểm bốn ảnh riêng biệt 720p, thị sai mốc trên ảnh, tham số camera ổn định và biên độ chirp nở rồi giảm. Mỗi ảnh gốc render/lưu PNG khoảng 0,048–0,472 giây; RSS đỉnh 270.716 KiB.

CAM015 kiểm kỹ thuật riêng, không commit clip: 3,000 giây, H.264 1280×720 24 fps, 72 khung, 87.527 byte; CPU render và mã hóa 17,574 giây, RSS Python 277.624 KiB. `ffprobe` xác nhận thông số, `ffmpeg -xerror` giải mã đủ 72/72; đã mở khung 0/36/71 thấy góc máy đổi, không cắt đối tượng hoặc chữ.
