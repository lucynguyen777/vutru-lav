# Tiến độ phim trường

## CP00 · Kiểm kê

Nhánh `foundation-410` xuất phát từ `b0e91bf`. Kho gốc có AGENTS.md, README và Excel. Đã đọc hướng dẫn và nhập đủ năm sheet, kiểm thứ tự VT01–VT50 ở ba bảng theo tập. Bốn đợt có 96, 179, 322 và 996 phút, tổng 1.593 phút. Bộ nhập đối chiếu đủ 410 ID gốc. Kiểm tra bằng `python -m pipeline.inventory`.

Máy Cloud có 5 luồng logic, khoảng 17 GiB RAM, Blender 4.3.2, FFmpeg, Python, NumPy và Pillow. Tại checkpoint này, 410 ID đang chờ dựng và chấm QA.

## Lô 1 · Engine CPU và 250 tài sản thủ tục

Các nhóm PL, AST, EQ, BIO, GEO, GFX và FX có hàm dựng hoặc công thức riêng chạy qua cùng entry point. Ảnh thử 448 × 252, seed cố định, có bảng ảnh đối chiếu theo nhóm trong `qa/`. QA xem hình phát hiện mặt cắt bị che, màu vật liệu đá nhiễu và một số bề mặt chưa phân biệt rõ, đã sửa và xuất lại. Cảnh tái dựng, bề mặt ngoại hành tinh và các đồ thị giả lập được gắn nhãn minh họa.

Lệnh lô `python -m pipeline.studio batch PL AST EQ BIO GEO GFX FX --sheets qa`. Giữ tệp riêng và thông số kỹ thuật ở `build/foundation/`. Bằng chứng tổng hợp lên GitHub ở `qa/`. Mức chất lượng và giới hạn của từng ID sẽ được ghi trong bảng QA tổng.

## Lô 2 · 90 bối cảnh

Đã cấu hình và render 90/90 mã SC. Mỗi cảnh kết hợp đạo cụ theo ID, bố trí tọa độ, thang dựng, ánh sáng và môi trường, hoặc bố cục bảng khoa học. Đã xem cả năm bảng ảnh và sửa cảnh quỹ đạo bị lặp đối tượng, bối cảnh Sao Mộc có mặt đất, băng Trái Đất và sinh cảnh rừng dương xỉ. Bằng chứng ở `qa/SC-01.jpg` đến `qa/SC-05.jpg`.

Lệnh `python -m pipeline.studio batch SC --sheets qa`. Ánh xạ cho VT01–VT50 nằm ở `scenes/episodes.tsv`, giữ nguyên Excel. Chưa dựng shot sản xuất dài.

## Lô 3 · Camera và SFX

Đã xuất 30/30 clip H.264 400 × 224, 12 fps, thời lượng 6–12 giây. Kiểm số khung hình, media, thay đổi khung hình, tiêu cự và giới hạn khoảng gần. Đã xem ba mốc của từng clip và chỉnh CAM018 để kết thúc bằng góc nhìn ngoài Mặt Trăng, cùng bố cục lát cắt CAM019. Mẫu CAM030 dùng ảnh tổng hợp có ghi nhãn khi đối chiếu với mô hình.

Đã sinh 40/40 WAV stereo PCM 48 kHz, kiểm FFprobe và đo true peak qua FFmpeg. Đã xem dạng sóng và phổ từng tệp, lưu bốn MP3 nghe thử kèm timecode. Phiên hiện tại không có đầu vào nghe để xác nhận chất âm bằng tai. Giữ trạng thái chờ nghe cho 40 SFX.

Lệnh `python -m pipeline.studio batch CAM --sheets qa`, `python -m pipeline.media CAM --evidence qa` và `python -m pipeline.media SFX --evidence qa`. Bằng chứng nằm ở `qa/CAM-motion-*.jpg`, `qa/SFX-analysis-*.jpg` và `qa/SFX-listen-*.mp3`.

## Ánh xạ tập và trạng thái

Tất cả tập đang ở bước chuẩn bị phim trường.

| Tập | Phút | Bối cảnh ưu tiên |
|---|---:|---|
| VT01 | 9 | SC001 SC057 |
| VT02 | 9 | SC005 SC006 |
| VT03 | 10 | SC016 SC017 |
| VT04 | 9 | SC002 SC003 |
| VT05 | 10 | SC006 SC007 SC050 |
| VT06 | 10 | SC018 |
| VT07 | 10 | SC009 SC044 |
| VT08 | 9 | SC020 SC021 |
| VT09 | 10 | SC058 SC079 |
| VT10 | 10 | SC008 SC055 |
| VT11 | 20 | SC001 SC057 |
| VT12 | 17 | SC019 |
| VT13 | 18 | SC030 SC038 |
| VT14 | 16 | SC011 SC014 |
| VT15 | 15 | SC022 SC066 SC084 |
| VT16 | 19 | SC035 SC041 SC076 |
| VT17 | 18 | SC042 SC045 |
| VT18 | 19 | SC023 SC043 |
| VT19 | 17 | SC034 SC041 |
| VT20 | 20 | SC012 SC049 |
| VT21 | 30 | SC043 |
| VT22 | 34 | SC020 SC021 SC038 |
| VT23 | 31 | SC032 SC041 |
| VT24 | 31 | SC013 SC052 |
| VT25 | 32 | SC045 SC086 |
| VT26 | 33 | SC031 SC084 |
| VT27 | 33 | SC004 |
| VT28 | 32 | SC045 SC068 SC087 |
| VT29 | 31 | SC033 SC041 |
| VT30 | 35 | SC049 SC088 |
| VT31 | 45 | SC002 SC006 SC047 |
| VT32 | 42 | SC023 SC068 SC084 |
| VT33 | 55 | SC029 SC048 SC069 |
| VT34 | 44 | SC024 SC067 |
| VT35 | 50 | SC042 SC083 SC088 |
| VT36 | 50 | SC035 SC075 |
| VT37 | 50 | SC015 SC059 |
| VT38 | 55 | SC021 SC085 |
| VT39 | 58 | SC036 SC048 SC078 |
| VT40 | 60 | SC042 SC050 SC083 |
| VT41 | 45 | SC025 |
| VT42 | 50 | SC045 SC082 SC086 |
| VT43 | 40 | SC014 SC058 |
| VT44 | 48 | SC026 |
| VT45 | 42 | SC027 |
| VT46 | 55 | SC037 SC087 |
| VT47 | 40 | SC043 |
| VT48 | 52 | SC023 SC060 SC085 |
| VT49 | 55 | SC010 SC011 SC012 |
| VT50 | 60 | SC050 SC059 |

