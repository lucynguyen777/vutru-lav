# QA: chuyển nét, bám khóa, cảnh sơ khai và hai bàn lab

| Mã | Thay đổi và bằng chứng đã xem | Giới hạn | Điểm |
|---|---|---|---:|
| CAM024 | Chuyển nét từ mẫu vàng gần sang mẫu xanh xa; làm mờ hai lớp riêng, máy và tiêu cự đứng yên. | Gaussian theo lớp, không mô phỏng quang học vật lý. | 5 |
| CAM027 | Chủ thể giữ đúng vị trí và kích thước; camera và tàu cùng chạy trên đường cong, hậu cảnh đổi vị trí. | Đường bay thử, không phải dữ liệu tàu thật. | 5 |
| SC028 | Ba lớp địa hình, mặt nước tối và dải nham thạch có nguồn sáng tương phản. | Một minh họa, không chốt niên đại, nhiệt độ hay quy mô biển. | 5 |
| SC039 | Thay khối mẫu của nền bằng kính có ống ngắm, vật kính, bệ lam và vùng chiếu vàng; thanh đèn lùi về hậu cảnh. | Hình học và chiếu sáng cách điệu. | 5 |
| SC040 | Tách bộ quang khỏi nền, phổ màu hướng về cụm thu và màn hiển thị; đồ họa hiện màn hình là dữ liệu giả lập. | Bối cảnh, không phải sơ đồ vận hành hay phép đo. | 5 |

SC028 tham chiếu bài tổng hợp [Ancient Crystals Suggest Earlier Ocean, NASA](https://science.nasa.gov/earth/earth-observatory/ancient-crystals-suggest-earlier-ocean/) và [Giant Asteroids Battered Early Earth, NASA](https://astrobiology.nasa.gov/news/giant-asteroids-battered-early-earth/), truy cập 21/12/2026. Không khẳng định cả Trái Đất luôn phủ magma, không dùng ảnh ngoài. Hai bối cảnh lab và hai góc máy dùng mô hình thủ tục, không phải ảnh thiết bị thật.

Ảnh gốc 1280×720 ở [qa/camera-lab2](../qa/camera-lab2/). CAM024 lưu khung đầu để có một mẫu đang nét; đã mở cả khung đầu, giữa và cuối hai camera. Hai chuỗi thật 48 khung tại 12 fps, H.264 1280×720: giải mã sạch `ffmpeg -v error -xerror`; `ffprobe` xác nhận 48 khung. CAM024 thay đổi 33/47 cặp khung (có giữ nét hai đầu), chênh trung bình tối đa 0,09913/255; CAM027 thay đổi 47/47 cặp, tối đa 0,40566/255. Các cảnh tĩnh chấm bố cục tại 16:9, chưa duyệt dọc. Không commit MP4.
