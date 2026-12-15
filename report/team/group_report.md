# Báo cáo gửi đội mô hình — Nhóm Duc7mau

Một trang. Chỉ ghi số tổng hợp; không dán ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast.

## Kết luận ngắn (2 câu)

Nhóm tái lập khớp số liệu công bố (recall giảm 3,59 điểm phần trăm từ 83,38% xuống 79,78%; IDSW tăng gần gấp đôi từ 49 lên 94) và bác bỏ nhận định quy phần suy giảm này cho nhãn dữ liệu: 243/245 hộp v2 mất thêm có từ 8 điểm LiDAR trở lên và đã được v1 khớp đúng trên cùng bộ nhãn, trong đó riêng class 5 tầm 10–40 m chiếm 210/245 hộp. Do lỗi nghiêm trọng ở mô hình v2 (bỏ sót class 5, co chiều dài 125/125 hộp class 3 còn ~0,62×, IDSW +45) kèm lỗi quy trình lệch 1 frame tại `sequence_03` f22–30, nhóm đề xuất **Rework** mô hình v2 và đồng bộ lại bộ nhãn `sequence_03` trước khi đánh giá lại.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = **83,38%** (`5683/6816`), v2 = **79,78%** (`5438/6816`). Chênh lệch = **−3,59 điểm phần trăm** (mất ròng `245` TP; v2 khớp `0` hộp mà v1 bỏ sót).

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | ---: | ---: |
| MDL | 25 (62,5%) | 40 |
| SNS | 7 (17,5%) | 40 |
| LBL | 5 (12,5%) | 40 |
| PRC | 3 (7,5%) | 40 |

**Quy phần chênh lệch và giới hạn:** Mẫu 40 episode chỉ mô tả phân bố lỗi của riêng **v2** theo tầng ưu tiên (`24` episode cấu trúc `id/cls/yaw/size`, sau đó `miss/fp ≥ 3` frame trên tổng `1009` episode), nên **chưa đủ chứng cứ để quy trực tiếp 3,59 điểm suy giảm theo tỉ lệ phần trăm của mẫu 40 episode**. Tuy nhiên, khi **so từng cặp hộp ở cùng frame và track giữa v1 và v2** trên toàn bộ `6816` hộp nhãn (giữ nguyên nhãn và dữ liệu LiDAR), toàn bộ `245` TP mất thêm đều đến từ phía mô hình (`243/245` hộp có `≥ 8` điểm LiDAR; `210/245` là `class 5` ở khoảng cách `10–40 m` làm recall class 5 giảm `40,2` điểm từ `84,5%` xuống `44,3%`; bỏ class 5 ra thì recall chỉ giảm `0,6` điểm từ `83,3%` xuống `82,7%`).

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
| ---: | --- | --- | --- | :---: |
| 1 | **MDL** (v2 bỏ sót class 5 & co chiều dài class 3) | Class 5 tụt từ `84,5%` (`441/522`) xuống `44,3%` (`231/522`, Δ `−40,2` điểm), toàn bộ `210` TP mất thuộc vùng `10–40 m`; `125/125` hộp `class 3` khớp của v2 bị co chiều dài còn trung vị `0,62×` (v1 là `1,00×`, `0/125` lỗi size); `MDL` chiếm `25/40` episode mẫu (`10 id`, `6 size`, `4 miss`, `3 fp`, `1 cls`, `1 yaw`). | Kiểm tra lại đầu ra/anchor/hậu xử lý của detector v2 cho `class 5` (tầm `10–40 m`) và chuẩn hóa kích thước `class 3`; sửa bộ liên kết tracker giảm `IDSW` (`49 → 94`). | **P0** |
| 2 | **PRC** (lệch 1 frame nhãn ở `sequence_03`) | Đoạn `sequence_03` f22–30 có recall chỉ `7,6%` (`9/118`) ở cả v1 và v2 khi khớp cùng frame `f`, nhưng dịch nhãn sang `f+1` tăng lên `93,2%` (`110/118`); chiếm `3/40` episode mẫu. | Đồng bộ lại timestamp/chỉ số frame giữa LiDAR và nhãn ở `sequence_03` f22–30 trước khi huấn luyện hoặc chấm lại. | **P1** |
| 3 | **SNS** (vùng 0 điểm LiDAR) & **LBL** (nhãn nhiễu cục bộ) | `702/1133` hộp v1 bỏ sót nằm ở 5 đoạn thấp chung, trong đó 4 đoạn (`sequence_01, 03, 04, 05`) có `532` hộp `0` điểm (`516/532` dồn vào cung `120°`, `SNS` `7/40` mẫu); `LBL` chiếm `5/40` mẫu (`3 id`, `1 yaw`, `1 cls`) và đã sửa 27 thao tác đại diện trong `fixes.csv`. | Kiểm tra log che khuất/góc quét LiDAR ở 4 đoạn `0` điểm (không xóa nhãn `SNS`); rà soát thêm các track `LBL` ngoài 27 thao tác (tách/nhập track, lật hướng, bổ sung nhãn thiếu). | **P2** |

## Recall có trọng số theo class

Bộ trọng số dương áp dụng chung cho v1 và v2 (cùng giao thức khớp tham lam `BEV IoU ≥ 0,3`): **trọng số `2` cho `class 4` (xe hai bánh, 1320 hộp) và `class 5` (người đi bộ, 522 hộp); trọng số `1` cho `class 1` (4597 hộp), `class 2` (222 hộp) và `class 3` (155 hộp)**. Lý do: ưu tiên an toàn cho nhóm người tham gia giao thông dễ bị tổn thương (VRU), tránh để `class 1` (chiếm `67,4%` tổng hộp) làm mờ mức suy giảm nghiêm trọng ở `class 5` (`7,7%` tổng hộp).

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | ---: | ---: | ---: |
| v1 | `7231` | `8658` | **83,52%** |
| v2 | `6762` | `8658` | **78,10%** |

So với recall thường (`83,38% → 79,78%`, giảm `3,59` điểm phần trăm), **recall có trọng số giảm mạnh hơn tới `5,42` điểm phần trăm** (nới rộng thêm `1,83` điểm) do tổn thất dồn vào `class 5`. **IDSW báo riêng theo số lần đổi ID:** `v1 = 49` (`class 1: 39, class 2: 8, class 3: 0, class 4: 2, class 5: 0`) → `v2 = 94` (`class 1: 66, class 2: 10, class 3: 0, class 4: 11, class 5: 7`), tăng **`+45` lần (`+91,8%`)** (theo `--consecutive-idsw`: `27 → 51`).

## Quyết định: Rework — điều kiện: sửa lỗi `class 5`, `class 3` và `IDSW` trên v2 đồng thời đồng bộ lại `sequence_03` f22–30

Chi tiết trong `ket-qua/decision.md`.
