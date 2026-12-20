# QA tài sản Sao Mộc, Sao Thổ và Titan

Đây là **preview prototype 5/10**, không phải phim, ảnh quan sát, mô hình 3D lưới hoặc dữ liệu dựng theo tỷ lệ. Dùng Pillow + NumPy trên CPU; toàn bộ điểm ảnh tạo từ code, không lấy ảnh NASA hoặc dịch vụ trả phí.

| ID | Bằng chứng đã mở 1280×720 | Điểm | Dấu hiệu và giới hạn |
|---|---|---:|---|
| PL005 | overview.jpg | 5 | Chân dung cầu dẹt có dải mây và xoáy Vết Đỏ Lớn ở bán cầu nam; trường mây thủ tục và vị trí quay không phải dữ liệu quan sát. |
| PL006 | overview.jpg | 5 | Dải C/B/A, khe Cassini và lớp vành đai che khuất thân đúng thứ tự; không thể hiện các vành mờ, không hiệu chuẩn bán kính/độ dày. |
| PL012 | overview.jpg | 5 | Viền sương cam và đĩa khí quyển nổi trên nền tối; cố ý không vẽ hồ, núi hay bề mặt trong khung ánh sáng thấy được. Chưa mô phỏng tán xạ theo bước sóng. |
| SC024 | overview.jpg | 5 | Cận cảnh khác PL005: nhấn dải mây và hình xoáy Vết Đỏ Lớn; đáy ra ngoài vùng hình có chủ ý; chưa mô phỏng động lực khí quyển. |
| SC025 | overview.jpg | 5 | Góc mở vành lớn hơn PL006 nên thấy rõ khe giữa B/A và mặt phẳng có trước/sau; bóng là xấp xỉ giải tích, không dùng lịch thiên văn. |

## Nguồn NASA Science

- [Jupiter Facts](https://science.nasa.gov/jupiter/jupiter-facts/): dải mây/xoáy khí quyển và Vết Đỏ Lớn. Dùng để xác định đặc điểm, không chép ảnh hay gán kích thước cố định cho vết bão.
- [Saturn Facts](https://science.nasa.gov/saturn/facts/): thành phần và trật tự các vành; phân khu Cassini nằm giữa B và A.
- [Titan Facts](https://science.nasa.gov/saturn/moons/titan/facts/): tầng sương màu cam/vàng che bề mặt trong ánh sáng khả kiến.

## Kiểm thử và QA

- Đã trực tiếp mở từng JPG cuối, kiểm chi tiết, ánh sáng, chữ và viền vùng hình; không chấm từ kết quả test tự động.
- `python -m unittest discover -s tests -v` tại nhánh thử: 9 kiểm thử đạt, gồm route, tính lặp, thay đổi theo thời gian và xuất ảnh đủ 1280×720. Test tích hợp có thể khác; log bộ test có thể thay đổi theo nhánh tích hợp.
- `render-times.tsv` là phép đo CPU từng preview gồm mã hóa JPG; `process-resource.txt` là một lần đo tổng cả năm lần render và xác minh JPG, không phải yêu cầu RAM tối thiểu.
