# Cắt lát — Nhóm Duc7mau

Cùng tập hộp nhãn cho v1 và v2; một hộp vào tử số khi `lab_match >= 0` (BEV IoU ≥ 0,3). Lát dưới 30 hộp ghi “ít mẫu”. Δ tính bằng điểm phần trăm. “TP mất” = TP v1 − TP v2 trong lát; trong các nhóm phủ kín, cột này cộng lại bằng tổng số TP mất.

**Toàn bộ:** v1 83,4% (5683/6816), v2 79,8% (5438/6816), Δ -3,59, TP mất 245.

## Khoảng cách

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Δ | Nhận xét |
| --- | --- | --- | --- | --- | --- |
| 0–10 m | 0 ≤ khoảng cách BEV < 10 m | 92,3% (492/533) | 91,2% (486/533) | -1,1 | TP mất 6, bằng 2% tổng; chiếm 8% số hộp |
| 10–20 m | 10 ≤ khoảng cách BEV < 20 m | 89,2% (1044/1171) | 80,8% (946/1171) | -8,4 | TP mất 98, bằng 40% tổng; chiếm 17% số hộp |
| 20–30 m | 20 ≤ khoảng cách BEV < 30 m | 84,8% (1077/1270) | 79,1% (1004/1270) | -5,7 | TP mất 73, bằng 30% tổng; chiếm 19% số hộp |
| 30–40 m | 30 ≤ khoảng cách BEV < 40 m | 83,2% (1157/1390) | 78,9% (1097/1390) | -4,3 | TP mất 60, bằng 24% tổng; chiếm 20% số hộp |
| ≥ 40 m | khoảng cách BEV ≥ 40 m | 78,0% (1913/2452) | 77,7% (1905/2452) | -0,3 | TP mất 8, bằng 3% tổng; chiếm 36% số hộp |

## Class

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Δ | Nhận xét |
| --- | --- | --- | --- | --- | --- |
| Class 1 | nhãn `cls` = 1 | 82,8% (3808/4597) | 82,4% (3787/4597) | -0,5 | TP mất 21, bằng 9% tổng; chiếm 67% số hộp |
| Class 2 | nhãn `cls` = 2 | 91,0% (202/222) | 91,0% (202/222) | 0,0 | TP mất 0, bằng 0% tổng; chiếm 3% số hộp |
| Class 3 | nhãn `cls` = 3 | 80,6% (125/155) | 80,6% (125/155) | 0,0 | TP mất 0, bằng 0% tổng; chiếm 2% số hộp |
| Class 4 | nhãn `cls` = 4 | 83,9% (1107/1320) | 82,8% (1093/1320) | -1,1 | TP mất 14, bằng 6% tổng; chiếm 19% số hộp |
| Class 5 | nhãn `cls` = 5 | 84,5% (441/522) | 44,3% (231/522) | -40,2 | TP mất 210, bằng 86% tổng; chiếm 8% số hộp |

## Số điểm LiDAR trong hộp nhãn

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Δ | Nhận xét |
| --- | --- | --- | --- | --- | --- |
| 0 điểm | `n_points` = 0 | 7,1% (46/649) | 6,9% (45/649) | -0,2 | TP mất 1, bằng 0% tổng; chiếm 10% số hộp |
| 1–7 điểm | 1 ≤ `n_points` < 8 | 11,3% (27/239) | 10,9% (26/239) | -0,4 | TP mất 1, bằng 0% tổng; chiếm 4% số hộp |
| 8–19 điểm | 8 ≤ `n_points` < 20 | 93,8% (1010/1077) | 91,5% (985/1077) | -2,3 | TP mất 25, bằng 10% tổng; chiếm 16% số hộp |
| 20–49 điểm | 20 ≤ `n_points` < 50 | 91,5% (1353/1479) | 85,3% (1262/1479) | -6,2 | TP mất 91, bằng 37% tổng; chiếm 22% số hộp |
| ≥ 50 điểm | `n_points` ≥ 50 | 96,3% (3247/3372) | 92,5% (3120/3372) | -3,8 | TP mất 127, bằng 52% tổng; chiếm 49% số hộp |

## Ngưỡng ít điểm

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Δ | Nhận xét |
| --- | --- | --- | --- | --- | --- |
| < 8 điểm | 0 ≤ `n_points` < 8 | 8,2% (73/888) | 8,0% (71/888) | -0,2 | TP mất 2, bằng 1% tổng; chiếm 13% số hộp |

