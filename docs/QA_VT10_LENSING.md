# VT10 · QA cụm và thấu kính hấp dẫn

Ảnh bằng chứng chung `qa/VT10-lensing.jpg`: 4 ảnh gốc 1280×720, xếp dọc rồi nén thành bảng 960×2160, thứ tự CAM029, SC008, SC055, FX018. Đã mở trực quan từng ảnh. Đây là **ảnh prototype 5/10**, không phải phim hoặc dữ liệu quan trắc. Dựng hoàn toàn bằng code trên CPU, không lấy lại ảnh của nguồn tham khảo.

| Mã | Điểm | Dấu hiệu trong ảnh và giới hạn |
|---|---:|---|
| CAM029 | 5 | Dựng hai góc máy thật trên cùng bộ tia hình học, một cố định một thay đổi nhẹ; mặt phẳng thấu kính minh họa, không phải đường truyền ánh sáng tính từ dữ liệu quan sát. |
| SC008 | 5 | Các thiên hà tụ quanh một lõi nhìn rõ, có kích thước, màu và hướng khác nhau; mật độ và thông số thiên hà chỉ là thủ tục. |
| SC055 | 5 | Cụm tiền cảnh tông ấm và cung sáng từ các thiên hà nền tách biệt; làm cong hình bằng phương trình thấu kính mỏng tròn làm mềm, trong tọa độ vô thứ nguyên. Chưa mô tả phân bố khối lượng của cụm thật. |
| FX018 | 5 | Hai vế cùng vị trí và kiểu nguồn, cùng vùng trời, thay có/không tác động thấu kính. Màu chỉ để đối chiếu nguồn, không biểu thị phép đo phổ hay độ dịch đỏ. |

- [NASA Hubble – Gravitational Lenses](https://science.nasa.gov/mission/hubble/science/science-behind-the-discoveries/hubble-gravitational-lenses/): khối lượng tiền cảnh bẻ cong ánh sáng nguồn phía sau, có thể tạo cung và nhiều ảnh.
- [NASA Hubble – Gravitational Lensing in Galaxy Cluster Abell 370](https://science.nasa.gov/asset/hubble/gravitational-lensing-in-galaxy-cluster-abell-370/): ví dụ quan sát dùng đối chiếu khái niệm, không dùng ảnh này làm đầu vào.
- [ESA – Einstein ring explained](https://www.esa.int/media/einstein-ring-explained): thiên thể xếp hàng gần đúng có thể cho ảnh dạng vòng, vòng hoàn chỉnh không mặc định cho mọi bố cục.

`python -m unittest discover -s tests -v`: chạy các bài kiểm route, ảnh riêng biệt, ánh xạ identity nếu tắt lens, tọa độ hữu hạn và góc nhìn phải của CAM029 đổi theo thời gian. Không tạo video.

CPU, giây mỗi ảnh gồm mã hóa JPG (720p):

```text
CAM029 0.091
SC008 2.338
SC055 2.578
FX018 0.122
Peak RSS KiB 163896
```

CAM029: clip kỹ thuật im lặng (không commit), H.264 1280×720, 24 fps, 72 khung / 3,000 giây, 73.209 byte. Render/mã hóa 2,581 giây, Python RSS 60.812 KiB. `ffprobe` xác nhận thông số, `ffmpeg -xerror … -f null -` giải mã hết không lỗi. Đã mở các khung 0/36/71: khung trái cố định theo thiết kế, mặt phẳng và hai đường tia ở khung phải chuyển nhẹ, nhãn an toàn. Full test suite: 25/25.
