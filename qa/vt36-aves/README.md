# VT36 — Chân thú và chim (QA nguyên mẫu 5/10)

Năm mã hình 1280 × 720, CPU Pillow/NumPy, seed cố định, không sử dụng ảnh hóa thạch hoặc ảnh động vật thật. Không cùng tỷ lệ. Tất cả màu sắc, vật liệu, tư thế, cấu hình góc máy và cảnh quan được xây bằng mã trong repo để minh họa, không phải phục dựng bảo tàng hoặc phép đo. Đã mở ảnh từng mã; sửa sàn có khe, bo tròn thân/đầu bằng vòng mesh trung gian, làm rõ lông cánh và chỉnh cỡ khung. Vẫn còn dáng low-poly và lông cứng; không dùng suy luận khí động học/dáng bay.

| Mã | Đặc điểm phân biệt và giới hạn |
|---|---|
| BIO021 | Dáng chân thú có lông kiểu dromaeosaurid: hai chân sau, vuốt tay, đuôi dài và lông; đây là một kiểu trong Theropoda, không khái quát tất cả chân thú. Chưa có số đo xương, không nhận là loài xác định. |
| BIO023 | Dáng Confuciusornis: mỏ không răng, đôi cánh có lông, đuôi xương ngắn, minh họa đôi lông đuôi dài ở một số mẫu. Không khẳng định giới tính từ hai lông. |
| BIO024 | Dáng chim hiện đại tổng quát với mỏ không răng, cánh gấp và đuôi ngắn. Các phiến lông có trục và hai mặt vanes; không phải mô hình định danh loài hay tính khí động. |
| BIO051 | Dáng Archaeopteryx: cánh có lông, tay có vuốt, hàm có răng và đuôi xương dài mang lông. Không suy khả năng bay, màu da/lông hay số răng từ bản dựng. |
| SC075 | Đầm phá có đảo xa, bờ cạn, dương xỉ và kiểu cây lá kim minh họa; Archaeopteryx trong tư thế dang cánh bên cành cây làm đạo cụ; không kết luận thói quen sinh hoạt hoặc quần xã tại một địa điểm lịch sử cụ thể. |

## Nguồn khoa học đối chiếu 21/12/2026
- [Natural History Museum — Archaeopteryx](https://www.nhm.ac.uk/discover/dino-directory/Archaeopteryx.html): cánh rộng có lông, hàm có răng và đuôi xương dài; môi trường vùng Solnhofen thời Jura gồm đầm phá và đảo cận nhiệt. Tập tính cư trú trên đất hay cây còn chưa chắc chắn.
- [Natural History Museum — What were the first birds like?](https://www.nhm.ac.uk/discover/what-were-the-first-birds-like.html): Archaeopteryx còn có vuốt tay; chim phát sinh trong nhóm theropod nhưng nhãn “chim đầu tiên” và cơ chế bay của Archaeopteryx cần thận trọng.
- [American Museum of Natural History — Get to Know a Dino: Velociraptor](https://www.amnh.org/explore/news-blogs/velociraptor): dạng dromaeosaurid đi hai chân có lông ở cánh tay/đuôi; dùng làm tham chiếu hình thái cho dạng tổng quát BIO021, không phải mẫu Velociraptor đo thật.
- [AMNH — Confuciusornis](https://www.amnh.org/explore/ology/ology-cards/264-confuciusornis/%28view%29/modal): mỏ không răng, đuôi xương ngắn, cánh lớn; [Chinsamy et al., 2013, Nature Communications 4, 1381](https://www.nature.com/articles/ncomms2377): một số mẫu có hai lông đuôi dài, một số không. Không suy từ ảnh này giới tính hay tỷ lệ mẫu có lông.
- [Cornell Lab Bird Academy — Everything You Need to Know About Feathers](https://academy.allaboutbirds.org/feathers-article/): cấu trúc trục lông, phiến lông và các dạng lông cánh, lông đuôi, lông bao. Phiến lông dựng biểu trưng, không mô phỏng vi cấu trúc/mô học.

Giấy phép: toàn bộ hình gốc do mã thủ tục của repo sinh, không sao chép ảnh minh họa từ các trang nguồn. Không có video hoặc âm thanh trong lô này.

Lệnh render: `python -m pipeline.studio render <ID> --width 1280` (lô đã chạy cùng `run_item`, 1280 × 720); QA bằng ảnh JPEG lưu riêng, không ghép nhỏ và không commit PNG build.
