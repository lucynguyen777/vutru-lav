# QA cụm Enceladus – VT06

Mốc mã nền: `f9569d9`. Kết xuất CPU bằng Pillow/NumPy, không dùng ảnh, lưới đo, hình học hay tệp âm thanh bên ngoài. Đã mở kiểm ảnh 1280×720 gồm từng mã và bảng ghép. `qa/enceladus/review.jpg` là bảng soát bốn mã:

| Mã | Cải tiến đã kiểm | Giới hạn còn lại | Điểm đề xuất |
|---|---|---|---:|
| PL011 | Mặt băng khuếch tán, hố rõ trên phần mặt sáng; bốn rãnh có độ sâu màu tương phản và chú thích cực nam | Hố và rãnh là các đường thủ tục; không phải bản đồ Cassini hay đo địa hình | 5/10 |
| SC018 | Cột phun phát ngay từ các mẫu lấy dọc rãnh cực nam; độ loe và hạt phân biệt được; Cassini cùng chú thích ở cạnh | Cảnh tổng hợp, góc tàu và khoảng cách chỉ để giảng giải, không tái dựng một lần bay qua | 5/10 |
| FX009 | Cột mờ càng lên cao càng loe; hạt băng nối từ gốc và tiến theo thời gian | Mô hình hạt đồ họa; chưa mô phỏng dòng khí hay vận tốc hạt định lượng | 5/10 |
| GEO005 | Vỏ băng, vết nứt, đại dương mặn và lõi đá phân tầng; mũi tên theo khe lên cột phun | Hình học, độ dày, số và vị trí khe không dùng để suy ra cấu trúc thực | 5/10 |

NASA Science: [Cassini: Enceladus](https://science.nasa.gov/mission/cassini/science/enceladus/) (dòng hơi nước và hạt băng, đại dương mặn dưới lớp vỏ băng); [Hidden Activity](https://science.nasa.gov/resource/hidden-activity/) (dòng phun vùng cực nam, gắn với các nhóm rãnh); [Arabian Sulci](https://science.nasa.gov/photojournal/arabian-sulci/) (dữ kiện hình thái các rãnh, chỉ đọc văn bản). Không sao chép ảnh minh họa hoặc sơ đồ từ nguồn.

Kiểm thử: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -v`. Test riêng xác nhận snapshot cùng seed/time khớp từng byte ở 720p, thay time ảnh đổi (hạt hoặc hướng nhìn), thay camera cho SC018, mô hình world đặt được qua Stage queue, cùng fingerprint theo tập tin mã thật.

Ảnh chuẩn time=.4, thời gian render đo được: PL011 .787 giây; SC018 .599 giây; FX009 .326 giây; GEO005 .304 giây. Chi phí bên ngoài 0; chỉ render ảnh, không render phim.

CAM013 tách riêng: máy quay bám Cassini với tiêu cự cố định; Enceladus trượt về phía trái khung, phản ánh thị sai trong cảnh. Đã mở ba mốc trong `qa/enceladus/CAM013.jpg` từ bản render 720p; clip QA 96 khung/8 giây/12 fps được FFmpeg giải mã hết. Chuyển động không theo số đo tàu thật. Ở mốc đầu, đầu cần đo chồng hình chiếu vệ tinh, nhưng vẫn thấy rõ tàu, rãnh và hai hình khối chính. Điểm prototype 5/10.
