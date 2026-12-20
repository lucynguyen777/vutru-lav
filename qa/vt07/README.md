# VT07: QA năm ảnh prototype

Đã mở trực tiếp từng ảnh JPG 1280×720, kiểm chữ/biến thiên tông/chi tiết. Không làm phim, không tải ảnh nguồn, không API trả phí. Điểm không phải QA phim thành phẩm.

| ID | Preview | Điểm | Đã kiểm và hạn chế |
|---|---|---:|---|
| SC009 | SC009.jpg | 5 | Ba giai đoạn khác nhau: plasma tán xạ, vũ trụ trở nên trong suốt và thời kỳ tối chưa có sao; màu và cảnh là sơ đồ, không mô phỏng truyền bức xạ. |
| SC044 | SC044.jpg | 5 | Trục 13,8 tỷ năm và trục 1 tỷ năm đầu, đơn vị khác nhau, xuất hiện sao đầu tiên là ước lượng; không thể tách mốc 0 và 0,38 triệu năm trên thang ảnh hiện có, thể hiện bằng chú thích ngay tại đầu trục. |
| AST018 | AST018.jpg | 5 | Hình bầu dục dùng phép chiếu Mollweide, chú giải nóng/lạnh tương đối và nhãn giả lập rõ; không biểu thị biên độ thật, không khớp Planck hay phổ góc vật lý. |
| AST019 | AST019.jpg | 5 | Nhãn phân biệt sợi/cụm/vùng rỗng, minh họa mật độ tương đối bằng điểm và vệt sáng; không phải khảo sát hay mô phỏng N-body. |
| GFX002 | GFX002.jpg | 5 | Lịch rõ trên màn hình nhỏ, chia 12 tháng và nhấn 3 mốc; ngày đầu CMB khoảng 14 phút theo quy đổi tuyến tính, Hệ Mặt Trời xấp xỉ đầu tháng 9. |

Nguồn kiểm nội dung:
- [NASA: Universe Overview](https://science.nasa.gov/universe/overview/): tuổi vũ trụ, tái kết hợp ~380.000 năm và thời kỳ tối.
- [NASA Webb: What Were the First Stars Like?](https://science.nasa.gov/mission/webb/science-overview/science-explainers/what-were-the-first-stars-like/): thời điểm chưa chắc chắn; sao đầu tiên có thể xuất hiện sớm khoảng 100 triệu năm sau Big Bang.
- [ESA: Planck and the cosmic microwave background](https://www.esa.int/articles/about-us/directorates/science/planck/planck-and-the-cosmic-microwave-background): ý nghĩa của bản đồ CMB và dao động nhiệt độ, không nhập dữ liệu ảnh.
- [NASA: Large Scale Structures](https://science.nasa.gov/universe/galaxies/large-scale-structures/): thiên hà, cụm, sợi và vùng rỗng.
- [NASA: Solar System Facts](https://science.nasa.gov/solar-system/solar-system-facts/): sự hình thành Hệ Mặt Trời khoảng 4,6 tỷ năm trước. Quy đổi với 13,8 tỷ năm; 365 ngày / 13,8 tỷ năm.

Kiểm thử: `python -m unittest discover -s tests -v` (log kèm theo). Kiểm ảnh tĩnh ở hai thời điểm không bị nhấp nháy hay tự đổi dữ liệu, các ảnh khác nhau và mặt nạ bản đồ bầu dục. Thời gian, bộ nhớ và JPG được xác minh trong `render.tsv`.
