# Báo cáo gửi đội mô hình — Nhóm <tên>

Một trang. Chỉ ghi số tổng hợp; không dán ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast.

## Kết luận ngắn (2 câu)

…

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = … (TP / số hộp nhãn), v2 = … (TP / số hộp nhãn). Chênh lệch = … điểm phần trăm.

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | --- | --- |
| MDL | | |
| LBL | | |
| SNS | | |
| PRC | | |

Nếu ước lượng phần chênh lệch recall theo nguyên nhân, ghi cách so cùng hộp và frame giữa hai bản, cách xử lý mẫu ưu tiên loại lỗi và giả định còn lại. Ghi “chưa đủ chứng cứ để quy phần chênh lệch” khi dữ liệu chỉ hỗ trợ mô tả mẫu v2.

## Căn cứ sửa nhãn

Nhóm nộp **27/30 thao tác** trong `ket-qua/fixes.csv` (kiểm tuần tự 0 lỗi, tác động trực tiếp ~89 dòng nhãn). Mọi thao tác dựa trên điểm LiDAR (`support.csv`, `bev_points`), quỹ đạo bù chuyển động xe thu (`ego.json`) và đối chiếu độc lập với v1, không sửa nhãn cho khớp dự đoán v2 (0/27 thao tác chỉ xảy ra ở v2):

- **Thao tác #1–#5 (5 `split`, ~16 dòng):** tách track bị gộp/hoán đổi ID đúng tại frame chuyển vật khi quỹ đạo bù ego nhảy phi vật lý và hai vật tồn tại song song trước/sau điểm tách.
- **Thao tác #6 (1 `merge`, ~2 dòng):** gộp hai track không trùng frame, cùng class/kích thước, khớp dự phóng quỹ đạo 2 chiều.
- **Thao tác #7–#12 (6 `set_size`, ~36 dòng, toàn bộ class 1):** sửa kích thước nhảy/trôi nội tại hoặc lệch chuẩn class và cụm điểm LiDAR, đặt lại theo phần ổn định của track / cụm LiDAR (không sửa nhầm lỗi v2 co chiều dài class 3).
- **Thao tác #13–#16 (4 `set_class`, ~24 dòng):** sửa sai class khi kích thước hộp và cụm điểm LiDAR mâu thuẫn rõ với class cũ.
- **Thao tác #17–#27 (11 `set_yaw`, 11 dòng):** sửa các frame lật hướng ~180° ngược hướng di chuyển bù ego và các frame liền kề.
- **Không sửa trong 30 thao tác (khuyến nghị hệ thống):** đoạn lệch 1 frame ở `sequence_03` f22–30 (PRC, cần đồng bộ lại dữ liệu thay vì sửa từng hộp); các xe bị che khuất 0 điểm (SNS, không xóa bằng `delete_label`); thiếu nhãn trên vật thật (không có thao tác `add_label`).
- **Chất lượng nhãn khôi phục:** *[cập nhật sau khi coach trả kết quả mốc phút 110]*.

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

## Recall có trọng số theo class

Ghi trọng số dương của từng class nhãn và lý do chọn. Dùng cùng bộ trọng số cho v1 và v2.

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | --- | --- | --- |
| v1 | | | |
| v2 | | | |

So với recall thường, mức chênh lệch v1 → v2 thay đổi thế nào? Báo IDSW riêng theo số lần đổi ID.

## Quyết định: Release / Hold / Rework — điều kiện: …

Chi tiết trong `ket-qua/decision.md`.
