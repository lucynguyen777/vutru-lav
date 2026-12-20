# QA VT18 – TRAPPIST-1 d–h

Mốc gốc `cb7abe9daa8a8700fc895fd56b72bdd7fc5d2402`, nhánh `asset-qa-410`. Ghi hình cầu bằng CPU với chiếu sáng và đặc trưng bề mặt tạo thủ tục, không chép ảnh/mô hình ngoài repo. Cả năm đĩa cầu 720p dùng cùng thang bán kính theo Trái Đất. Góc quay là chuyển động trình bày, không hàm ý chu kỳ tự quay thật. Từng ảnh ghi rõ không suy ra khí quyển, nước hay sự sống. Hố, vệt, màu và các chi tiết dưới đây là cách minh họa tạo sự phân biệt, không phải dự đoán về địa chất.

| Mã | Quỹ đạo (ngày Trái Đất) | Bán kính (lần Trái Đất) | Đặc trưng giả lập đã kiểm | QA |
|---|---:|---:|---|---:|
| PL018 · d | 4 | 0,788 | Nâu ấm, vành hố tương phản, tia ngắn | 5/10 |
| PL019 · e | 6,1 | 0,92 | Xám trầm, rãnh rộng và hố nhỏ thưa | 5/10 |
| PL020 · f | 9,2 | 1,045 | Đá gồ ghề mô phỏng, tông tím nhạt | 5/10 |
| PL021 · g | 12,4 | 1,129 | Các mảng diện rộng sáng/tối và hố lớn, là đĩa lớn nhất trong nhóm | 5/10 |
| PL022 · h | 18,8 | 0,755 | Xám nâu nhạt, hình thái mấp mô và nhiều hố nhỏ, là đĩa nhỏ nhất trong nhóm | 5/10 |

Nguồn sơ cấp NASA Science Exoplanet Catalog: [d](https://science.nasa.gov/exoplanet-catalog/trappist-1-d/), [e](https://science.nasa.gov/exoplanet-catalog/trappist-1-e/), [f](https://science.nasa.gov/exoplanet-catalog/trappist-1-f/), [g](https://science.nasa.gov/exoplanet-catalog/trappist-1-g/), [h](https://science.nasa.gov/exoplanet-catalog/trappist-1-h/). Tham khảo [NASA/Webb tóm tắt kết quả hệ TRAPPIST-1](https://science.nasa.gov/mission/webb/science-overview/science-explainers/what-is-webb-revealing-about-the-trappist-1-system/) để tránh suy diễn điều kiện bề mặt từ thông số quỹ đạo.

Đã mở kiểm từng ảnh RGB 1280×720 và bảng ghép `qa/VT18-TRAPPIST-d-h-review.jpg`. `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -p test_trappist_outer_qa.py -v`: 3/3 đạt, gồm ảnh lặp lại khớp byte, đo số pixel bán kính theo cùng thang, route mô hình world, chuyển thời gian tạo ra chuyển động, và dữ liệu nguồn. CPU 720p: d 0,275 s; e 0,190 s; f 0,409 s; g 0,355 s; h 0,278 s. Không render phim, không đặt lịch, không chi phí bên ngoài.