## Vị trí trong sequence

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Δ | Nhận xét |
| --- | --- | --- | --- | --- | --- |
| Một phần ba đầu | một phần ba đầu của số frame | 88,0% (2427/2758) | 83,8% (2310/2758) | -4,2 | TP mất 117, bằng 48% tổng; chiếm 40% số hộp |
| Một phần ba giữa | một phần ba giữa của số frame | 83,2% (1808/2174) | 79,2% (1722/2174) | -4,0 | TP mất 86, bằng 35% tổng; chiếm 32% số hộp |
| Một phần ba cuối | một phần ba cuối của số frame | 76,9% (1448/1884) | 74,6% (1406/1884) | -2,2 | TP mất 42, bằng 17% tổng; chiếm 28% số hộp |

## Khoảng đứt dữ liệu (chỉ sequence có khoảng đứt)

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Δ | Nhận xét |
| --- | --- | --- | --- | --- | --- |
| Gần khoảng đứt | 2 frame trước và 2 frame sau khoảng đứt | 89,9% (968/1077) | 85,7% (923/1077) | -4,2 | TP mất 45, bằng 18% tổng; chiếm 16% số hộp |
| Xa khoảng đứt | các frame còn lại của cùng các sequence đó | 80,5% (3284/4077) | 77,6% (3165/4077) | -2,9 | TP mất 119, bằng 49% tổng; chiếm 60% số hộp |

## Lát nhóm tự chọn: cảm biến đủ tốt

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Δ | Nhận xét |
| --- | --- | --- | --- | --- | --- |
| Gần và đủ điểm | < 20 m và `n_points` ≥ 20 | 97,4% (1513/1553) | 91,0% (1414/1553) | -6,4 | TP mất 99, bằng 40% tổng; chiếm 23% số hộp |
| Phần còn lại | mọi hộp không thuộc lát trên | 79,2% (4170/5263) | 76,5% (4024/5263) | -2,8 | TP mất 146, bằng 60% tổng; chiếm 77% số hộp |

## So từng cặp hộp giữa v1 và v2

|  | v2 khớp | v2 bỏ sót |
| --- | --- | --- |
| v1 khớp | 5438 | 245 |
| v1 bỏ sót | 0 | 1133 |

v2 bỏ sót thêm 245 hộp v1 đã khớp và khớp được 0 hộp v1 bỏ sót. Hiệu số 245 là số TP mất. Có 1133 hộp cả hai bản cùng bỏ sót.

## Theo thời gian trong từng sequence (recall v1 → v2)

| Sequence | Đầu | Giữa | Cuối |
| --- | --- | --- | --- |
| sequence_01 | 91,8% (458/499) → 87,2% (435/499) | 92,4% (427/462) → 85,7% (396/462) | 77,9% (546/701) → 74,0% (519/701) |
| sequence_02 | 90,8% (505/556) → 84,9% (472/556) | 92,6% (299/323) → 88,2% (285/323) | 91,5% (183/200) → 87,0% (174/200) |
| sequence_03 | 93,5% (458/490) → 88,0% (431/490) | 59,3% (181/305) → 54,4% (166/305) | 63,9% (230/360) → 63,3% (228/360) |
| sequence_04 | 74,1% (401/541) → 70,1% (379/541) | 74,7% (426/570) → 72,3% (412/570) | 91,0% (283/311) → 90,0% (280/311) |
| sequence_05 | 90,0% (605/672) → 88,2% (593/672) | 92,4% (475/514) → 90,1% (463/514) | 66,0% (206/312) → 65,7% (205/312) |

## Frame có nhiều track cùng bị v2 bỏ sót thêm

Ba frame cao nhất mỗi sequence. Nhiều track lỗi cùng frame là gợi ý kiểm PRC hoặc SNS, chưa phải kết luận.

| Sequence | Frame | Hộp mất thêm / hộp nhãn | Bỏ sót v1 | Bỏ sót v2 | Gần khoảng đứt |
| --- | --- | --- | --- | --- | --- |
| sequence_01 | 2 | 8/37 | 2 | 10 | không |
| sequence_01 | 25 | 5/40 | 1 | 6 | không |
| sequence_01 | 26 | 4/37 | 1 | 5 | không |
| sequence_02 | 10 | 6/36 | 4 | 10 | không |
| sequence_02 | 9 | 5/38 | 3 | 8 | không |
| sequence_02 | 11 | 5/35 | 2 | 7 | không |
| sequence_03 | 19 | 6/51 | 6 | 12 | có |
| sequence_03 | 20 | 6/48 | 2 | 8 | có |
| sequence_03 | 18 | 5/47 | 3 | 8 | không |
| sequence_04 | 3 | 6/28 | 5 | 11 | có |
| sequence_04 | 1 | 5/28 | 2 | 7 | không |
| sequence_04 | 2 | 5/28 | 2 | 7 | có |
| sequence_05 | 25 | 4/47 | 3 | 7 | có |
| sequence_05 | 8 | 2/37 | 6 | 8 | không |
| sequence_05 | 15 | 2/41 | 3 | 5 | không |