## Tổng hợp QA nền móng

Điểm tách theo kiểm tra kỹ thuật và duyệt nội dung. Bảng `MASTER_ASSET_QA.csv` chứa đủ 410 ID cùng tệp, bằng chứng, lỗi và kế hoạch nâng chất lượng. Đã duyệt ảnh/khung hình và xác nhận 370 mục hình ảnh ở mức 3–4/10. Với 40 SFX, mức kỹ thuật tạm là 3/10, đỉnh thực đo từ −21 đến −15 dBTP, điểm nghe cuối để trống. Điểm thị giác dựa trên ảnh thử và ba mốc clip, ưu tiên độ đọc và đúng chức năng hơn độ hoàn thiện.

Benchmark CPU tại máy Cloud, một lần dựng SC001 1280 × 720 mất 1,55 giây, RAM đỉnh tiến trình khoảng 84 MiB. Clip QA dùng 400 × 224 ở 12 fps. `qa/technical.json` ghi thông số, thời gian, dấu vân tay đầu vào và SHA-256 từng bằng chứng.

Sau duyệt nghe, thứ tự nâng cấp đề xuất là VT01 M87*, VT02 Andromeda, VT03 mặt cắt Europa, VT04 quỹ đạo S2, VT05 các kịch bản tương tác thiên hà và VT06 cột phun Enceladus. Sau sáu tập đầu, dùng ánh xạ có sẵn của cả 50 tập để chọn cảnh và mẫu dựng. Phần việc hiện tại chưa vào sản xuất tập dài.

## QA-T05 · Nâng tài sản, không sản xuất phim

- Chỉ thị mới nhất: nâng dần đủ 410 mã lên ≥5/10; ưu tiên camera và ánh sáng. Không làm phim, không viết thêm lời dẫn, không đăng YouTube. Nhánh asset-qa-410 tách từ foundation-410, không chứa mã/tệp sản xuất tập.
- Đã render và mở ảnh AST007, SC001, GFX003, EQ009, SC057. Đã mở ba mốc CAM010, chạy FFmpeg decode toàn clip kiểm và xác minh camera di chuyển thật quanh cụm kính. Clip QA 120 khung/10 giây/12 fps, không phải phim. Trạng thái 6/410 đã chấm 5/10 ở mức thử; 404 chưa đạt mốc mới, gồm 40 SFX chờ duyệt nghe. Giữ nguyên bảng gốc.
- Hình EQ009 phân biệt chảo thu, chân đỡ, cụm thu và bệ; không tự nhận tái hiện trạm có thật. SC057 là hai minh họa khác nhau, không phải phép chiếu vật lý cùng một quan sát.
- Lệnh kiểm: `python -m pipeline.upgrade_queue --json build/asset-queue.json`; `python -m pipeline.studio render <ID> --width 1280`; `python -m pipeline.media CAM --id 10`; `python -m unittest discover -s tests -v`. Bằng chứng và điểm trong qa/ASSET_UPGRADES.csv.
- Tiếp lô SC005, SC006, AST015, GFX001; ưu tiên chiều sâu thiên hà Andromeda, tương phản màn hình nhỏ và bố cục khoảng cách ánh sáng. SFX001 chỉ nâng khi có thể nghe bản thực; báo HOLD thay cho đoán.

### QA-T05 lô Andromeda · 20/12/2026

- Không dùng lịch tự chạy, không sản xuất tập. Nhánh asset-qa-410: AST015, SC005, SC006, GFX001 và CAM006 lên 5/10 ở mức bản thử sau khi mở ảnh/ba mốc khung. Tổng 11/410, 359 mã hình/camera còn chờ nâng và 40 SFX chờ nghe.
- M31 thể hiện phần phình sáng, đĩa nghiêng và bụi tối bằng hình sinh mã, không giả làm ảnh Hubble. Ba mốc thời gian lấy theo NASA và hiển thị bằng thẻ riêng không có tỷ lệ giả. CAM006 tiến thật trong tọa độ cảnh, không đổi tiêu cự. Đã nâng chủ thể nền trước để tránh dính dải chữ; clip QC 96 khung/8 giây/12 fps, FFmpeg decode hết không lỗi.
- Đã chạy bốn lệnh render 1280×720, `python -m pipeline.media CAM --id 6`, FFmpeg kiểm decode và 9/9 unit test. Bằng chứng: qa/VT02-asset-batch03.jpg. Tiếp Europa: SC016, SC017, PL010, GEO004, EQ003.

### QA-T05 lô Europa · cuối 20/12/2026

