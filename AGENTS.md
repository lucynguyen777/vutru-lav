# AGENTS.md — Phòng Lab Vũ Trụ

## 1. Mục tiêu và phạm vi

- Repo: `lucynguyen777/vutru-lav`.
- Xây một hệ thống sản xuất phim tài liệu khoa học tiếng Việt, có phim trường 3D và thư viện dùng lại được. Khán giả mục tiêu là người Việt Nam yêu thích khám phá vũ trụ, sinh học, nguồn gốc sự sống và tiến hóa.
- Nguồn công việc chính: `Phong-Lab-Vu-Tru-50-video-dai.xlsx` ở thư mục gốc. Đọc cả 5 sheet: **50 video**, **Đề cương**, **SEO video**, **SEO kênh**, **vidIQ**.
- Định vị trải nghiệm: **khoa học kể chuyện ban đêm cùng MC nữ Bống Xinh**. Giọng nữ dịu dàng, nhẹ nhàng, thư thái để người xem có thể nghe khi nghỉ ngơi hoặc trước khi ngủ. Giữ nội dung khoa học chính xác và không cam kết tác dụng điều trị mất ngủ.
- Sản xuất đúng 50 tập VT01–VT50, thời lượng tăng dần theo bốn đợt ở mục 1.1 và số phút riêng trong Excel. Tổng mục tiêu là 1.593 phút (26 giờ 33 phút). Không tạo Shorts trong phạm vi này.
- 20 tập khám phá vũ trụ, 15 tập tìm sự sống ngoài Trái Đất, 10 tập Trái Đất và tiến hóa, 5 tập câu hỏi khoa học còn bỏ ngỏ. Giữ mã tập, chủ đề và ý định tìm kiếm riêng của từng tập.
- Mục tiêu thiết kế: **250 tài sản đồ họa và hiệu ứng hình ảnh, 90 bối cảnh dùng chung, 30 kiểu chuyển động camera, 40 hiệu ứng âm thanh, 12 bản nhạc ambient, 11 giọng đọc và 8 mô-đun sản xuất**. Đây là quy mô mở rộng dài hạn. Lập danh mục đầy đủ ngay, triển khai dần theo nhu cầu các video và năng lực máy. Không chờ hoàn thành toàn bộ thư viện mới bắt đầu sản xuất. Số cảnh quay dự kiến 6.372–9.558 cho 1.593 phút nếu mỗi cảnh trung bình 10–15 giây. Cảnh quay thư giãn có thể kéo dài hơn khi phù hợp nên đây chỉ là dự toán. Được điều chỉnh nhịp theo nội dung. Không ép cắt cảnh hoặc kéo dài video để đạt số lượng.
- Bắt đầu bằng việc kiểm kê repo và máy dựng. Những số lượng nêu ở đây là chỉ tiêu thiết kế, không phải tài sản đã hoàn thành. Không báo cáo pass khi chưa chạy và kiểm tra thật.

### 1.1. Chiến thuật thời lượng theo thứ tự 50 tập

| Đợt | Mã tập | Số lượng | Thời lượng mỗi tập | Tổng phút dự kiến |
|---|---|---:|---|---:|
| 1 | VT01–VT10 | 10 | 9–10 phút | 96 |
| 2 | VT11–VT20 | 10 | 15–20 phút | 179 |
| 3 | VT21–VT30 | 10 | 30–35 phút | 322 |
| 4 | VT31–VT50 | 20 | 40–60 phút | 996 |
| | | **50** | | **1.593** |

- Bắt đầu với 10 tập ngắn để kiểm thử giọng MC Bống Xinh, nhạc nền, chủ đề và nhịp kể. Tăng dần thời lượng đúng đợt như trên để hình thành trải nghiệm nghe khoa học trước khi ngủ.
- Khi đã phát hành và có đủ dữ liệu, so sánh tỷ lệ nhấp, thời lượng xem trung bình, phút xem, giữ chân sau 30 giây và các mốc tương ứng, cùng ý kiến về âm thanh. Không mặc định video dài hơn sẽ nhiều view hơn. Đánh giá hiệu quả theo dữ liệu thật, ghi vào checkpoint.
- Với tập 30–60 phút, mở rộng thành nhiều lớp thông tin có liên quan, các câu chuyện và thí nghiệm, cách phát hiện, bối cảnh khoa học, giả thuyết và chứng cứ. Dẫn chuyện liền mạch để người nghe có thể nhắm mắt. Không nhồi nhạc hoặc lặp kịch bản để đủ phút. Thời lượng chính xác của từng tập lấy từ Excel.
- Không trì hoãn sản xuất nếu chưa có dữ liệu YouTube, tiếp tục theo bốn đợt đã giao. Nếu dữ liệu khiến cần thay đổi chiến lược lớn, ghi đề xuất và trình Tổng Thống.

## 2. Kiến trúc và tiêu chuẩn kỹ thuật

Ưu tiên chạy được trên CPU, tiết kiệm RAM/đĩa và dùng mã nguồn mở. Có thể chọn Blender render CPU hoặc WebGL/Three.js kèm renderer headless khi đã thử nghiệm trong môi trường hiện tại. Dùng Python/Node.js để điều phối và FFmpeg/FFprobe cho đóng gói, âm thanh, kiểm tra media. TTS tiếng Việt chạy cục bộ nếu khả thi. Không giả định có GPU, API trả phí, tài khoản dịch vụ hoặc quyền YouTube. Đo hiệu suất thật trước khi chọn renderer; không phụ thuộc một công cụ chưa cài được.

Tổ chức tối thiểu (điều chỉnh đường dẫn theo repo nếu đã có engine phù hợp):

| Thư mục | Công việc |
|---|---|
| `engine/` | Renderer, mô phỏng khoa học, camera, ánh sáng, vật liệu, compositor |
| `assets/` | Mô hình 3D, texture, rig, đồ họa, hiệu ứng, cấu hình tài sản |
| `scenes/` | Bối cảnh có tham số, ánh sáng, điểm đặt camera và animation |
| `episodes/VTxx/` | Hồ sơ riêng từng tập: nghiên cứu, script, storyboard, shotlist, âm thanh, SEO |
| `pipeline/` | Nhập Excel, lập kế hoạch, tạo job, dựng, render, TTS, mix, phụ đề, kiểm thử |
| `tests/` | Kiểm thử engine, vật lý, dữ liệu, timeline và lỗi hồi quy |
| `outputs/VTxx/` | MP4, thumbnail, SRT, metadata và QA (không commit media nặng) |
| `docs/` | ASSET_BIBLE.md, SCENE_BIBLE.md, SOURCES.md, LICENSES.md, PROGRESS.md và RUNBOOK.md |

Tạo CLI có tài liệu lệnh thực tế để chọn một mã tập, render cảnh, render tập, chạy lô, chạy QA và tiếp tục job đã gián đoạn. Lưu seed, phiên bản engine, hash đầu vào và thông số render. Lệnh chạy lại phải tái sử dụng phần đã hoàn tất nếu đầu vào không đổi. Có chế độ preview nhẹ trước khi render đầy đủ.

## 3. Thư viện 250 tài sản dùng chung

Lập `docs/ASSET_BIBLE.md` và manifest JSON/CSV cho tất cả ID bên dưới. Mỗi ID có tên, nhóm, mô tả khoa học, kích thước/đơn vị, file hoặc hàm tạo, vật liệu, chuyển động, nguồn tham khảo, giấy phép, biến thể mức chi tiết, trạng thái, tập sử dụng và QA. Các mô hình thủ tục hoặc dữ liệu quan sát được phép dùng thay cho mesh dựng tay nếu đáp ứng cảnh quay. Tạo các tài sản cần cho tập mở màn trước, hoàn thiện phần còn lại theo lô. Các tâm điểm khoa học phải có hình dáng riêng và biến thể tác nghiệp, không chỉ là một khối đổi màu.

