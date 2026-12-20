# VT19 · QA hình thể cá voi và hóa thạch

Bảy tài sản thủ tục hình học động vật, điểm là mức nguyên mẫu, không phải phục dựng định lượng. Bằng chứng `qa/VT19-whale-evolution.jpg` ghép từ 7 ảnh render gốc HD 1280×720; đã mở từng ô. Không sao chép mô hình, ảnh bảo tàng hay bộ xương đo thật; không làm phim, không đăng, không lên lịch, không phát sinh chi phí.

| Mã | Nền → QA | Đã thấy trong ảnh | Giới hạn |
|---|---|---|---|
| BIO017 | 3 → 5 | Pakicetus có mõm dài, bốn chi đi trên cạn, tai/mắt trên đầu; tư thế thay đổi | Lông, màu da, tai ngoài và dáng đi cụ thể là giả lập |
| BIO018 | 3 → 5 | Ambulocetus thân thấp, mõm dài, chân to, bàn chân sau dài; có chuyển động chèo minh họa | Độ rộng màng, màu thân và kiểu bơi không phải bằng chứng trực tiếp |
| BIO019 | 3 → 5 | Basilosaurus rất dài, chi trước dạng mái chèo, chi sau tiêu giảm và đuôi uốn theo chiều lên xuống | Dáng vây đuôi, màu da và biên độ chuyển động là minh họa |
| BIO020 | 3 → 5 | Cá voi tấm sừng khái quát đặt cạnh sơ đồ đốt sống, sườn, chi trước có xương ngón, phần xương chậu tiêu giảm | Không lấy số lượng đốt, hộp sọ và tỷ lệ từ một cá thể thật |
| GEO013 | 3 → 5 | Khay xương minh họa dáng Basilosaurus, chi sau nhỏ và thước tương đối không có đơn vị đo | Không phải một mẫu triển lãm và không dùng để suy kích thước |
| GFX016 | 4 → 5 | Hai sơ đồ chi trước có mã màu tách xương cánh tay, hai xương cẳng tay và đốt ngón | Không theo cùng tỷ lệ; số đoạn/đốt và tọa độ trên sơ đồ không phải dữ liệu xương đo |
| SC034 | 3 → 5 | Bốn khung đối chiếu theo hình thể và vận động, nhãn riêng và cảnh cạn/dưới nước | Không khẳng định các dạng là tổ tiên trực tiếp của nhau; không so kích cỡ qua các ô |

## Nguồn bảo tàng

- [Smithsonian Ocean – Whales and Dolphins](https://ocean.si.edu/ocean-life/marine-mammals/whales): Pakicetus đi bốn chân; Basilosaurus có chi sau nhỏ; cá voi hiện đại còn cấu trúc tiêu giảm ở vùng chậu.
- [Smithsonian NMNH – Evolution of Whales Animation](https://naturalhistory.si.edu/education/teaching-resources/life-science/evolution-whales-animation): tham chiếu cách phân biệt chi, thân và mốc so sánh hình thái của Pakicetus và Ambulocetus; không dùng chuỗi minh họa này như một cây phả hệ trực tiếp.
- [Smithsonian NMNH – Sant Ocean Hall Visual Description](https://naturalhistory.si.edu/visit/accessibility/audio-and-visual-description/sant-ocean-hall-visual-description-highlights-tour): dáng Basilosaurus rất dài, chi trước như mái chèo, đuôi với vây nhỏ suy ra và chi sau tiêu giảm.
- [Natural History Museum, London – When whales walked on four legs](https://www.nhm.ac.uk/discover/when-whales-walked-on-four-legs.html): đối chiếu họ hàng cổ của cá voi từ hóa thạch; mẫu mô hình không suy được màu hoặc cấu trúc mô mềm chính xác.

## Kiểm thử

- `python -m unittest discover -s tests -p 'test_vt19_whale_qa.py' -v`: ba test kiểm hình học hữu hạn và phân biệt tỷ lệ, bảy route HD khớp ảnh ghép và cache, chuyển động các mô hình và tính cố định của infographic GFX016.
- Đo một lượt CPU khung 1280×720, chưa gồm ghi JPEG: BIO017 khoảng 0,063 s; BIO018 0,057 s; BIO019 0,037 s; BIO020 0,059 s; GEO013 0,042 s; GFX016 0,007 s; SC034 0,134 s. Không phải tốc độ dựng phim.

CAM008: góc trượt ngang trước khay Basilosaurus minh họa, giữ tiêu cự 40°, độ cao và hướng. Đã xem đầu/giữa/cuối bản 720p và giới hạn biên lái để đầu bộ xương không bị cắt ở khung cuối. FFmpeg kiểm 96 khung clip QA toàn phần; chỉ commit bảng ghép `qa/VT19-fossil-slide.jpg`. Nguyên mẫu 5/10, không phải khay hiện vật đã đo.