- Nâng 5 mã PL010, SC016, SC017, GEO004 và EQ003. Đã mở ảnh CPU 1280×720 từng mã và xem lại sau khi tách bối cảnh dưới băng khỏi sơ đồ kỹ thuật và đưa tàu vào bố cục gần hơn. Bằng chứng qa/VT03-asset-batch04.jpg; 5/10 mức bản thử. Không dùng ảnh thật, không diễn giải màu là thành phần đã xác nhận hoặc độ dày là con số quan sát.
- Hai cánh pin của EQ003 mỗi cánh có năm tấm, mô hình giản lược theo tài liệu NASA JPL. Thêm test cho nhãn/cấu trúc hình ở kích thước thu nhỏ. Tổng 16/410 đã đạt 5/10; 354 hình/camera còn cần nâng và 40 SFX chưa nghe. Không tự chạy theo lịch, không làm phim. Tiếp CAM019 và nhóm quỹ đạo S2.

- Hoàn thành thêm CAM019 và GFX007 trong cùng cụm: đã xem ba mốc quay mặt cắt hình khối, giải mã toàn clip QA, và giảm độ dài nhãn để nằm trong các ô ở bản thu nhỏ. Ba điều kiện không được diễn giải thành chứng cứ có sinh vật. Bằng chứng: qa/VT03-camera-chemistry.jpg. Tổng trên ngưỡng 5/10: **18/410**; 352 mã hình/camera chờ nâng, 40 SFX chờ nghe. Tiếp nhóm quỹ đạo Sagittarius A* và sao S2. Không có lịch tự chạy.

### QA-T05 · Lô ghép lớn 20 mã, 21/12/2026

- Nhóm quỹ đạo: AST008, SC002, SC003, GFX004, CAM014. Render 1280×720 và clip QA 108 khung; xem montage, xác minh nghiệm Kepler, chuyển động gần tiêu điểm và decode clip. Không dùng dữ liệu đo để giả quỹ đạo.
- Nhóm Sao Mộc, Sao Thổ, Titan: PL005, PL006, PL012, SC024, SC025. Kiểm ảnh 720p từng mã và mở lại bảng ghép; nhấn ánh sáng mặt ngày/đêm, khe Cassini và lớp mây/sương; nguồn NASA ở qa/giants/README.md.
- Nhóm thiết bị: EQ001, EQ002, EQ004, EQ005, EQ006. Kiểm riêng 5 ảnh và bảng ghép; render 720p, tái lập ảnh và kiểm góc máy hai mốc. Mô hình dùng lại từ cả route asset và scene. Nguồn và giới hạn ở docs/ASSET_QA_SPACE_GEAR.md.
- Nhóm hành tinh trong: PL001, PL002, PL003, PL004, SC020. Đã xem ảnh; mở lại Jezero sau tích hợp rover EQ005 và bóng tiếp xúc, không dùng DEM/ảnh quỹ đạo. Nguồn và kiểm riêng ở qa/VT15-inner-planet-qa.md.
- Tích hợp 13/13 unit test và git diff --check sạch. Có 38/410 mã đạt mức thử ≥5; 332 hình/bối cảnh/camera còn lại cần nâng, 40 SFX chờ nghe. Chỉ dùng nhánh asset-qa-410; không làm phim, không mở lịch tự chạy, không đưa lên YouTube.

### QA-T05 · Lô 20 mã VT04–07 và thiết bị, 21/12/2026

- Ngân Hà và tương tác thiên hà: AST014, SC007, SC050, GFX005, CAM011. Bốn ảnh 720p và ba góc của orbit khóa tiêu cự, clip QA 120 khung giải mã toàn bộ. Các kịch bản tương tác khác nhau, không phải dự báo va chạm. Bằng chứng `qa/VT05-galaxy-pair.jpg`.
- Enceladus: PL011, SC018, FX009, GEO005, CAM013. Bốn ảnh 720p; kiểm ba khung camera bám Cassini và giải mã toàn bộ clip QA 96 khung. Mặt băng, cột phun và mặt cắt vỏ–nước–đá có nguồn NASA; không dựng nguyên chuyến bay thật. Bằng chứng `qa/enceladus/`.
- Vũ trụ sơ khai: SC009, SC044, AST018, AST019, GFX002. Đã mở năm ảnh 720p, tách plasma/tái kết hợp/thời kỳ tối, mô hình CMB và mạng vũ trụ; ghi nguồn NASA/ESA và nhãn minh họa. Bằng chứng `qa/vt07/`.
- Thiết bị: EQ010 Paranal/VLTI, EQ016 Juno, EQ017 Galileo, EQ018 MRO, EQ019 Curiosity. Đã mở năm ảnh 720p; kiểm góc và nhận diện từng mô hình; nguồn ESO/NASA và giới hạn ở `docs/ASSET_QA_VLTI_EXPEDITIONS.md`.
- Chấm ở mức bản thử: **58/410 đạt từ 5/10**, còn **312 mã hình/camera cần nâng** và **40 âm thanh cần duyệt nghe**. Bảo toàn đủ 410 ID và bảng điểm nền, cập nhật `qa/ASSET_UPGRADES.csv`. Không dựng phim, không hẹn giờ, không đổi nhánh chính. Tiếp CAM028 và các tài sản VT08 chưa duyệt.

