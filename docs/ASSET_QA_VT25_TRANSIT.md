# QA VT25 – Đo quá cảnh ngoại hành tinh

Mốc gốc `e0d2c431f2cda493159daa74921e42e05173ef0f`. Ba ảnh gốc 1280×720 RGB đã được mở kiểm; bảng chứng cứ duy nhất `qa/VT25-transit-review.jpg`.

| Mã | Đã kiểm | Giới hạn | Điểm đề xuất |
|---|---|---|---:|
| EQ014 | Cắt mở ô quan sát để thấy các cụm thấu kính, đường sáng và mặt cảm biến CCD; model nhúng được trong cảnh | Dụng cụ quang trắc thiên văn minh họa, không phải bản sao hay sơ đồ chế tạo TESS; không mô tả thông số thấu kính thật | 5/10 |
| GFX009 | Đồ thị xuất từ diện tích phần đĩa sao bị che, có mô hình tối rìa; độ sáng ngoài quá cảnh chuẩn hóa 100%, giảm khoảng 1,79% trong ví dụ; quy ước trục, dấu mốc và mẫu nhiễu có chú thích | Một quỹ đạo tổng hợp, mẫu điểm có nhiễu giả lập, không dùng đo kích thước một ngoại hành tinh thật | 5/10 |
| SC086 | Hành tinh di chuyển qua đĩa sao bên trái, mức sáng và chỉ báo thời gian bên phải thay đổi đồng bộ bởi cùng tham số | Góc nhìn chiếu lên bầu trời, không phải ảnh của một hệ sao cụ thể | 5/10 |

Nguồn sơ cấp NASA Science: [What’s a transit?](https://science.nasa.gov/exoplanets/whats-a-transit/) cho hình học quá cảnh và sụt sáng; [TESS Cameras](https://science.nasa.gov/exoplanets/tess-spacecraft/cameras/) cho nguyên lý nhiều thấu kính và cảm biến CCD; [Exoplanet Watch: Analyze your data](https://science.nasa.gov/citizen-science/exoplanet-watch/how-to-contribute/how-to-analyze-your-data/) cho cách xem đường cong ánh sáng chuẩn hóa và phân tích phép đo. Không chép ảnh, số liệu đo hoặc bản vẽ từ nguồn.

QA: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -p test_transit_vt25_qa.py -v` đạt 3/3; kiểm đối xứng đường cong, không che khuất thì sáng chuẩn 100%, trường hợp đĩa đồng nhất cho mức che hình học gần bình phương tỷ số bán kính, chụp lặp RGB 720p, chuyển động đồng bộ hai khung, giới hạn Board và khả năng đặt thiết bị trong cảnh. Cả 3 chạy qua pipeline kiểm thử chuẩn 448×252. Render CPU lần cuối: EQ014 0,079 s; GFX009 0,033 s; SC086 0,032 s. Chỉ tạo ảnh QA, không sản xuất phim, không đặt lịch, không dùng API trả phí.
