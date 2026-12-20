# VT28 / VT33 — bảng phản ứng và suy luận cây sự sống

Tất cả là hình minh họa gốc tạo bằng Pillow/NumPy từ mã trong `assets/science_maps_vt28_33.py`. Không sử dụng hình ảnh bên ngoài; không phải ảnh quan sát, không phải đầu ra mô hình động học hay cây phát sinh từ tập dữ liệu gen thực. Nguồn đối chiếu nội dung đã truy cập 21/12/2026:

| Mã | Nguồn | Nội dung đối chiếu / giới hạn |
| --- | --- | --- |
| SC087 | NASA / University of Washington: [Life or illusion? Avoiding false positives](https://science.nasa.gov/universe/exoplanets/life-or-illusion-avoiding-false-positives-in-the-search-for-living-worlds/) | Quang hợp sinh O₂ và quang phân CO₂ dưới UV cũng có thể dẫn đến O₂; CO có thể hỗ trợ nhận diện trường hợp dương tính giả. Phương trình là tổng quát/gộp bước; không gợi ý xác suất phát hiện sự sống. Các biểu tượng phân tử đại diện loại chất, không đếm số hạt hoặc mô tả cấu trúc thật. |
| GFX029 | NOAA Ocean Exploration: [Chemosynthesis Fact Sheet, trang 2](https://oceanexplorer.noaa.gov/wp-content/uploads/2023/02/chemosynthesis-fact-sheet.pdf#page=2) | Một con đường oxy hóa H₂S giải phóng năng lượng và dùng năng lượng để cố định carbon; không phải tất cả hóa tổng hợp đều dùng O₂ hoặc H₂S. Không phải quy trình thí nghiệm; không ngụ ý phản ứng này xảy ra trên hành tinh khác. |
| SC048 | University of Bristol: [How we reconstructed the ancestor of all life on Earth](https://www.bristol.ac.uk/research/impact/stories/reconstructing-the-ancestor-of-all-life-on-earth/), [Insight into one of life's earliest ancestors](https://www.bristol.ac.uk/news/2024/july/luca.html) | Dùng điểm chung như DNA, ATP và bộ máy tổng hợp protein ở sinh vật đang sống để suy luận LUCA. LUCA không phải sinh vật đầu tiên. Các mũi tên là hướng suy luận chứ không phải quan hệ tổ tiên trực tiếp. |
| GFX015 | Williams et al. (2020): [Phylogenomics provides robust support for a two-domains tree of life](https://doi.org/10.1038/s41559-019-1040-x); Williams et al. (2013): [An archaeal origin of eukaryotes supports only two primary domains of life](https://doi.org/10.1038/nature12779) | Cây giản lược theo giả thuyết hai miền có hỗ trợ phát sinh hệ gen, nhánh nhân thực xuất hiện từ trong dòng cổ khuẩn. Không mô tả hết cộng sinh ty thể, trao đổi gen hoặc các nhánh còn tranh luận; chiều dài cạnh không phải tuổi hay số thay đổi gen. |

## QA

- Mỗi mã render riêng bằng `OPENBLAS_NUM_THREADS=1 python -m pipeline.studio render ID --width 1280`.
- Đã mở và xem toàn bộ bốn ảnh PNG 1280×720, kiểm độ tương phản, nét chữ, nhãn hóa học/nhánh, vùng an toàn. Vòng đầu sửa vị trí dòng tên phản ứng, tránh tràn thẻ LUCA và căn các đầu nhánh cùng cột hiện tại; sau sửa đã render và mở lại.
- Bốn ảnh bổ sung là bảng trực diện, không có mã CAM mới trong nhóm. Không dựng clip thử riêng, không tạo âm thanh, không sản xuất tập.
- Các ảnh gốc được giữ nguyên 1280×720, không lấy từ thumbnail lưới.
- Mốc 5/10 thử nghiệm: bố cục/ánh sáng đồ họa và nội dung minh họa đọc được; chưa QA trên điện thoại thực, chưa đạt chuẩn phim cuối.