### 3.1. Danh mục nền tảng (120 ID giữ nguyên)

| ID | Nhóm | SL | Danh sách định hướng (theo thứ tự ID) |
|---|---|---:|---|
| PL001–PL025 | Hành tinh, vệ tinh, tiểu hành tinh, ngoại hành tinh | 25 | Mặt Trời được quản lý ở nhóm AST; ở đây gồm Sao Thủy, Sao Kim, Trái Đất, Sao Hỏa, Sao Mộc, Sao Thổ, Sao Thiên Vương, Sao Hải Vương, Mặt Trăng, Europa, Enceladus, Titan, Ganymede, Sao Diêm Vương, Bennu, TRAPPIST-1 b/c/d/e/f/g/h (7 ID), Proxima Centauri b, hành tinh thứ chín giả định, ngoại hành tinh đá tổng quát. |
| AST001–AST020 | Thiên thể và hiện tượng | 20 | Mặt Trời, sao lùn đỏ, sao khối lượng lớn, sao khổng lồ đỏ, sao lùn trắng, sao neutron/pulsar, hố đen M87*, Sagittarius A*, cặp hố đen, đĩa bồi tụ và tia phản lực, tàn dư siêu tân tinh, tinh vân, cụm sao, Dải Ngân Hà, Andromeda, cụm thiên hà, thấu kính hấp dẫn, mô hình bức xạ nền vi sóng, mạng vũ trụ, bụi và sao chổi/sao băng. |
| EQ001–EQ015 | Tàu và thiết bị khoa học | 15 | Hubble, James Webb, Europa Clipper, Cassini, Perseverance, OSIRIS-REx, Voyager 1, New Horizons, đài vô tuyến EHT, đài quang học quan sát quỹ đạo sao, thiết bị LIGO, kính thiên văn vô tuyến SETI, máy quang phổ, thiết bị đo quá cảnh, khoang lấy/trả mẫu. |
| BIO001–BIO025 | Sinh vật và mô hình sinh học | 25 | Tế bào LUCA giả định, vi khuẩn và cổ khuẩn minh họa riêng (2 ID), vi khuẩn lam, tảo, sinh vật đơn bào, vi khuẩn hóa tổng hợp, giun ống thủy nhiệt, sinh vật biển sâu, Dickinsonia, Charnia, Kimberella, sinh vật đáy biển cổ tổng quát, Tiktaalik, cá vây thùy, động vật bốn chi sớm, Pakicetus, Ambulocetus, Basilosaurus, cá voi hiện đại có sơ đồ xương, khủng long chân thú, khủng long ăn thực vật, chim cổ, chim hiện đại, hominin minh họa cây tiến hóa (có biến thể được kiểm chứng). |
| GEO001–GEO015 | Địa chất và phòng lab | 15 | Đá trầm tích Sao Hỏa, mẫu Bennu, lõi băng, mặt cắt Europa, mặt cắt Enceladus, trầm tích Titan, miệng hố va chạm, lớp ranh giới địa chất K–Pg, stromatolite, đá và mạch khoáng thủy nhiệt, mẫu đá Trái Đất cổ, hóa thạch cá/chi (biến thể), bộ mẫu xương hóa thạch, kính hiển vi, bộ ống nghiệm/khay mẫu. |
| GFX001–GFX020 | Đồ họa khoa học | 20 | Thước năm ánh sáng, lịch vũ trụ, sơ đồ bóng hố đen, quỹ đạo sao S2, va chạm thiên hà, mặt cắt nội thất hành tinh, sơ đồ năng lượng và hóa học, phổ điện từ, đường cong ánh sáng quá cảnh, phổ hấp thụ khí quyển, vùng có thể ở được, chu kỳ sao, sơ đồ tiến hóa nguyên tố, dòng thời gian địa chất, cây tiến hóa, so sánh giải phẫu, sóng hấp dẫn, đồ thị Hubble, bản đồ có chú giải, đồ thị sai số/so sánh dữ liệu. |
| | **Tổng** | **120** | |

Tên và phương pháp dựng có thể tinh chỉnh sau nghiên cứu khoa học, giữ ổn định ID và ghi lý do sửa. Một ID có thể có các biến thể có ý nghĩa; không đếm bản sao, ảnh chụp hay nhiều LOD thành tài sản độc lập. Mô hình giả định như hành tinh thứ chín, LUCA, nội thất thiên thể chưa đo trực tiếp phải gắn nhãn minh họa đúng mức độ chắc chắn.

### 3.2. Danh mục bổ sung (130 ID mới)

Giữ nguyên PL001–PL025, AST001–AST020, EQ001–EQ015, BIO001–BIO025, GEO001–GEO015 và GFX001–GFX020. Mở rộng bằng các mã nối tiếp dưới đây. Cột cuối liệt kê lần lượt từng ID trong dải; ghi rõ nguồn khoa học và tình trạng minh họa trong manifest.

| ID | Nhóm | SL | Danh sách định hướng (theo thứ tự ID) |
|---|---|---:|---|
| PL026–PL040 | Hành tinh, vệ tinh và vật thể nhỏ | 15 | Io, Callisto, Triton, Charon, Mimas, Tethys, Dione, Rhea, Hyperion, Iapetus, Ceres, Vesta, Ryugu, sao chổi 67P, ngoại hành tinh khí khổng lồ tổng quát. |
| AST021–AST035 | Thiên thể và hiện tượng | 15 | tiền sao, sao lùn nâu, hệ sao đôi, sao siêu khổng lồ xanh, sao Wolf–Rayet, magnetar, hệ hai sao lùn trắng, hố đen khối lượng sao, hố đen khối lượng trung gian minh họa, quasar, nhân thiên hà hoạt động, cụm sao cầu, cụm sao mở, thiên hà lùn, quầng vật chất tối minh họa. |
| EQ016–EQ025 | Tàu và thiết bị khoa học | 10 | Juno, Galileo, Mars Reconnaissance Orbiter, Curiosity, MAVEN, Kepler, TESS, Chandra, XMM-Newton, Gaia. |
| BIO026–BIO060 | Sinh vật và giải phẫu | 35 | tế bào nhân thực minh họa, ty thể, lục lạp, màng tế bào, mô hình DNA, mô hình RNA, protein gấp cuộn, tardigrade, trùng lỗ, trùng roi, bọ ba thùy, Hallucigenia, Anomalocaris, bọt biển, sứa, san hô, ammonite, nautilus, cá sụn cổ, cá phổi, Acanthostega, Ichthyostega, lưỡng cư tổng quát, bò sát biển cổ, thú có vú cổ tổng quát, Archaeopteryx, Velociraptor, Triceratops, sauropod tổng quát, pterosaur, Australopithecus, Homo habilis, Homo erectus, Neanderthal, Homo sapiens minh họa giải phẫu. |
| GEO016–GEO035 | Địa chất, mẫu vật và lab | 20 | bazan, granit, đá phiến sét, sa thạch, đá vôi, thiên thạch chondrite carbon, olivin, pyrit, magnetit, hematit, hóa thạch ammonite, hóa thạch bọ ba thùy, hóa thạch phân, mặt cắt miệng hố va chạm, ống khói thủy nhiệt, đá có vết băng hà, thiết bị khoan mẫu, máy phân tích mẫu phổ cầm tay, lam kính mẫu vi sinh, bộ dụng cụ tách DNA minh họa. |
| GFX021–GFX035 | Đồ họa khoa học | 15 | chú giải phép đo và đơn vị, so sánh kích thước hành tinh, so sánh khoảng cách và quỹ đạo, hình học pha Mặt Trăng và nhật thực, sơ đồ khí nhà kính, mô hình thoát khí quyển, bản đồ nhiệt theo thời gian, mô hình tuần hoàn thủy văn, sơ đồ phản ứng hóa tổng hợp, cấu trúc phân tử và liên kết, dòng năng lượng hệ sinh thái, mặt cắt địa tầng có tuổi, so sánh dữ liệu quan sát và mô phỏng, biểu đồ xác suất và độ bất định, bảng kiểm chứng giả thuyết. |
| FX001–FX020 | Hiệu ứng hình ảnh và shader | 20 | trường hạt bụi không gian, bụi bề mặt hành tinh, vệt sao băng, dòng vật chất bồi tụ, tia phản lực có tham số, luồng plasma minh họa, lớp khí quyển tán xạ ánh sáng, cực quang, cột phun băng/hơi nước, phun trào núi lửa, mây và thời tiết, mưa chất lỏng theo bối cảnh, sóng nước, hạt chất lơ lửng dưới biển, bong bóng và đối lưu thủy nhiệt, băng kết tinh, đá vỡ và ejecta, mô phỏng trường thấu kính, chuyển động hạt vi mô, bộ hiệu ứng chuyển lớp cắt khoa học. |
| | **Tổng bổ sung** | **130** | |

