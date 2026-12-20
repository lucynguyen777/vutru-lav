# VT20 · QA siêu tân tinh và minh họa cách đọc dữ liệu

Bốn ảnh gốc 1280×720 đã mở kiểm chi tiết. Bảng `qa/VT20-supernova.jpg` ghép theo thứ tự SC012, AST011, SC049, GFX033; đã mở lại ảnh ghép. Toàn bộ render thủ tục trên CPU; không dùng điểm ảnh của NASA, không trả phí và không làm phim.

| ID | Điểm | Dấu hiệu đã kiểm và giới hạn |
|---|---:|---|
| SC012 | 5 | Mặt sóng gợn nở ra theo thời gian, lõi sáng và vật chất phóng ra được phân tách bằng màu quy ước. Không suy ra tốc độ, thời gian vật lý, thành phần hay mức độ sáng thật. |
| AST011 | 5 | Vỏ bất đối xứng, nhiều dải/sợi sáng, giữa thưa sáng hơn; không phải hình thái vũ trụ mô phỏng từ khí động lực, không phải ảnh Cassiopeia A. |
| SC049 | 5 | Hai trục, đơn vị, đỉnh sáng quy ước, đường mẫu riêng, điểm giả lập và thanh sai số riêng. Lấy ý tưởng từ đường cong Ia, không fit dữ liệu, không biểu thị khoảng tin cậy hay độ chính xác thực nghiệm. |
| GFX033 | 5 | Nêu riêng các đặc điểm quan sát công bố của tàn dư Cassiopeia A; hình tổng hợp bên cạnh là ví dụ định tính, không gọi là khớp mô phỏng hay ảnh đo. |

Nguồn NASA Science:
- [Hubble: Stellar Explosions](https://science.nasa.gov/mission/hubble/science/science-behind-the-discoveries/hubble-stellar-explosions/) và [The Lives, Times, and Deaths of Stars](https://science.nasa.gov/universe/stories/quick-reads/the-lives-times-and-deaths-of-stars/): sao nặng suy sụp lõi và vật chất ngoài bị tống ra.
- [Cassiopeia A, aftermath of a stellar death](https://science.nasa.gov/missions/hubble/cassiopeia-a-the-colorful-aftermath-of-a-violent-stellar-death/) và [Webb, Chandra, Hubble and Spitzer together](https://science.nasa.gov/svs/webb-chandra-hubble-and-spitzer-together-explore-cassiopeia-a/): nút/sợi vật chất, những cấu trúc được các miền bước sóng khác nhau làm nổi bật. Chỉ diễn giải văn bản, không lấy ảnh.
- [Roman: Type Ia Supernovae](https://science.nasa.gov/mission/roman-space-telescope/type-ia-supernovae/): ý nghĩa thiên văn của phép đo sáng theo thời gian; chart trong repo chỉ dùng để dạy cách đọc thanh sai số.

`python -m unittest discover -s tests -p test_supernova_vt20_qa.py -v`: 2/2 đạt; kiểm bốn render riêng biệt 720p, độ ổn định ảnh tĩnh và bán kính pixel mặt sóng nở theo thời gian. CPU render và mã hóa bốn PNG lần lượt 0,210 / 0,173 / 0,033 / 0,105 giây; RSS đỉnh 173.872 KiB.

Kiểm thử toàn repo trên base cb7abe9: `python -m unittest discover -s tests -v`, 60/60 đạt (65,126 giây); `git diff --check` sạch.
