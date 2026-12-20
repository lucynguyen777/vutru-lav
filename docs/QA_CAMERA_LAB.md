# QA camera · cảnh giả lập và máy CPU

Đã mở 5 ảnh trung điểm và so chuỗi đầu / giữa / cuối. Tàu dùng hình thủ tục sẵn có; các vật thể thiên văn, tỷ lệ, quỹ đạo, và bố trí ánh sáng đều là minh họa, không phải ảnh hoặc dữ liệu chuyến bay.

| Mã | Thay đổi và kết quả thấy được | Giới hạn | Điểm |
|---|---|---|---:|
| CAM001 | Góc cao đủ rộng để tách tàu, đá gần, thiên thể xa. Khung đứng yên đúng thiết kế. | Chưa chấm khung dọc. | 5 |
| CAM002 | Bám tia ngắm với khoảng trống phía phải, giữ trọn hai cánh; chuyển động nền vẫn thấy được. | Đường bay mẫu áp dụng cho tàu thử. | 5 |
| CAM003 | Máy tiến/chuyển nhẹ sang trái, không đổi FOV; đĩa phản xạ lớn dần và luôn trọn khung. | Biên cánh và vật thể nền được cắt có chủ ý. | 5 |
| CAM009 | Nâng máy 2,05 đơn vị với easing hai đầu; đá gần trượt nhanh hơn thiên thể xa. | Chỉ thử chiều nâng, 16:9. | 5 |
| CAM022 | Góc nhìn thấp và xiên, tách dáng tàu khỏi phông xanh. Khung đứng yên. | Lưới chỉ minh họa; tấm cánh mỏng khi nhìn ngang, đá gần chạm dải nhãn. | 5 |

Render qua engine.studio.render ở 48 mốc j/47 mỗi mã tại 1280×720. FFmpeg ghi H.264 12 fps rồi giải mã đầy đủ với -xerror; FFprobe đếm đúng 48 khung ở mỗi chuỗi. Số cặp khung RGB thay đổi: CAM001 0/47, CAM002 47/47, CAM003 47/47, CAM009 47/47, CAM022 0/47. Mức chênh trung bình tối đa theo khung trên thang 0–255 lần lượt 0; 0,61444; 1,32415; 0,88419; 0. Đã xem ảnh ba thời điểm và kiểm chuyển động bằng chuỗi thật; không suy ra chất lượng ở fps/khung khác.

Ảnh QA: [camera-lab](../qa/camera-lab/). Không đưa các video thử lên repo. Kiểm hồi quy bằng `python -m unittest discover -s tests -q`.
