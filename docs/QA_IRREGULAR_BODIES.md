# QA-T18 · Hyperion, Iapetus, Ceres, Vesta và Ryugu

Năm chân dung thủ tục dành cho minh họa góc máy tĩnh 16:9: hướng sáng nhất quán, nền không có chi tiết lấn chủ thể, lề chữ và phần đĩa tách nhau. Chấm **5/10 bản thử** sau khi xem từng ảnh 1280×720 và chỉnh vân định hướng quá rõ ở lần đầu. Không chấm chuyển động, 9:16, tỷ lệ giữa các vật thể hoặc độ chính xác địa hình. Không dùng ảnh của nguồn làm texture.

| Mã | Dấu hiệu nhận diện và giới hạn |
|---|---|
| [PL034](../qa/irregular-bodies/PL034.jpg) | Hyperion: đường viền bất quy tắc, hố sâu tối, [NASA](https://science.nasa.gov/saturn/moons/hyperion/). Hố tạo thủ tục. |
| [PL035](../qa/irregular-bodies/PL035.jpg) | Iapetus: hai vùng sáng tối, gờ xích đạo [NASA](https://science.nasa.gov/saturn/moons/iapetus/). Không tái dựng ranh giới quan sát. |
| [PL036](../qa/irregular-bodies/PL036.jpg) | Ceres: đĩa gần tròn và điểm sáng minh họa hố Occator [NASA](https://science.nasa.gov/dwarf-planets/ceres/). Không mô phỏng độ phản xạ hay vị trí thật. |
| [PL037](../qa/irregular-bodies/PL037.jpg) | Vesta: thân hơi dẹt, chậu va chạm nam và rãnh [NASA](https://science.nasa.gov/solar-system/asteroids/4-vesta/); chỉnh lớp sáng tối để phân biệt chậu khỏi rãnh. Không phải địa hình Dawn. |
| [PL038](../qa/irregular-bodies/PL038.jpg) | Ryugu: dáng con quay, gờ và đá tảng [JAXA](https://www.hayabusa2.jaxa.jp/topics/20180710je/index_e.html). Đá không theo mật độ hoặc tọa độ đo. |

Lệnh render: `OPENBLAS_NUM_THREADS=1 python -c 'from engine.studio import render; render("PL034",(1280,720)).save("qa/irregular-bodies/PL034.jpg",quality=87,optimize=True)'` (đổi mã cho từng ảnh). Kiểm thử tập trung xác minh đường render, lề, tính ổn định, sự khác nhau giữa hình và tách sáng ở Iapetus/Occator.