- Kiểm thử tích hợp: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -v` đạt 22/22; FFmpeg kiểm decode hai clip QA và `git diff --check` không báo lỗi.

### QA-T05 · Lô Sao Hỏa, Bennu, thấu kính và Titan (19 mã)

- Sao Hỏa: SC021, GEO001, GEO007, CAM018. Kiểm lớp đá và hố va chạm; camera đi từ chân trời lên bao trọn quả cầu, cùng một bề mặt và khóa FOV, không cắt chồng hai cảnh khác nhau. Bằng chứng: `qa/VT08-Mars-review.jpg`.
- Bennu: PL015, GEO002, EQ015, SC058, SC079, CAM004. Kiểm hình khối Bennu, khoang mẫu, khay mẫu sẫm, tủ găng và macro bám mẫu. Cảnh không theo tỉ lệ và không giả ảnh NASA. Bằng chứng: `qa/VT09-Bennu-workflow.jpg`.
- Thấu kính và bản đồ: SC008, SC055, FX018, CAM029, AST035, GFX019. Đã xem cung và nguồn nền trước/sau, khung so sánh hai góc, quầng và đường mức có chú giải. Không dùng để suy ra khối lượng hoặc vị trí cụm thật. Bằng chứng: `qa/VT10-lensing.jpg` và `qa/VT07-10-reference-views.jpg`.
- Bảng dữ liệu CAM028 giữ góc cố định. SC019 và FX012 minh họa bờ hồ hydrocarbon và hai trạng thái mưa methane trên Titan. Đã xem ảnh và kiểm nền ổn định; bằng chứng `qa/VT12-titan-rain.jpg`.
- Tích hợp: 34/34 kiểm thử đạt. Tạo clip QA cho CAM004/018/028/029 và giải mã đủ 84/144/72/96 khung ở 12 fps không lỗi. Không commit clip. `git diff --check` sạch.
- **77/410 mã đạt mức thử từ 5/10**; còn **293 mã hình/camera cần nâng**, **40 âm thanh chờ duyệt nghe**. Giữ nguyên bảng điểm nền, chỉ cập nhật sổ nâng cấp. Tiếp CAM016, AST028, CAM023, FX011, GEO006. Không làm phim, không đặt lịch.

### QA-T05 · Lô hố đen, Titan, địa tầng và tiến hóa sao (17 mã)

- AST028/CAM016: đĩa bồi tụ có che khuất chiều sâu, đường bay góc máy có biên an toàn. Không phải ảnh hố đen thật hoặc phép dò tia tương đối tính. Bằng chứng `qa/VT11-stellar-hole.jpg`.
- CAM023, FX011 và GEO006: góc ngang giữ đường chân trời, mây có chuyển động và mặt cắt cát xiên giả lập; không quy màu/thành phần từ mẫu thật. Bằng chứng `qa/VT12-Titan-weather-review.jpg`.
- CAM020, SC030, SC038, GEO009 và GFX014: góc trượt dọc địa tầng và minh họa đá phân lớp, stromatolite, phòng mẫu và thang thời gian địa chất. Không phải hiện trường hoặc quy trình làm thí nghiệm. Bằng chứng `qa/VT13-strata-workflow.jpg` và `qa/VT13-14-stellar-geology.jpg`.
- CAM017, SC011, SC014, AST001, AST004, AST005, GFX012: ghép được ảnh quang cầu, sao khổng lồ đỏ, lõi sao lùn trắng, vòng đời sao giống Mặt Trời và sơ đồ tám quỹ đạo. CAMERA tiến vào một chủ thể với FOV giữ nguyên; đã chỉnh khung để Mặt Trời không lấn dải chữ khi cận. Bằng chứng `qa/VT14-solar-dolly.jpg` và `qa/VT13-14-stellar-geology.jpg`.
- **94/410 đạt mức thử từ 5/10**, còn **276 mã hình/camera cần nâng** và **40 âm thanh chờ duyệt nghe**. Sổ gốc không đổi; cập nhật qa/ASSET_UPGRADES.csv. Không làm phim, không đặt lịch; tiếp Sao Kim/Sao Thủy và nhóm địa chất K–Pg.

- Tích hợp: 46/46 kiểm thử đạt. Ảnh bằng chứng đã mở; clip kiểm máy không đưa lên repo.

### QA-T05 · Lô khí hậu hành tinh, K–Pg, quang phổ và TRAPPIST-1 (19 mã)

- VT15 **SC022, SC066, SC084, GFX025**: kiểm mây Sao Kim, bóng vành hố Sao Thủy, bảng so sánh nhiệt độ và sơ đồ ánh sáng vào/bức xạ hồng ngoại. Nguồn NASA; tách số cực trị Sao Thủy với nhiệt độ bề mặt Sao Kim gần đúng. Xem `qa/VT15-Venus-Mercury-climate.jpg`.
- VT16 **SC076, FX017, GEO008, GEO029**: địa tầng sau va chạm tự nhiên, lớp ranh giới K–Pg, đá bụi minh họa và mặt cắt hố. Nguồn USGS/IODP; không dùng ảnh để suy ra độ dày, năng lượng hay tọa độ quan trắc thực. Xem `qa/VT16-kpg.jpg`.
- VT17 **SC042, SC045, GFX008, GFX010**: phòng quan sát dựng 3D, so sánh đường cong sáng với phổ, trục phổ điện từ log và đồ thị hấp thụ minh họa. Đã xem chữ và trục ở 720p. Xem `qa/VT17-spectrum-workflow.jpg`.
- VT18 **SC023, SC043, CAM021, PL016, PL017, GFX011, GFX023**: hệ bảy hành tinh, minh họa quá cảnh, góc nhìn vuông mặt phẳng, hai bề mặt giả lập và hai bảng. Camera mở đầu/giữa/cuối, 72 khung 6 giây đã giải mã hết; đã thu vùng quỹ đạo để không lấn dải chú thích. Bề mặt b/c không phải ảnh chụp, vùng ôn hòa không chứng minh có sự sống. Xem `qa/VT18-trappist.jpg`.
- **113/410 mã đạt mức thử từ 5/10**; còn **257 mã hình/camera** và **40 âm thanh** chờ nghe. Điểm nền giữ nguyên. Không sản xuất phim, không đặt lịch. Hàng đợi tiếp các mã TRAPPIST-1 d–h, bảo tàng hóa thạch và các mã Vũ Trụ chưa nâng.

### QA-T05 · Lô TRAPPIST-1 d–h, hóa thạch cá voi, sao nổ và Mặt Trăng (20 mã)

- PL018–PL022: năm hình minh họa hành tinh TRAPPIST-1 d–h. Bán kính được đặt cùng thang và chu kỳ có nguồn NASA; màu và địa hình dựng bằng mã, không kết luận về khí quyển, nước hay sự sống. Bằng chứng `qa/VT18-TRAPPIST-d-h-review.jpg`.
- GEO013, GFX016, BIO017–BIO020, SC034 và CAM008: mẫu xương, so sánh chi và phục dựng nhóm cá voi; không diễn giải thành một chuỗi tổ tiên trực tiếp. Camera trượt ngang trước khay, điều chỉnh vùng an toàn để không cắt đầu xương rồi mở đầu, giữa, cuối bản 720p. Giải mã 96 khung clip QA không lỗi. Bằng chứng `qa/VT19-whale-evolution.jpg`, `qa/VT19-fossil-slide.jpg`.
- SC012, AST011, SC049, GFX033: mặt sóng nở, tàn dư dạng sợi, minh họa sai số và bảng phân biệt quan sát được mô tả từ NASA với hình tổng hợp. Bằng chứng `qa/VT20-supernova.jpg`.
- GFX018, PL009, GFX024: đồ thị Hubble–Lemaître với điểm tổng hợp, Mặt Trăng với đồng bằng bazan minh họa, và bốn mốc pha kèm điều kiện nhật thực. Bằng chứng `qa/VT20-21-moon-hubble.jpg`.
- **133/410 mã đạt bản thử từ 5/10**; còn **237 mã hình/camera đánh giá tiếp**, **40 âm thanh chờ nghe**. Không đổi bảng điểm gốc và không đưa clip QA lên repo. Không dựng phim, không đặt lịch.

### QA-T05 · Lô hóa thạch, sao neutron và đo quá cảnh (19 mã)

- **SC035, SC041, BIO053, CAM026, GEO033, GFX035:** dựng Triceratops, phòng trưng bày sọ, góc ngẩng từ bệ trưng bày, đạo cụ máy đọc phổ và bảng kiểm chứng. Kiểm hai sừng mắt và sừng mũi riêng; hình làm bằng mã, không phải ảnh hiện vật hoặc kết quả đo. Bằng chứng `qa/VT16-22-exhibit.jpg`.
- **SC032, GEO012, BIO010–BIO012:** biển Ediacara và ba nhóm hình thể đã phục dựng; đặt mẫu vây/chi Devon riêng, không trộn thời kỳ. Đã mở ảnh 720p và mô tả giới hạn kiến thức. Bằng chứng `qa/VT23-ediacara-forms.jpg`.
- **CAM012, SC013, SC052, AST006, AST026:** orbit cực, chùm quét pulsar, trường từ và magnetar minh họa. Đã mở ba khung camera, kiểm toàn bộ clip QA. Bằng chứng `qa/VT24-neutron-stars.jpg`.
- **SC086, EQ014, GFX009:** vị trí đĩa hành tinh và đồ thị độ sáng chạy đồng bộ; cắt bổ thiết bị quang trắc minh họa. Không lấy dữ liệu thật hoặc bản vẽ kết cấu. Bằng chứng `qa/VT25-transit-review.jpg`.
- **152/410 mã đạt bản thử từ 5/10**; còn **218 mã hình/camera** và **40 âm thanh chờ nghe**. Giữ bảng điểm gốc; không làm phim, không đặt lịch, không commit clip kiểm thử.

### QA-T05 · Lô băng hà, sóng hấp dẫn, hóa thạch Devon và dữ liệu (19 mã)

- **VT26 – SC031, FX016, GEO031, GFX027:** minh họa các kịch bản đóng băng, kết tinh sáu nhánh và vết xước băng hà. Sơ đồ nhiệt chỉ định tính; không quy ra nhiệt độ hoặc niên đại cụ thể. `qa/VT26-Snowball-review.jpg`.
- **VT27 – CAM015, SC004, AST009, GFX017, EQ011:** cặp hố đen và sóng minh họa, diorama LIGO với hai nhánh đứng vuông góc. Tách số liệu GW150914 khỏi hình vẽ tổng hợp. `qa/VT27-merger.jpg` và `qa/VT27-32-observatory.jpg`.
- **VT29 – SC033, BIO014–BIO016:** môi trường nước nông và các dạng vây, chi đã phục dựng; không ngụ ý các loài này cùng sống một nơi hoặc là tổ tiên trực tiếp của nhau. `qa/VT29-devonian-forms.jpg`.
- **CAM025, SC068, SC088, GFX020, GFX034, GFX028:** góc pan LIGO giữ máy và tiêu cự cố định, khí quyển ngoại hành tinh tổng hợp, phòng đọc dữ liệu, đồ thị sai số và phân bố giả lập, sơ đồ vòng tuần hoàn nước. Mở đầu/giữa/cuối camera và giải mã 96 khung. `qa/VT27-32-observatory.jpg`.
- **171/410 mã đạt bản thử từ 5/10**; còn **199 mã hình/camera** và **40 âm thanh chờ nghe**. Không đổi bảng điểm gốc, không làm phim, không đặt lịch, không commit clip kiểm thử.

### QA-T05 · Lô bản đồ, ngoại hành tinh, tàu khoa học và liên sao (20 mã)

- **SC047, GFX021, GFX022, GFX026, CAM007:** xem bản đồ sơ đồ vị trí Mặt Trời, ba đơn vị khoảng cách, tám đường kính hành tinh trên cùng thang, hai cơ chế thoát khí quyển và dolly lùi giữ FOV. Mở ba khung và giải mã 96 khung. `qa/VT31-scales-map.jpg`.
- **SC067, SC083, PL023, EQ012, PL024:** tầng mây Sao Mộc, mô hình đọc phổ, Proxima b, chảo thu khoa học và Hành tinh thứ Chín ở dạng dấu hỏi. Không ngụ ý quan sát được Hành tinh thứ Chín hoặc xác minh khí quyển/sự sống trên Proxima b. `qa/VT34-35-astronomy-review.jpg`.
- **EQ007, EQ008, EQ020–EQ022:** mô hình Voyager 1, New Horizons, MAVEN, Kepler và TESS theo nguồn NASA/JPL. Đã mở ảnh 720p; mô hình không phải bản vẽ kỹ thuật. `qa/EQ-civil-orbiters-05.jpg`.
- **SC015, SC059, FX001, FX006, SC085:** môi trường liên sao, vành ngoài, bụi, plasma và các đường thoát khí quyển minh họa. Các kịch bản được ghi định tính. `qa/VT37-38-heliophysics.jpg`.
- **191/410 mã đạt ít nhất 5/10 ở bản thử**; còn **179 mã hình/camera** và **40 âm thanh chờ nghe**. Giữ nguyên bảng điểm gốc; không làm phim, không đặt lịch và không đưa clip kiểm thử lên repo.

### QA-T05 · Lô 24 mã vi sinh, phản ứng, chim cổ, khí quyển và hominin (21/12/2026)

- Đồng bộ HEAD từ `16c42db` (171/410) tới `074dbc0` (191/410), bỏ các mã trùng đã duyệt và giữ nguyên 20 kết quả mới của phiên khác.
- Vi sinh: BIO004, CAM005, SC029, SC069, BIO001, BIO026. Các dạng sợi/cắt lớp có hướng sáng, phân biệt tế bào có nhân và LUCA giả định. Mở từng ảnh 720p và 3 khung clip CAM005 84 khung/7 giây/12 fps 1280×720; FFmpeg giải mã hết. Nguồn và ảnh `qa/microbes/`.
- Phản ứng và cây sự sống: SC087, GFX029, SC048, GFX015. Tách dương tính giả, ví dụ hóa tổng hợp, cơ sở suy luận LUCA và cây hai miền rút gọn; không phải dữ liệu gen hay động học. `qa/vt28-33-maps/`.
- Chim cổ: SC075, BIO021, BIO023, BIO024, BIO051. Dáng riêng, chân/vuốt, cánh và đuôi, ánh sáng và môi trường Jura minh họa; không khẳng định màu lông hay khả năng bay. `qa/vt36-aves/`.
- FX007: viền tán xạ và mặt đêm, màu và độ dày phóng đại, không phải ảnh quan sát. `qa/vt38-limb/`.
- Hominin: SC036, SC078, BIO025, BIO056–BIO060. Các sọ và niên đại được giản lược, không phải quét hóa thạch, không coi các loài là chuỗi trực tiếp. `qa/vt39-hominin/`.
- **215/410 đạt bản thử từ 5/10**; còn 155 hình/camera QUEUED và 40 SFX HOLD_LISTEN. Không thay bảng điểm gốc; không phim, không xuất bản, không lịch, không lưu clip QA nặng.
- Tiếp hàng đợi GEO003, SC082, EQ013, FX003, AST020, SC026, FX008, PL013, CAM030, SC027, PL014, SC037, FX015, GEO030, BIO008, SC060, AST002, SC010, AST012, GFX013.

- Kiểm thử bản tích hợp: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -v` **113/113 PASS**; `python -m pipeline.upgrade_queue` và `git diff --check` sạch.

