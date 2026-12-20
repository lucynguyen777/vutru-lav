# QA tài sản thiết bị, 21/12/2026 (giờ Hà Nội)

Chỉ nâng tài sản của repo, không có phim, dịch vụ trả phí hoặc lịch. Các mô hình được dựng thủ tục bằng mã trong repo; nguồn NASA/JPL chỉ dùng tham chiếu hình dạng, không sao chép ảnh, lưới, logo hoặc dữ liệu bên ngoài. Không dùng các mô hình này như sơ đồ lắp ráp, hình theo tỷ lệ hoặc đánh giá tính năng thật.

| Mã | Điểm nền → prototype | Thấy khi mở JPG 1280×720 | Hạn chế và lần sau |
|---|---|---|---|
| EQ001 | 4 → 5 | Thân quang học bạc có vành; miệng mở; hai cánh pin có ô và hai chảo liên lạc | Cửa mở, các móc và chi tiết service bay chỉ biểu diễn; cải thiện bản lề/cánh theo sơ đồ |
| EQ002 | 4 → 5 | 18 mảnh lục giác vàng, tâm trống; gương phụ trên giá và năm lá chắn | Độ cong, khung đỡ và foil giản lược; tách lớp sáng/tối khi lên cận cảnh |
| EQ004 | 3 → 5 | Ăng-ten chảo, cần từ kế có kết cấu, thân kim loại và Huygens chưa tách | Không tái tạo anten/cảm biến hay phần quang học bên trong; tinh chỉnh vị trí khi dùng minh họa cận |
| EQ005 | 4 → 5 | Cột máy ảnh, bánh có gờ, càng treo cách điệu, tay và turret, nguồn điện phía sau | Ảnh ngắm chỉ thấy bốn trong sáu bánh do che khuất, mô hình đủ sáu; địa hình/bóng giản lược, không tái dựng Jezero |
| EQ006 | 3 → 5 | Hai tấm pin, thân bọc foil, khoang trả mẫu dạng nón thấp; TAGSAM riêng với đầu lấy mẫu, không nhầm hai khối | Không theo tỷ lệ thật; khớp tay lấy mẫu tĩnh, không mô phỏng lấy mẫu |

## Nguồn tham khảo chính thức

- EQ001: [NASA Hubble Design](https://science.nasa.gov/mission/hubble/observatory/design/) và [NASA sơ đồ Hubble](https://www.nasa.gov/wp-content/uploads/2015/02/hubble_telescope_diagram.pdf): thân phản xạ Cassegrain, cửa chặn ánh sáng, hai cánh pin và hai ăng-ten.
- EQ002: [NASA Telescope Overview](https://science.nasa.gov/mission/webb/science-overview/science-explainers/telescope-overview/) và [NASA sơ đồ Webb](https://science.nasa.gov/asset/webb/webb-telescope-spacecraft-diagram/): 18 gương xếp thành vòng quanh tâm, kính phụ nhô trước và 5 lớp Kapton.
- EQ004: [NASA Cassini Orbiter](https://science.nasa.gov/mission/cassini/spacecraft/cassini-orbiter/), [JPL arrival press kit](https://www.jpl.nasa.gov/news/press_kits/cassini-arrival.pdf) và [NASA history](https://www.nasa.gov/history/15-years-ago-cassini-huygens-begins-to-reveal-saturns-secrets/): chảo lớn cố định, cần từ kế, cột ăng-ten phụ và Huygens bên hông trước khi tách.
- EQ005: [NASA Rover Components](https://science.nasa.gov/mission/mars-2020-perseverance/rover-components/) và [JPL launch press kit](https://www.jpl.nasa.gov/news/press_kits/mars_2020/launch/mission/spacecraft/perseverance_rover/): sáu bánh bộ treo rocker-bogie, cột quan sát và tay có turret đầu khoan.
- EQ006: [NASA Spacecraft and Instrument Animations](https://science.nasa.gov/svs/osiris-rex-spacecraft-and-instrument-animations/): hai cánh pin, khoang trả mẫu và tay gấp lấy mẫu TAGSAM.

## Bằng chứng

- Các ảnh 720p đã mở từng mã ở cây kiểm riêng; bản ghép lưu tại [qa/space-gear/overview.jpg](../qa/space-gear/overview.jpg).
- Render CPU đơn 1280×720 tại t=0,4, chưa tính JPEG: EQ001 0,078 s; EQ002 0,033 s; EQ004 0,052 s; EQ005 0,118 s; EQ006 0,064 s trong cùng một lần thực đo. Đây không phải benchmark render phim.
- `python -m unittest discover -s tests -v`: 8/8 kiểm thử xanh trong 9,825 s trên cây riêng. Bài mới kiểm render HD và cache, tính xác định, camera thay đổi thực giữa t=0,08 và 0,82, và JPEG đúng kích thước. Không thay thế QA hoạt họa sản xuất.
