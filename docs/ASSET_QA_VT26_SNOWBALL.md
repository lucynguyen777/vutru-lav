# QA VT26 – Trái Đất tuyết cầu và dấu vết băng hà

Mốc đầu `991b0d5769c8e44a5c81ba1129c462947e7ffde9`. 4 ảnh gốc RGB 1280×720 đã mở kiểm từng ảnh; bảng ghép duy nhất `qa/VT26-Snowball-review.jpg`. Tất cả do mã dựng CPU, không sử dụng ảnh/mesh bên ngoài.

| Mã | Diễn giải nhìn thấy | Giới hạn | Điểm đề xuất |
|---|---|---|---:|
| SC031 | Quả cầu phủ băng rộng, viền khí quyển, minh họa nhỏ cho khả năng có biển hở; camera giữ được thay đổi góc/tiêu cự | Hai kịch bản không phải bản đồ băng cổ, không kết luận thời gian/vị trí biển hở xưa | 5/10 |
| FX016 | Lõi sáu cạnh, sáu nhánh đều góc và có nhánh bên, phát triển liên tục từ tâm | Kiểu dendrit tạo thủ tục, không mô phỏng nhiệt độ, độ ẩm, tốc độ thật hay mọi dạng tinh thể | 5/10 |
| GEO031 | Khối đá đầy đủ cạnh, mặt trên có các vết gần song song, thước của mô hình 0–10 cm | Không phải mẫu thực địa hay quy mô vết đo được; không suy chiều dịch chuyển chỉ từ hình | 5/10 |
| GFX027 | Bản đồ nhiệt định tính vĩ độ–giai đoạn, thang tương đối ấm/lạnh, cơ chế phản hồi băng–phản xạ | Không có số đo °C, không định tuổi, không tái tạo các mùa hay đại dương tại một địa điểm | 5/10 |

Nguồn: nghiên cứu gốc [Hoffman và cộng sự, Science 1998](https://pubmed.ncbi.nlm.nih.gov/9721097/) về giả thuyết băng hà toàn cầu; nghiên cứu gốc [Nature Communications 2023](https://www.nature.com/articles/s41467-023-37172-x) về bằng chứng vùng biển hở trong giai đoạn cuối Marinoan (hình nhỏ chỉ minh họa khả năng, không khái quát cho đỉnh băng hà); [NASA Earth Observatory về suất phản xạ](https://science.nasa.gov/earth/earth-observatory/earths-albedo-in-decline-5484/); [Libbrecht/Caltech về tăng trưởng tinh thể tuyết](https://www.its.caltech.edu/~atomic/snowcrystals/faqs/faqs.htm); [NPS về vết xước băng hà](https://www.nps.gov/articles/glacialstriations.htm). Không chép hình các nguồn.

QA: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -p test_snowball_vt26_qa.py -v` 3/3 đạt, kiểm 4 ảnh bit-repeatable, sáu hướng cách nhau 60° và phát triển liên tục, giới hạn thang định tính, thay góc máy và đường gọi tái dùng Board/world. `pipeline.studio.run_item()` 448×252: 4/4 pass. CPU 720p đo cuối SC031 0,504 s; FX016 0,059 s; GEO031 0,182 s; GFX027 0,034 s. Không làm phim hoặc đặt lịch, không chi phí ngoài.
