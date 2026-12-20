# VT16 · QA địa tầng K–Pg

**4 tài sản prototype 5/10.** Từng ảnh gốc xuất 1280×720 và được mở kiểm trực quan. Bảng `qa/VT16-kpg.jpg` ghép bốn ảnh theo thứ tự SC076, GEO008, GEO029, FX017, đã mở lại sau khi nén. Tất cả điểm ảnh sinh từ mã; không lấy ảnh nguồn, không sản xuất video, không API.

| ID | Điểm | Dấu hiệu/giới hạn |
|---|---:|---|
| SC076 | 5 | Vách đá tổng hợp hiển thị nguyên tắc xếp chồng khi tầng không đảo lộn; lớp ranh giới mảnh, gợn, tương phản. Không phải ảnh hoặc mặt cắt của một điểm lộ thật. |
| GEO008 | 5 | Phóng lớn khu vực ranh giới, ba chú thích có đích rõ. Màu và độ dày không đại diện cho mọi địa phương; không nhận diện iridi bằng màu hoặc mắt thường. |
| GEO029 | 5 | Trong sơ đồ hố đã chôn lấp, mặt cắt đối xứng cho thấy vòng đỉnh thành hai gờ, lớp vật liệu do va chạm bên trên đá nền và trầm tích phủ. Không dùng tọa độ khoan, tỷ lệ, bề dày hay độ sâu định lượng; cũng không biểu diễn mọi đơn vị địa chất. |
| FX017 | 5 | Đá góc cạnh và lớp bụi biến thiên theo thời gian, mặt đất đứng yên; chỉ minh họa đá văng từ va chạm tự nhiên, không mô phỏng năng lượng, tốc độ, kích thước hay đường bay của một sự kiện thật. |

Nguồn chuyên môn:
- [IODP/ICDP Expedition 364: Expedition summary](https://publications.iodp.org/proceedings/364/101/364_101.html): tuổi xấp xỉ 66 triệu năm, địa chất và bối cảnh vòng đỉnh Chicxulub.
- [IODP/ICDP Expedition 364: Upper Peak Ring](https://publications.iodp.org/proceedings/364/106/364_106.html) và [Post-Impact Sedimentary Rocks](https://publications.iodp.org/proceedings/364/105/364_105.html): quan hệ các nhóm vật liệu trong phần khoan qua vòng đỉnh và trầm tích hình thành sau va chạm.
- [USGS: Raton Basin boundary clay bed](https://www.usgs.gov/publications/mineralogy-and-petrology-cretaceous-tertiary-boundary-clay-bed-and-adjacent-clay-rich): tham khảo lớp sét ranh giới và tương quan trầm tích tại một lưu vực, không áp thông số sang ảnh.
- [USGS: New links between the Chicxulub impact structure and the Cretaceous/Tertiary boundary](https://pubs.usgs.gov/publication/70017259): đối chiếu nguồn gốc vật liệu va chạm và ranh giới địa chất.

Kiểm thử `python -m unittest discover -s tests -p test_kpg_geology_qa.py -v`: 2/2 đạt (ảnh độc lập, độ phân giải gốc, ba ảnh địa chất tĩnh, đá/bụi có chuyển động và nền đất đứng yên). Thời gian CPU kèm mã hóa PNG gốc: 0,217 giây SC076; 0,163 GEO008; 0,039 GEO029; 0,082 FX017. RSS đỉnh của lượt render này 112.284 KiB.

Kiểm thử toàn repo trên base ef196346: `python -m unittest discover -s tests -v`, 48/48 đạt (53,752 giây); `git diff --check` sạch.