### QA-T06 · Lõi băng, quang phổ và sao băng (5 mã)

- Từ mốc `1105291`: GEO003, SC082, EQ013, FX003, AST020. Đã mở ảnh 1280×720, so trước/sau và kiểm riêng ba mốc FX003. Nguồn, cải tiến và giới hạn: [QA VT41–VT43](QA_VT41_43.md).
- **220/410 mã đạt bản thử ≥5/10**, còn **150 hình/camera QUEUED và 40 âm thanh HOLD_LISTEN**. Không đổi điểm gốc, không dựng phim, không đăng và không đặt lịch.
- Kế tiếp: SC026, FX008, PL013, CAM030, SC027 (hàng đợi ưu tiên). Giữ chế độ kiểm bằng chứng trước khi nâng.
- Kiểm thử: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -q`: 116/116 PASS; `python -m pipeline.upgrade_queue --limit 0` xác nhận 410 ID; `git diff --check` sạch.

### QA-T07 · Ganymede, cực quang và Sao Diêm Vương (5 mã)

- Từ mốc `edf482a`: SC026, FX008, PL013, CAM030, SC027 đạt 5/10 bản thử sau khi xem các ảnh đã render 1280×720. Kiểm đầu/giữa/cuối và giải mã toàn bộ hai chuỗi thử 48 khung FX008/CAM030. Tham số, nguồn, ảnh và giới hạn: [QA VT44–VT45](QA_VT44_45.md).
- `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -p test_vt44_45_qa.py -v`: 3/3 PASS. `python -m pipeline.upgrade_queue --limit 0`: **225/410 đạt bản thử**, **145 hình/camera chờ duyệt**, **40 âm thanh chờ nghe**.
- Tiếp từ hàng đợi thật; không làm lại các mã trên, không phim, không đổi lịch đăng hay điểm nền.
- Hồi quy đầy đủ: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -q` 119/119 PASS; `git diff --check` sạch.

