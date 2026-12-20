# QA đài quan sát và tàu thám hiểm, 21/12/2026

Mọi mô hình là mã thủ tục CPU, nguồn chính thức chỉ để tham chiếu, không nhúng hình/logo/mesh bên ngoài. Không dựng phim, không lên lịch, không phát sinh chi phí. Cả năm ảnh JPG 1280×720 đã mở để xem riêng. Đây là điểm cho bản nguyên mẫu, không phải phê duyệt sản xuất.

| Mã | Nền → QA | Đã thấy trong JPG | Cần cải thiện |
|---|---|---|---|
| EQ010 | 3 → 5 | Bốn tháp UT hình trụ, mỗi tháp có cửa quan sát riêng; sân quan sát và khối phụ | Địa hình/bố trí định tính, không có hầm ghép chùm tia thật; góc máy xa chưa đủ tài liệu cho dựng cận |
| EQ016 | 3 → 5 | Ba cánh pin chia phần và đặt quanh thân lục giác, chảo trên đỉnh và một cần ngoài cánh | Chưa dựng chi tiết cơ cấu gập hoặc bố trí mọi thiết bị |
| EQ017 | 3 → 5 | Dáng lưới bất đối xứng của ăng-ten bung không hết, thân, cần dài và cụm bên hông | Mô tả một trạng thái định tính, không suy ra chính xác góc của từng nan |
| EQ018 | 3 → 5 | Hai cánh pin kép, chảo bạc và khối camera HiRISE tối nổi trên thân | Không dùng vị trí/tỷ lệ các khối để làm sơ đồ kỹ thuật |
| EQ019 | 3 → 5 | Bánh xe có gờ, cột mắt lớn/nhỏ, tay lấy mẫu và khối điện phía sau | Có sáu bánh, ảnh hero thấy bốn do che khuất; nền Sao Hỏa tưởng tượng, không tái dựng hố Gale |

## Nguồn chính thức

- EQ010: [ESO, Very Large Telescope Interferometer](https://www.eso.org/public/teles-instr/paranal-observatory/vlt/vlti/) và [ESO, GRAVITY+ và quỹ đạo sao S2](https://www.eso.org/public/blog/gravity-leap-vlti/). VLTI có thể ghép ánh sáng từ bốn UT hoặc bốn AT; ảnh này chỉ dựng tượng trưng bốn UT, không ngụ ý cả 4 luôn quan sát một lần. Công cụ GRAVITY đã được dùng theo dõi S2.
- EQ016: [NASA Science, Juno](https://science.nasa.gov/mission/juno/) và [JPL, Juno Spacecraft](https://www.jpl.nasa.gov/news/press_kits/juno/spacecraft/): thân lục giác, ba cánh quang điện ghép đoạn, ăng-ten lớn trên đỉnh.
- EQ017: [NASA, Galileo Science](https://science.nasa.gov/mission/galileo/galileo-science/) và [NASA, Onboard Systems](https://science.nasa.gov/learn/basics-of-space-flight/chapter11-2/): ăng-ten độ lợi cao không mở hết, Galileo dùng ăng-ten độ lợi thấp để truyền dữ liệu.
- EQ018: [NASA hình tham chiếu MRO](https://science.nasa.gov/photojournal/mars-reconnaissance-orbiter-front-view-artists-concept/) và [NASA Mars Reconnaissance Orbiter Arrival Press Kit, tr. 37](https://science.nasa.gov/wp-content/uploads/2024/03/44745_mro-arrival.pdf#page=37): hai cánh pin, ăng-ten bạc, camera HiRISE bọc vật liệu tối.
- EQ019: [NASA Curiosity at Kennedy Space Center](https://science.nasa.gov/resource/curiosity-at-kennedy-space-center/) và [NASA ảnh cột camera Curiosity](https://science.nasa.gov/photojournal/top-of-mars-rover-curiositys-remote-sensing-mast/): sáu bánh, cột cảm biến và camera, tay và đầu công cụ.

## QA kỹ thuật

- `python -m unittest discover -s tests -v`: **14/14**, 15,019 s trên cây riêng. Test mới kiểm đủ mã, render thật/cache tại HD, JPEG phải khớp với render, tính xác định và đổi góc đủ nhìn thấy ở hai thời điểm.
- Một lần đo CPU, khung 1280×720 tại t=0,4 chưa gồm ghi JPEG: EQ010 0,077 s; EQ016 0,054 s; EQ017 0,042 s; EQ018 0,040 s; EQ019 0,074 s. Đây là đo khung tĩnh, không phải tốc độ dựng phim.
- Bằng chứng riêng: `qa/EQ010-expedition-qa.jpg`, `qa/EQ016-expedition-qa.jpg`, `qa/EQ017-expedition-qa.jpg`, `qa/EQ018-expedition-qa.jpg`, `qa/EQ019-expedition-qa.jpg`.
