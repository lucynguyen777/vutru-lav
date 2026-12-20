# QA: PL001–PL004 và SC020 (bản thử riêng trước tích hợp)

Ảnh kiểm: `qa/VT15-inner-planet-qa.jpg`. Đã mở kiểm 5 ảnh cuối (ảnh đơn 1280×720 RGB, bảng bằng chứng 1280×1080), đề xuất 5/10 prototype cho từng mã, không chấm mức tư liệu định lượng.

| Mã | Chi tiết nhìn thấy | Giới hạn |
|---|---|---|
| PL001 | Bề mặt xám nâu đá va chạm, đáy và vành hố, tia vật liệu | Vị trí và độ sâu hố thủ tục; không phải bản đồ MESSENGER |
| PL002 | Lớp mây phủ liên tục, dải mây uốn và viền khí quyển | Màu mây minh họa, không phải ảnh phổ; không biểu diễn bề mặt |
| PL003 | Đại dương, châu lục cách điệu, mây, vùng băng và viền khí quyển | Đường bờ vẽ tay giản lược; không dùng để dạy địa lý chính xác |
| PL004 | Bụi đỏ nâu tương phản vùng sẫm, chỏm cực | Không dùng đo cao độ/địa mạo và không tái dựng thời tiết thật |
| SC020 | Đá trầm tích phân tầng, mặt bằng khô trước vách delta cổ, mô hình rover và góc máy thay đổi được | Không phải ảnh/DEM Jezero; rover mô hình sân khấu, không theo tỷ lệ địa hình |

Nguồn NASA Science (chỉ đọc, không nhập ảnh): [Mercury](https://science.nasa.gov/mercury/facts/), [Venus](https://science.nasa.gov/venus/venus-facts/), [Earth](https://science.nasa.gov/earth/facts/), [Mars](https://science.nasa.gov/mars/facts/), [Jezero delta](https://science.nasa.gov/resource/perseverance-view-of-the-delta-in-jezero-crater/), [Perseverance mission](https://science.nasa.gov/mission/mars-2020-perseverance/).

QA kỹ thuật CPU: `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -v`: 7/7 đạt. `git diff --check`: sạch. Kiểm thử riêng gọi `engine.studio.render(key,(1280,720),.4)` hai lần và so byte ảnh; render đầu/cuối ở 448×252, 4 hành tinh có chuyển động, Jezero tĩnh; đổi camera 448×252 bằng `scenes.sets.stage_for()` cho ảnh khác. Kết quả lần cuối dưới đây (giây chỉ để tham khảo, phụ thuộc tải máy).

```text
PL001 (1280, 720) RGB 2.568s std=34.78 animated=True 619e3bf2b58774de33712056c78dde651c7c3ea7d0e616229249205b760eec17
PL002 (1280, 720) RGB 0.417s std=51.35 animated=True 9d6c9be307a25e9c4eedb5b4a26de1e0c46ad0ec8797049a957413a34293c253
PL003 (1280, 720) RGB 0.491s std=41.39 animated=True 5e61374749f37ef7dab4cff2ce442261cd73aa59670e31884f21e6615addb9f3
PL004 (1280, 720) RGB 1.291s std=40.84 animated=True b8276104e632815dc15d988fd31d95030cc9b62fee5fb650c0b9f562fe6a4485
SC020 (1280, 720) RGB 0.684s std=46.29 animated=False f14a09312c389b6c076e3ecfaf650f18bf4d87776020b7cbc052c9ac669d5b1a
Deterministic static terrain, alternate camera valid; 5/5 render and deterministic tests passed.
```

Khi tích hợp, ảnh cuối SC020 trong montage được thay bằng render với EQ005 đã nâng và bóng tiếp xúc mặt đất. Chuỗi hash trên giữ cho bản thử riêng, không dùng để kiểm ảnh SC020 tích hợp.
