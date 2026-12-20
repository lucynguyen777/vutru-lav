# VT17 · QA phòng điều khiển và phổ truyền qua

Bốn tài sản thủ tục phục vụ minh họa khoa học: mô hình 3D CPU và biểu đồ tổng hợp. Không sao chép hình ảnh, đồ thị đo lường, giao diện và dữ liệu từ NASA/ESO. Mở từng ô ảnh `qa/VT17-spectrum-workflow.jpg`: ghép từ bốn khung render gốc 1280×720, không upscale.

| Mã | Điểm nền → nguyên mẫu | Đã thấy trong ảnh | Giới hạn |
|---|---|---|---|
| GFX008 | 3 → 5 | Bảy nhóm/dải truyền thống xếp bước sóng dài → ngắn; thang logarit có mốc; ô phóng đại khoảng 380–700 nm; vi ba là nhóm con của vô tuyến | Ranh giới có quy ước và không tuyệt đối; màu ngoài vùng khả kiến chỉ mã hóa đồ họa |
| GFX010 | 4 → 5 | Trục µm và phần trăm ánh sáng bị che; đỉnh mô phỏng của hơi nước và CO₂; ghi chú đỉnh cao hơn nghĩa là ánh sáng sao bị chắn nhiều hơn tại dải đó | Không phải dữ liệu Webb; vạch/biên độ dạng Gaussian để dạy khái niệm, không dùng chẩn đoán khí quyển hay suy nồng độ |
| SC042 | 3 → 5 | Phòng kính thiên văn dân sự có tường màn hình, bàn điều khiển, ghế và biểu đồ kiểm soát; góc đổi có parallax 3D | Không tái dựng phòng, thiết bị, bố trí hay giao diện thật của ESO |
| SC045 | 4 → 5 | Hai đường độ sáng theo thời gian ở 1,0 và 4,3 µm bên trái; phổ độ sâu quá cảnh theo bước sóng bên phải. Dải che nhiều hơn ở phổ có đồ thị độ sáng lõm sâu hơn | Giữ các trục khác biệt; số là minh họa, không phải một phép đo thiên văn |

## Nguồn chính thức

- [NASA – Introduction to the Electromagnetic Spectrum](https://science.nasa.gov/ems/01_intro/) và [NASA – Visible Light](https://science.nasa.gov/ems/09_visiblelight/): bước sóng vô tuyến dài hơn gamma; khoảng khả kiến tím–đỏ ~380–700 nm. Mô hình thang logarit, `f = c / λ` trong chân không.
- [NASA – WASP-96 b, phổ NIRISS](https://science.nasa.gov/asset/webb/exoplanet-wasp-96-b-niriss-transmission-spectrum/) và [NASA – WASP-39 b, phổ NIRSpec](https://science.nasa.gov/asset/webb/exoplanet-wasp-39-b-nirspec-transmission-spectrum/): tham chiếu cách đọc độ sâu và vùng dấu hiệu hơi nước (~1,4 và ~1,9 µm) và CO₂ (~4,3 µm). Không nhập số đo Webb, và hai tài liệu là hai ngoại hành tinh khác nhau.
- [NASA – Mô phỏng phổ truyền qua khí quyển Trái Đất](https://science.nasa.gov/mission/webb/science-overview/science-explainers/what-would-earths-atmosphere-look-like-from-the-james-webb-space-telescope/): đường truyền qua khí quyển chặn ánh sáng tùy bước sóng.
- [ESO – VLT control building](https://www.eso.org/public/images/uhd_beletsky_0906c-cc/): tham chiếu nhiệm vụ của phòng điều khiển quan sát và điều phối thiết bị dân sự. Hình 3D không tái tạo căn phòng này.

## Kiểm thử thật

- Bốn khung CPU 1280×720 đã mở trong ảnh ghép; thời gian đơn khung 0,062 s (GFX008), 0,062 s (GFX010), 0,078 s (SC042), 0,054 s (SC045), chưa tính JPEG.
- `python -m unittest discover -s tests -p 'test_vt17_spectra_qa.py' -v`: 4/4; kiểm thứ tự bước sóng và tần số, quan hệ độ sâu phổ với đường cong theo thời gian, render/cache HD & bằng chứng, parallax của phòng và tính đứng yên của bảng phổ.
- Không render phim, không đặt lịch, không chi phí.
