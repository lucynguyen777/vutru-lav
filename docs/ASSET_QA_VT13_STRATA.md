# VT13 · QA đá phân lớp và bối cảnh oxy hóa sớm

Bốn tài sản thủ tục CPU mức nguyên mẫu. Không nhập texture, ảnh mẫu vật hoặc dữ liệu địa tầng bên ngoài. Không dựng tập, không xuất bản hoặc đặt lịch. Ảnh ghép `qa/VT13-strata-workflow.jpg` gồm bốn khung dựng HD 1280×720 thu nhỏ và ba khung giải mã trực tiếp từ clip camera thử.

| Mã | Điểm nền → QA | Hình đã kiểm | Giới hạn |
|---|---|---|---|
| GEO009 | 3 → 5 | Các vòm nhiều lớp chồng lên nhau trong mặt cắt stromatolite; nhóm lớp uốn nhẹ, không cắt lẫn nhau | Không phải hiện vật, không khẳng định kích thước hay nhận diện nhóm vi sinh cụ thể |
| SC030 | 3 → 5 | Nước nông và khối đá sắt phân dải đỏ/xám; mốc khoảng 2,4 tỷ năm trước và nhãn không suy trực tiếp nồng độ oxy | Cảnh giả lập, không nói mọi đá phân dải đều cùng thời sự kiện hoặc đều do một cơ chế |
| SC038 | 3 → 5 | Bàn quan sát có đèn, khay và hai mẫu khác biệt; mặt cắt stromatolite và đá sắt phân dải được phân biệt | Không dựng lại phòng nghiên cứu nào, không mô tả quy trình xét nghiệm |
| CAM020 | 4 → 5 | Camera tịnh tiến ngang qua bề mặt lớp gợn, không đổi tiêu cự; cả đầu, giữa, cuối giữ lớp chính trong khung | Góc thử không phải mặt cắt thực địa; không suy tuổi từ phối cảnh hay màu |

## Nguồn chính thức

- [Smithsonian National Museum of Natural History – Early Life on Earth](https://naturalhistory.si.edu/education/teaching-resources/life-science/early-life-earth-animal-origins): màng vi sinh giữ và kết dính trầm tích qua thời gian, tạo lớp. Vòm và màu cụ thể là quy ước của mô hình.
- [NASA Astrobiology – The Biology Behind Banded Iron Formations](https://astrobiology.nasa.gov/news/the-biology-behind-banded-iron-formations/): tầng đá phân dải là chỉ dấu để nghiên cứu quá trình oxy hóa sắt; các tầng Isua lâu đời hơn sự kiện oxy hóa khí quyển khoảng 2,4 tỷ năm trước. Ảnh không dùng màu hoặc số lớp để suy ra thành phần chính xác hoặc nồng độ oxy.
- [USGS – Geologic Age: Activity](https://www.usgs.gov/educational-resources/geologic-age-activity): mối quan hệ chồng lớp và tuổi tương đối chỉ áp dụng với địa tầng chưa bị xáo trộn; nhãn camera không gán tuổi tuyệt đối.

## Kiểm thử thật

- Camera: `python -m pipeline.media CAM --id 20` render CPU 15,5535 s; 96 khung H.264, 400×224, 8 s ở 12 fps. `ffmpeg -v error -xerror -i build/foundation/review/CAM020.mp4 -f null -` giải mã đầy đủ, exit 0. Mở đúng các khung 0/48/95 từ MP4 (hàng cuối ảnh ghép). MP4 QA không commit.
- `python -m unittest discover -s tests -v`: test mới kiểm thứ tự các lớp, vòm dày theo chiều cao, bốn render HD khớp ảnh ghép và camera chạy song song mặt lớp ở tiêu cự không đổi.
