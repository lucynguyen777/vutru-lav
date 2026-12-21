# QA-T20 · Năm minh họa sao đặc và thiên hà

Mỗi ảnh là đồ họa do mã trong repo tạo (1280 × 720, CPU). Không phải ảnh quan sát, phổ, bản đồ sao thật, dự đoán hay tích phân quỹ đạo. Hình tĩnh không thay cho QA chuyển động.

| Mã | Cải tiến đã kiểm | Bằng chứng |
|---|---|---|
| AST027 | Khối tâm và hai đường quay không trùng; ô phụ giải thích giảm sáng nếu nhìn gần cạnh. Đường sáng là đồ thị minh họa, không khớp chu kỳ hay độ sâu đo được. | [Ảnh](../qa/compact-objects/AST027.jpg) |
| AST029 | Phân biệt khí bồi tụ sáng và vùng tối qua bố cục nghiêng; không suy khối lượng hay rìa chân trời từ ảnh. | [Ảnh](../qa/compact-objects/AST029.jpg) |
| AST030 | Nhân sáng nổi lên khỏi thiên hà chủ mờ, trục phát xạ chỉ là minh họa; không hàm ý mọi quasar có tia mạnh. | [Ảnh](../qa/compact-objects/AST030.jpg) |
| AST031 | Mặt cắt nghiêng cho thấy đĩa bồi tụ, vành bụi và hai hướng thoát bức xạ, không dựng thành phần vật lý 3D. | [Ảnh](../qa/compact-objects/AST031.jpg) |
| AST032 | Phân bố sao dày về tâm, giảm dần ở rìa, sao được tạo thủ tục, không dùng tọa độ, độ sáng hoặc quần thể đo được. | [Ảnh](../qa/compact-objects/AST032.jpg) |

Nguồn: [Binary sao lùn trắng che nhau · nghiên cứu Burdge và cộng sự](https://www.nature.com/articles/s41586-019-1403-0), [NASA · Hố đen khối lượng trung gian](https://science.nasa.gov/missions/hubble/hubble-finds-best-evidence-for-elusive-mid-sized-black-hole/), [NASA · Hubble Quasars](https://science.nasa.gov/mission/hubble/science/science-behind-the-discoveries/hubble-quasars/), [NASA · Anatomy of an Active Galactic Nucleus](https://science.nasa.gov/svs/anatomy-of-an-active-galactic-nucleus/), [NASA · Cụm cầu Messier 15](https://science.nasa.gov/mission/hubble/science/explore-the-night-sky/hubble-messier-catalog/messier-15/).

Lệnh tạo: `engine.studio.render(mã, (1280, 720))` rồi ghi JPEG. Chỉ duyệt bản thử 5/10 cho khung tĩnh 16:9; chưa kiểm khung dọc hoặc cảnh động.
