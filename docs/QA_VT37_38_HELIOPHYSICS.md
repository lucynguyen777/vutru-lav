# VT37–38 · QA nhật quyển, bụi liên sao và thoát khí quyển Sao Hỏa

Năm ảnh gốc 1280×720 đã mở kiểm trực quan; bảng gộp `qa/VT37-38-heliophysics.jpg` đọc theo hàng: FX006, SC015; SC059, FX001; SC085. Toàn bộ điểm ảnh tạo bằng mã CPU, không dùng ảnh NASA/ESA, API trả phí hoặc thiết bị ngoài. Đây là prototype 5/10, không phải ảnh khoa học hay QA phim.

| Mã | Điểm | Đã kiểm và hạn chế |
|---|---:|---|
| FX006 | 5 | Hình đĩa Mặt Trời cắt mép có chủ ý; chấm plasma lan ra theo các đường giả định. Không cho biết thành phần theo màu, tốc độ, kích thước hạt hay mật độ. |
| SC015 | 5 | Dải và hạt thưa để biểu diễn môi trường có khí, plasma và bụi, không phải dòng đo tại vị trí của Voyager. |
| SC059 | 5 | Tách nhật mãn và vùng Oort giả thuyết; Voyager 1 vượt nhật mãn năm 2012, không đồng nghĩa ra khỏi toàn bộ Hệ Mặt Trời. Mũi tên biểu thị hướng, không phải quỹ đạo. |
| FX001 | 5 | Hạt gần lớn và trôi nhanh hơn để đọc lớp chiều sâu; màu, kích thước và mật độ không vật lý. |
| SC085 | 5 | Tách trực quan ion bị tác động điện từ và hạt trung hòa có thể bật ra sau va chạm. Sơ đồ chỉ hai cơ chế, không thay thế các quá trình thoát nhiệt hoặc bản đồ dòng MAVEN. |

Nguồn sơ cấp:
- [NASA: What Is the Solar Wind?](https://science.nasa.gov/sun/what-is-the-solar-wind/): plasma lan ra từ vành nhật hoa, có hạt mang điện.
- [NASA: Our Interstellar Medium](https://science.nasa.gov/svs/our-interstellar-medium/) và [NASA: Voyager Interstellar Science](https://science.nasa.gov/mission/voyager/interstellar-science/): ngữ cảnh vật chất giữa các sao và các quan sát trên quỹ đạo Voyager.
- [NASA: Voyager 1](https://science.nasa.gov/mission/voyager/voyager-1/) và [NASA: Oort Cloud Facts](https://science.nasa.gov/solar-system/oort-cloud/facts/): sự kiện 2012 và phân biệt với vùng Oort giả thuyết.
- [NASA: MAVEN Makes First Observation of Atmospheric Sputtering at Mars](https://science.nasa.gov/missions/maven/nasas-maven-makes-first-observation-of-atmospheric-sputtering-at-mars/) và [NASA SVS: Stripping the Martian Atmosphere](https://science.nasa.gov/svs/stripping-the-martian-atmosphere/): phân biệt tương tác hạt đến với sự phóng hạt trung hòa và thoát do ion.

`python -m unittest discover -s tests -p test_interstellar_vt37_qa.py -v`: 2/2 đạt, kiểm định tuyến ảnh, kích thước gốc, chuyển động hạt và vùng nhãn cố định. Render + ghi PNG 0,050–0,280 giây/ảnh; RSS đỉnh 102.900 KiB. Không có mã camera hoặc clip mới trong lô.

Kiểm tra toàn repo trên base 16c42db: `python -m unittest discover -s tests -v`, 94/94 đạt (106,569 giây); `git diff --check` sạch.
