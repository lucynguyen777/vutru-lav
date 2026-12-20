# QA Sao Hỏa – VT08

Bản gốc: `0b5e633`. Tài sản dựng từ mã CPU, không dùng ảnh, bản đồ địa hình hoặc mô hình bên ngoài. Mở kiểm 6 ảnh 1280×720 RGB (ba mã tài sản và ba mốc camera); bảng ghép chứng cứ `qa/VT08-Mars-review.jpg`.

| Mã | Cải tiến được kiểm bằng ảnh | Giới hạn | Đề xuất |
|---|---|---|---:|
| SC021 | Vách phân tầng, khe giữa các gò, sỏi nền và cảnh xa mờ hơn; đổi máy đi được vào địa hình thật dạng lưới | Địa hình ghép giả lập, không gắn tọa độ thật ở Jezero | 5/10 |
| GEO001 | Mẫu khối có các vỉa liên tục qua các cạnh, hạt có tiếp xúc; thước model chia 12 vạch 1 cm theo tỷ lệ stage tự định | Không phải đá được Perseverance thu, không dùng để suy thành phần khoáng/chứng minh cỡ hạt | 5/10 |
| GEO007 | Hố dạng bát có vành nhô và vùng ejecta; địa hình liên tục từ đáy ra ngoài vành | Không mô phỏng vụ va chạm, kích thước thật hoặc hố phức tạp có đỉnh giữa | 5/10 |
| CAM018 | Một đường máy cao dần từ gần tiếp tuyến đến toàn cầu, FOV cố định 36°, dựa trên giao tia–cầu; không dissolve | Quỹ đạo máy sân khấu, khí quyển và mặt cầu là minh họa, không phải dữ liệu quỹ đạo hay truyền bức xạ | 5/10 |

Nguồn NASA Science (chỉ tham chiếu nội dung, không sao chép ảnh): [Kodiak](https://science.nasa.gov/resource/perseverance-captures-image-of-kodiak/) và [châu thổ Jezero](https://science.nasa.gov/resource/perseverance-view-of-the-delta-in-jezero-crater/) cho vỉa trầm tích; [hố va chạm Hellespontus](https://science.nasa.gov/photojournal/a-young-fresh-crater-in-hellespontus/) cho lòng bát, vành nhô và vật liệu văng ra; [Mars Facts](https://science.nasa.gov/mars/facts/) cho đặc điểm bề mặt và khí quyển Sao Hỏa.

QA: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -p test_mars_vt08_qa.py -v`: 3/3 đạt; bộ kiểm thử repo đầy đủ 25/25 đạt. Kiểm byte lặp lại 720p cho cả 4 mã, lòng–vành hố tương đối, đổi camera SC021, 61 mốc camera luôn ở ngoài bán kính dựng R=3, tăng cao độ đơn điệu, hướng nhìn trực giao với trục up và FOV cố định. `git diff --check`: sạch.

CPU đo lần xuất ảnh: SC021 0,756 s; GEO001 0,040 s; GEO007 0,109 s; CAM018 ở t=0, .5 và 1 lần lượt 0,866/0,677/0,839 s. Chỉ render ảnh QA; không render phim, không đặt lịch, không dùng API trả tiền.

Clip kỹ thuật CAM018 theo cấu hình QA sẵn có (`pipeline.media.clips(18)`): H.264 400×224, 12 fps, 12,000 giây, đủ 144 khung đếm bằng ffprobe. FFmpeg giải mã toàn clip với `-v error -xerror`, exit 0, không lỗi. Chênh lệch mức xám trung bình giữa các khung 1,632/255, tối đa 2,406/255; render CPU 13,239 giây. Clip kỹ thuật chỉ nằm trong thư mục build và không đưa vào Git.
