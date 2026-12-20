# Vận hành phim trường CPU

Yêu cầu Python 3.10 trở lên, các gói trong `requirements.txt`, FFmpeg/FFprobe với libx264 và libmp3lame, DejaVu Sans. Máy triển khai đã có đủ các thành phần này.

```bash
python -m pipeline.inventory
python -m pipeline.studio render AST007 --width 1280
python -m pipeline.studio render SC017
python -m pipeline.studio batch PL AST EQ BIO GEO GFX FX SC CAM --sheets qa
python -m pipeline.media CAM --evidence qa
python -m pipeline.media SFX --evidence qa
python -m pipeline.media SFX --id 18
python -m pipeline.report
python -m unittest discover -s tests -v
```

- `build/foundation/<ID>.png` là ảnh gốc trong QA. `build/foundation/review/` có MP4 riêng từng CAM, WAV từng SFX và JSON đo được. `qa/` chứa contact sheet, ảnh ba mốc camera, phổ và 4 MP3 kèm timecode. Git lưu bảng ảnh và nghe thử gọn.
- Batch đối chiếu đầu vào và checksum dữ liệu, chỉ tái sử dụng khi trùng và sản phẩm còn đọc được qua checksum. Chạy lại đúng lệnh để tiếp tục. Dùng một tiến trình cho cùng loại đầu ra. Các tệp tạm được thay bằng tệp đích sau kiểm tra.
- `scenes/sets.py` định nghĩa bối cảnh. `engine.camera.pose(n, t)` trả thông số đường đi với `t` từ 0 đến 1. `engine.studio.render` là điểm vào hình theo ID. Hình có lớp nền, prop, dữ liệu vẽ và nhãn Việt.
- Khi nghe duyệt SFX, lấy WAV riêng hoặc dùng `qa/SFX-timecodes.json` để nhảy đến từng ID trong bốn MP3. Nghe ở âm lượng thấp, đánh giá nhận diện, độ gắt, nhịp, độ dài và click. Ghi điểm cuối và nhận xét vào `qa/listening.csv` theo định dạng `id,score,notes`. Chạy lại `python -m pipeline.report` để cập nhật trạng thái.
- Picker tập và nhóm dùng lại nằm trong `scenes/episodes.tsv`. Các ánh xạ là đề xuất dựng shot tương ứng với trọng tâm Excel. Chỉ số shot, script, TTS, nhạc, mix và render video dài thuộc giai đoạn sản xuất.

## Pilot VT01 60–120 giây

Cài toolchain VieNeu v3 Turbo CPU theo [commit tham chiếu](https://github.com/thuexemayhanoi/video-youtube/tree/97e53e55c4a26f24528f669568d63e0b865534aa/vendor/vieneu-tts). Kiểm tra package, thư mục model chứa onnx_update/config.json và cache codec offline. Không lấy trọng số vào repo. Kiểm MIME/giấy phép bằng hồ sơ nguồn trước khi phát hành.

```bash
# VENV_PY trỏ tới Python trong môi trường TTS đã cài; MODEL_DIR là thư mục model.
"$VENV_PY" -m pipeline.pilot_voice --model "$MODEL_DIR" --out build/VT01/voice
python -m pipeline.pilot
python -m unittest discover -s tests -v
ffprobe -v error -show_format -show_streams build/VT01/VT01-Bong-Xinh-Pilot.mp4
ffmpeg -hide_banner -i build/VT01/VT01-Bong-Xinh-Pilot.mp4 -af ebur128=peak=true -f null -
```

Bản thử ghép năm cảnh, camera tiến nhẹ và fade chậm. SRT tính sau khi đổi tốc độ giọng, theo WAV thật. Ba mẫu nhạc thủ tục 45 giây nằm trong build/VT01 và không commit. Không dùng hình mô phỏng làm ảnh tư liệu. Nút `--mute` chỉ để smoke test hình, không sản xuất phụ đề hay giả báo đã có giọng.