## ID switch nằm ở đâu

| Lát | Số hộp nhãn | IDSW v1 | IDSW v2 | Tăng | IDSW trên 1000 hộp, v1 → v2 |
| --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 18 | 25 | +7 | 10,8 → 15,0 |
| sequence_02 | 1079 | 0 | 11 | +11 | 0,0 → 10,2 |
| sequence_03 | 1155 | 12 | 22 | +10 | 10,4 → 19,0 |
| sequence_04 | 1422 | 10 | 20 | +10 | 7,0 → 14,1 |
| sequence_05 | 1498 | 9 | 16 | +7 | 6,0 → 10,7 |
| Class 1 | 4597 | 39 | 66 | +27 | 8,5 → 14,4 |
| Class 2 | 222 | 8 | 10 | +2 | 36,0 → 45,0 |
| Class 3 | 155 | 0 | 0 | 0 | 0,0 → 0,0 |
| Class 4 | 1320 | 2 | 11 | +9 | 1,5 → 8,3 |
| Class 5 | 522 | 0 | 7 | +7 | 0,0 → 13,4 |
| Gần khoảng đứt | 1077 | 6 | 9 | +3 | 5,6 → 8,4 |
| Xa khoảng đứt | 4077 | 25 | 60 | +35 | 6,1 → 14,7 |

## Kiểm chứng 1: tách class 5 khỏi các class còn lại

| Lát | Class 5, v1 | Class 5, v2 | Class 1–4, v1 | Class 1–4, v2 |
| --- | --- | --- | --- | --- |
| Toàn bộ | 84,5% (441/522) | 44,3% (231/522) | 83,3% (5242/6294) | 82,7% (5207/6294) |
| Cách xe < 10 m | 92,9% (13/14) | 92,9% (13/14) | 92,3% (479/519) | 91,1% (473/519) |
| 10–40 m | 90,3% (325/360) | 31,9% (115/360) | 85,1% (2953/3471) | 84,5% (2932/3471) |
| ≥ 40 m | 69,6% (103/148) | 69,6% (103/148) | 78,6% (1810/2304) | 78,2% (1802/2304) |
| ≥ 20 điểm LiDAR | 95,2% (300/315) | 35,2% (111/315) | 94,8% (4300/4536) | 94,2% (4271/4536) |
| Gần khoảng đứt | 81,6% (84/103) | 37,9% (39/103) | 90,8% (884/974) | 90,8% (884/974) |
| Xa khoảng đứt | 84,0% (225/268) | 49,6% (133/268) | 80,3% (3059/3809) | 79,6% (3032/3809) |

## Kiểm chứng 2: các đoạn frame có recall thấp ở cả hai bản

Các đoạn này được chọn sau khi xem recall theo frame, nên dùng để giải thích, không dùng để ước lượng cho dữ liệu khác. Cột cuối khớp nhãn frame f với dự đoán v1 ở frame f−1, f và f+1: nếu f±1 khớp hơn hẳn f thì nhãn và dữ liệu lệch frame.

| Đoạn | Recall v1 | Recall v2 | Hộp 0 điểm | Hộp 0 điểm nằm trong cung 120° dày nhất | Recall v1 của hộp có điểm | Nhãn f khớp dự đoán f−1 · f · f+1 |
| --- | --- | --- | --- | --- | --- | --- |
| sequence_03, frame 22–30 | 7,6% (9/118) | 7,6% (9/118) | 78/118 | 50/78 | 17,5% (7/40) | 0/118 · 9/118 · 110/118 |
| sequence_03, frame 38–50 | 38,2% (78/204) | 38,2% (78/204) | 131/204 | 131/131 | 98,6% (72/73) | 25/204 · 78/204 · 33/204 |
| sequence_04, frame 10–24 | 57,9% (312/539) | 55,8% (301/539) | 219/539 | 214/219 | 90,3% (289/320) | 57/539 · 312/539 · 58/539 |
| sequence_05, frame 38–56 | 65,3% (211/323) | 65,0% (210/323) | 104/323 | 99/104 | 92,2% (202/219) | 27/323 · 211/323 · 27/323 |
| sequence_01, frame 40–54 | 75,4% (392/520) | 71,2% (370/520) | 78/520 | 72/78 | 87,8% (388/442) | 152/520 · 392/520 · 168/520 |

