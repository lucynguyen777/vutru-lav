# VT29 · QA hình thể vây thùy và chi sớm

Ảnh `qa/VT29-devonian-forms.jpg` ghép từ bốn render CPU 1280×720; đã mở kiểm từng ô. Mô hình thủ tục nguyên gốc, không nhập dữ liệu hoặc lưới quét từ mẫu vật. Điểm chấm mức nguyên mẫu. Không gán cách bơi/đi, màu và mô mềm phục dựng thành dữ kiện quan sát. GEO012 đã qua QA trong VT23; không sửa hoặc đếm lại.

| Mã | Nền → QA | Thấy trong ảnh | Giới hạn |
|---|---|---|---|
| BIO014 | 3 → 5 | Tiktaalik đầu dẹt và rộng, thân vảy và vây ngực có cuống với tia, không có bàn tay | Không đo hình thể hoặc lực chống đáy thật; kiểu động tác chỉ minh họa |
| BIO015 | 3 → 5 | Cá vây tay giản lược, vây đôi có phần cuống thịt, đuôi ba thùy với phần giữa kéo dài | Chỉ là ví dụ cá vây tay mang đặc điểm cá vây thùy, không khái quát hình đuôi cho cả nhóm |
| BIO016 | 3 → 5 | Acanthostega minh họa chi trước tám ngón và đuôi có vây, tư thế ở dưới nước | Không cho rằng chi đã đi trên đất theo dáng thú hiện đại; đường cong đuôi là giả lập |
| SC033 | 3 → 5 | Hai dáng cá và động vật bốn chi trong bố cục nước nông, có lớp đáy và chú thích từng dạng | Cảnh ghép giáo dục, không nói hai loài đồng cư hoặc có quan hệ tổ tiên trực tiếp |

## Nguồn chính thức

- [University of Chicago – New Tiktaalik fossils](https://news.uchicago.edu/story/discovery-new-fossils-reveals-key-link-evolution-hind-limbs): nhóm nghiên cứu mô tả đầu rộng dẹt, cổ cử động, mình có vảy, vây ngực có khớp và môi trường nước nông. Phân biệt tia vây với các ngón độc lập.
- [University of Cambridge – Transitional Fossils](https://darwin200.christs.cam.ac.uk/transitional-fossils): tham chiếu vây của Tiktaalik, Acanthostega và ngữ cảnh thích nghi nước nông; không dùng để gán tư thế phục dựng chính xác.
- [Cambridge Museum of Zoology – Highlights Trail](https://www.museum.zoo.cam.ac.uk/system/files/highlights_trail_of_the_museum_of_zoology_0.pdf#page=2): mẫu hóa thạch minh họa nghiên cứu chi trước tám ngón của Acanthostega; không nhầm với bảy ngón chi sau của Ichthyostega.
- [Smithsonian Ocean – Coelacanth](https://ocean.si.edu/ocean-life/fish/coelacanth): vây đôi cuống thịt có phần xương đỡ và phần thùy giữa đuôi nhô ra. Nhãn mô hình không gán cho phả hệ riêng hoặc tất cả cá vây thùy.

## Kiểm thử thực tế

- `python -m unittest discover -s tests -p 'test_vt29_devonian_qa.py' -v`: 3/3 trong 4,068 s. Test hình học hữu hạn, đặc trưng vây/chi và nhãn phân biệt, đối chiếu bốn render HD với montage, cache và đổi khung theo thời gian.
- Đo một lượt khung 1280×720 trước khi ghi JPG: BIO014 0,093 s; BIO015 0,078 s; BIO016 0,099 s; SC033 0,134 s. Đây không phải thông số dựng phim.
- Không sản xuất phim, lên lịch hoặc phát sinh chi phí.
