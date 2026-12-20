# VT23 · QA sinh vật Ediacara và biến thể hóa thạch Devon

Tạo hình thủ tục CPU, không dùng ảnh, bản quét hay lưới bảo tàng. `qa/VT23-ediacara-forms.jpg` là ảnh ghép từ năm render gốc 1280×720, đã mở từng ô. Điểm dưới đây là mức nguyên mẫu; không dùng các mô hình để suy mẫu đo, phân loại chuyên sâu hoặc màu khi sống.

| Mã | Nền → QA | Đã thấy trong ảnh | Giới hạn |
|---|---|---|---|
| BIO010 | 3 → 5 | Dickinsonia dạng oval thấp, nhiều gờ uốn ngang tụ về gần trục | Màu, chiều dày, số gờ và cách lệch hai bên không đại diện mẫu cụ thể |
| BIO011 | 4 → 5 | Charnia dạng phiến đứng với nhiều cấp nhánh lặp; có đế bám và đoạn cuống ở đáy, không vẽ cuống trung tâm chạy suốt phiến | Dáng đứng, mềm và màu chỉ là mô phỏng; không gọi đây là cây hay dương xỉ |
| BIO012 | 3 → 5 | Kimberella thân thấp kéo dài, vùng lưng lồi nông, viền riêng | Không khẳng định vỏ khoáng, cấu trúc phần mềm hoặc vị trí chắc chắn trong ngành Thân mềm |
| GEO012 | 3 → 5 | Biến thể giữ nội dung cá/chi: dạng vây thùy Tiktaalik với tia vây và chi minh họa Acanthostega có 8 ngón | Đây là cặp so sánh Devon; không đặt trong SC032 hoặc gọi là sinh vật Ediacara. Không theo đúng kích thước/vị trí xương của từng mẫu |
| SC032 | 4 → 5 | Những phiến bám nền và sinh vật thấp trên trầm tích, ba mô hình đúng mã và chú thích riêng, thấy parallax khi đổi góc | Cảnh tổng hợp: không phải một di chỉ và không suy các dạng sống cùng một tầng/địa điểm, không có cá Devon |

## Nguồn bảo tàng và nghiên cứu

- [Flinders University VAMP – Dickinsonia costata](https://sites.flinders.edu.au/vamp/fossils/early-life/ediacaran-fauna/dickinsonia-costata/) và [South Australian Museum, bộ mẫu trưng bày mượn](https://www.governor.sa.gov.au/government-house/exhibits-at-government-house/prehistoric-wonders-a-deep-dive-into-fossils-from-south-australias-past): hình oval dẹt với gờ lặp; không dùng số đoạn để định danh.
- [Natural History Museum, London – Origin of Life](https://www.nhm.ac.uk/discover/origin-of-life-on-earth.html) và [Dunn và cộng sự, Science Advances – Phân nhánh Charnia](https://pmc.ncbi.nlm.nih.gov/articles/PMC8302126/): rangeomorph có cấp nhánh tự lặp, cấu tạo phiến khác cuống kết nối với phần bám đáy; không gọi là thực vật.
- [Fedonkin & Waggoner, Nature – Kimberella dạng bilaterian giống thân mềm](https://www.nature.com/articles/42242): tham chiếu hình dáng tổng quan của hóa thạch; khả năng giống thân mềm không được biến thành phân loại khẳng định.
- [University of Cambridge – Transitional Fossils](https://darwin200.christs.cam.ac.uk/transitional-fossils) và [Cambridge Museum of Zoology – giới thiệu hóa thạch](https://www.museum.zoo.cam.ac.uk/system/files/highlights_trail_of_the_museum_of_zoology_0.pdf#page=2): Tiktaalik có bộ phận dạng cổ tay sơ khai trong vây thùy; Acanthostega có tám ngón ở chi trước. Cả hai dùng để so sánh dạng hình học ở Devon, ngoài bối cảnh Ediacara.

## Kiểm thử

- `python -m unittest discover -s tests -p 'test_vt23_ediacara_qa.py' -v`: 3/3. Kiểm primitive hữu hạn, năm route thực + cache + ảnh HD khớp montage, nhãn phân biệt Devon và parallax cảnh.
- Thời gian CPU cho một khung HD, chưa tính ghi JPEG: BIO010 0,094 s; BIO011 0,102 s; BIO012 0,075 s; GEO012 0,041 s; SC032 0,588 s.
- Không sản xuất phim, không đăng hay lên lịch, không phát sinh chi phí.
