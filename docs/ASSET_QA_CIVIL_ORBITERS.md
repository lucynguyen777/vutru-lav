# QA năm tàu khảo sát, quan sát dân sự

Tài sản thủ tục mới, không dùng ảnh, logo hoặc mesh từ NASA. Ảnh `qa/EQ-civil-orbiters-05.jpg` là montage từ năm render CPU 1280×720, đã mở từng ô. Điểm là mức nguyên mẫu và không dùng các hình làm bản vẽ thiết kế kỹ thuật hay mô hình vận hành.

| Mã | Nền → QA | Thấy trong ảnh | Giới hạn |
|---|---|---|---|
| EQ007 | 3 → 5 | Voyager 1: chảo liên lạc chủ đạo, cần từ kế dài dạng giàn, đĩa vàng và nhóm khối ở các cần khác | Không khắc lại nội dung đĩa vàng; không theo tỷ lệ các cần hay chi tiết từng cảm biến |
| EQ008 | 3 → 5 | New Horizons: thân gần tam giác, chảo liên lạc, một khối hình trụ có gân bên hông, không có cánh pin | Vị trí các khối sau chảo chỉ định tính; hình không mô tả chi tiết bên trong |
| EQ020 | 3 → 5 | MAVEN: hai cánh pin gập góc, từ kế ở đầu cánh, chảo và phần nhô dụng cụ | Không dựng trạng thái vận hành hay sơ đồ chính xác của dụng cụ |
| EQ021 | 3 → 5 | Kepler: ống quang dài để đo độ sáng, phần chắn nắng và cánh pin cố định một bên | Không mô phỏng quang học, CCD hoặc hiệu suất đo |
| EQ022 | 3 → 5 | TESS: bốn camera thành một hàng trên khối quan sát và hai dãy pin | Cụm đặt hướng để nhìn rõ bốn cửa; không dùng hình để suy trường nhìn hoặc các góc thật |

## Nguồn chính thức

- [NASA Voyager — Model of Voyager](https://science.nasa.gov/photojournal/model-of-voyager-artist-concept/) và [Voyager FAQ](https://science.nasa.gov/mission/voyager/frequently-asked-questions/): chảo độ lợi cao, đĩa Golden Record và cần từ kế.
- [NASA Planetary Data System — New Horizons spacecraft](https://pds.nasa.gov/ds-view/pds/viewContext.jsp?identifier=urn%3Anasa%3Apds%3Acontext%3Ainstrument_host%3Aspacecraft.nh&version=1.5): thân gần tam giác, chảo, khối phát điện ở đỉnh, không phụ thuộc pin Mặt Trời.
- [NASA — MAVEN orbiter visual reference](https://science.nasa.gov/resource/maven-orbiter-3d-model/) và [MAVEN’s Magnetometer](https://science.nasa.gov/blogs/maven/2013/11/05/mavens-magnetometer/): hình dáng tàu và cảm biến từ kế ở mỗi đầu cánh. Chỉ tham chiếu bố cục nguyên mẫu, không nhập mesh NASA.
- [JPL — Kepler Launch Press Kit, sơ đồ trang 20](https://www.jpl.nasa.gov/news/press_kits/Kepler-presskit-2-19-smfile.pdf#page=20): photometer, tấm chắn nắng, dãy pin, khối thiết bị.
- [NASA — TESS Cameras](https://science.nasa.gov/exoplanets/tess-spacecraft/cameras/) và [NASA — TESS camera layout](https://science.nasa.gov/wp-content/uploads/2023/10/Exoplanets_Coloring_Book_07-22-2016.pdf#page=17): bốn camera chung một tổ hợp, có tấm chắn và hai dãy pin. Không dùng hình minh họa NASA trong kết quả.

## Kiểm thử

- `python -m unittest discover -s tests -p 'test_civil_orbiters_qa.py' -v`: 2/2 trong 5,575 s. Kiểm năm route HD và khung đệm khớp JPG, năm model riêng biệt, orbit đổi góc nhìn thực.
- Một lượt đo CPU mỗi ảnh HD chưa tính lưu JPG: Voyager 0,140 s; New Horizons 0,085 s; MAVEN 0,059 s; Kepler 0,096 s; TESS 0,081 s.
- Không sản xuất phim, không đặt lịch, không phát sinh chi phí.