### QA-T08 · Sao Diêm Vương và bối cảnh thủy nhiệt (5 mã)

- Từ `0e48e40`: PL014, SC037, FX015, GEO030, BIO008 đạt 5/10 bản thử. Xem ảnh 1280×720 và kiểm ba mốc thử FX015, giải mã 48 khung. [Nguồn và hình](QA_VT45_46.md).
- `python -m pipeline.upgrade_queue --limit 0`: **230/410 bản thử đạt**, **140 hình/camera còn chờ**, **40 SFX chờ nghe**. Không đổi điểm nền, Matrix, lịch đăng hoặc dựng phim.
- Kế tiếp: kiểm QUEUED theo HEAD thật; mốc tiếp gồm SC060, AST002, SC010, AST012, GFX013.
- Hồi quy đầy đủ: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -q` 122/122 PASS. FX015: FFmpeg `-xerror` giải mã hết, FFprobe xác nhận 1280×720, 12 fps, 48 khung. `git diff --check` sạch.

### QA-T09 · Sao lùn đỏ, tinh vân và nguyên tố (5 mã)

- Từ `5a9aee8`: SC060, AST002, SC010, AST012, GFX013 đạt 5/10 bản thử. Đã xem 5 ảnh 1280×720; chỉnh quỹ đạo có lớp trước/sau để không vẽ xuyên toàn bộ đĩa sao. [Nguồn và ảnh QA](QA_VT47_50.md).
- `python -m pipeline.upgrade_queue --limit 0`: **235/410 bản thử đạt**, còn **135 hình/camera chờ duyệt** và **40 SFX chờ nghe**. Không đổi Matrix, điểm nền hoặc xuất bản.
- Kế tiếp ưu tiên các mã camera còn QUEUED, kiểm chuỗi thật khi chấm.
- Hồi quy đầy đủ: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -q` 125/125 PASS. `git diff --check` sạch.

