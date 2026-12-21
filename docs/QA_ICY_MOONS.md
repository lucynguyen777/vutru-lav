# QA tĩnh: Charon và bốn vệ tinh Sao Thổ

Mỗi ảnh dưới đây được dựng bằng mã trên CPU, 1280×720. Đã xem bản JPEG cuối; chấm 5/10 mức bản thử cho bố cục, hướng sáng, phân tách đường viền và khả năng nhận ra đặc điểm chính. Không chấm chuyển động, tỉ lệ, địa hình thực hoặc 9:16. Màu, vị trí các hố nhỏ, kích thước và đường đứt gãy là minh họa, không dùng để đo.

| Mã | Đặc điểm đối chiếu và phần minh họa | Render + ghi JPG |
|---|---|---:|
| [PL029](../qa/icy-moons-backlog/PL029.jpg) | Charon: vùng cực đỏ và hẻm vực theo [flyover NASA](https://science.nasa.gov/resource/flyover-pluto-moon-charon/) và [tổng quan NASA](https://science.nasa.gov/dwarf-planets/pluto/moons/charon/). Màu cường điệu nhẹ để dễ đọc, đường hẻm không theo bản đồ. | 0,947 s |
| [PL030](../qa/icy-moons-backlog/PL030.jpg) | Mimas: hố Herschel và đỉnh giữa theo [NASA](https://science.nasa.gov/saturn/moons/mimas/). Tăng đỉnh sau lượt xem đầu cho rõ, không theo cao độ thật. | 1,235 s |
| [PL031](../qa/icy-moons-backlog/PL031.jpg) | Tethys: hố Odysseus và rãnh Ithaca theo [NASA](https://science.nasa.gov/saturn/moons/tethys/) và [ảnh Cassini](https://science.nasa.gov/resource/dark-chasm/). Sắp xếp trong cùng khung để dễ nhận biết, không định vị. | 0,783 s |
| [PL032](../qa/icy-moons-backlog/PL032.jpg) | Dione: dải vách băng sáng theo [NASA](https://science.nasa.gov/saturn/moons/dione/) và [ảnh vách băng](https://science.nasa.gov/resource/chasms-on-dione/). Hình đường gãy tạo thủ tục, không phải bản đồ. | 1,442 s |
| [PL033](../qa/icy-moons-backlog/PL033.jpg) | Rhea: vùng mật độ hố khác nhau theo [NASA](https://science.nasa.gov/saturn/moons/rhea/); khác biệt thể hiện bằng phân bổ hố minh họa, không ánh xạ tọa độ nguồn. | 1,864 s |

Hai kiểm thử tập trung xác minh đường gọi renderer, vùng có chủ thể, và đỉnh cục bộ Herschel. Bộ đầy đủ: 144 kiểm thử, 120,384 giây.
