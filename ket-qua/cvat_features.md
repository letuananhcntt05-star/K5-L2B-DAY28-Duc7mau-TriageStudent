# Tính năng CVAT cần có — Nhóm Duc7mau (nâng cao)

Mỗi tính năng gắn với một vấn đề nhóm đã gặp trong bài. Số liệu lấy từ `slices.md`, `triage.json`, `fixes.csv` và công cụ ở cuối tệp. Tính năng 1 đã làm trọn; tính năng 2, 3 và 6 mới có phần cảnh báo.

| # | Vấn đề (sequence / track / episode, kèm số) | Hành vi mong muốn | Ưu tiên và lý do | Đo trước / sau bằng gì |
| --- | --- | --- | --- | --- |
| 1 | **Nhãn lệch frame.** `sequence_03` f22–30: nhãn chỉ khớp 9/118 hộp với dự đoán v1 cùng frame, nhưng khớp 110/118 với frame kế tiếp. Không ai thấy khi duyệt từng hộp. | Khi người gán bấm đóng job, CVAT đếm điểm LiDAR trong bộ hộp của frame f trên đám mây f−1, f và f+1. Nếu frame kề khớp hơn từ 3 frame liền nhau thì chặn đóng job và chỉ ra đoạn lệch. | **P0.** Một lỗi quy trình làm hỏng cả đoạn, và sửa từng hộp không giải quyết được. | Số đoạn lệch còn lại khi đóng job; tỉ lệ bắt được khi cấy lệch giả. |
| 2 | **Lật hướng 180°.** Nhóm dùng 11/27 thao tác `set_yaw` cho 3 track mà vẫn sót 3 frame ngược hướng chạy (cùng track với dòng #17–#20 và #26–#27). | Vẽ mũi tên hướng chạy đã bù chuyển động xe thu. Khi hộp ngược mũi tên, tô đỏ và có nút “Lật cả đoạn” áp cho mọi frame cùng phía. | **P1.** Sửa từng frame vừa tốn thao tác vừa dễ sót. | Số thao tác cho 3 track này (11 → 3); số frame còn ngược hướng (3 → 0). |
| 3 | **Kích thước trôi trong track.** 6 thao tác `set_size` sửa khoảng 36 dòng nhãn. Toàn gói có 253/1763 track có cạnh lớn nhất/nhỏ nhất trên 1,3 lần. | Khóa l, w, h theo track. Khi người gán đổi một keyframe, CVAT hỏi áp cho cả track hay tách track. | **P1.** Vật cứng không đổi kích thước; khóa từ đầu thì không phải sửa sau. | Số track vượt 1,3 lần trước và sau khi bật khóa, tách theo class. |
| 4 | **Nhầm lỗi mô hình với lỗi nhãn.** v2 co chiều dài 125/125 hộp class 3 khớp được còn khoảng 0,62 lần, còn v1 là 0/125. Nhóm từng gán nhầm 3 episode `size` là LBL rồi mới sửa thành MDL. | Lớp phủ dự đoán v1 và v2 chỉ để đọc, bật tắt được, hiện tỉ lệ kích thước dự đoán/nhãn theo class. Không có nút chép dự đoán sang nhãn. | **P1.** Tránh sửa nhãn đúng cho khớp mô hình sai. | Số episode `size` phải đổi mã sau phản biện chéo (hiện là 3). |
| 5 | **Hộp 0 điểm do mất điểm theo vùng.** Bốn đoạn ở `sequence_01`, `03`, `04`, `05` có 532 hộp 0 điểm, 516 hộp nằm trong một cung 120°. Nhóm từng định xóa nhầm 5 nhãn bị che. | Tô cung góc không có điểm trên BEV. Khi người gán xóa hộp nằm trong cung đó, CVAT hiện số điểm của track ở frame trước và sau rồi yêu cầu ghi lý do. | **P2.** Nguyên nhân còn ở mức Hold, nên chỉ cảnh báo, chưa chặn. | Số lần xóa hộp trong cung mất điểm mà không có lý do. |
| 6 | **Track bị gộp hoặc tách sai ID.** `fixes.csv` có 5 `split` và 1 `merge`; bản nháp có 2 điểm tách sớm 1 frame. | Đánh dấu frame mà tâm hộp lệch xa vị trí ngoại suy. Bấm vào thì nhảy tới đúng frame để tách, kèm xem trước hai track mới. | **P2.** Quan trọng với IDSW nhưng số thao tác ít hơn. | Số điểm tách sai frame (hiện là 2); số lần đổi ID do nhãn gãy. |

## Tính năng đã làm

- **Tên:** kiểm nhãn trước khi đóng job (tính năng 1, kèm cảnh báo cho 2, 3 và 6).
- **Đầu vào:** `labels.csv`, `ego.json`, `bev_points.json`. Công cụ không dùng dự đoán v1 hay v2, nên cảnh báo không kéo nhãn về phía mô hình.
- **Đầu ra:** bảng số đếm trên màn hình và `ket-qua/canh_bao.csv` trên máy của nhóm (không commit).
- **Cách chạy, từ gốc repo:**

```
python -m pip install -r requirements.txt
python src/tinh-nang/kiem_truoc_khi_dong_job.py
python src/tinh-nang/kiem_truoc_khi_dong_job.py --tu-kiem
```

### Con số cho thấy tác dụng

- **Dữ liệu thật:** quét 5 sequence × 60 frame trong dưới 10 giây và báo đúng một đoạn lệch, `sequence_03` f22–30. Đoạn này trùng với kết quả ở `slices.md`, vốn tìm bằng cách khác (khớp nhãn với dự đoán v1). Đổi ngưỡng từ 1,05 đến 2 lần vẫn ra đúng đoạn đó.
- **Cấy lệch giả ±1 frame** (trong bộ nhớ, bỏ các cửa sổ chạm f22–30):

| Độ dài đoạn cấy | Số đoạn bắt được | Số frame phủ được |
| --- | --- | --- |
| 3 frame | 91,8% (490/534) | 91,7% (1469/1602) |
| 5 frame | 96,5% (492/510) | 94,0% (2398/2550) |
| 9 frame | 99,8% (461/462) | 95,4% (3967/4158) |

- **So với `fixes.csv`:** cảnh báo trùng 11/11 `set_yaw`, 6/6 `set_size` và 4/5 `split` (±1 frame). Công cụ còn chỉ ra 3 frame ngược hướng mà nhóm sửa sót. Quy tắc hướng được chỉnh sau khi so với `fixes.csv`, nên con số 11/11 không phải đánh giá độc lập.

### Chưa làm được

- Chạy trên tệp của gói lab, chưa nối vào CVAT qua SDK và chưa có nút chặn đóng job thật.
- Không bắt được đoạn lệch ngắn hơn 3 frame, lệch hơn 1 frame chưa được đo.
- Chưa kiểm `set_class` (0/4) và `merge` (0/1).
- Cảnh báo theo track còn nhiều nhiễu và chỉ để xem tay. Loại “ngược cả track” có 340 hộp, trong đó v1 cùng hướng với nhãn ở 289 hộp, nên phần lớn chưa thể coi là lỗi nhãn.
- Không có nhãn chuẩn, nên nhóm không tính được độ chính xác của các cảnh báo theo track.

Mã do công cụ AI hỗ trợ viết, chạy trên máy của nhóm và chỉ in số tổng hợp. Cách kiểm lại: chạy hai lệnh trên rồi so đoạn lệch với mục “Kiểm chứng 2” trong `slices.md`.
