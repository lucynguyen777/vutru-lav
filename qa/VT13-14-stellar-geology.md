# QA: ảnh sao và thang địa chất

- AST001, AST004, AST005: phân biệt vết đen trên quang cầu, bề mặt màu mô phỏng sao khổng lồ đỏ và lõi sao lùn trắng. Không diễn giải màu thành phép đo nhiệt độ, cấu trúc theo ngày hoặc độ phân giải quan sát.
- SC011: ba trạng thái chọn trước, dãy chính, phồng lên và lõi còn lại giữa khí vỏ tản ra. GFX012 là sơ đồ đọc theo thứ tự của một sao như Mặt Trời, không dùng cho mọi sao và không theo kích cỡ thật. Trạng thái dùng trong cảnh không phải mô phỏng thời gian tiến hóa.
- SC014: tám quỹ đạo sơ đồ, dải tiểu hành tinh ở giữa Sao Hỏa và Sao Mộc. Kích cỡ, vị trí và khoảng cách hiển thị không theo tỉ lệ.
- GFX014: hai trục tuyến tính, toàn bộ và phần Hiển Sinh mở rộng. Tuổi Trái Đất từ USGS, các biên từ bảng ICS bản 12/2024, số trên khung được làm tròn; màu không sao chép chuẩn ICS.
- Kết xuất CPU 1280×720, mở xem bảng ghép và kiểm tương phản vùng vết đen, hình ảnh khác nhau, ba trạng thái SC011. Điểm nguyên mẫu 5/10 cho mỗi mã; không sử dụng ảnh nguồn.

Nguồn: [NASA: Mặt Trời](https://science.nasa.gov/sun/facts/), [NASA: các loại sao](https://science.nasa.gov/universe/stars/types/), [NASA: Hệ Mặt Trời](https://science.nasa.gov/solar-system/solar-system-facts/), [USGS: tuổi Trái Đất](https://pubs.usgs.gov/gip/geotime/age.html), [International Commission on Stratigraphy: bảng địa tầng, 12/2024](https://stratigraphy.org/ICSchart/ChronostratChart2024-12SpanishAmer.pdf).

CAM017: cùng một Mặt Trời ở tọa độ cảnh trong suốt cú tiến. Khóa FOV 39°, theo dõi kích cỡ phóng lên thay vì thay tiêu cự; đường quỹ đạo chỉ dẫn chiều sâu cảnh, không theo tỉ lệ. Mở ba khung 720p sau khi chỉnh hướng ngắm để đáy Mặt Trời không lấn dải chữ ở khung cuối. Bằng chứng `VT14-solar-dolly.jpg`, 120 khung QA được kiểm giải mã bằng FFmpeg; điểm thử 5/10.