### QA-T10 · 5 góc máy cho cảnh thử

- Từ `6ea0f86`: CAM001, CAM002, CAM003, CAM009, CAM022 đạt **5/10 bản thử**. Toàn cảnh tĩnh, bám tàu, cận cảnh dolly, nâng máy và góc xiên thấp. [Ảnh và hồ sơ kiểm](QA_CAMERA_LAB.md).
- Render từng chuỗi 1280×720, 12 fps, 48 khung; kiểm mốc đầu / giữa / cuối, đo chuyển động và giải mã FFmpeg `-xerror`. Không commit clip thử.
- `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -q`: **128/128 PASS**; `git diff --check` sạch.
- `python -m pipeline.upgrade_queue --limit 0`: **240/410** đã duyệt bản thử; **130 hình/camera** chờ duyệt, **40 SFX** chờ nghe. Kế tiếp CAM024, CAM027 rồi các cảnh theo thứ tự hàng đợi. Không đổi điểm nền hay dữ liệu tập.

### QA-T11 · Hai góc máy và ba bối cảnh

- Từ `59a2c83`: CAM024, CAM027, SC028, SC039, SC040 đạt **5/10 bản thử**. Camera đổi nét theo hai lớp và bám khóa chủ thể; bối cảnh Trái Đất sơ khai, bàn kính hiển vi và bàn quang phổ. [Ảnh, nguồn và giới hạn](QA_CAMERA_LAB2.md).
- Hai chuỗi camera 1280×720, 12 fps, 48 khung qua kiểm mốc đầu/giữa/cuối, đo sai khác từng khung và giải mã FFmpeg `-xerror`. Các cảnh tĩnh chỉ chấm hình 16:9.
- `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -q`: **131/131 PASS**; `git diff --check` sạch.
- `python -m pipeline.upgrade_queue --limit 0`: **245/410** đã duyệt bản thử; **125 hình/camera** còn chờ, **40 SFX** chờ nghe. Kế tiếp từ SC046 theo hàng đợi. Không đổi điểm nền, không dựng hay xuất bản phim.

### QA-T12 · Năm cảnh tĩnh: mặt cắt và thiên văn

- Từ `8efd675`: SC046, SC051, SC053, SC054, SC056 đạt **5/10 bản thử**. Đã mở ảnh 1280×720 và kiểm lại đường dóng mặt cắt. [Ảnh và nguồn NASA](QA_ASTRO_BACKLOG.md).
- `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -q`: **134/134 PASS**; `git diff --check` sạch.
- `python -m pipeline.upgrade_queue --limit 0`: **250/410** đã duyệt bản thử; **120 hình/camera** chờ duyệt, **40 SFX** chờ nghe. Kế tiếp từ SC061 theo hàng đợi. Giữ điểm nền, không làm phim hay sửa lịch đăng.

### QA-T13 · Bề mặt thiên thể

- Từ `a6379d0`: SC061–SC065 đạt **5/10 bản thử**. Đã mở 5 JPG 1280×720 của Io, Callisto, Triton, cặp minh họa Ceres/Ryugu và Mặt Trăng. Ánh xiên, viền hố, vật liệu rải hạt và chú thích tách nền. [Nguồn và giới hạn](QA_SURFACE_BACKLOG.md).
- Render CPU theo mã, thời gian 0,375–2,98 giây/ảnh trên máy thực thi; chưa QA chuyển động hoặc 9:16. `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -q`: **136/136 PASS** (111,217 giây); `git diff --check` sạch.
- `python -m pipeline.upgrade_queue --limit 0`: **255/410** đã duyệt bản thử; **115 hình/camera** chờ duyệt, **40 SFX** chờ nghe. Giữ điểm nền. Tiếp từ SC070 theo hàng đợi; không làm phim hay xuất bản.

### QA-T14 · Năm cảnh cổ sinh

- Từ `739edc7`: SC071, SC072, SC073, SC074, SC077 đạt **5/10 bản thử**. Đã mở đủ năm ảnh 1280×720 sau sửa lề, ánh xiên, hình khối rạn, đường lạch nước và khoảng trống giữa chủ thể. [Nguồn và giới hạn](QA_PALEO_LANDSCAPE.md).
- Render CPU lần cuối 0,077–0,228 giây mỗi ảnh; chỉ đánh giá 2D tĩnh 16:9. `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -q`: **138/138 PASS** (114,325 giây); hai test lô này cũng chạy riêng đạt sau hiệu chỉnh, `git diff --check` sạch.
- `python -m pipeline.upgrade_queue --limit 0`: **260/410** đã duyệt bản thử, **110 hình/camera** chờ QA, **40 SFX** chờ nghe. Giữ điểm nền; lô tiếp ưu tiên bối cảnh địa chất và quang cảnh an toàn theo hàng đợi. Không làm phim.