### 3.3. Tổng quy mô thư viện

| Nhóm | Nền tảng | Bổ sung | Tổng |
|---|---:|---:|---:|
| Hành tinh và vật thể nhỏ (PL) | 25 | 15 | 40 |
| Thiên thể và hiện tượng (AST) | 20 | 15 | 35 |
| Thiết bị (EQ) | 15 | 10 | 25 |
| Sinh vật và giải phẫu (BIO) | 25 | 35 | 60 |
| Địa chất và lab (GEO) | 15 | 20 | 35 |
| Đồ họa khoa học (GFX) | 20 | 15 | 35 |
| Hiệu ứng hình ảnh (FX) | 0 | 20 | 20 |
| **Tổng** | **120** | **130** | **250** |

Các hiệu ứng FX là cấu hình/hàm có thể tái sử dụng. Một thiên thể AST và một hiệu ứng FX có thể cùng xuất hiện trong cảnh, nhưng chỉ đếm mỗi ID một lần nếu có chức năng và tài sản độc lập. Đối với sinh vật cổ, hình thái tái dựng phải dựa trên tài liệu chuyên ngành. Các danh mục trên là hàng đợi thiết kế để phát triển lâu dài, đánh dấu PLANNED trước khi thực sự xây dựng và kiểm thử.

## 4. Thư viện 90 bối cảnh có thể cấu hình

Lập `docs/SCENE_BIBLE.md` và manifest. Mỗi cảnh có không gian, thang đo, asset IDs, phần chuyển động, camera, ánh sáng, dữ liệu nguồn, thời lượng, ảnh preview và QA. Giữ 50 mã gốc và bổ sung 40 mã nối tiếp.

| ID | SL | Bối cảnh định hướng |
|---|---:|---|
| SC001–SC015 | 15 | Ảnh hố đen và đĩa sáng; trung tâm Ngân Hà; quỹ đạo sao; hai hố đen hợp nhất; xa điểm quan sát bằng năm ánh sáng; thiên hà xoắn ốc; hai thiên hà tiến gần; cụm thiên hà; vũ trụ sơ khai; tinh vân hình thành sao; sao tiến hóa; siêu tân tinh; pulsar; Hệ Mặt Trời nhìn xa; môi trường liên sao. |
| SC016–SC027 | 12 | Europa bề mặt; Europa đại dương dưới băng; Enceladus và cột phun; Titan khí quyển/sông hồ; Sao Hỏa Jezero; Sao Hỏa thạch tầng và bầu trời; Sao Kim; ngoại hành tinh quanh sao lùn đỏ; Sao Mộc; vành đai Sao Thổ; Ganymede; Sao Diêm Vương. |
| SC028–SC037 | 10 | Trái Đất sơ khai; đại dương vi sinh; thời kỳ oxy hóa; Trái Đất đóng băng; biển Ediacara; vùng nước nông thời cá vây thùy; tiến hóa cá voi; khủng long và môi trường; giai đoạn tiến hóa loài người; đáy biển thủy nhiệt. |
| SC038–SC042 | 5 | Phòng nghiên cứu mẫu đá; phòng kính hiển vi; phòng phân tích hóa học; bảo tàng hóa thạch; phòng quan sát và điều khiển kính thiên văn. |
| SC043–SC050 | 8 | Không gian sơ đồ quỹ đạo; quy mô và timeline; bảng phổ/đường cong ánh sáng; đồ họa mặt cắt; bản đồ có dữ liệu; cây tiến hóa; biểu đồ khoa học và sai số; đối chiếu hai mô hình/giả thuyết. |
| SC051–SC060 | 10 | Hệ sao đôi, vùng từ trường sao neutron, thiên hà hoạt động/quasar, hệ sao lùn trắng, thấu kính hấp dẫn chi tiết, cụm sao, dòng bồi tụ theo góc nhìn, trường vật thể nhỏ, vành ngoài Hệ Mặt Trời, sao lùn đỏ và ngoại hành tinh nhìn từ xa. |
| SC061–SC068 | 8 | Io núi lửa, Callisto hố va chạm, Triton băng lạnh, Ceres/Ryugu bề mặt vật thể nhỏ, Mặt Trăng địa hình, Sao Thủy địa hình, khí quyển hành tinh khí, tầng khí quyển ngoại hành tinh. |
| SC069–SC078 | 10 | Thế giới tế bào, tổ hợp phân tử, rạn biển cổ, biển Cambri, biển có bò sát cổ, rừng dương xỉ, môi trường chim cổ, địa tầng sau va chạm, môi trường thú cổ, cảnh biến thể sinh cảnh người cổ. |
| SC079–SC083 | 5 | Khu chuẩn bị mẫu thiên thạch, kho lưu trữ địa chất, lab sinh học phân tử, lab quang phổ, phòng phân tích dữ liệu quan sát. |
| SC084–SC090 | 7 | Sơ đồ nhiệt và khí hậu, sơ đồ thoát khí quyển, không gian so sánh quá cảnh, biểu đồ phản ứng hóa học, không gian đọc dữ liệu kính viễn vọng, bản đồ địa tầng tương tác camera, không gian minh họa phân tử và cấu trúc. |
| | **90** | |

Tái sử dụng cấu hình, vật liệu, rig, camera và renderer để giảm thời gian. Mỗi tập phải có shotlist riêng phù hợp lời thuyết minh; tránh lặp cùng khung hình vô nghĩa. Khi thiếu cảnh đặc thù, mở rộng scene có tham số hoặc bổ sung cảnh mới, không hi sinh tính chính xác để ép vào các mẫu đã định.

### 4.1. Thư viện 30 kiểu camera

| ID | SL | Kiểu chuyển động/Góc quay |
|---|---:|---|
| CAM001–CAM005 | 5 | toàn cảnh định vị tĩnh, trung cảnh theo chủ thể, cận cảnh di chuyển chậm, macro tập trung vào chi tiết, siêu cận cảnh vi mô. |
| CAM006–CAM010 | 5 | dolly tiến, dolly lùi, trượt ngang, nâng hạ camera, orbit quanh vật thể. |
| CAM011–CAM015 | 5 | orbit nghiêng, orbit cực, tracking theo tàu, tracking theo quỹ đạo thiên thể, fly-by có điểm định hướng. |
| CAM016–CAM020 | 5 | fly-through có giới hạn clipping, chuyển từ toàn cảnh tới cận cảnh theo thang đo, di chuyển từ bề mặt tới góc nhìn ngoài không gian, quan sát mặt cắt, đi dọc mặt cắt địa tầng. |
| CAM021–CAM025 | 5 | góc nhìn từ trên xuống, góc nhìn xiên thấp, góc nhìn ngang đường chân trời, rack focus mô phỏng cân nhắc, pan reveal chậm. |
| CAM026–CAM030 | 5 | tilt reveal chậm, camera khóa theo chủ thể đang di chuyển, camera tĩnh dành cho bảng dữ liệu, so sánh hai góc nhìn bằng khung chia, chuyển từ ảnh quan sát sang mô hình tương ứng. |
| **Tổng** | **30** | |