Năm đoạn này chứa 702/1133 hộp v1 bỏ sót và 610/649 hộp 0 điểm, nhưng chỉ 34/245 hộp v2 mất thêm. Ngoài năm đoạn: v1 91,6% (4681/5112), v2 87,4% (4470/5112).

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

- Class: Class 5: 84,5% (441/522) → 44,3% (231/522), Δ -40,2
- Khoảng cách: 10–20 m: 89,2% (1044/1171) → 80,8% (946/1171), Δ -8,4
- Lát nhóm tự chọn: cảm biến đủ tốt: Gần và đủ điểm: 97,4% (1513/1553) → 91,0% (1414/1553), Δ -6,4
- Số điểm LiDAR trong hộp nhãn: 20–49 điểm: 91,5% (1353/1479) → 85,3% (1262/1479), Δ -6,2
- Khoảng cách: 20–30 m: 84,8% (1077/1270) → 79,1% (1004/1270), Δ -5,7

**Lát không giảm, tức là đi ngược bức tranh chung:**

- Class: Class 2: 91,0% (202/222) → 91,0% (202/222), Δ 0,0
- Class: Class 3: 80,6% (125/155) → 80,6% (125/155), Δ 0,0

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

Năm lát có recall thấp nhất, chỉ lấy lát mà cả v1 và v2 đều dưới recall gộp của chính bản đó. Recall thấp ở cả hai bản gợi ý nhãn, cảm biến hoặc quy trình, nhưng hai bản mô hình vẫn có thể cùng sai.

- Số điểm LiDAR trong hộp nhãn: 0 điểm: 7,1% (46/649) → 6,9% (45/649), Δ -0,2
- Ngưỡng ít điểm: < 8 điểm: 8,2% (73/888) → 8,0% (71/888), Δ -0,2
- Số điểm LiDAR trong hộp nhãn: 1–7 điểm: 11,3% (27/239) → 10,9% (26/239), Δ -0,4
- Vị trí trong sequence: Một phần ba cuối: 76,9% (1448/1884) → 74,6% (1406/1884), Δ -2,2
- Khoảng cách: ≥ 40 m: 78,0% (1913/2452) → 77,7% (1905/2452), Δ -0,3

## Nhận định của nhóm

1. **Phần recall giảm từ v1 sang v2 chủ yếu là lỗi mô hình với class 5.** Class 5 chỉ chiếm 8% số hộp nhưng chiếm 210/245 TP mất. Cả 210 hộp này cách xe 10–40 m. Bỏ class 5 ra, recall chỉ giảm từ 83,3% (5242/6294) xuống 82,7% (5207/6294).
2. **Nhãn và cảm biến không giải thích được phần giảm này.** Hai bản được chấm trên cùng bộ nhãn, và v1 khớp được cả 245 hộp mà v2 bỏ sót. Trong đó 243 hộp có từ 8 điểm LiDAR trở lên.
3. **Recall thấp ở cả hai bản lại chủ yếu do dữ liệu.** 702/1133 hộp v1 bỏ sót nằm trong năm đoạn frame. Ở sequence_03, frame 22–30, nhãn lệch một frame so với dự đoán (khớp 110/118 khi dịch một frame, so với 9/118), nên nghiêng về PRC. Bốn đoạn còn lại có hộp 0 điểm dồn vào một cung góc, nên nghiêng về SNS.
4. **Lát “gần khoảng đứt” không cho thấy lỗi lệch frame.** Lát này chỉ lấy 2 frame mỗi phía, còn đoạn lệch kéo dài 9 frame. Vì vậy không thể loại PRC chỉ vì recall gần khoảng đứt cao.

**Chưa giải thích được:** IDSW tăng 45 lần nhưng class 5 chỉ góp 7, class 1 góp 27. Phép đo tiếp theo là xem từng lần đổi ID có đi kèm che khuất hoặc mất khớp ở frame trước không.

**Giới hạn:** hộp 0 điểm cũng có thể là nhãn đặt ở nơi không có vật. Cần xem điểm LiDAR ở các frame ngay trước và sau mỗi đoạn để phân biệt SNS với LBL.

## Cách tạo và kiểm số liệu

Script `cong-cu/do_va_cat_lat.py` do công cụ AI hỗ trợ viết, chạy trên máy của nhóm. Script dùng phép khớp của `evalkit` và dừng nếu tổng các lát hoặc số IDSW không bằng số của `evalkit`.

Đã chạy riêng hai lệnh `python -m evalkit --metrics all --v1` và `python -m evalkit --metrics all`; bảng gộp và bảng theo sequence khớp. Lượt đối chiếu này do công cụ AI chạy trên máy của nhóm. Script giữ trên máy nhóm, không nằm trong danh sách tệp nộp, và có thể chạy lại khi coach yêu cầu.
