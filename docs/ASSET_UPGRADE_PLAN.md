# Nâng dần 410 mã lên từ 5/10

## Nền và mốc chất lượng

Giữ nguyên danh mục 410 ID ở commit 6dfe545. Bảng QA cũ là đường cơ sở: 291 mục 3 điểm, 79 mục 4 điểm, 40 SFX chờ nghe. Dùng qa/ASSET_UPGRADES.csv để ghi điểm đo mới sau khi mở bằng chứng; không thay điểm hàng loạt hoặc coi 5/10 là đủ phát hành.

- Hình/hiệu ứng: giữ đúng nhận diện, không sai dữ kiện, hình sáng/tối và chi tiết đọc được ở 720p; xem ảnh thực, kiểm cắt khung và ghi hạn chế.
- Bối cảnh: có phân lớp, điểm nhìn chính, nguồn hoặc nhãn minh họa; tránh trùng bố cục, kiếm đủ bằng chứng nếu có tỷ lệ khoa học.
- Camera: mở khung đầu–giữa–cuối và xem video, kiểm độ êm, vùng an toàn, nhấp nháy và clipping. Camera/ánh sáng ưu tiên trước bóng đổ hay hiệu ứng trang trí.
- SFX: chạy kiểm số kênh, clipping, phổ và true peak rồi nghe riêng lẫn trong cảnh. Không thay duyệt nghe bằng số đo.
- Mẫu thử chưa đúng khoa học hoặc vướng quyền thì HOLD dù hình đẹp. Không gọi 5/10 là bản phát hành.

## Thứ tự triển khai

1. VT01 M87*: AST007, SC001; tiếp SC057, GFX003, EQ009 và camera phù hợp shot thực tế. 
2. VT02: SC005, SC006, AST015, GFX001 (Andromeda và khoảng cách ánh sáng).
3. VT03: SC016, SC017, PL010, GEO004 và EQ003 (Europa, mặt cắt băng và tàu).
4. VT04: SC002, SC003, AST008, GFX004 (Sagittarius A* và quỹ đạo S2).
5. VT05: SC007 và mô hình tương tác thiên hà; phân biệt mô phỏng với dự báo.
6. VT06: SC018, PL011, GEO005 (Enceladus, cột phun). Sau VT01–06, xếp tiếp theo scenes/episodes.tsv; các ID không dùng trong 50 tập theo lô từng nhóm.

Mỗi lô lưu ID, tham số, lệnh đã chạy, ảnh/đoạn clip, nhận xét và QA trước/sau. Mở từng bằng chứng rồi mới cập nhật điểm. Không cần chờ đủ 410 để sản xuất bản thử có phạm vi riêng.