### QA-T15 · Năm minh họa thiên văn tĩnh

- Từ `c3e1fdb`: AST003, AST013, AST016, AST021 và AST022 đạt **5/10 bản thử**. Đã mở đủ 5 JPG 1280×720; kiểm hình khối, tách lớp sáng tối, khoảng thở và lề chú thích. [Nguồn, ảnh và giới hạn](QA_STAR_FIELD_BACKLOG.md).
- Render CPU và ghi JPEG mất 0,13–1,66 giây/ảnh; chỉ QA tĩnh 16:9. `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -q`: **140/140 PASS** (114,030 giây); `git diff --check` sạch.
- `python -m pipeline.upgrade_queue --limit 0`: **265/410** bản thử đã duyệt, **105 hình/camera** chờ QA, **40 SFX** chờ nghe. Giữ điểm nền; tiếp tục nhóm quang cảnh và tài sản vật lý an toàn. Không dựng phim.

### QA-T16 · Năm chân dung vùng ngoài Hệ Mặt Trời (21/12, lượt 15:45 ICT)

- Từ `a0de5f5`: PL007, PL008, PL026, PL027, PL028 đạt **5/10 bản thử**. Đã mở từng JPG 1280×720; kéo góc máy để vành không cắt khung, giảm vân bề mặt, dùng chung hướng sáng và giữ riêng vùng chữ. [Ảnh, nguồn và giới hạn](QA_OUTER_WORLDS.md).
- Lượt cuối CPU + JPEG 0,33–1,89 giây/ảnh, chỉ chấm ảnh tĩnh 16:9. `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -q`: **142/142 PASS**; `git diff --check` sạch.
- `python -m pipeline.upgrade_queue --limit 0`: **270/410** bản thử đã duyệt, **100 hình/camera** chờ QA, **40 SFX** chờ nghe. Lô sau tiếp các cảnh hoặc thiên thể chưa duyệt theo HEAD. Không đổi điểm nền, không dựng phim.

### QA-T17 · Năm vệ tinh băng (21/12, lượt 16:45 ICT)

- Từ `ad52f58`: PL029–PL033 đạt **5/10 bản thử**; đã mở ảnh sau khi giảm vân nhỏ, kiểm ánh xiên và làm rõ đỉnh Herschel. [Ảnh, nguồn NASA và giới hạn](QA_ICY_MOONS.md).
- CPU + JPEG 0,783–1,864 giây/ảnh, chỉ chấm tĩnh 1280×720. `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -q`: **144/144 PASS**; hai test của lô chạy riêng đạt.
- `python -m pipeline.upgrade_queue --limit 0`: **275/410** bản thử đã duyệt, **95 hình/camera** chờ duyệt, **40 SFX** chờ nghe. Giữ điểm nền, không làm phim. Tiếp từ mã an toàn chưa duyệt trên HEAD.

### QA-T18 · Năm thiên thể đá và băng (21/12, lượt 21:45 ICT)

- Từ `f6481dd`: PL034–PL038 đạt **5/10 ở bản thử**. Đã mở từng JPG 1280×720 sau chỉnh vân góc máy và tăng phân biệt chậu va chạm của Vesta. [Nguồn NASA/JAXA, ảnh và giới hạn](QA_IRREGULAR_BODIES.md).
- `python -m pipeline.upgrade_queue --limit 0`: **280/410** đã duyệt bản thử, **90 hình/camera** chờ QA, **40 SFX** chờ nghe. Giữ nguyên điểm nền; không dựng hay đăng phim.
- Kiểm thử: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -q`: **146/146 PASS** (215,127 giây); kiểm thử riêng bản sửa cuối 2/2 PASS. `git diff --check` sạch.

### QA-T19 · Sao chổi 67P, hành tinh khí và ba hệ sao (21/12, lượt 22:45 ICT)

- Từ `7f4279d`: PL039, PL040, AST023, AST024 và AST025 đạt **5/10 bản thử**. Đã mở năm ảnh 1280 × 720 sau khi đi liền phần eo sao chổi, chỉnh chú thích khối tâm và lùi khung khí Wolf–Rayet. [Nguồn, ảnh và giới hạn](QA_SPACE_GALLERY.md).
- `python -m pipeline.upgrade_queue --limit 0`: **285/410** đã duyệt bản thử; **85 hình/camera** còn chờ, **40 SFX** chờ nghe. Không đổi điểm nền, không dựng hoặc xuất bản phim.
- Kiểm thử đầy đủ: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -q`: **148/148 PASS**. Kiểm thử hai ca của lô chạy riêng sau chỉnh ảnh cuối cũng đạt. `git diff --check` sạch.

### QA-T20 · Năm khung sao đặc và thiên hà (21/12, lượt 23:45 ICT)

- Từ `e7b0467`: AST027, AST029, AST030, AST031 và AST032 đạt **5/10 bản thử**. Đã mở từng ảnh 1280 × 720 sau khi thêm ô phụ giải thích che sao, giảm đường cắt gắt ở đĩa bồi tụ và lùi hình nón khỏi lề. [Nguồn, ảnh và giới hạn](QA_COMPACT_OBJECTS.md).
- `python -m pipeline.upgrade_queue --limit 0`: **290/410** đã duyệt bản thử; **80 hình/camera** còn chờ, **40 SFX** chờ nghe. Không đổi điểm nền hoặc dữ liệu sản xuất, không dựng/đăng phim.
- `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -q`: **150/150 PASS**. Hai ca riêng bản sửa cuối cũng đạt. `git diff --check` sạch.
