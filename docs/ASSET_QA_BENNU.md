# VT09 · QA tài sản Bennu và xử lý mẫu

Sáu mã dựng thủ tục, không tải mô hình, ảnh, bản đồ địa hình hoặc dữ liệu của NASA. Tất cả ở mức nguyên mẫu hình ảnh 5/10, không dùng như mô hình đo đạc, bản dựng sản xuất hoặc detector khoáng vật. Mở từng ô trong proof `qa/VT09-Bennu-workflow.jpg`; ảnh ghép 1280×1312 gồm sáu khung HD 1280×720 thu nhỏ và ba khung giải mã từ clip QA CAM004, không upscale.

| Mã | Nền → QA | Thấy trong ảnh kiểm | Hạn chế |
|---|---|---|---|
| PL015 | 3 → 5 | Dáng con quay có gờ xích đạo; các tảng đá và vùng sáng tối theo hướng quan sát | Hình và phân bố bề mặt do mã sinh, không phải lưới đo địa hình |
| GEO002 | 3 → 5 | Khay với mảnh tối, các kích cỡ hạt riêng; có hạt mịn và các mảnh góc cạnh | Không đại diện hình dạng, màu đo được, thành phần hoặc kích thước từng mảnh thật |
| EQ015 | 3 → 5 | Tấm chắn nhiệt, hộp mẫu kín và vỏ sau rời có tên riêng | Sơ đồ định tính, không mô phỏng thứ tự tháo hoặc cấu tạo thật ở cấp chi tiết |
| SC058 | 4 → 5 | Các lớp vật thể ở độ sâu khác nhau, có mẫu Bennu trung tâm | Không mô tả vị trí không gian thật, khoảng cách bị nén và không ngụ ý Bennu thuộc vành đai chính |
| SC079 | 3 → 5 | Tủ găng nitơ có hai cổng thao tác, mẫu bên trong và thiết bị bên cạnh | Hình dạng, bố trí tùy ý; không tái dựng phòng thật tại JSC |
| CAM004 | 3 → 5 | Cận cảnh khay mẫu bằng camera tiến gần trong không gian 3D, khá rõ các cạnh gãy | Hiệu ứng macro qua bố cục và chuyển động, không mô phỏng lấy nét hay độ sâu quang học |

## Nguồn chính thức

- PL015: [NASA – Global model of Bennu](https://science.nasa.gov/svs/osiris-rex-global-model-of-asteroid-bennu/) và [NASA – Bennu facts](https://science.nasa.gov/solar-system/asteroids/101955-bennu/facts/). Dùng dáng con quay, gờ xích đạo và bề mặt đá tảng làm mốc; không nhập dữ liệu mô hình NASA.
- GEO002: [NASA – Nắp hộp mẫu và các hạt tối được tìm thấy](https://science.nasa.gov/blogs/osiris-rex/2023/09/26/the-osiris-rex-sample-canister-lid-is-removed/). Hình minh họa chỉ giữ cách phân biệt bụi, hạt cỡ cát và các mảnh lớn hơn.
- EQ015: [NASA – Phiên hỏi đáp về khoang và các thành phần thu hồi](https://www.nasa.gov/podcasts/houston-we-have-a-podcast/ep-285-return-of-the-orex/) và [NASA GSFC – Khoang mở và hộp mẫu JSC](https://earthsciences.gsfc.nasa.gov/sed/content/uploadFiles/publication_files/Dworkin_s11214-026-01347-x.pdf).
- SC058: [NASA Dawn – Khoảng cách trong vành đai](https://science.nasa.gov/mission/dawn/faq/) và [NASA OSIRIS-REx FAQ – Bennu cắt quỹ đạo Trái Đất](https://science.nasa.gov/mission/osiris-rex/osiris-rex-faq/). Nhãn ảnh làm rõ khoảng cách bị nén, không phải ảnh thiên văn.
- SC079/CAM004: [NASA NTRS – Năm đầu tiên xử lý mẫu Bennu](https://ntrs.nasa.gov/citations/20240010710) và [NASA – chuyên gia sử dụng tủ găng](https://science.nasa.gov/blogs/osiris-rex/2023/09/29/initial-curation-of-nasas-osiris-rex-sample/). Hai cổng găng và mẫu trong môi trường kín chỉ minh họa cho mục đích chống nhiễm.

## Kiểm thử

- `python -m unittest discover -s tests -v`. Test mới kiểm 2.520 mặt Bennu và định lượng gờ, HD/cached render/evidence của cả 6 mã, và CAM004 giữ tiêu cự/điểm ngắm khi tịnh tiến. Kiểm `camera_image` thực và `render` cùng khung ảnh.
- Một lượt đo khung HD CPU: 0,304 s (PL015), 0,057 s (GEO002), 0,067 s (EQ015), 0,356 s (SC058), 0,063 s (SC079), 0,062 s (CAM004), không tính JPEG.
- Camera proof: `python -m pipeline.media CAM --id 4`: 84 khung H.264, 7 giây ở 12 fps, 400×224; render CPU 4,0224 s. Dùng `ffmpeg -v error -xerror -i build/foundation/review/CAM004.mp4 -f null -` giải mã toàn bộ, mã thoát 0. Tách khung 0/42/83 trực tiếp từ MP4, mở cả ba ở hàng cuối của proof: vật mẫu chính không ra khỏi khung.
- Không render phim, đăng hay lên lịch. Không phát sinh chi phí.
