# QA VT12: Titan – chân trời, mây và cồn cát

Mốc đầu `03baa790`. Đã dựng và mở 5 ảnh gốc 1280×720 RGB: CAM023 ở 0/.5/1, FX011 và GEO006. Bảng ghép duy nhất: `qa/VT12-Titan-weather-review.jpg`. Không dùng ảnh hoặc mô hình ngoài repo.

| Mã | Chi tiết đã kiểm trên ảnh | Giới hạn | Điểm đề xuất |
|---|---|---|---:|
| CAM023 | Máy trượt ngang có đổi phối cảnh giữa bờ gần, hồ bề mặt và đồi xa; FOV và hướng giữ nguyên, chân trời không xoay | Bờ hồ là cảnh tưởng tượng; không tái dựng bờ hồ hoặc chuyến bay cụ thể | 5/10 |
| FX011 | Dải mây trôi khác lớp sương quanh chân trời; hiệu ứng gắn được vào Stage như billboard | Hướng gió, màu, vệt mây không phải dữ liệu khí tượng; không mô phỏng truyền bức xạ | 5/10 |
| GEO006 | Khối mẫu 3D có bề mặt hạt, các lớp xiên dừng ở ranh giới, thước đồng phẳng 0–10 cm cho mô hình | Phép tương tự cồn cát gió, không phải mẫu thật, không khẳng định thành phần/hình lớp đo được | 5/10 |

Nguồn NASA Science (dữ kiện dùng để định hướng, không lấy ảnh): [Titan Facts](https://science.nasa.gov/saturn/moons/titan/facts/) về khí quyển dày, sương mù và hồ hydrocarbon trên bề mặt; [Revealing Titan’s Rugged Surface](https://science.nasa.gov/solar-system/planets/saturn/saturn-moons/revealing-titans-rugged-surface/) về các cồn cát/trầm tích và cách hiểu từ dữ liệu Cassini/Huygens. Không đưa thông tin đại dương ngầm vào cụm này.

Lệnh QA: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -p test_titan_atmosphere_qa.py -v`: 3/3 PASS. Giới hạn mẫu 5/10; không sản xuất phim, không lập lịch, không dùng API trả phí. Đo CPU ảnh final: FX011 1,450 s; GEO006 0,084 s; CAM023 2,093–2,438 s ở 3 mốc 720p khi chạy cùng tác vụ khác.

Clip QA CAM023 kỹ thuật: H.264 400×224, 12 fps, đúng 6,000 giây, ffprobe đọc đủ 72 khung. `ffmpeg -v error -xerror` giải mã toàn clip (exit 0). Chênh lệch mức xám giữa khung trung bình 1,443/255, tối đa 2,275/255; dựng CPU 50,805 s. Clip chỉ nằm trong build của môi trường kiểm thử, không commit.
