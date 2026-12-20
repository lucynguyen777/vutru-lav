# QA VT15: Sao Kim, Sao Thủy và hiệu ứng nhà kính

Mốc gốc `ef196346`. Dựng bằng mã CPU trong repo, đọc tài liệu NASA nhưng không chép ảnh hoặc bản đồ. Đã mở 4 ảnh gốc RGB 1280×720; ảnh ghép duy nhất `qa/VT15-Venus-Mercury-climate.jpg`.

| Mã | Bằng chứng nhìn thấy | Giới hạn | Điểm đề xuất |
|---|---|---|---:|
| SC022 | Viền cong khí quyển, các dải đỉnh mây và khác biệt sáng tối; đổi góc máy qua Stage hoặc đổi thời gian làm đỉnh mây thay đổi | Màu sắc minh họa, không phải ảnh quỹ đạo, không hiển thị bề mặt | 5/10 |
| SC066 | Nhiều cỡ hố, vành hố, nền đá xám và bóng đổ từ chính lưới độ cao; không tô sương kiểu môi trường có khí quyển dày | Địa hình và vùng tia vật liệu đều thủ tục, không phải bản đồ MESSENGER | 5/10 |
| SC084 | Dải cực trị ban đêm/ban ngày Sao Thủy −180/+430°C; một mốc nhiệt độ khoảng 467°C của Sao Kim nằm trên cùng trục nhưng là loại số khác | Không đặt hai giá trị thành hai trung bình toàn cầu hay bảng nhiệt theo vĩ độ | 5/10 |
| GFX025 | Mũi tên phân biệt ánh sáng tới và hồng ngoại từ bề mặt; cho thấy khí nhà kính hấp thụ/phát hồng ngoại lên và xuống; tái dùng qua Board | Độ dài/cỡ mũi tên không đại diện thông lượng; bỏ bớt các nhánh phụ để dễ đọc | 5/10 |

Nguồn chính thức: [Venus Facts](https://science.nasa.gov/venus/venus-facts/) (lớp mây/khí quyển giàu CO₂ và nhiệt độ bề mặt); [Mercury Facts](https://science.nasa.gov/mercury/facts/) (dải nhiệt độ, hố va chạm, đá xám nâu và tia vật liệu); [Greenhouse Effect](https://science.nasa.gov/climate-change/faq/what-is-the-greenhouse-effect/) và [Climate and Earth’s Energy Budget](https://science.nasa.gov/earth/earth-observatory/climate-and-earths-energy-budget/) (tách bức xạ sóng ngắn, hấp thụ và phát hồng ngoại mọi hướng).

QA: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -p test_venus_mercury_qa.py -v`: 4/4 đạt. Lần render ảnh 720p trên CPU: SC022 0,608 s; SC066 1,443 s; SC084 0,031 s; GFX025 0,031 s. Chỉ render ảnh QA; không làm phim, không đặt lịch, không dùng tài nguyên trả phí.
