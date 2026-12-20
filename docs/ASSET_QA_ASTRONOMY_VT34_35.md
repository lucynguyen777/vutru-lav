# QA VT34/VT35: Sao Mộc, Proxima b, thu vô tuyến và giả thuyết Hành tinh 9

Mốc đầu `16c42db44fe09ae41f32406e0644cd4cfbb3afa9`. Năm tài sản làm bằng mã CPU, không sao chép ảnh, bản đồ, mesh hoặc dữ liệu đo. Đã mở kiểm từng ảnh gốc RGB 1280×720; bảng ghép duy nhất `qa/VT34-35-astronomy-review.jpg`.

| Mã | Đã kiểm trên ảnh | Giới hạn | Điểm đề xuất |
|---|---|---|---:|
| SC067 | Hai họa tiết mây rõ và xoáy biến dạng dải mây, nhìn từ trên đỉnh mây; đổi góc/time xuất ảnh khác | Không là ảnh Juno hay bản đồ thời tiết; không vẽ mặt đất rắn | 5/10 |
| SC083 | Hai phổ thời gian–tần số mô phỏng có vệt hẹp gần như trùng, nền nhiễu riêng và chú giải “cần kiểm tra” | Không phải dữ liệu BLC1 hay bằng chứng ngoài Trái Đất; sự lặp lại là dấu hiệu định hướng kiểm tra chứ không kết luận nguồn | 5/10 |
| PL023 | Tách vật thể đã phát hiện bằng vận tốc xuyên tâm khỏi màu/hình minh họa; chu kỳ 11,2 ngày, bán trục lớn khoảng 0,049 AU | Không có chi tiết địa hình quan trắc, không diễn giải khí quyển/nước/sự sống, không vẽ theo tỷ lệ | 5/10 |
| EQ012 | Ba kính thu thụ động có mặt phản xạ và bộ thu ở tiêu điểm; nhúng được vào Stage | Không tái tạo thông số, bố trí hay thiết bị của Allen Telescope Array | 5/10 |
| PL024 | Biểu tượng dấu hỏi, ghi rõ chưa phát hiện, không mô phỏng bề mặt, không khẳng định vị trí/kích thước | Khái niệm giả thuyết, không phải tọa độ/bản đồ/ảnh phát hiện | 5/10 |

Nguồn chính: [NASA – Jupiter Facts](https://science.nasa.gov/jupiter/jupiter-facts/) cho các dải mây và xoáy; [bài nghiên cứu gốc xác minh BLC1](https://www.nature.com/articles/s41550-021-01508-8) cho kiểm tra nhiễu vô tuyến; [ESO – thông báo phát hiện Proxima b bằng vận tốc xuyên tâm năm 2016](https://www.eso.org/public/news/eso1629/) và [NASA Exoplanet Catalog](https://science.nasa.gov/exoplanet-catalog/proxima-centauri-b/) cho số chu kỳ/khoảng cách; [SETI Institute](https://www.seti.org/about/faq/) mô tả cụm kính thu của họ; [NASA – Hypothetical Planet X](https://science.nasa.gov/solar-system/planet-x/) cho trạng thái chưa phát hiện. Chỉ dùng dữ kiện và nguyên lý, không nhập tài nguyên ngoài.

QA: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -p test_astronomy_vt34_35_qa.py -v`: 3/3 đạt (5 ảnh lặp byte, mô hình world, góc máy và mây thay đổi, xác nhận phổ là tổng hợp và phân biệt phát hiện/giả thuyết). `pipeline.studio.run_item()` 448×252: 5/5 đạt, `git diff --check` sạch. CPU lần xuất ảnh 720p cuối môi trường đang có tải: 0,036–0,963 giây mỗi ảnh. Không sản xuất phim, không đặt lịch, không dịch vụ trả phí.
