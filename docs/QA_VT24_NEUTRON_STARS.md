# VT24 · QA sao neutron, pulsar, magnetar và quỹ đạo qua cực

Đã mở bốn PNG tĩnh 1280×720 và ba khung giải mã cùng kích thước của clip thử. Bảng `qa/VT24-neutron-stars.jpg` có AST006 / AST026, SC013 / SC052, rồi CAM012 đầu / giữa / cuối. Tất cả điểm ảnh tạo bằng mã, không tái dùng ảnh NASA. Điểm prototype, không phải ảnh quan sát hay phim thành phẩm.

| ID | Điểm | Đã kiểm và giới hạn |
|---|---:|---|
| AST006 | 5 | Quả cầu và hai chùm mỏng đối cực; điểm vàng chỉ vị trí minh họa, không thể hiện bề mặt thật, bước sóng hay góc mở đo được. |
| AST026 | 5 | Phân biệt magnetar bằng bố cục từ trường và chú thích từ trường rất mạnh; tím là quy ước. Cường độ, độ rối và số lượng đường không phải đo đạc từ một magnetar. |
| SC013 | 5 | Trục quay nét đứt tách khỏi trục chùm đang quay; đồ thị đơn xung cho một hướng nhìn có giao chùm, không coi mọi quan sát đều có một xung hoặc chỉ có phát xạ cực. |
| SC052 | 5 | Đường từ lưỡng cực kiểu chân không với hai đầu có bán kính bằng bề mặt, bố trí trong 3D. Đường là cách biểu diễn hướng hình học; không mô phỏng plasma, dòng điện tầng ngoài hoặc từ trường bậc cao. |
| CAM012 | 5 | Góc máy đi qua vùng cực của mô hình, đổi phối cảnh thật và giữ điểm ngắm, tiêu cự, khoảng cách cùng hướng lên tham chiếu. Cố định hướng từ trường để so sánh góc nhìn; ánh sáng và đường sức không đại diện đo đạc. |

Nguồn:
- [NASA: Pulsars](https://science.nasa.gov/mission/hubble/science/science-behind-the-discoveries/hubble-pulsars/) và [NASA: Pulsar Artist’s Concept](https://science.nasa.gov/photojournal/pulsar-artists-concept/), giải thích cơ chế ví dụ quét chùm qua hướng nhìn.
- [NASA: Neutron Stars Are Weird!](https://science.nasa.gov/universe/stories/quick-reads/neutron-stars-are-weird/) và [NASA: Illustration of Magnetar](https://science.nasa.gov/asset/hubble/illustration-of-magnetar/), magnetar là sao neutron từ trường rất mạnh.
- [NASA: Pulsars Emit Gamma-rays from Equator](https://science.nasa.gov/svs/pulsars-emit-gamma-rays-from-equator/) nêu vì sao không áp cơ chế sơ đồ chùm cực lên mọi phát xạ hay mọi bước sóng.

Kiểm thử cục bộ `python -m unittest discover -s tests -p test_neutron_vt24_qa.py -v`: 3/3. Năm ảnh gốc 0,078–0,095 giây/ảnh kèm ghi PNG; RSS đỉnh 92.528 KiB.

Clip kỹ thuật CAM012 (không commit): 1280×720 H.264 24 fps, 72 khung / 3,000 giây, 639.019 byte. CPU render/mã hóa trong 3,853 giây (RSS Python 104.160 KiB); giải mã 72/72 bằng FFmpeg `-xerror` không lỗi, đã mở khung 0/36/71: sao và các dải từ trong khung, góc thay đổi, chữ không cắt. Không làm hay đăng phim.

Toàn bộ repo trên base e0d2c43: `python -m unittest discover -s tests -v` 71/71 đạt (73,343 giây); `git diff --check` sạch.
