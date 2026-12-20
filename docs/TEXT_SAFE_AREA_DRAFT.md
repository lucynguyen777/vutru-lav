# Đề xuất: kiểm vùng an toàn chữ của preview tài sản

Bản thảo cục bộ dựa trên `asset-qa-410` tại `110529162f324595d1686dec3f875d3e59b22cd8`. Không tích hợp vào build, không đổi điểm, lịch hay ledger. Đây là một phép kiểm mới trước khi mở ảnh kiểm thủ công, không thay thế việc nhìn ảnh.

```sh
python -m pipeline.text_safe_area GFX008 GFX010 SC045 EQ022
python -m pipeline.text_safe_area GFX008 --layout 9:16 --strict
python -m unittest discover -s tests -p 'test_text_safe_area.py' -v
```

- Render tĩnh dùng `engine.studio.render` ở 1280×720 và 720×1280. Khung dọc là render native, không phải cắt trung tâm khung ngang và không bật luồng sản xuất video.
- Đo hộp chữ PIL `textbbox` với font, anchor, stroke, text nhiều dòng và tọa độ thật. Theo được phép ghép ảnh không mask, crop và resize đơn giản. Công cụ chạy độc lập, không cài thêm gói, không gọi mạng.
- Theo mặc định chỉ báo JSON và không chặn. `--strict` kiểm tra để lấy exit code trong CI, nhưng chỉ dùng sau khi chọn ngưỡng và danh sách cảnh thích hợp. Điều kiện của prototype không coi vùng an toàn là quy định chính thức của nền tảng.
- Vùng an toàn thử cho ngang: lề trái/phải 4%, trên 4%, dưới 3,5%. Dọc: trái/phải 5,5%, trên 6%, dưới 6,5%. Có ba nhóm cảnh báo: chữ bị cắt, ngoài lề dự án, hai hộp chữ giao nhau đủ lớn.
- Không phải OCR: chữ vẽ bằng nét hình học, ảnh nhập từ ngoài, phép phối phức tạp/mask hoặc chữ đã bị lớp khác che có thể bị bỏ sót/báo dư. Không đo độ tương phản, kích thước dễ đọc, chuẩn nội dung khoa học hoặc UI của nền tảng. Không chạy song song trong cùng tiến trình do trace giới hạn trong lần gọi render.
- Mốc đối chiếu: bốn ID trên ở cả hai tỷ lệ cho **16 cảnh báo ngoài lề** (ngang 4, dọc 12), 0 cắt, 0 chồng. Phần lớn là chân trang mặc định hoặc tiêu đề sát trái trên dọc. Đây là ví dụ cho thấy cần bố cục dọc độc lập, không tự hạ điểm asset đã đạt.
