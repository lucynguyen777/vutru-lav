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

## VT01 · Bản thử CPU 20/12/2026

- Nhánh độc lập dựa trên foundation-410 @ 6dfe545. Chuẩn mới: nâng dần 410 mã lên 5/10 trở lên, ưu tiên camera và ánh sáng; xem/nghe bằng chứng trước khi chấm.
- AST007, SC001 và GFX003: render 1280×720, đã mở ảnh kiểm. Vòng sáng bất đối xứng, bóng tách rõ, chú giải đọc được. Đạt 5/10 ở mức prototype cho ba mã; không phải phân tích định lượng hoặc điểm đạt sản xuất. Giữ bảng QA nền; xem qa/ASSET_UPGRADES.csv và JPG bằng chứng. 407 mã còn lại chưa chấm lại, gồm 40 SFX chờ nghe.
- Đã chạy `python -m pipeline.pilot_voice ...` với VieNeu v3 Turbo ONNX offline, preset nữ Ngọc Linh dự tuyển, tốc độ 0,92. Phải trỏ đúng cache codec, bổ sung thư viện tokenizers đã cài và lấy cấu hình từ onnx_update. Không khóa giọng sản xuất trước khi nghe duyệt.
- `python -m pipeline.pilot`: tạo 5 cảnh, 1.793 khung, 1280×720/24 fps, video 74,708 giây, âm thanh AAC 48 kHz và SRT 10 cue không chồng lấn. Container dài 74,800 giây. Ba nền ambient nguyên gốc MUS001–003 được tổng hợp; chỉ dùng MUS001 trong pilot, chưa duyệt nghe; 9 bản khác mới lên danh mục.
- `ffprobe`, `ffmpeg -v error -xerror -i ... -f null -` và ebur128: decode hết không lỗi, -16,9 LUFS, true peak -3,4 dBTP. `python -m unittest discover -s tests -v`: 7/7 qua. Duyệt tai trên thiết bị và nội dung khoa học đầy đủ là bước riêng.
- Không sửa tệp Excel hoặc nhánh main; không đăng YouTube. VT01 đủ 9 phút và 49 tập tiếp theo chưa dựng. Tiếp SC057, EQ009, camera cảnh VT01; duyệt giọng + nhạc, rồi hoàn chỉnh lô VT01–VT06.
