# Thành viên và phân công · Day 28

<<<<<<< HEAD
- Tên nhóm: **[nhóm điền]**
- Mã nhóm dùng cho evalkit và giao diện: **[nhóm chốt trước phút 10, sau đó không đổi]**

| Họ và tên | MSSV | Vai trò | Phần việc | Tỉ trọng |
| --- | --- | --- | --- | ---: |
| Trưởng nhóm (chủ repo) | [điền khi repo private] | P1 Trưởng đánh giá, kiêm P5 Điều phối | T1, T2, T3; 4 episode ở T4; giữ giờ, tag và bảo mật dữ liệu | 31% |
| Thành | [điền khi repo private] | P2 Trưởng phân loại, kiêm P3 Trưởng sửa nhãn | T4: 24 episode và hợp nhất `triage.json`; T5: `fixes.csv` | 34% |
| Đức | [điền khi repo private] | P4 Trưởng báo cáo | T4: 12 episode; T6: recall có trọng số, báo cáo, quyết định, slide | 35% |
=======
- Tên nhóm: Duc7mau
- Mã nhóm dùng cho evalkit và giao diện: `DUC7MAU`

| Họ và tên | MSSV | Vai trò | Phần việc | Tỉ trọng |
| --- | --- | --- | --- | ---: |
| Le Tuan Anh (Trưởng nhóm) | 2A202604064 | P1 Trưởng đánh giá, kiêm P5 Điều phối | T1, T2, T3; 4 episode ở T4; giữ giờ, tag và bảo mật dữ liệu | 31% |
| Pham Trung Thanh | 2A202604050 | P2 Trưởng phân loại, kiêm P3 Trưởng sửa nhãn | T4: 24 episode và hợp nhất `triage.json`; T5: `fixes.csv` | 34% |
| Đức (bổ sung họ tên đầy đủ) | 2A202604036 | P4 Trưởng báo cáo | T4: 12 episode; T6: recall có trọng số, báo cáo, quyết định, slide | 35% |
>>>>>>> e66e8fcab7b8a9b8d79c4b8f1ca360145efe7903

Nhóm có 3 người nên có bạn kiêm hai vai. Tài liệu lab viết cho nhóm 4–5 người, cần coach xác nhận trước buổi.

## Cách tính tỉ trọng

Tính theo điểm trong [RUBRIC.md](RUBRIC.md). Điểm T4 chia theo số episode mỗi người gán.

| Hạng mục | Điểm | Trưởng nhóm | Thành | Đức |
| --- | ---: | ---: | ---: | ---: |
| T2 Tái lập số liệu | 12 | 12 | | |
| T3 Cắt lát và phân tích theo thời gian | 15 | 15 | | |
| T4 Phân loại 40 episode | 30 | 3 (4 episode) | 18 (24 episode) | 9 (12 episode) |
| T5 Sửa nhãn | 15 | | 15 | |
| T6 Recall có trọng số theo class | 8 | | | 8 |
| T6 Báo cáo và quyết định | 12 | | | 12 |
| T7 Trình bày và exit ticket | 8 | 1 | 1 | 6 (làm slide) |
| **Tổng** | **100** | **31** | **34** | **35** |

## Việc từng người theo giờ

| Phút | Trưởng nhóm | Thành | Đức |
| --- | --- | --- | --- |
| 0–10 | Chạy `check_setup.py`, hoàn tất `TEAM.md` | Mở `error_triage.html`, nhập mã nhóm | Kiểm quyền đọc repo của coach |
| 10–30 | `metrics_repro.md` | Xuất `sample40.json`, xem bản đồ nhiệt | Tính recall có trọng số v1 và v2 |
| 30–45 | `slices.md` | Bắt đầu gán episode | Bắt đầu gán episode |
| 45–90 | 4 episode, phản biện 5 episode | 24 episode, phản biện 5 episode, hợp nhất | 12 episode, phản biện 5 episode |
| 90–110 | Kiểm từng dòng `fixes.csv`, commit, tag `fixes-d28` | `fixes.csv`, tối đa 30 thao tác | Dựng khung báo cáo và slide |
| 110–135 | Soát số liệu trong báo cáo và slide, tag `nop-d28` | Viết phần căn cứ sửa nhãn | `group_report.md`, `decision.md`, `present.pdf` |
| 135–175 | Trình bày slide 2 và 3 | Trình bày slide 4 | Trình bày slide 1 và 5 |
| 175–180 | Exit ticket cá nhân | Exit ticket cá nhân | Exit ticket cá nhân |

Mỗi người tự viết `report/team/<MSSV>_<HoTen>.md` trước phút 135.

## Chia 40 episode

Đánh số 1–40 theo thứ tự trong `ket-qua/sample40.json`, rồi chia theo chữ số cuối để ai cũng có nhiều loại lỗi.

| Người gán | Chữ số cuối | Số episode | Phản biện chéo |
| --- | --- | ---: | --- |
| Trưởng nhóm | 0 | 4 | 1, 2, 11, 21, 31 (của Thành) |
| Thành | 1, 2, 4, 5, 7, 8 | 24 | 3, 6, 13, 23, 33 (của Đức) |
| Đức | 3, 6, 9 | 12 | 10, 20 (của Trưởng nhóm) và 4, 14, 24 (của Thành) |

Đến phút 70, nếu Thành còn hơn 10 episode chưa gán thì chuyển bớt cho Trưởng nhóm.

## Điểm bàn giao

1. **Phút 30, Trưởng nhóm → Đức:** số v1 và v2 đã tái lập, dùng cho báo cáo và slide 2.
2. **Phút 45, Trưởng nhóm → cả nhóm:** các lát giảm mạnh và các lát thấp ở cả hai bản, dùng làm giả thuyết cho T4.
3. **Phút 90, Thành → Đức:** `triage.json` đủ 40/40, có số 40/40.
4. **Phút 110, Thành → Trưởng nhóm:** `fixes.csv` không còn dòng báo lỗi.
