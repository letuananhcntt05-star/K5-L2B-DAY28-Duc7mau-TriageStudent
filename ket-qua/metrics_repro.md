# Tái lập số liệu — Nhóm Duc7mau

Lệnh đã chạy:

```
python cong-cu/do_va_cat_lat.py
```

Lệnh đối chiếu độc lập: xem ô kiểm ở cuối tệp.

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% | 83,38% | -0,02 điểm | 5683/6816 | Khớp, phần lệch chỉ do làm tròn 1 chữ số |
| Recall | v2 | 79,8% | 79,78% | -0,02 điểm | 5438/6816 | Khớp, phần lệch chỉ do làm tròn 1 chữ số |
| Precision | v1 | 96,8% | 96,83% | +0,03 điểm | 5683/5869 | Khớp, phần lệch chỉ do làm tròn 1 chữ số |
| Precision | v2 | 95,9% | 95,86% | -0,04 điểm | 5438/5673 | Khớp, phần lệch chỉ do làm tròn 1 chữ số |
| IDSW | v1 | 49 | 49 | 0 | số đếm: lần đổi pred ID giữa hai lần khớp của một track nhãn | Khớp |
| IDSW | v2 | 94 | 94 | 0 | số đếm: lần đổi pred ID giữa hai lần khớp của một track nhãn | Khớp |
| Frag | v1 | 207 | 207 | 0 | số đếm: số đoạn khớp liên tiếp trừ 1, cộng trên các track nhãn | Khớp |
| Frag | v2 | 225 | 225 | 0 | số đếm: số đoạn khớp liên tiếp trừ 1, cộng trên các track nhãn | Khớp |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán.

v1 → v2: recall -3,59 điểm phần trăm, precision -0,97 điểm, IDSW +45, Frag +18.

Mẫu số recall v1 trong `model_report.json`: 6816; nhóm đếm: 6816.

Mẫu số recall v2 trong `model_report.json`: 6816; nhóm đếm: 6816.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1450 | 1431 | 86,1% (1431/1662) | 98,7% (1431/1450) | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,5% (987/1079) | 100,0% (987/987) | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,2% (869/1155) | 86,4% (869/1006) | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,1% (1110/1422) | 98,7% (1110/1125) | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,8% (1286/1498) | 98,8% (1286/1301) | 9 | 41 |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1378 | 1350 | 81,2% (1350/1662) | 98,0% (1350/1378) | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,3% (931/1079) | 98,9% (931/941) | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,4% (825/1155) | 85,1% (825/969) | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,3% (1071/1422) | 97,5% (1071/1099) | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,2% (1261/1498) | 98,1% (1261/1286) | 16 | 43 |

## Độ nhạy (mỗi dòng đổi một yếu tố)

| Phép thử | Recall v1 | Recall v2 | Δ recall (điểm) | IDSW v1 → v2 | Frag v1 → v2 |
| --- | --- | --- | --- | --- | --- |
| IoU ≥ 0,2 | 83,6% (5695/6816) | 80,0% (5450/6816) | -3,59 | 50 → 95 | 207 → 225 |
| IoU ≥ 0,3 (công bố) | 83,4% (5683/6816) | 79,8% (5438/6816) | -3,59 | 49 → 94 | 207 → 225 |
| IoU ≥ 0,5 | 82,1% (5598/6816) | 78,6% (5359/6816) | -3,51 | 48 → 92 | 221 → 233 |
| IoU ≥ 0,7 | 70,3% (4792/6816) | 66,2% (4509/6816) | -4,15 | 47 → 87 | 345 → 329 |
| IoU ≥ 0,3, `--consecutive-idsw` | như trên | như trên | như trên | 27 → 51 | như trên |

Recall v2 thấp hơn v1 ở 4/4 ngưỡng IoU đã thử.

## Giao thức đã kiểm

- Ngưỡng IoU: BEV IoU ≥ 0,3
- Cách khớp: tham lam, cặp IoU cao nhất trước, từng frame
- Có xét class không: không
- Cách gộp sequence: cộng tử số và mẫu số của 5 sequence rồi mới chia

## Cách tạo và kiểm số liệu

Script `cong-cu/do_va_cat_lat.py` do công cụ AI hỗ trợ viết, chạy trên máy của nhóm. Script dùng phép khớp của `evalkit` và dừng nếu tổng các lát hoặc số IDSW không bằng số của `evalkit`.

Đã chạy riêng hai lệnh `python -m evalkit --metrics all --v1` và `python -m evalkit --metrics all`; bảng gộp và bảng theo sequence khớp. Lượt đối chiếu này do công cụ AI chạy trên máy của nhóm. Script giữ trên máy nhóm, không nằm trong danh sách tệp nộp, và có thể chạy lại khi coach yêu cầu.