Camera có tham số vị trí, điểm nhìn, tiêu cự/FOV, thời lượng, đường chuyển động, easing và giới hạn clipping. Ưu tiên sự dễ hiểu, tỉ lệ đúng và khả năng đọc trên điện thoại. Kiểm preview từng kiểu khi đưa vào engine.

### 4.2. Thư viện 40 hiệu ứng âm thanh

| ID | SL | Âm thanh |
|---|---:|---|
| SFX001–SFX010 | 10 | nền không gian trừu tượng nhẹ, chuyển cảnh quy mô vũ trụ, tín hiệu điện tử ngắn, nhịp căng thẳng thấp, âm dâng mở cảnh, âm trầm minh họa thiên thể, xung nhịp dữ liệu, quét phổ, điểm báo dữ liệu, âm nhấn xuất hiện chú giải. |
| SFX011–SFX020 | 10 | gió nhẹ, gió mạnh có bối cảnh khí quyển, mưa, sóng nước, dòng nước chảy, lách tách băng, băng nứt, bọt khí dưới nước, dòng nước thủy nhiệt, chuyển động trầm tích. |
| SFX021–SFX030 | 10 | đá lăn, đá vỡ, địa hình rung minh họa, phun trào minh họa, va chạm nhẹ, tiếng thiết bị cơ khí, servo robot, động cơ phòng lab, tiếng nút bấm thiết bị, máy phân tích mẫu. |
| SFX031–SFX040 | 10 | kính hiển vi điều chỉnh, tiếng đặt lọ mẫu, âm mở cơ cấu tàu minh họa, âm tín hiệu liên lạc mô phỏng, bầu không khí rừng cổ minh họa, nền sinh cảnh biển cổ minh họa, âm dẫn sang câu hỏi, âm nhấn phát hiện, chuyển chương nhẹ, âm kết tập. |
| **Tổng** | **40** | |

Lưu manifest SFX gồm nguồn, giấy phép, tần số lấy mẫu, mức âm, file, biến thể, QA và thông tin ghi công nếu cần. Âm thanh mô phỏng phải phù hợp bối cảnh và không làm người xem hiểu rằng âm truyền qua chân không. Các chuyển âm dựa trên dữ liệu khoa học cần nguồn và cách chuyển đổi rõ ràng. Nhạc nền được quản lý độc lập. Camera và SFX không cộng vào 250 tài sản đồ họa.

## 5. Tám mô-đun sản xuất bắt buộc

1. **Dựng 3D:** tải/tạo asset, vật liệu PBR phù hợp, LOD, render headless và compositing.
2. **Mô phỏng khoa học:** chuyển động quỹ đạo, sự chiếu sáng, góc quan sát, hiện tượng thiên văn/sinh học; phân biệt mô phỏng định lượng với minh họa. Dùng đơn vị và thang đo rõ ràng, kiểm độ nhất quán.
3. **Camera:** toàn cảnh, trung cảnh, cận cảnh, macro, quỹ đạo, fly-through, tracking và camera tĩnh đọc biểu đồ. Chuyển động mượt, an toàn clipping, có điểm nhìn chính, tránh chóng mặt.
4. **Ánh sáng và hiệu ứng:** tương phản đủ đọc trên điện thoại, ánh sáng không gian, khí quyển, bụi, nước, băng, hiệu ứng hạt có giới hạn hợp lý. Hình ảnh điện ảnh nhưng không gây hiểu sai.
5. **TTS:** kế thừa VieNeu-TTS v3 Turbo từ repo video-youtube theo mục 5.1 bên dưới. Chuẩn bị 11 giọng Việt dùng chung, giữ giọng dẫn chính nhất quán, bổ sung từ điển phát âm tên khoa học, điều khiển nhịp/ngắt và căn timestamp theo audio thật. Không sao chép giọng người khác khi chưa có quyền.
6. **Âm thanh:** nhạc nền có quyền sử dụng, foley/FX phù hợp; mô tả rõ âm thanh chuyển đổi dữ liệu và âm thanh nghệ thuật trong cảnh không gian. Giọng đọc phải nổi bật. Mục tiêu mix khởi điểm -18 đến -16 LUFS tích hợp cho phong cách nghe thư giãn, true peak không quá -1 dBTP và kiểm bằng phép đo thực tế. Kiểm nghe trên điện thoại ở mức âm lượng nhỏ.
7. **Dựng phim:** ghép cảnh, ảnh quan sát, đồ họa, audio, phụ đề SRT UTF-8, metadata, thumbnail, xuất MP4 theo cấu hình thống nhất.
8. **QA:** kiểm tra tính khoa học, quyền tài sản, lời thuyết minh, khung hình, audio, thời lượng, phụ đề, nhịp, SEO, báo cáo và checkpoint tự động.

### 5.1. Kế thừa bộ 11 giọng đọc từ video-youtube

