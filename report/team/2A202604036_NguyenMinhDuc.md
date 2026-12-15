# Báo cáo cá nhân · Day 28

- MSSV: 2A202604036
- Họ và tên: Nguyen Minh Duc
- Mã nhóm và vai trò: DUC7MAU, Trưởng báo cáo (P4)

## Việc đã thực hiện

| Chặng | Phần việc | Kết quả |
| --- | --- | --- |
| T1 | Xác nhận vai trò, dọn xung đột `TEAM.md`, giữ mã nhóm `DUC7MAU` | [TEAM.md](../../TEAM.md) |
| T4 | Phân loại 12 episode được phân công (số thứ tự tận cùng `3, 6, 9`: `8 MDL, 2 SNS, 1 LBL, 1 PRC`), 12/12 có bằng chứng số, bàn giao cho P2 hợp nhất đủ 40/40 | [triage.json](../../ket-qua/triage.json) |
| T6 | Tính recall có trọng số theo class cho v1 & v2 (VRU: `class 4–5 = 2`, `class 1–3 = 1`), báo IDSW riêng, hoàn thiện báo cáo nhóm 1 trang | [group_report.md](group_report.md) |
| T6 | Lập bảng quyết định Release / Hold / Rework kèm điều kiện và chỉ số nghiệm thu | [decision.md](../../ket-qua/decision.md) |
| T6–T7 | Thiết kế bộ 5 slide trình bày (số liệu tổng hợp, không chứa ảnh BEV/nhãn VinFast) phục vụ trình bày slide 1 và slide 5 | [present.pdf](../../ket-qua/present.pdf) |

Phần trích xuất thống kê, tính recall có trọng số và tạo PDF slide có công cụ AI hỗ trợ chạy cục bộ trên máy của nhóm (chỉ đưa số liệu tổng hợp vào báo cáo và slide, không tải ảnh hay dữ liệu từng hộp lên dịch vụ ngoài). Cách kiểm chứng: chạy script Python trên `evalkit` để đối chiếu lại tử/mẫu số từng class cộng gộp khớp `5683/6816` (v1) và `5438/6816` (v2) trong [metrics_repro.md](../../ket-qua/metrics_repro.md); kiểm tra trực quan toàn bộ 5 trang `present.pdf` khớp số liệu trong `group_report.md` và `decision.md`.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:**
  - Áp dụng trọng số ưu tiên VRU (`class 4–5 = 2`, `class 1–3 = 1`) trên cùng giao thức khớp tham lam `BEV IoU ≥ 0,3`: recall có trọng số giảm từ **`83,52%` (`7231/8658`)** ở v1 xuống **`78,10%` (`6762/8658`)** ở v2 (**−5,42 điểm phần trăm**), nặng hơn mức giảm recall thường (**−3,59 điểm**, từ `83,38%` xuống `79,78%`) thêm **`1,83` điểm phần trăm** vì tổn thất dồn vào `class 5` (`84,48% → 44,25%`, −40,23 điểm).
  - Trong 12 episode phụ trách ở T4: `8 MDL` (gồm cả 2 ca `class 3` bị v2 co chiều dài ~`0,62×` mà v1 khớp `1,00×`, 2 ca `miss class 5` có 28–196 điểm LiDAR, 3 ca đổi/tráo ID ở v2), `2 SNS` (cung mù `0` điểm và xe đứng yên `< 8` điểm), `1 LBL` (nhãn lật `180°` suốt 5 frame) và `1 PRC` (lệch 1 frame ở `sequence_03` f22–30).
- **Điều đã học:**
  - Chỉ số gộp (recall thường) dễ bị chi phối bởi class chiếm đa số (`class 1` chiếm `67,4%` tổng số hộp) và che mờ sự sụt giảm nghiêm trọng ở class ít mẫu nhưng rủi ro an toàn cao (`class 5` chỉ chiếm `7,7%` số hộp nhưng chiếm `210/245` TP mất thêm).
  - Không thể quy phần suy giảm recall trực tiếp theo tỉ lệ % của mẫu 40 episode v2 (vì mẫu ưu tiên cấu trúc lỗi và chỉ mô tả v2), mà phải kết hợp đối chiếu từng cặp hộp `v1`–`v2` trên cùng bộ nhãn và cùng dữ liệu LiDAR.
  - Bảng quyết định chỉ thuyết phục khi tách riêng từng đối tượng (`Rework` cho mô hình v2, `Rework` cho đoạn lệch frame `sequence_03`, `Hold` để kiểm log cảm biến ở 4 đoạn 0 điểm) kèm ngưỡng nghiệm thu định lượng cụ thể.
