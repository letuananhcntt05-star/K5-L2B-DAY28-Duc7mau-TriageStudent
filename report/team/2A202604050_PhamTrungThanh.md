# Báo cáo cá nhân · Day 28

- MSSV: 2A202604050
- Họ và tên: Pham Trung Thanh
- Mã nhóm và vai trò: DUC7MAU, Trưởng phân loại (P2) kiêm Trưởng sửa nhãn (P3)

## Việc đã thực hiện

| Chặng | Phần việc | Kết quả |
| --- | --- | --- |
| T1–T2 | Cài gói `student_pack/`, kiểm môi trường bằng `check_setup.py`, đối chiếu mẫu 40 episode cố định cho mã `DUC7MAU` | [sample40.json](../../ket-qua/sample40.json) |
| T4 | Phân loại 24 episode (đuôi `1, 2, 4, 5, 7, 8`), phản biện chéo 5 episode của Đức (`#3, #6, #13, #23, #33`), hợp nhất đủ 40/40 mục (40/40 có số) của nhóm | [triage.json](../../ket-qua/triage.json) |
| T5 | Kiểm toán lỗi nhãn dựa trên điểm LiDAR và động học bù ego (không dùng dự đoán v2), lập và kiểm định bảng sửa nhãn 27/30 thao tác (0 lỗi tuần tự) | [fixes.csv](../../ket-qua/fixes.csv) |
| T6 | Viết mục căn cứ sửa nhãn trong báo cáo nhóm và chuẩn bị trình bày slide 4 | [group_report.md](group_report.md) |

Phần sàng lọc ban đầu và kiểm định định dạng có công cụ AI hỗ trợ viết script chạy cục bộ trên máy của nhóm (chỉ xuất thống kê tổng hợp, không tải dữ liệu từng hộp hay ảnh VinFast lên dịch vụ bên ngoài). Cách kiểm chứng: đối chiếu khớp 100% `sample40.json` với `python -m evalkit --sample DUC7MAU`, rà chéo 12/12 mục của Minh Đức (khớp 12/12 sau khi vá lỗi quy tắc sàng lọc) và 4/4 mục của Tuấn Anh, kiểm định tuần tự `fixes.csv` bằng đúng quy tắc của `error_triage.html` (0 lỗi, 0/30 thao tác chỉ xuất hiện ở v2).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:**
  - Mẫu 40 episode cố định cho `DUC7MAU` gồm 14 `id`, 11 `miss`, 6 `size`, 5 `fp`, 2 `cls`, 2 `yaw` (trên tổng 1009 episode của v2).
  - Phần 24 episode phụ trách: **15 MDL, 4 SNS, 3 LBL, 2 PRC** (24/24 có số). Sau khi hợp nhất với 4 episode của Tuấn Anh và 12 episode của Minh Đức, bảng 40/40 của nhóm có **25 MDL (62,5%), 7 SNS (17,5%), 5 LBL (12,5%), 3 PRC (7,5%)** — bác bỏ nhận định quy lỗi chính cho nhãn dữ liệu.
  - Bảng sửa nhãn [fixes.csv](../../ket-qua/fixes.csv) gồm **27/30 thao tác hợp lệ** (0 lỗi tuần tự, tác động trực tiếp ~89 dòng nhãn): 5 `split`, 1 `merge`, 6 `set_size` (toàn bộ class 1), 4 `set_class`, 11 `set_yaw`; cả 27/27 thao tác đều có căn cứ LiDAR/động học độc lập và khớp đúng frame bất nhất ở cả v1 lẫn v2 (0/27 sửa theo v2).
- **Điều đã học:**
  - Phản biện chéo và soát chéo trong nhóm giúp phát hiện điểm mù của quy tắc sàng lọc tự động: (1) khi so bài của Đức, phát hiện v2 co chiều dài ~0,62× trên toàn bộ 125/125 hộp xe buýt class 3 trong khi v1 khớp sát nhãn, từ đó sửa kịp 3 ca `size` từ `LBL` sang `MDL`; (2) khi kiểm tia LiDAR chắn phía trước trên các hộp 0 điểm, loại bỏ được 5 dòng `delete_label` vốn là xe bị che khuất (SNS); (3) khi Trưởng nhóm soát `fixes.csv` trước lúc gắn tag, phát hiện 3 dòng `split` trùng track và 2 dòng `split` sớm 1 frame (do cửa sổ kiểm tra ±1 frame) cùng 1 ca `cls` gần class 1 hơn class 2, giúp rút bảng sửa về 27/30 thao tác chính xác từng frame.
  - Không thể gán nguyên nhân hàng loạt theo loại episode: cùng là `miss` có thể là MDL (đủ điểm, v1 khớp còn v2 bỏ sót), SNS (mất điểm theo cung góc hoặc bị xe trước che), hay PRC (lệch 1 frame ở `sequence_03` f22–30); cùng là `id` phải phân biệt tracker đổi ID với nhãn bị tách/gộp gãy quỹ đạo.
  - Các lỗi ngoài phạm vi 6 thao tác / 30 dòng (lệch frame quy trình PRC, thiếu nhãn `fp` trên vật thật) cần tách riêng thành khuyến nghị hệ thống thay vì cố ép vào bảng sửa nhãn.
