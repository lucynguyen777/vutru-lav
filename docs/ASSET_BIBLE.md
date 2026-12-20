# Thư viện tài sản

`assets/manifest.csv` mô tả 250 ID hình/hiệu ứng và 40 SFX. Mỗi ID hình gọi đúng hàm dựng hoặc công thức của nhóm từ `engine/studio.py`. Mỗi SFX có công thức tổng hợp và WAV riêng. Điểm, lỗi, hướng cải tiến và bằng chứng của từng ID nằm ở `MASTER_ASSET_QA.csv`.

| Nhóm | Hình học, vật liệu và chuyển động |
|---|---|
| PL · 40 | Cầu kết cấu theo vĩ tuyến, rãnh, vùng va chạm, băng, dải mây, vành và mesh đá. Bề mặt exoplanet là cách điệu, các giá trị sân khấu theo đơn vị quy ước. |
| AST · 35 | Đĩa, sao phát sáng, vệt, quầng, nhánh xoắn, tia, trường hạt và sơ đồ quỹ đạo. Các cấu hình có biến đổi theo thời gian khi mô tả hiện tượng động. |
| EQ · 25 | Thân hộp, ống quang, đĩa thu, pin Mặt Trời, gương lục giác, rover, dụng cụ khoa học. Vật liệu phẳng tách theo chức năng. |
| BIO · 60 | Bộ phận ghép và hình thái tham số hóa. Mô hình giải phẫu, tế bào và sinh vật cổ là minh họa cấp nền móng, không phải dữ liệu hóa thạch quét. |
| GEO · 35 | Mesh tảng, tinh thể khối, lát địa tầng, vệt hóa thạch, cắt lớp và thiết bị phòng lab. |
| GFX · 35 | Bảng 2D tiếng Việt, đồ thị mẫu, sơ đồ so sánh, chú giải và hình học minh họa. |
| FX · 20 | Hạt, đường, dải, vân, mặt sóng và các lớp có tham số thời gian. Cùng một FX có thể gắn nhiều vị trí và kích thước. |
| SFX · 40 | Dao động, nhiễu lọc phổ, va đập tổng hợp và bao âm hai kênh. Seed theo ID, WAV 48 kHz, true peak đo và lưu trong manifest. |

Chất lượng hình là hoạt hình khoa học mức nền móng. Có thể đổi độ phân giải render mà không đổi kích thước sân khấu. Chưa có LOD tự động, bản PBR, Blender export hoặc solver vật lý định lượng.