- Repo nguồn đã xác minh: [thuexemayhanoi/video-youtube](https://github.com/thuexemayhanoi/video-youtube). Thư viện gốc nằm ở [vendor/vieneu-tts](https://github.com/thuexemayhanoi/video-youtube/tree/97e53e55c4a26f24528f669568d63e0b865534aa/vendor/vieneu-tts), commit tham chiếu `97e53e55c4a26f24528f669568d63e0b865534aa`. Đọc SKILL.md và references/licensing-security.md trong phiên bản này trước khi tích hợp. Ưu tiên lấy đúng bộ script, lockfile, mẫu lexicon, hướng dẫn cài đặt và cơ chế cache đã có, tránh xây TTS lại từ đầu.
- Chỉ lấy thư mục cần thiết bằng bản sao theo commit hoặc sparse checkout. Không tải toàn bộ repo video-youtube dung lượng lớn chỉ để lấy TTS. Ghi commit nguồn, license và notice vào manifest. Dùng môi trường Python riêng hoặc môi trường VieNeu đã cài tương thích. Kiểm tra runtime bằng lệnh `doctor --smoke --verify` theo hướng dẫn của skill trước khi sản xuất.
- Tài liệu tại repo nguồn hiện ghi **25 giọng preset v3 Turbo**. Chọn và kiểm thử **11 giọng** dùng chung cho Phòng Lab Vũ Trụ, mã VO01–VO11. Nếu tìm thấy danh sách 11 giọng đã được Tổng Thống chọn trong repo nguồn hoặc dự án liên quan, giữ đúng danh sách đó. Nếu chưa có, chạy lệnh `voices` của bộ script để lấy tên preset và thông tin thật, rồi chọn 11 giọng phù hợp giọng phim tài liệu khoa học. Không tạo tên preset giả. Hải Đăng và Ngọc Huyền là hai tên preset được nêu trong tài liệu nguồn.
- Ghi `assets/voices/manifest.json` có 11 ID, tên preset thực tế, vai trò, giới tính/vùng giọng nếu xác minh được, model và commit, tham số tốc độ, tình trạng quyền sử dụng, sample TTS, QA. Lấy quyền dùng giọng và điều kiện phân phối từ nguồn, không tự nhân bản giọng người. Chỉ sử dụng giọng được phép cho mục đích của dự án. Không dùng 6 giọng v2 có điều khoản phi thương mại được cảnh báo trong tài liệu nguồn.
- **VO01 là giọng MC nữ Bống Xinh**. Bống Xinh là tên MC thương hiệu của Phòng Lab Vũ Trụ, không phải tên preset TTS. Chọn preset nữ thực sự có trong VieNeu-TTS sau khi nghe mẫu (ưu tiên giọng mềm, tròn chữ, ấm và tự nhiên), xác minh quyền sử dụng, khóa tên preset/model/thông số trong manifest cho cả 50 tập. Không lấy giọng Hải Đăng làm MC nữ. Mười giọng còn lại dùng khi thật sự cần và vẫn giữ nhịp êm. Không đổi tên MC hay đổi giọng dẫn chính giữa các tập nếu chưa có chỉ thị.
- Tạo sample khoảng 20–40 giây cho mỗi giọng với cùng đoạn văn chứa từ khoa học, số liệu, tên riêng quốc tế. Đánh giá sự tự nhiên, rõ chữ, cách đọc thuật ngữ, sự ổn định, âm lượng và khoảng lặng. Ghi kết quả.

- Tạo audio theo từng câu/cụm câu bằng VieNeu-TTS offline CPU, dùng cache, sinh lại phần lỗi hoặc chỉnh sửa. Bổ sung lexicon cho NASA, Europa, Andromeda, Sagittarius A*, TRAPPIST-1, ký hiệu vật lý/sinh học và thuật ngữ phát sinh. Phụ đề giữ chính tả khoa học, timestamp lấy từ lời đọc thật. Dùng pipeline mix hiện có khi tương thích và kiểm tra âm lượng/true peak.
- Tích hợp bộ TTS và kiểm thử mẫu trong CP01, bổ sung dần các giọng còn lại tới đủ 11. Không chờ đủ 11 giọng mới sản xuất tập đầu nếu giọng dẫn chính đã đạt QA. Không commit cache model, dữ liệu giọng mẫu cá nhân, file bí mật hoặc trọng số lớn lên repo công khai. Đánh dấu từng giọng PLANNED/READY/PASS/FAIL theo kiểm thử thật.

### 5.2. Hồ sơ phong cách MC Bống Xinh — khoa học trước khi ngủ

- **Tên hiển thị chính xác:** MC Bống Xinh. Dùng tên này trong lời giới thiệu phù hợp, metadata và hồ sơ nhận diện của kênh. Không hiển thị tên kỹ thuật của preset TTS làm tên MC. Không chèn tên MC lặp lại trong từng cảnh.
- **Giọng nữ:** ấm áp, dịu dàng, nhẹ nhàng, tự nhiên như đang kể chuyện riêng bên người nghe. Tránh giọng quảng cáo, giọng bản tin, nói gấp hoặc nhấn quá kịch tính. Không bắt buộc thì thầm, ưu tiên rõ chữ ngay cả khi nghe nhỏ. Tốc độ thử nghiệm khoảng 0,86–0,95x của preset, điều chỉnh theo cách phát âm thật và thời lượng từng tập. Nghỉ tự nhiên giữa các ý, tránh im lặng quá dài.
- **Kịch bản:** câu văn dễ nghe, nhịp từ tốn, giải thích khoa học qua hình ảnh và ví dụ dễ hình dung. Mở đầu bằng lời chào ngắn, một câu hỏi gợi tò mò nhẹ nhàng, sau đó kể liền mạch. Ví dụ lời mở đầu: “Chào bạn, Bống Xinh đây. Đêm nay, chúng ta hãy cùng chậm rãi rời Trái Đất và nhìn lên bầu trời…” Đây là gợi ý phong cách, thay đổi câu chuyện theo tập. Cuối video giảm nhịp, kết nhẹ nhàng, có thể chúc người nghe một đêm bình yên.
- **Âm thanh:** nền ambient nhẹ và đều, âm nhạc có quyền sử dụng, ít nhịp rõ, giảm nhạc nền khoảng 12–18 dB so với lời đọc làm điểm xuất phát rồi kiểm nghe và điều chỉnh. Dùng fade-in/fade-out, loại bỏ tiếng chói, tiếng động bất ngờ, tiếng hù dọa, hiệu ứng quá lớn, tiếng chuông/CTA đột ngột. Giữ giọng dẫn dễ nghe ở mức âm lượng nhỏ. Kiểm mức âm giữa các cảnh và các tập để tránh đột biến, không ép chuẩn loudness nếu phải hi sinh nhịp êm.
- **Hình ảnh:** không gian điện ảnh thư thái, ánh sáng dịu, màu tối vừa phải nhưng vẫn đọc được trên điện thoại, camera chậm có chủ đích, hạn chế cắt nhanh, flash và chuyển cảnh gấp. Có thể giữ cảnh lâu hơn mốc trung bình khi hợp ý thuyết minh. Các hình ảnh thiên văn sáng mạnh vẫn có thể xuất hiện khi cần khoa học, trình bày có chuyển tiếp êm.
- **QA riêng:** tạo một mẫu 60–120 giây giọng nữ và mix hoàn chỉnh trong CP01/CP02. Nghe thử liên tục bằng loa điện thoại và tai nghe, xác nhận không có tiếng gắt, lỗi phát âm, nhảy âm lượng, nhạc lấn lời hoặc nhịp đọc quá nhanh. Sau khi chọn giọng, giữ cấu hình cố định và kiểm hồi quy cho mỗi tập. Không tuyên bố nội dung có tác dụng chữa mất ngủ.
- **SEO:** duy trì tiêu đề và từ khóa khoa học trong Excel. Khi phù hợp, bổ sung mô tả về phong cách kể chuyện thư giãn, nghe trước khi ngủ hoặc khoa học ban đêm. Không nhồi cụm từ về giấc ngủ vào tất cả tiêu đề và không tạo video lệch chủ đề.

### 5.3. Trải nghiệm nghe ban đêm và thư viện 12 bản nhạc nền

Mục tiêu khán giả có thể nghe trọn nội dung khi nhắm mắt, thư giãn hoặc chuẩn bị ngủ. Giữ chất lượng khoa học cho cả người nghe để học và người nghe để nghỉ ngơi.

**Nhạc nền độc lập (MUS001–MUS012, ngoài 40 SFX):**

| ID | Phong cách bản nhạc |
|---|---|
| MUS001 | Không gian tĩnh lặng, pad ambient mềm |
| MUS002 | Ánh sao xa, hợp âm kéo dài ấm |
| MUS003 | Hành trình qua thiên hà, giai điệu thưa nhẹ |
| MUS004 | Đại dương dưới băng, kết cấu âm thanh sâu và êm |
| MUS005 | Trái Đất về đêm, piano mềm với nốt thưa |
| MUS006 | Bình minh ngoài quỹ đạo, ambient chuyển tiếp chậm |
| MUS007 | Tinh vân mờ, pad thay đổi rất nhẹ |
| MUS008 | Biển cổ yên bình, nền không gian biển mềm |
| MUS009 | Khu vườn sự sống, âm sắc ấm áp |
| MUS010 | Chuyến du hành liên sao, hòa âm có ít cao trào |
| MUS011 | Phòng lab về đêm, ambient tối giản |
| MUS012 | Kết thúc một đêm khoa học, âm kết lắng dịu |

- Kiểm kê nhạc có sẵn trong `video-youtube/assets/music` và `video-youtube/cine3d/music` trước khi tìm hoặc sáng tác thêm. Chỉ tái sử dụng khi thực sự nghe thử và xác minh được giấy phép. Ưu tiên nhạc không lời nguyên gốc, tự tạo hoặc được cấp phép phù hợp với phát hành thương mại. Không sao chép giai điệu nhận diện của tác phẩm có bản quyền. Ghi nguồn, tác giả, license, hash, metadata và QA vào `assets/music/manifest.json`.
- Tạo tối thiểu ba bản phù hợp đã kiểm QA cho VT01–VT06 trước. Bổ sung dần tới 12 bản theo nhu cầu. Mỗi bản có đoạn mở/giữa/kết hoặc cấu trúc loop mượt để phủ thời lượng 9–60 phút theo đợt. Có thể thay đổi hòa âm chậm, tránh lặp một motif ngắn suốt video. Không dùng tiếng trống trận, bass dồn dập, nhạc cao trào, tiếng chuông báo thức hay âm sắc chói. Không hứa rằng tần số, sóng não hoặc nhạc cụ thể có khả năng gây ngủ hoặc chữa mất ngủ.
- Làm một preset mix `BONG_XINH_NIGHT` có track giọng, nhạc nền và ambience/SFX tách riêng. Nhạc thấp hơn giọng, duck nhẹ khi lời dày, chuyển gain chậm và không bơm âm lượng. Tránh tiếng bật ở điểm ghép, fade mềm và crossfade khi đổi nhạc. Có thể dùng compressor nhẹ và de-esser khi cần sau khi kiểm nghe giọng. Không xử lý quá mạnh làm giọng mỏng hoặc méo.
- Trải nghiệm xuyên suốt: bỏ intro logo ồn ào, không có đoạn quảng bá xen giữa lời bình do phim trường tự chèn. Lời chào vào ngay, không đọc dồn tiêu đề, không liên tục thúc người nghe đăng ký kênh. Kết thúc bằng một vài câu nhẹ nhàng hoặc nhạc fade dần trong khoảng 20–40 giây tùy ngữ cảnh, nằm trong thời lượng tập đã đặt. Không chèn sting âm thanh kết thúc lớn. Nội dung do nền tảng chèn hoặc các cài đặt quảng cáo thuộc bước xuất bản riêng theo quyền được cấp.
- Viết narration tự đứng được khi không nhìn màn hình. Giải thích bằng lời điều đang xảy ra, chuyển đoạn bằng câu dẫn rõ, hạn chế mật độ thông số và tên riêng liên tiếp. Vẫn giữ đủ bằng chứng khoa học. Đồ họa và chữ trên màn hình là phần bổ trợ. Nếu cần mô tả một hình, nói rõ chủ thể và ý nghĩa của hình.
- Tạo cấu hình màu và camera ban đêm thống nhất cho kênh: màu xanh tím/than dịu, camera chậm, hạn chế độ sáng bật lên đột ngột. Tránh đối tượng nhấp nháy không cần thiết. Kiểm độ đọc chữ ở màn hình nhỏ với độ sáng thấp. Cho phép cảnh sáng khi cần thể hiện hiện tượng thật, chuyển tiếp mềm.
- QA nghe-only: trong mỗi tập, nghe đoạn mở đầu, các điểm chuyển chương, đoạn nhạc ghép, đoạn có thuật ngữ dày nhất và đoạn kết ở mức âm lượng nhỏ mà không theo dõi hình. Kiểm FFprobe và loudness thực tế, độ rõ lời, chênh lệch mức âm giữa tập, lỗi loop, đỉnh âm đột ngột, nhạc lấn lời và lời kêu gọi quá mạnh. Bổ sung hạng mục `night_listening` trong báo cáo QA, lưu nhận xét và timestamp lỗi để sửa trước khi xuất bản.
- Sau sáu tập đầu, nếu có dữ liệu thực tế từ YouTube, xem thời lượng xem trung bình, đường giữ chân và nhận xét liên quan đến giọng, nhạc, mức âm. Không suy đoán chắc chắn rằng người xem đã ngủ. Có thể nghiên cứu phiên bản nghe dài hơn trong giai đoạn sau nếu được giao. Hiện giữ đủ 50 tập theo thời lượng trong Excel và không tự tạo thêm Shorts hay video tổng hợp.

## 6. Chất lượng nội dung khoa học và tài nguyên

- Nghiên cứu từng tập từ nguồn trong sheet Đề cương, đối chiếu nghiên cứu gốc, cơ quan khoa học, trường đại học và tài liệu có thẩm quyền phù hợp. Kiểm tra nguồn thực tế trước khi khẳng định con số, phát hiện mới hay sự tồn tại của sự sống ngoài Trái Đất.
- Không bịa hình ảnh quan sát, lời trích dẫn, số liệu hoặc kết luận. Nêu sự khác nhau giữa quan sát, mô hình, giả thuyết và phần chưa biết. Ghi rõ ngày dữ liệu khi diễn biến có thể thay đổi.
- Với mỗi phát biểu quan trọng, ghi claim, nguồn URL/DOI, ngày truy cập và đoạn chứng cứ vào `episodes/VTxx/sources.md` hoặc bảng tương đương.
- Chỉ dùng tài liệu ảnh/video/nhạc/mô hình có giấy phép phù hợp với mục đích sử dụng, kể cả thương mại và chỉnh sửa nếu cần. Kiểm từng tài sản, ghi tác giả/tổ chức, link nguồn, giấy phép, yêu cầu ghi công vào `docs/LICENSES.md`; không mặc định mọi ảnh NASA/ESA đều được dùng tự do. Tự tạo tài sản còn thiếu hoặc thay bằng minh họa có nhãn.
- Hình ảnh thật/ảnh xử lý/mô phỏng/AI minh họa phải nhận diện đúng trong video khi cần. Giữ đúng bối cảnh và không bóp méo dữ liệu để tạo cảnh hấp dẫn. Thêm ghi công vào mô tả theo yêu cầu giấy phép.
- Tỷ lệ thời lượng tham khảo: 50% 3D, 30% tư liệu thực, 20% đồ họa khoa học. Tùy từng tập dùng tỷ lệ khác nếu phù hợp nội dung. Không thay cảnh khoa học phức tạp bằng hình ảnh ngẫu nhiên.

## 7. Quy trình cho từng tập

1. Đọc các hàng cùng ID trong Excel. Giữ tiêu đề, trọng tâm nội dung và SEO; nếu phải sửa vì bằng chứng khoa học, ghi lý do và cập nhật nhất quán.
2. Viết lời thuyết minh đầy đủ bằng tiếng Việt dựa trên đề cương. Mở bằng lời chào nhẹ nhàng của Bống Xinh, câu hỏi khoa học hoặc hình ảnh gợi tò mò, sau đó triển khai vấn đề, giải thích, kiểm chứng và kết luận với nhịp kể thư thái. Không lặp văn bản để kéo thời lượng.
3. Viết storyboard/shotlist chứa `shot_id`, timecode dự kiến, đoạn narration, loại shot, asset IDs, scene ID, camera, hành động, nguồn hoặc nhãn minh họa, đồ họa và âm thanh. Mỗi cảnh truyền đạt một thông tin có ích. Thời lượng shot phụ thuộc diễn tiến; khoảng 10–15 giây là mốc dự toán, cảnh đọc dữ liệu có thể dài hơn.
4. Tạo TTS, đo thời lượng thật và dựng timeline; rút/gia tăng phần lời và cảnh có nội dung bổ ích để đạt thời lượng trong Excel.
5. Render preview các cảnh mới và đoạn kết hợp đầu tiên 60–120 giây, kiểm tra khoa học, camera, vật liệu, audio, phụ đề. Sửa lỗi hệ thống trước khi chạy bản đầy đủ.
6. Render từng đoạn, checkpoint từng shot, cache tài sản và âm thanh, ghép bản final. Khi lỗi, tiếp tục từ đoạn còn thiếu sau khi sửa, không render lại toàn bộ nếu phần cũ còn hợp lệ.
7. Xuất sản phẩm `outputs/VTxx/VTxx.mp4`, `VTxx.srt`, `VTxx-thumbnail.jpg`, `VTxx-metadata.json`, `VTxx-qa.json` và nội dung mô tả đã gắn nguồn. Metadata gồm tiêu đề, mô tả, tags, hashtag, playlist, chương có timestamp thật, tập liên quan, ghi công. Dùng đúng dữ liệu SEO trong Excel và sửa khi cần; không bịa thêm search volume/điểm cạnh tranh.
8. Kiểm tra từng file và báo cáo QA. Chỉ đánh dấu đã dựng khi MP4 final tồn tại, mở được và QA xác nhận. Chỉ đánh dấu đã đăng khi kiểm tra được trên YouTube. Không tự đăng hoặc hẹn lịch chỉ vì đã render xong; thực hiện khi có chỉ thị xuất bản tương ứng.

## 8. Tiêu chuẩn xuất bản và QA

- Khung ngang 16:9, mục tiêu Full HD 1920×1080, 30 fps, MP4 H.264, AAC 48 kHz; preview 720p hoặc thấp hơn tùy tài nguyên. Có thể chọn 24/25 fps đồng nhất nếu kết quả phù hợp hơn và ghi lại thông số. Không upsample để giả thành 1080p native.
- Thiết kế tiêu đề/đồ họa và phụ đề đọc dễ trên điện thoại, chữ rõ, đủ tương phản, không chạm mép; thumbnail đúng chủ đề.
- Không để mất khung, frame đen ngoài chủ ý, nhảy camera, mô hình xuyên vật thể, ánh sáng nhấp nháy lỗi, chữ bị cắt, audio clipping, khoảng im lặng bất thường hoặc phụ đề lệch lời. Sử dụng FFprobe và phép đo âm lượng; lấy contact sheet theo shot và xem các đoạn video đại diện có audio.
- Đánh giá tách biệt: chính xác khoa học, quyền tài sản, chất lượng mô hình 3D, ánh sáng/camera, dựng phim, lời bình, âm thanh, phụ đề/khả năng đọc trên điện thoại. Chấm 0–10 kèm bằng chứng và vấn đề cần sửa. Mục tiêu ban đầu: đồ họa 3D từ 6/10, hình ảnh/khả năng đọc trên điện thoại và lời bình từ 7/10. Đây là mốc cải tiến dự kiến; mọi lỗi khoa học, quyền và kỹ thuật nghiêm trọng phải sửa dù điểm thẩm mỹ cao. Không biến các điểm chủ quan thành kiểm định tự động.
- Tập có lỗi nghiêm trọng ghi FAIL/HOLD, lý do và bằng chứng. Tập đạt QA ghi PASS. Nếu hạ tiêu chuẩn thẩm mỹ cho bản thử nghiệm, ghi rõ mức prototype; không gọi là thành phẩm.
- Ghi thời gian render, RAM đỉnh, dung lượng, FPS, thời lượng và số shot thành công/thất bại trên lô thử, dùng để quyết định số worker an toàn. Không hứa thời gian hoàn thành trước benchmark.

## 9. Thứ tự triển khai và checkpoint

| Mốc | Công việc |
|---|---|
| CP00 | Đọc repo, AGENTS.md, Excel; kiểm tra đúng 50 ID và 1.593 phút; kiểm kê máy, phụ thuộc, quyền và nguồn; tạo manifest cho đủ 250 tài sản, 90 bối cảnh, 30 camera, 40 SFX, 12 bản nhạc nền và 11 giọng đọc, RUNBOOK và PROGRESS. Các ID chưa xây dựng ghi PLANNED. |
| CP01 | Xây khung renderer, dữ liệu episode/shot, camera, audio/TTS; tạo smoke test ngắn chạy được, kiểm thử trên CPU. |
| CP02 | Ưu tiên tài sản và bối cảnh cho VT01–VT06. Kiểm preview hố đen, Andromeda và đại dương dưới băng; hoàn chỉnh đoạn thử 60–120 giây có lời đọc Bống Xinh, phụ đề, tối thiểu ba bản nhạc nền phù hợp và QA nghe ban đêm. |
| CP03 | Sản xuất VT01–VT10 (đợt 1, 9–10 phút), ưu tiên VT01–VT06 trước. Kiểm QA từng tập, ghi benchmark, sửa engine. |
| CP04 | VT11–VT20 (đợt 2, 15–20 phút), bổ sung tài sản và bối cảnh cần dùng, kiểm duyệt từng tập. |
| CP05 | VT21–VT30 (đợt 3, 30–35 phút), tiếp tục mở rộng thư viện theo đúng ID. |
| CP06 | VT31–VT50 (đợt 4, 40–60 phút), tổng hợp QA, rà soát toàn bộ 50 tập và metadata. Kiểm kê thư viện đã sử dụng và phần còn PLANNED, tiếp tục bổ sung dần cho các tập tương lai. Không trì hoãn 50 tập vì các ID chưa cần dùng. |

Chiến lược làm dần: ưu tiên đúng tài sản, bối cảnh, camera và SFX cần cho tập đang sản xuất. Sau mỗi lô, kiểm tra khả năng tái sử dụng, chất lượng và backlog. Mở rộng từng ID khi có nhu cầu thật hoặc khi tối ưu chất lượng. Giữ mục tiêu dài hạn 250/90/30/40, không yêu cầu hoàn tất toàn bộ trước khi dựng VT01 hoặc trước khi xuất bản 50 tập đạt QA.

Ở mỗi checkpoint, ghi `docs/PROGRESS.md`: thời điểm, branch/commit, lệnh thực sự đã chạy, episode IDs, shot IDs, tài sản đạt/thiếu, thành phẩm, thông số đo, lỗi, cách khắc phục, việc tiếp theo. Bổ sung bảng trạng thái theo VT01–VT50; mặc định giữ nguyên Excel gốc và khóa ID. Nếu cập nhật tiến độ Excel, giữ cả 5 sheet, công thức, link nguồn và dữ liệu SEO; QA lại trước khi commit. Tránh đổi tiêu đề hàng loạt.

## 10. Nguyên tắc làm việc GitHub và chi phí

- Tạo nhánh triển khai có tên rõ ràng khi bắt đầu sửa engine; commit theo checkpoint, chạy test trước khi đồng bộ. Không ghi đè công việc của agent khác, không force-push, không xóa dữ liệu hàng loạt. Giữ README, AGENTS.md và Excel dễ tìm.
- Repo công khai: không commit API key, token, file cookie, thông tin cá nhân hoặc tài nguyên không có quyền phân phối. Thêm .gitignore cho cache, thư mục build, file môi trường, media nặng và file tạm; chỉ đưa mã, cấu hình, manifest và báo cáo cần thiết lên GitHub. Video nặng lưu ở nơi được cấp quyền, ghi vị trí thực trong báo cáo.
- Kiểm tra phụ thuộc thật, ưu tiên offline/CPU và tài nguyên sẵn có. Không phát sinh chi phí API/mua dịch vụ ngoài quyền được giao. Nếu tài nguyên chưa đủ, tiếp tục triển khai phần khả thi, ghi rõ giới hạn và đề xuất phương án.
- Khi được giao triển khai, tự tiếp tục từ checkpoint gần nhất, sửa lỗi và kiểm tra lại trong phạm vi được cấp. Không tự dựng lại mọi thứ khi đã có tài sản hợp lệ. Không dừng ở báo cáo nếu có thể hoàn thành bước được giao.
- Tiêu chí kết thúc dự án: 50 mã tập khác nhau, đủ 50 MP4 dài đạt QA, đủ phụ đề/thumbnail/SEO, hồ sơ nguồn và giấy phép, các tài sản tái sử dụng đã được dùng và đã QA, hướng dẫn chạy lại và checkpoint hoàn chỉnh. Báo riêng số tài sản, bối cảnh, camera, SFX, nhạc nền và giọng đọc đã đạt so với mục tiêu dài hạn 250/90/30/40/12/11. Báo riêng các phần chưa đạt, không tính đề cương hoặc clip preview là video final.


## 11. Hướng nâng cấp hình ảnh — Cinematic Cosmic Motion Graphics (Cinematic Space V2)

**Trạng thái: PLANNED / DEFERRED — chỉ triển khai khi Tổng Thống giao nâng cấp V2.** Đây là chỉ dẫn chuẩn bị cho phiên có quota và tài nguyên sau này, không phải lệnh bắt đầu dựng ngay. Không gián đoạn công việc sản xuất phim đang chạy; giữ nguyên engine CPU hiện tại, 410 ID nền tảng, checkpoint, kết quả QA và các đầu ra hợp lệ. Không tự khởi động render hàng loạt, thay renderer mặc định, mở lịch tự động, đăng phim hoặc hợp nhất main.

### 11.1. Định hướng nghệ thuật

- Phong cách gốc của kênh: trực quan hóa khoa học 3D điện ảnh (Cinematic 3D Scientific Visualization), kết hợp 3D Motion Graphics, Cosmic Infographics, Particle Galaxy, Glowing Orbits, Cinematic Lighting và Spatial Typography.
- Bố cục không gian nhiều lớp: thiên hà xoắn ốc bằng hạt sao, nhiều hệ sao/hành tinh trong chiều sâu, sao phát quang, quỹ đạo màu có chiều sâu và che khuất đúng, vật thể có ánh sáng/bóng tối, viền khí quyển, dải bụi và tinh vân khi phù hợp. Thể hiện chủ thể chính rõ, ít chữ, không dùng khung thông tin che phần lớn cảnh.
- Camera chuyển động êm: dolly, orbit, parallax, fly-through và chuyển quy mô từ thiên hà tới hệ sao/hành tinh; chuyển cảnh có động cơ khoa học, không zoom hoặc rung liên tục. Chú thích tiếng Việt bám đúng chủ thể 3D, có safe area, bố trí tránh chồng lấn, đọc được trên điện thoại.
- Bảng màu xanh tím/than dịu, ánh sáng điểm vàng/cam/xanh ngọc; bloom mềm vừa đủ, không cháy sáng hoặc chớp nhanh. Ưu tiên cảm giác thư giãn đồng nhất với MC Bống Xinh, nhạc ambient và trải nghiệm kể chuyện ban đêm.
- Thiết kế bố cục, đồ họa, chữ, camera và chuyển động nguyên bản của Phòng Lab Vũ Trụ; chỉ học nguyên lý hình ảnh, không sao chép clip, nhận diện, bố cục đặc trưng hoặc tài sản độc quyền của kênh khác.
- Hình minh họa phải phân biệt rõ dữ liệu quan sát, mô hình, giả thuyết và tỷ lệ nén. Không tự bịa số hành tinh, quỹ đạo, kích thước hoặc chứng cứ sự sống; kiểm nguồn chính thống tại thời điểm sản xuất và ghi nguồn/giấy phép.

### 11.2. Kiến trúc thử nghiệm và tương thích

- Khi được giao triển khai: đồng bộ HEAD và đọc `docs/PROGRESS.md`, `MASTER_ASSET_QA.csv`, `qa/ASSET_UPGRADES.csv`; chạy `python -m pipeline.upgrade_queue`. Không làm lại mã đã đạt nếu chưa cần nâng mức chất lượng. Tạo nhánh thử nghiệm riêng từ checkpoint phù hợp, phối hợp với phiên đang sản xuất; không thay đổi main, không force-push.
- Thử renderer Three.js/WebGL với shader/particle system, headless và FFmpeg; đo khả năng chạy phần mềm trên CPU (không mặc định có GPU). Có thể chọn giải pháp CPU khác nếu benchmark cho kết quả tốt hơn. Tích hợp dưới module tùy chọn, giữ renderer cũ làm fallback. Không đổi ID hiện có hoặc ghi đè tài sản/clip đã sản xuất.
- Dùng particle instancing/batching, LOD, seed xác định, cache texture/geometry và render từng shot có checkpoint. Thử mức 10.000–100.000 hạt như khoảng benchmark, không đặt số hạt cao hơn chất lượng/thời gian/RAM cho phép. Có bloom, tone mapping, khí quyển, chiều sâu, quỹ đạo, nhãn 3D và occlusion; tách logic khoa học khỏi hiệu ứng trang trí. Ưu tiên miễn phí/offline, không tự mua API/dịch vụ.
- Giữ video dài chính 16:9 theo mục 8; hỗ trợ khung 9:16 ở engine bằng bố cục riêng để dùng khi có yêu cầu, không crop mù và không tự sản xuất Shorts. QA native 1280×720 preview và 1920×1080 sản xuất khi máy đáp ứng; 30 fps mục tiêu, ghi thông số thực tế, không giả upscale là native.

### 11.3. Checkpoint và cổng QA V2

1. V2-CP01: benchmark renderer và dựng **clip thử nguyên bản 30 giây** gồm tối thiểu ba đoạn: toàn cảnh thiên hà hạt sao, chuyển quy mô tới một hệ sao/ngoại hành tinh, cận cảnh hành tinh với khí quyển/quỹ đạo và chú thích. Camera mượt, nội dung có lớp thông tin khoa học, không cần sản xuất phim dài để thử engine.
2. V2-CP02: mở MP4 và xem toàn bộ; kiểm từng đoạn trên màn hình nhỏ, lấy khung đầu/giữa/cuối, đo FPS, RAM đỉnh, thời gian render, kiểm decode FFmpeg/FFprobe và hồi quy renderer cũ. So cùng cảnh/ID với bằng chứng trước nâng cấp. Chấm riêng 0–10: hình khối/vật liệu, ánh sáng, camera/chuyển động, bố cục, chữ/khả năng đọc trên điện thoại, thẩm mỹ tổng thể, khoa học và hiệu suất. Mục tiêu hình ảnh, ánh sáng, camera và khả năng đọc từ 7/10, hướng tới 8/10; các lỗi khoa học, quyền, clipping, nhấp nháy và kỹ thuật nghiêm trọng phải sửa trước PASS. Không tự nâng điểm chỉ vì test code xanh.
3. V2-CP03: chỉ khi clip thử đạt QA và Tổng Thống duyệt chuyển V2, lập matrix nâng cấp theo ID ưu tiên PL, AST, SC, CAM, FX, GFX đang dùng trong các tập thiên văn; triển khai lô 20–30 ID nếu đủ năng lực máy. Ghi điểm cũ/mới, renderer, bằng chứng, vấn đề, benchmark và checkpoint trong `qa/ASSET_UPGRADES.csv` và `docs/PROGRESS.md` theo cấu trúc tương thích. Đối với sinh học/địa chất/SFX, lựa chọn nâng cấp phù hợp nội dung, không áp hiệu ứng vũ trụ máy móc.
4. Không coi bản thử 5/10 là bản phát hành, không xóa nền 410 ID, không đặt lại trạng thái đã duyệt, không bắt render lại 50 tập chỉ vì có V2. Chỉ dùng V2 vào cảnh/tập mới sau khi QA đạt và được duyệt, tiếp tục dự án chính theo checkpoint hiện hữu.
