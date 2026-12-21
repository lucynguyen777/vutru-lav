# QA-T13 · Bề mặt các thiên thể

Cảnh tĩnh procedural. Nguồn dùng để đối chiếu đặc điểm; không lấy ảnh hoặc texture từ các nguồn. Không có DEM, màu quan sát, thang đo hoặc tính toán quang học.

| Mã và ảnh đã mở | Ưu tiên QA | Nguồn |
|---|---|---|
| [SC061](../qa/surface-backlog/SC061.jpg) | Màu lưu huỳnh minh họa, vùng vật liệu núi lửa lệch khỏi tâm, ánh xiên giúp đọc vành | [NASA Io](https://science.nasa.gov/jupiter/jupiter-moons/io/) |
| [SC062](../qa/surface-backlog/SC062.jpg) | Lòng chảo nhiều vòng, hố nhỏ chồng lên vùng cũ; đây không phải vị trí địa hình cụ thể | [NASA Callisto](https://science.nasa.gov/jupiter/jupiter-moons/callisto/) |
| [SC063](../qa/surface-backlog/SC063.jpg) | Nền băng sáng và vài vệt tối loe dần; không vẽ cột phun đang hoạt động | [NASA Triton](https://science.nasa.gov/neptune/neptune-moons/triton/) |
| [SC064](../qa/surface-backlog/SC064.jpg) | Hai khung nhìn tách biệt: Ceres với đốm sáng; Ryugu lởm chởm dạng con quay | [NASA Ceres](https://science.nasa.gov/dwarf-planets/ceres/) · [JAXA Ryugu](https://www.hayabusa2.jaxa.jp/en/topics/20180906e/index.html) |
| [SC065](../qa/surface-backlog/SC065.jpg) | Vùng tối tương phản với cao nguyên sáng, đổi hướng sáng xiên để đọc mép hố | [NASA Moon](https://science.nasa.gov/moon/) |

Lệnh render: gọi `engine.studio.render("SC061", (1280,720))`, tương tự SC062–SC065, lưu JPG 86%. Mở từng ảnh sau vòng sửa hạt vật liệu, kích thước vòng Callisto và khu vực chữ. 5/10 bản thử 16:9; chưa QA khung dọc, hoạt họa hay chiếu sáng vật lý. Giữ điểm nền.
