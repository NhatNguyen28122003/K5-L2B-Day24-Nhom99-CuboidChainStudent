# Hướng dẫn làm Lab Day 24 · Dây chuyền cuboid (Nhóm 99)

> Tài liệu nội bộ để cả nhóm làm theo từ lúc chuẩn bị đến lúc nộp bài.
> Nguồn: `README.md`, `ngay-24/lab-24.md`, `docs/lab-day24.html`, `CHECKPOINTS.md`, `SUBMISSION.md`, `RUBRIC.md`, `RULES.md`.
> Khi có chỗ khác với hướng dẫn của Coach thì **làm theo Coach**.

---

## 0. Tóm tắt trong 1 phút

- **Mục tiêu:** Sửa nhãn cuboid 3D do PointPillars gán sẵn. Mỗi phần việc đi qua 3 người: **Tác giả (T) → Kiểm 1 (K1) → Kiểm 2 (K2)**. Làm **2 vòng**. Viết script bắt lỗi, nghiệm thu lô (**Release / Hold / Rework**), cuối buổi so với Gold.
- **Dữ liệu:** Mỗi người 6 frame (nhóm N người có 6·N frame). Có 5 lớp: Car, Truck, Bus, Cyclist, Pedestrian. Chỉ xét trong **50 m**.
- **Mọi hồ sơ nộp nằm trong `ket-qua/`.** Bản nháp và dữ liệu riêng để trong `local/` hoặc `data/` (đã có trong `.gitignore`).
- **Không commit:** BIN/PCD, ảnh camera, ảnh BEV, Gold, mật khẩu CVAT.
- **3 quy tắc của buổi:** (1) Muốn đổi quy tắc thì phải qua form đề xuất (`cr_form.csv`), không sửa miệng. (2) Mọi kết luận phải có số. (3) Báo cáo điểm yếu là phản hồi nghề nghiệp, **không xếp hạng người** (vi phạm bị trừ 5 điểm).

---

## 1. Phân công 5 người

> Điền tên thật vào cột "Thành viên" **chỉ trong bản gửi nội bộ**. Mọi hồ sơ trong `ket-qua/` (fork Public) chỉ dùng **bí danh TA–TE**.
> Thứ tự bí danh **không được đổi** giữa hai vòng, vì `session.py` dựa vào thứ tự này để xếp lịch.

### 1.1 Ai là ai

| STT | Bí danh | Thành viên | Vai phụ trách (cố định cả buổi) | Tác giả phần |
| :-: | :-: | --- | --- | :-: |
| 1 | **TA** | ............ | **Guideline owner**: guideline v0/v1, bảng mã lỗi, changelog, đề xuất đổi quy tắc | L1 |
| 2 | **TB** | ............ | **Script lead**: `checks.py`, đo recall/precision, `script_report.md` | L2 |
| 3 | **TC** | ............ | **Audit lead**: gom nhật ký, `audit_report.py`, báo cáo điểm yếu | L3 |
| 4 | **TD** | ............ | **QA lead**: lấy mẫu QC5, quét E5, ký quyết định | L4 |
| 5 | **TE** | ............ | **Điều phối**: fork repo, lịch chuyền, đồng hồ, tên tệp, `gold_report.md`, ghép `present.pdf`, commit và nộp | L5 |

Vai phụ trách là việc **cộng thêm**. Ai cũng phải làm đủ ba vai: tác giả, K1 và K2.

### 1.2 Lịch chuyền: ai ngồi phần nào ở từng lượt

**Vòng 1** (`schedule.csv`):

| Phần | Máy / Tác giả (lượt 1) | K1 (lượt 2) | K2 (lượt 3) |
| :-: | :-: | :-: | :-: |
| L1 | TA | TB | TC |
| L2 | TB | TC | TD |
| L3 | TC | TD | TE |
| L4 | TD | TE | TA |
| L5 | TE | TA | TB |

**Vòng 2** (`schedule_r2.csv`, giữ tác giả, **đổi chỗ K1 và K2**):

| Phần | Máy / Tác giả (lượt 1) | K1 (lượt 2) | K2 (lượt 3) |
| :-: | :-: | :-: | :-: |
| L1 | TA | TC | TB |
| L2 | TB | TD | TC |
| L3 | TC | TE | TD |
| L4 | TD | TA | TE |
| L5 | TE | TB | TA |

**Tra nhanh theo người** (ngồi ở máy của ai, làm phần nào):

| Người | V1 lượt 1 | V1 lượt 2 (K1) | V1 lượt 3 (K2) | V2 lượt 1 | V2 lượt 2 (K1) | V2 lượt 3 (K2) |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| TA | L1 (máy TA) | L5 → máy TE | L4 → máy TD | L1 (máy TA) | L4 → máy TD | L5 → máy TE |
| TB | L2 (máy TB) | L1 → máy TA | L5 → máy TE | L2 (máy TB) | L5 → máy TE | L1 → máy TA |
| TC | L3 (máy TC) | L2 → máy TB | L1 → máy TA | L3 (máy TC) | L1 → máy TA | L2 → máy TB |
| TD | L4 (máy TD) | L3 → máy TC | L2 → máy TB | L4 (máy TD) | L2 → máy TB | L3 → máy TC |
| TE | L5 (máy TE) | L4 → máy TD | L3 → máy TC | L5 (máy TE) | L3 → máy TC | L4 → máy TD |

Quy tắc chung:
- Task CVAT của phần Lk **chỉ nằm trên máy của tác giả**. Người kiểm đi sang máy đó.
- **Người đang ngồi máy** (dù là T, K1 hay K2) phải lưu trên CVAT, xuất snapshot của lượt mình, rồi mới đứng dậy. Ví dụ ở vòng 1 lượt 2, TB ngồi máy TA và xuất `r1_L1_K1.csv`.
- K1 và K2 ghi dòng nhật ký của mình, rồi gửi cho **TC** ngay sau mỗi lượt (qua Google Sheet chung hoặc tin nhắn).
- Có 1 phút để đổi chỗ giữa các lượt. **TE** canh giờ và hô đổi lượt.

### 1.3 Việc của từng người theo chặng

| Giờ | Chặng | TA (Guideline) | TB (Script) | TC (Audit) | TD (QA) | TE (Điều phối) |
| --- | --- | --- | --- | --- | --- | --- |
| Trước buổi | Chuẩn bị | Bật CVAT, cài SDK, `check_setup.py` OK | Như TA và đọc trước `scripts/checks_starter.py` | Như TA và mở Google Sheet chung cho nhật ký | Như TA và đọc mục QC5 (4.9) | **Fork Public**, mời 4 bạn làm collaborator, kiểm tra setup của cả nhóm |
| 14:00–14:10 | Điểm danh | Nhận việc | Nhận việc | Nhận việc | Nhận việc | Lưu `local/frames.txt`, chạy `session.py`, viết `session.md`, `ket-qua/TEAM.md` và gửi lịch cho nhóm |
| 14:10–14:30 | T1 | **Dẫn viết `guideline_v0.md`** (≥ 5 Rule ID) | Góp ý quy tắc hướng đầu; chốt ngưỡng số cho script | Góp ý; chốt cột và mã lỗi cho nhật ký | Góp ý quy tắc thưa điểm và E5 | Góp ý; gán thử 2 frame tìm chỗ mơ hồ |
| 14:30–14:45 | T2 | Tạo task L1, pre-label, `r0_L1.csv` | Chọn `best_config.json` chung, gửi cả nhóm; tạo task L2, `r0_L2.csv` | Tạo task L3, `r0_L3.csv` | Tạo task L4, `r0_L4.csv` | Tạo task L5, `r0_L5.csv`; thu task ID của cả nhóm vào `session.md` |
| 14:45–15:30 | T3 | Chạy 3 lượt theo bảng 1.2 | Chạy 3 lượt | Chạy 3 lượt **và gom nhật ký thành `audit_log_r1.csv`** | Chạy 3 lượt | Chạy 3 lượt, canh giờ, kiểm đủ 20 snapshot; chạy `labkit --checkpoint round-1` |
| 15:30–16:05 | T4 | Viết **luật E1 ngược đầu** (so với xe lân cận) | **Ghép các luật vào `checks.py`**, chạy `script_eval.py` và `bev_viz.py`, viết `script_report.md` | Viết **luật E6 hộp trùng** (IoU BEV > 0,3) | Viết **luật E7 lệch tâm** (> 0,3 m) | Viết **luật E1 lệch trục** (PCA); xem cờ nhầm bằng BEV cùng TB |
| 16:05–16:25 | T5 | **Viết ≥ 3 đề xuất vào `cr_form.csv`**, xin Coach duyệt | Tự chọn điểm yếu, hành động, chỉ số và mục tiêu | **Chạy `audit_report.py`, viết `member_report_v0.md`** | Tự chọn điểm yếu, hành động, chỉ số và mục tiêu | Tự chọn điểm yếu, hành động, chỉ số và mục tiêu; kiểm cả 5 người đã chốt mục tiêu |
| 16:25–16:30 | Đổi yêu cầu | **Viết `guideline_v1.md` và changelog có mã ĐX** | **Sửa ngưỡng trong `checks.py`** theo đơn của khách | Ghi thay đổi vào báo cáo | Cập nhật tiêu chí QC theo phạm vi mới | Chạy `session.py --round 2`, ghi `session.md` |
| 16:30–17:10 | T6 | Chạy 3 lượt vòng 2 và cổng QC | Chạy 3 lượt; hỗ trợ ai gặp lỗi `checks.py`; chạy `script_eval.py --round 2` | Chạy 3 lượt; **gom `audit_log_r2.csv`**, chạy `audit_report.py` vòng 2 | Chạy 3 lượt | Chạy 3 lượt, canh giờ, kiểm đủ 15 snapshot r2; **commit để khóa bản v1** |
| 17:10–17:20 | T7 | Quét frame E5 (L1 và L2) | Kiểm mẫu cuboid của L1 và L2 | Kiểm mẫu cuboid của L3 và L4 | **Bốc mẫu ≥ 60 hộp (ghi seed), chia việc, nhập `qc5.html`, ký `decision.md`** | Quét frame E5 (L3, L4, L5) và kiểm mẫu L5; chạy `labkit --checkpoint qc` |
| 17:20–17:35 | T8 | Nhận xét: quy tắc nào vẫn gây lỗi | Nhận xét: luật nào lẽ ra đã bắt được lỗi | Nhận xét: lượt nào gây thêm lỗi | Nhận xét: quyết định QC5 có đúng không | **Ghi số Coach chiếu vào `gold_report.md`**, kèm 3 nhận xét có số |
| 17:35–17:55 | T9 | Slide 1: pre-label (accept/edit/delete/missed) | Slide 4: script, recall/precision | Slide 3: điểm yếu → hành động → kết quả | Slide 5: quyết định và bài học từ Gold | Slide 2: sơ đồ dây chuyền; **ghép `present.pdf`** |
| 17:55–18:00 | Exit ticket | Tự làm | Tự làm | Tự làm | Tự làm | Tự làm |
| Sau buổi | Nộp | Rà guideline | Rà `script_report.md` | **Viết `member_report_v1.md`** | Rà QC5 | **`labkit --checkpoint submit`**, soát tệp, commit, push, kiểm link bằng cửa sổ ẩn danh |
| Trước 23:59 | LMS | Nộp link fork | Nộp link fork | Nộp link fork | Nộp link fork | Nộp link fork và nhắc cả nhóm |

### 1.4 Ai chịu trách nhiệm tệp nào

| Tệp trong `ket-qua/` | Người làm chính | Người rà lại |
| --- | :-: | :-: |
| `TEAM.md`, `session.md`, `schedule.csv`, `schedule_r2.csv` | TE | TC |
| `guideline_v0.md`, `guideline_v1.md`, `cr_form.csv` | TA | TD |
| `snapshots/r0_Lk.csv`, `r1_Lk_*.csv`, `r2_Lk_*.csv` | Người ngồi máy ở lượt đó | TE kiểm đủ tệp |
| `audit_log_r1.csv`, `audit_log_r2.csv` | TC (gom từ K1, K2) | TA |
| `checks.py`, `script_report.md` | TB (mỗi người viết 1 luật) | TE |
| `member_report_v0.md`, `member_report_v1.md` | TC (mỗi người tự điền dòng của mình) | TD |
| `qc5.csv`, `qc5-frames.csv`, `decision.md` | TD | TB |
| `gold_report.md` | TE | TC |
| `present.pdf` (5 slide) | TE ghép, mỗi người làm 1 slide | Cả nhóm |

### 1.5 Mỗi người tự chịu trách nhiệm về

- Snapshot của **mọi lượt mình ngồi máy** (vòng 1 có 3 tệp, vòng 2 có 3 tệp), đúng tên tệp.
- Dòng nhật ký của **mọi lượt mình làm K1 hoặc K2**: đủ cột, có mã lỗi, mức và bằng chứng kèm Rule ID.
- **Một chỉ số cá nhân** và mục tiêu, chốt trước 16:30 rồi đo lại sau vòng 2 (điểm cải thiện là trung bình của cả 5 người, nên thiếu một người là cả nhóm mất điểm).
- **Một luật script** và **một slide**.
- Exit ticket và nộp link fork lên LMS.

---

## 2. Chuẩn bị trước buổi (mỗi người tự làm)

### 2.1 Repo
1. **TE** fork repo Student gốc, để fork ở chế độ **Public**, đặt tên theo mẫu `K5-<Level>-DAY24-Nhom99-CuboidChain` (ví dụ `K5-L2B-DAY24-Nhom99-CuboidChain`, hỏi lại Coach mã Level). Sau đó mời các thành viên làm collaborator.
2. Mỗi người clone **từ fork của nhóm** và mở terminal ở thư mục gốc repo.
3. Dùng **Python 3.11 trở lên**.

### 2.2 CVAT và SDK
1. Bật CVAT local đã cài ở Day 12–13 (`http://localhost:8080`).
2. Mở `http://localhost:8080/api/server/about` và đọc trường `version` (cần bản 2.x, từ 2.83 trở lên).
3. Cài SDK có cùng hai số đầu phiên bản với CVAT. Ví dụ với CVAT 2.83.0:

```powershell
python -m pip install -r requirements.txt "cvat-sdk==2.83.0"
```

```powershell
python -c "from importlib.metadata import version; print(version('cvat-sdk'))"
```

   Nếu PyPI không có đúng bản vá thì dùng `"cvat-sdk==2.83.*"`. Nếu repo Day 14 dùng môi trường Python khác, cài SDK **cùng phiên bản** vào cả môi trường đó.

### 2.3 Dữ liệu và kiểm tra setup
1. Giải nén ZIP Data-VF Coach phát vào `data/` (hoặc ra ngoài repo).
2. Kiểm tra môi trường Day 14: chạy `python scripts/pp_selftest.py --data <Data-VF>` trong repo Day 14 và phải thấy in **TẤT CẢ OK**.
3. Chạy lệnh kiểm tra setup trong repo Day 24 (lệnh sẽ hỏi mật khẩu CVAT):

```powershell
python check_setup.py --cvat-url http://localhost:8080 --cvat-user TEN_DANG_NHAP --data-vf "DUONG_DAN_DATA_VF"
```

   Khi thấy **Sẵn sàng** là xong. Nếu API task báo lỗi, đợi CVAT khởi động xong rồi chạy lại.
4. Mang theo file `best_config.json` tốt nhất của mình từ Day 14 (nếu có).
5. Tuỳ chọn: làm bài nhập môn bằng ảnh `docs/lab/nhap-mon-day-24.html` (25–35 phút) để quen cách nhìn hướng, đáy và kích thước hộp.

---

### 2.4 Dùng lại được gì từ Day 13 và Day 14?

| Thứ đã có | Dùng lại? | Cách dùng ở Day 24 |
| --- | :-: | --- |
| **Data-VF** (Day 13: `data/Data-VF`, gồm `sequence_01`–`sequence_05`, mỗi sequence 60 frame) | ✅ Có | Truyền thẳng vào `--data-vf "D:\project\AIthucchien\K5-L23-Day13-...-PointCloud-Cuboid\data\Data-VF"`. Nếu Coach phát ZIP Day 24 mới thì dùng ZIP mới. |
| **Repo Day 14** (`pp_prelabel.py`, `vf_cvat.py`, `.venv`) | ✅ Có | Đây chính là công cụ để tạo task và pre-label ở T2. Nhớ cài `cvat-sdk==2.83.0` vào `.venv` của Day 14. |
| **`best_config.json` Day 14** (`d14_<MSSV>/best_config.json`) | ✅ Có | Dùng cho `--config` ở T2. Cả nhóm chọn **một** config chung, là config có chi phí sửa thấp nhất. |
| **Guideline Day 13** (`docs/GUIDELINE.md`, Bảng 4.3 kích thước) | ✅ Có | Làm nền để viết `guideline_v0.md`, nhưng phải rút gọn còn 1 trang với ≥ 5 Rule ID đo được. |
| **Nhãn tay Day 13** (`submission/D13-*-bangA.csv`) | ❌ Không | Không nạp vào CVAT và không dùng làm `r0`. Day 24 bắt buộc `r0` là **pre-label PointPillars chưa sửa**, sau đó mới sửa qua dây chuyền T → K1 → K2. Nạp nhãn có sẵn sẽ làm hỏng số đo chi phí sửa và audit, đồng thời vi phạm "chỉ dùng file và task Coach cấp". |
| **`pred_*.json`, `ref_*.json`, task CVAT Day 14** | ❌ Không | Các file và task này dùng frame khác. Day 24 cần task mới, mỗi task đúng 6 frame theo `schedule.csv`. |

**Lưu ý chọn frame:** danh sách trong `local/frames.txt` đã **tránh các frame từng gán ở Day 13 và Day 14**, để không ai sửa theo trí nhớ. Mã `sSSfII` có `SS` từ 01 đến 05 và `II` từ 00 đến 59 (**không có `s00`**).

---

## 3. Bảng mã lỗi chung (cả nhóm phải thuộc)

| Mã | Lỗi | Cách nhận ra | Mức |
| --- | --- | --- | --- |
| **E1** | Sai hướng | Yaw lệch **> 90°** là ngược đầu, mức **nặng**. Lệch 30°–90° là lệch hướng, mức **chính**. Xem ảnh camera để phân biệt đầu và đuôi xe (đèn hậu nằm ở đuôi). | nặng / chính |
| **E2** | Sai đáy z | Đáy hộp lơ lửng hoặc chìm quá **0,3 m** so với mặt đường | chính |
| **E3** | Sai kích thước | Dài, rộng hoặc cao lệch quá **15%**, hoặc nằm ngoài khoảng Bảng 4.3 | chính |
| **E4** | Sai lớp | Nhầm Car/Truck, Bus/Truck. Nhầm Pedestrian ↔ Cyclist là **nặng** | nặng / chính |
| **E5** | Thiếu vật | Có vật đủ điểm trong 50 m nhưng không có hộp. **≤ 30 m là nặng**, trên 30 m là chính | nặng / chính |
| **E6** | Hộp ma | Hộp không bao vật thật (ít điểm, trùng đất, tường, cây) | chính |
| **E7** | Lệch tâm | Tâm lệch rõ khỏi cụm điểm (thường > 0,3 m) | chính |
| **E8** | Sai cờ che khuất | Bật/tắt `occluded` sai quy tắc 15–20% của Day 13 | nhẹ |

Nhóm được thêm tối đa 2 mã riêng (E9, E10) ở T1, mỗi mã phải có tiêu chí và mức.
Cách ghi trong CSV: `muc` là `nang` / `chinh` / `nhe`; `da_sua` là `co` / `khong`; `nguon_loi` là `T` / `K1` / `PL`.

### Thao tác sửa nhanh trên CVAT 3D
- **Xoay (Top view):** nhấn giữ chấm xanh bên ngoài hộp, kéo theo cung tròn, rồi so mũi tên hướng với ảnh camera.
- **Hạ hoặc nâng (Side view):** nhấn giữ **bên trong lòng hộp** rồi kéo thẳng xuống. **Không kéo riêng cạnh đáy** vì làm vậy sẽ đổi chiều cao.
- **Nới kích thước (Front view):** kéo chấm đỏ ở góc. Mép đối diện đứng yên nên tâm sẽ dịch theo, cần kiểm lại cả hai mép.
- Hộp sai vị trí nhưng đúng kích thước: **dời cả hộp**, không nới cạnh.
- Dùng cuboid loại **Shape** (không dùng track).

---

## 4. Lịch 240 phút và việc cần làm ở từng chặng

| Giờ | Chặng | Đầu ra phải có |
| --- | --- | --- |
| 14:00–14:10 | Điểm danh, phân phần việc | `session.md`, `schedule.csv` |
| 14:10–14:30 | **T1** Guideline v0 | `guideline_v0.md` |
| 14:30–14:45 | **T2** Pre-label | Task CVAT có hộp, `r0_L<n>.csv` |
| 14:45–15:30 | **T3** Vòng 1 (3 lượt × 15′) | `r1_L<n>_T/K1/K2.csv`, `audit_log_r1.csv` |
| 15:30–16:05 | **T4** Sprint script | `checks.py`, `script_report.md` |
| 16:05–16:25 | **T5** Báo cáo điểm yếu, đề xuất | `member_report_v0.md`, `cr_form.csv` |
| 16:25–16:30 | Đơn đổi yêu cầu, lịch v2 | `guideline_v1.md`, `schedule_r2.csv` |
| 16:30–17:10 | **T6** Vòng 2 có cổng QC | `r2_L<n>_T/K1/K2.csv`, `audit_log_r2.csv` |
| 17:10–17:20 | **T7** Phiếu QC 5 | `qc5.csv`, `qc5-frames.csv`, `decision.md` |
| 17:20–17:35 | **T8** Coach mở Gold | `gold_report.md` |
| 17:35–17:55 | **T9** Trình bày 5 slide | `present.pdf` |
| 17:55–18:00 | Exit ticket cá nhân | 3 câu trắc nghiệm |

Nếu nhóm tự canh giờ, mở đồng hồ `docs/lab/timer-lab-24.html`.

> Tất cả lệnh bên dưới chạy ở **thư mục gốc repo Day 24** (trừ khi ghi là repo Day 14).
> Nhớ thay `TEN_DANG_NHAP`, `DUONG_DAN_DATA_VF`, task ID (ví dụ `123`) và bí danh bằng giá trị thật. Đường dẫn có dấu cách thì đặt trong `"..."`.

---

### 4.1 Điểm danh và chia lượt (14:00–14:10)

1. Nhận từ Coach: **mã nhóm, SEED, danh sách frame**.
2. Lưu danh sách frame vào `local/frames.txt`, mỗi dòng một mã dạng `s03f17`, **giữ đúng thứ tự Coach giao**.
3. Tạo lịch vòng 1 (nhóm 5 người):

```powershell
python scripts/session.py local/frames.txt TA TB TC TD TE --out ket-qua/schedule.csv
```

4. Chép **SHA256** in trên terminal vào `ket-qua/session.md`. File này cần có: mã nhóm, SEED, SHA256, bí danh và số thứ tự của từng thành viên, vai phụ trách, bảng phần việc (lat, frames, T, K1, K2).
5. Điền `TEAM.md` rồi sau đó **chép một bản vào `ket-qua/TEAM.md`** (labkit sẽ kiểm tệp này).

✅ **Xong khi:** mỗi người biết ở lượt 1, 2, 3 mình làm phần việc nào.

---

### 4.2 T1 · Guideline v0 (14:10–14:30) do Guideline owner dẫn

Viết `ket-qua/guideline_v0.md`, **tối đa 1 trang**:
- 5 lớp cố định.
- **≥ 5 quy tắc có Rule ID** dạng `[R-N99-01]`… cho các chủ đề: che khuất, thưa điểm, hướng đầu xe, đáy chạm đường, ranh giới Car/Truck (bán tải, van).
- Mỗi quy tắc phải **đo được**, ví dụ "khoảng hở đáy ≤ 0,3 m". Không viết kiểu "vẽ cho đẹp".
- Bảng mã lỗi E1–E8 đã chốt, thêm E9/E10 nếu cần.
- Gán thử 2 frame để tìm chỗ còn mơ hồ.

Ví dụ khung:

```markdown
# Guideline v0 · Nhóm 99
Phạm vi: tâm hộp trong 50 m. Lớp: Car, Truck, Bus, Cyclist, Pedestrian. Cuboid Shape.
- [R-N99-01] Hướng đầu: mũi tên chỉ đầu xe, xác nhận bằng camera; xe đỗ theo đầu xe. Lệch ≤ 30°.
- [R-N99-02] Đáy: đáy hộp cách hàng điểm mặt đường ≤ 0,3 m (kiểm ở Side view).
- [R-N99-03] Kích thước: l/w/h trong khoảng Bảng 4.3 ± 15%; vật bị che thì vẽ theo kích thước thật ước lượng.
- [R-N99-04] Thưa điểm: gán nếu ≥ 5 điểm LiDAR hoặc thấy rõ trên camera trong 50 m.
- [R-N99-05] Car/Truck: bán tải, van dài ≤ 5,3 m là Car; xe có thùng hàng tách rời hoặc dài hơn là Truck.
- [R-N99-06] Che khuất: occluded = 1 khi bị che ≥ 15–20% (theo Day 13).
Mã lỗi: E1–E8 như bảng chung.
```

---

### 4.3 T2 · Tạo task và pre-label (14:30–14:45) mỗi người làm trên phần việc mình là tác giả

**Bước 1: Chọn config chung.** Cả nhóm dùng chung một `best_config.json`, là config có chi phí sửa thấp nhất (so bằng `pp_compare` trên 1 frame). Nếu không ai có thì dùng config mặc định.

**Bước 2: Tạo task CVAT 3D** (nếu Coach chưa tạo sẵn). Lấy 6 mã frame ở cột `frames` của phần việc mình trong `schedule.csv`, ghi mỗi mã một dòng vào `frames_L1.txt` trong **repo Day 14**, rồi chạy trong repo Day 14:

```powershell
python scripts/vf_cvat.py prelabel --student DAY24-NHOM99-L1 --task A --data "DUONG_DAN_DATA_VF" --frames frames_L1.txt --host http://localhost:8080 --user TEN_DANG_NHAP
```

Lấy **task ID** từ URL in ra. Mở job và kiểm đủ 6 frame và có ảnh camera.

**Bước 3: Chạy PointPillars** (trong repo Day 14):

```powershell
python scripts/pp_prelabel.py --data "DUONG_DAN_DATA_VF" --frames frames_L1.txt --out local/pp_L1.json --config best_config.json
```

**Bước 4:** Chép `pp_L1.json` sang `local/pp_L1.json` của repo Day 24, rồi chạy trong repo Day 24:

```powershell
python scripts/prelabel.py to-csv local/pp_L1.json --out local/pre_L1.csv
```

```powershell
python scripts/prelabel.py push local/pre_L1.csv --host http://localhost:8080 --user TEN_DANG_NHAP --task 123
```

```powershell
python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task 123 --out ket-qua/snapshots/r0_L1.csv
```

- Task phải **trống** trước khi push. Nếu Coach đã nạp sẵn pre-label thì chỉ chạy lệnh `export_snapshot.py`.
- `r0_L<n>.csv` là bản pre-label gốc, **không được sửa**.
- Ghi task ID của từng phần việc vào `session.md`.

✅ **Xong khi:** mọi phần việc mở được trên CVAT và có cuboid, đã có `r0_L1.csv` … `r0_LN.csv`.

---

### 4.4 T3 · Dây chuyền vòng 1 (14:45–15:30, 3 lượt × 15′)

| Lượt | Ai | Làm gì | Xuất snapshot |
| --- | --- | --- | --- |
| 1 | **T** (máy mình) | Sửa pre-label theo guideline v0: xoá hộp ma, thêm hộp thiếu, chỉnh hướng, đáy, kích thước, lớp | `r1_L<k>_T.csv` |
| 2 | **K1** (sang máy T) | Kiểm từng hộp bằng 4 view và camera, sửa hộp sai, **ghi mỗi lỗi thành một dòng nhật ký** | `r1_L<k>_K1.csv` |
| 3 | **K2** (sang máy T) | Kiểm lại cả T và K1, **phải bắt cả lỗi do K1 làm hỏng**. Ghi `nguon_loi` = T / K1 / PL | `r1_L<k>_K2.csv` |

Lệnh xuất snapshot sau mỗi lượt (đổi đuôi tên tệp theo lượt):

```powershell
python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task 123 --out ket-qua/snapshots/r1_L1_T.csv
```

> ⚠️ **Lưu trên CVAT, xuất snapshot ngay, rồi mới chuyền người.** Quên xuất là mất dữ liệu đo.

**Nhật ký** `ket-qua/audit_log_r1.csv` (chép header từ `templates/audit_log_r1.csv`):

```csv
round,lat,frame,box_id,class,tac_gia,nguoi_kiem,luot,ma_loi,muc,da_sua,nguon_loi,ghi_chu
1,L1,s01f12,7,Car,TA,TB,2,E2,chinh,co,T,đáy cao hơn mặt đường 0,45 m ở Side view [R-N99-02]
1,L1,s01f12,9,Cyclist,TA,TB,2,E1,nang,co,PL,ngược đầu so với camera trước
1,L1,s01f15,3,Truck,TA,TC,3,E3,chinh,co,K1,K1 kéo dài 7,2 m; thực tế khoảng 5,8 m
```

- `box_id` phải là **ID của hộp trong snapshot** của lượt trước đó (lượt 2 nối với `_T`, lượt 3 nối với `_K1`).
- Ghi nhật ký **ngay khi kiểm**. Cột `ghi_chu` ghi bằng chứng ngắn kèm Rule ID.
- K2 không được để nhật ký trống: phải soi lại ít nhất 3 hộp.
- Audit lead gom dòng của mọi người vào một file.

Kiểm tra mốc vòng 1:

```powershell
python -m labkit --checkpoint round-1
```

Tuỳ chọn, xem chi phí sửa từ pre-label đến bản cuối:

```powershell
python scripts/prelabel.py cost ket-qua/snapshots/r0_L1.csv ket-qua/snapshots/r1_L1_K2.csv
```

---

### 4.5 T4 · Sprint script (15:30–16:05) do Script lead dẫn, cả nhóm chia nhau viết luật

1. Chép starter:

```powershell
Copy-Item scripts/checks_starter.py ket-qua/checks.py
```

2. Starter có sẵn 3 luật: `rule_day` (E2), `rule_size` (E3), `rule_pts` (E6). **Viết thêm ≥ 3 hàm `rule_*`** (tổng ≥ 6), dựa vào các mã lỗi hay gặp trong nhật ký. Mỗi hàm nhận `(box, ctx)` và trả về danh sách mã lỗi. Gợi ý:
   - **E1 ngược đầu:** yaw ngược với các xe cùng làn hoặc cùng nhóm (dùng `ctx.neighbors(box, r)`).
   - **E1 lệch trục:** hướng hộp lệch với trục chính của cụm điểm (dùng PCA trên `ctx.points_in_box(box)`).
   - **E6 hộp trùng:** hai hộp chồng nhau với IoU BEV > 0,3.
   - **E6 hộp ma:** ít điểm và nằm sát mặt đất.
   - **E7 lệch tâm:** tâm hộp lệch > 0,3 m so với trọng tâm điểm trong hộp.
   - Lưu ý: Bus của VF rộng khoảng 2,90 m nên `rule_size` dễ gắn cờ nhầm. Có thể nới ngưỡng riêng cho Bus và ghi lại trong báo cáo.

   Khung mẫu:

```python
def rule_lech_tam(box, ctx):
    pts = ctx.points_in_box(box)
    if len(pts) < 10:
        return []
    cx, cy = pts[:, 0].mean(), pts[:, 1].mean()
    return ["E7"] if math.hypot(cx - box["x"], cy - box["y"]) > 0.3 else []
```

3. Chạy thử trên một snapshot:

```powershell
python ket-qua/checks.py ket-qua/snapshots/r1_L1_T.csv --data-vf "DUONG_DAN_DATA_VF" --out ket-qua/flags.csv
```

4. Đo recall và precision. Lệnh này tự chạy trên **snapshot `_T` và `_K1`** của mọi phần việc. **Không đo trên `_K2`**, vì ở đó lỗi đã được sửa nên recall gần 0.

```powershell
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "DUONG_DAN_DATA_VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
```

5. Với các cờ `khop_audit=0`, mở ảnh BEV để xem đó là cờ nhầm hay lỗi mà người kiểm bỏ sót (ảnh BEV **chỉ xem trên máy, không commit**):

```powershell
python scripts/bev_viz.py ket-qua/flags_eval_r1.csv --snapshot ket-qua/snapshots/r1_L1_T.csv --data-vf "DUONG_DAN_DATA_VF" --checks ket-qua/checks.py --out ket-qua/bev/r1_L1_T
```

6. Viết `ket-qua/script_report.md` gồm:
   - Recall và precision **theo mã lỗi**, số cờ và precision **theo luật**, ghi **tử số / mẫu số** (ví dụ `recall E2 = 4/6 = 0,67`).
   - Nếu mẫu số bằng 0 thì giữ `null` và giải thích lý do.
   - Tối đa 3 ví dụ cờ đúng và 2 ví dụ cờ nhầm (frame, box_id, lý do).
   - Mỗi luật mới cần ≥ 1 ví dụ bắt đúng. Nếu không có ca thật thì dùng ca tự tạo và **ghi riêng, không tính vào số đo**.
   - Nhận xét luật nào bắt tốt, luật nào cờ nhầm và vì sao (điểm chấm dựa vào phần này, không dựa vào độ dài code).

---

### 4.6 T5 · Báo cáo điểm yếu và đề xuất đổi quy tắc (16:05–16:25)

1. Audit lead chạy:

```powershell
python scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv --out ket-qua/audit_report_r1.json
```

   Kết quả có 2 bảng: (a) mã lỗi × tác giả, (b) lỗi bị bỏ lọt hoặc gây thêm × người kiểm.

2. Viết `ket-qua/member_report_v0.md`:

```markdown
# Báo cáo điểm yếu v0 · Nhóm 99
Nguồn: audit_log_r1.csv (<số> dòng, <số> lỗi tìm thấy sau lượt 3)
## Bảng 1 · Mã lỗi × tác giả
| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (K1 bỏ, K2 mới bắt)
| Người kiểm | E1 | E2 | ... | Tổng bỏ lọt | Gây thêm |
## Mỗi người một điểm yếu, một hành động
| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra |
| TB | E2 chiếm 5/11 lỗi phần L2 | Kiểm z đáy ở Side view trước khi lưu mọi hộp | E2/10 hộp: 4,5 → mục tiêu 2,0 |
## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi
| Mã lỗi | Số lần | Quy tắc gây ra | Mã đề xuất |
## Lưu ý
Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng.
```

   > **Quan trọng cho 7 điểm cải thiện:** mỗi người **chốt trước vòng 2** một chỉ số, giá trị ở vòng 1 và mục tiêu, dùng cơ sở so sánh cố định (ví dụ *số lỗi trên 10 hộp*). Cách tính: `(số vòng 2 − số vòng 1) / (mục tiêu − số vòng 1)`, giới hạn trong khoảng 0–1.
   > Viết đúng kiểu: "TB hay sai E2 ở xe xa". **Không** viết "TB làm tệ nhất".

3. Guideline owner điền **≥ 3 đề xuất** vào `ket-qua/cr_form.csv` (header lấy từ `templates/cr_form.csv`):

```csv
de_xuat_id,rule_id,clip_frame,quy_tac_hien_tai,de_nghi,bang_chung,trang_thai,nguoi_duyet
ĐX-01,R-N99-02,s03f09 #14,"Đáy cách mặt đường ≤ 0,3 m","Khi xe ở xa > 30 m, thì đáy hộp phải đặt theo hàng điểm nền quanh xe trong bán kính 4 m, đạt sai lệch ≤ 0,2 m","E2 xuất hiện 5 lần ở 4 hộp xe xa",da_duyet,Coach
```

   Câu đề nghị theo khuôn: *"Khi <kịch bản>, thì <lớp/thuộc tính/hình học> phải <hành vi>, đạt <tiêu chí đo được>"*. Coach duyệt ít nhất 1 đề xuất. **Chỉ áp dụng đề xuất có trạng thái `da_duyet`.**

---

### 4.7 Đơn đổi yêu cầu và lịch v2 (16:25–16:30)

1. Coach công bố đơn của khách, thường là một trong hai:
   - **Đơn A:** phạm vi còn 30 m, dung sai ±5% cho Car/Truck/Bus và ±10% cho Pedestrian/Cyclist. Khi đó sửa ngưỡng `SIZES`/`size_range` trong `checks.py`.
   - **Đơn B:** Cyclist tách thành 2 hộp (người và xe).
2. Viết đề xuất cho thay đổi này, cập nhật `ket-qua/guideline_v1.md` kèm **changelog ghi mã ĐX** cho mỗi thay đổi, rồi sửa luật script tương ứng.
3. Tạo lịch vòng 2 (cùng thứ tự bí danh như vòng 1):

```powershell
python scripts/session.py local/frames.txt TA TB TC TD TE --round 2 --out ket-qua/schedule_r2.csv
```

4. Ghi thay đổi vào `session.md`.

---

### 4.8 T6 · Dây chuyền vòng 2 với cổng QC (16:30–17:10, khoảng 13′ mỗi lượt)

- Bản xuất phát là bản K2 vòng 1. Làm theo **guideline v1** và **lịch v2** (K1 và K2 đã đổi chỗ).
- **Cổng QC:** trước khi chuyền cho người kế, chạy `checks.py` trên bản vừa lưu. Phải sửa hết cờ, hoặc ghi lý do giữ lại (ví dụ "vật thưa điểm, ngoài phạm vi"). **Chưa qua cổng thì không được chuyền.**

```powershell
python ket-qua/checks.py ket-qua/snapshots/r2_L1_T.csv --data-vf "DUONG_DAN_DATA_VF" --out local/gate_r2_L1_T.csv
```

- Xuất `r2_L<k>_T.csv`, `r2_L<k>_K1.csv`, `r2_L<k>_K2.csv`.
- Nhật ký `ket-qua/audit_log_r2.csv` dùng header `templates/audit_log_r2.csv`, có **thêm cột `co_bi_script_co`** (co/khong).
- Ghi số cờ còn lại, số cờ đã xử lý và lý do.
- Đo lại:

```powershell
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "DUONG_DAN_DATA_VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
```

```powershell
python scripts/audit_report.py ket-qua/audit_log_r2.csv --schedule ket-qua/schedule_r2.csv --out ket-qua/audit_report_r2.json
```

- Mỗi người đo lại chỉ số cá nhân **trên cùng định nghĩa và cơ sở**, rồi tính mức đạt mục tiêu.
- Tập `r2_L<n>_K2.csv` là **bản nhãn v1**. Commit để khóa bản này trước QC5.

---

### 4.9 T7 · Phiếu QC 5 và quyết định (17:10–17:20) do QA lead dẫn

1. **Khóa** bộ `r2_*_K2.csv`, lịch, guideline v1 và commit.
2. **Lấy mẫu cuboid** vào `ket-qua/qc5.csv` (header từ `docs/qc5.csv`):
   - **≥ 60 hộp** khác nhau trong 50 m, **≥ 10 hộp mỗi phần việc**, **≥ 6 hộp ở frame khó** Coach chỉ định, **≥ 1 Truck/Bus** nếu có, và có cả hộp ở dải 30–50 m.
   - Bốc ngẫu nhiên trong từng nhóm mẫu và **ghi lại seed**. Mỗi hộp chỉ tính một lần, theo mức lỗi cao nhất.
   - Hộp còn mơ hồ vì đề xuất đang chờ duyệt thì ghi `ambiguous_pending=yes`.
3. **Quét frame tìm E5** vào `ket-qua/qc5-frames.csv` (header từ `docs/qc5-frames.csv`): chốt trước ≥ 1 frame mỗi phần việc, ưu tiên frame thưa hoặc không có hộp. Ghi lại frame đã xem, các phát hiện và bằng chứng.
4. Mở `docs/qc5.html`, nhập tổng, rồi áp **luật quyết định theo đúng thứ tự**:
   1. Phạm vi hoặc phiên bản chưa xác minh → **Hold**
   2. Có lỗi nặng trong mẫu, **hoặc có E5 nặng đã xác minh khi quét** → **Rework**
   3. Số liệu mâu thuẫn, ngoài phạm vi hoặc thiếu thông tin → **Hold**
   4. Chưa đủ hạn ngạch mẫu → **Hold**
   5. Lỗi chính **> 5%** số hộp đã kiểm (ví dụ 4/60) → **Rework** (3/60 vẫn đạt)
   6. Quét chưa đủ hoặc còn ca chờ phân xử → **Hold**
   7. Còn lại → **Release**
5. Lưu `ket-qua/decision.md` (hoặc `qc5.pdf`) gồm quyết định, căn cứ có số và người ký.

```powershell
python -m labkit --checkpoint qc
```

---

### 4.10 T8 · Đối chiếu Gold (17:20–17:35)

Coach chấm trên bộ v1 đã khóa và chiếu F1 theo lớp, số ca ngược đầu, sai đáy và sai kích thước, cùng các chuyển tiếp (bắt thật, gây thêm, bỏ lọt).
Viết `ket-qua/gold_report.md`: **chép lại số từ bảng Coach chiếu** (không chép file Gold) và viết **3 nhận xét có số**:
- Lỗi nào còn sót sau v1.
- Một thao tác kiểm đã gây thêm lỗi và cách phòng tránh.
- Một chỗ pre-label sai mà cả nhóm đều giữ nguyên ("đồng thuận không có nghĩa là đúng").

---

### 4.11 T9 · Trình bày 5 slide (17:35–17:55)

`ket-qua/present.pdf` gồm **đủ 5 slide**, mỗi kết luận phải có số:
1. Gói frame và pre-label: số hộp accept / edit / delete / missed trên một phần việc.
2. Dây chuyền và phân vai: sơ đồ lượt chuyền.
3. Điểm yếu → hành động → kết quả vòng 2 (số trước và sau).
4. Script: luật bắt tốt nhất, recall và precision.
5. Quyết định QC5 và một bài học rút ra từ Gold.

> Fork để Public nên slide **chỉ dùng bảng, biểu đồ, sơ đồ**. Không chèn ảnh camera, ảnh chụp CVAT hay ảnh BEV. Nếu cần minh họa thì mở CVAT local khi trình bày.

Coach có thể chỉ cho trình bày 3 slide, nhưng vẫn phải nộp đủ 5.

### 4.12 Exit ticket (17:55–18:00)

Mỗi người làm 3 câu trắc nghiệm ở mục 12 của `docs/lab-day24.html`, tối đa 7 điểm. Coach phát và thu riêng từng người.

---

## 5. Tạo `member_report_v1.md` (cuối buổi)

Lấy báo cáo v0, thêm cột **"Kết quả vòng 2"** cho từng người (số vòng 1 → số vòng 2, mục tiêu, % đạt) và **3 dòng kết luận có số**.

---

## 6. Nộp bài

### 6.1 Checklist tệp trong `ket-qua/`

```
ket-qua/
├── TEAM.md                     session.md
├── schedule.csv                schedule_r2.csv
├── guideline_v0.md             guideline_v1.md
├── audit_log_r1.csv            audit_log_r2.csv
├── cr_form.csv
├── checks.py                   script_report.md
├── member_report_v0.md         member_report_v1.md
├── qc5.csv   qc5-frames.csv    decision.md (hoặc qc5.pdf)
├── gold_report.md              present.pdf (5 slide)
└── snapshots/
    ├── r0_L<n>.csv
    ├── r1_L<n>_T.csv  r1_L<n>_K1.csv  r1_L<n>_K2.csv
    └── r2_L<n>_T.csv  r2_L<n>_K1.csv  r2_L<n>_K2.csv
```

### 6.2 Kiểm tra lần cuối và commit

```powershell
python -m labkit --checkpoint submit
```

```powershell
git add -- ket-qua/
```

```powershell
git diff --cached --name-only
```

- Đọc kỹ danh sách. Nếu thấy Gold, dữ liệu VF, ảnh BEV hoặc tệp minh chứng riêng thì gỡ ra khỏi danh sách commit:

```powershell
git restore --staged -- "ket-qua/ten tep can bo.csv"
```

- Commit rồi push lên fork của nhóm:

```powershell
git commit -m "Day24 Nhom99: ho so nop bai"
```

```powershell
git push
```

### 6.3 Nộp LMS
- **Mỗi thành viên** nộp URL trang chính của fork lên LMS.
- Mở link bằng **cửa sổ ẩn danh** để chắc chắn ai cũng xem được.
- Hạn mặc định là **23:59 (giờ Việt Nam) ngày lab**, trừ khi LMS ghi khác. Coach chấm theo commit cuối cùng trước hạn.

---

## 7. Cách chấm (100 điểm)

| Tiêu chí | Điểm | Cần có |
| --- | ---: | --- |
| Guideline v0 → v1 | 10 | v0 ≤ 1 trang, ≥ 5 Rule ID đo được; changelog v1 ghi mã ĐX đã duyệt |
| Nhật ký và mã lỗi | 12 | 2 vòng đủ cột, ≥ 90% dòng có mã lỗi, mức và bằng chứng |
| Sprint script và cổng QC | 15 | ≥ 6 luật, recall/precision có tử/mẫu số, minh họa luật mới, dùng cổng QC ở vòng 2 |
| Điểm yếu và cải thiện | 15 | 8 điểm cho điểm yếu có số và hành động; 7 điểm cho mức đạt mục tiêu |
| Nghiệm thu QC 5 | 10 | Đủ hạn ngạch, có nhật ký quét frame, quyết định khớp bản v1 |
| Đối chiếu Gold | 23 | F1 theo lớp (15), ca ngược đầu (4), đáy và kích thước (4) |
| Trình bày | 8 | 5 slide, kết luận có số |
| Exit ticket | 7 | Cá nhân |

**Bị trừ điểm:** kết luận không có số (−5 mỗi câu, tối đa −10), đổi quy tắc ngoài quy trình (−5), xếp hạng người kiểm (−5).
**Gold (23 điểm) là phần nặng nhất.** Ưu tiên: **không để hộp ngược đầu** (từ 3 ca trở lên là mất trọn 4 điểm), đáy ≤ 0,2 m, kích thước ≤ 15%, không bỏ sót vật và không để hộp ma.

---

## 8. Lỗi hay gặp

| Vấn đề | Cách tránh |
| --- | --- |
| Nhật ký lượt 3 trống | K2 phải kiểm cả lỗi do K1 gây ra, soi lại ít nhất 3 hộp |
| Sửa theo cảm tính | Mỗi dòng nhật ký phải kèm Rule ID hoặc tiêu chí đo được |
| Script gắn cờ gần hết Bus | Nới dung sai riêng cho Bus (rộng khoảng 2,90 m) và ghi vào `script_report.md` |
| Thiếu hoặc sai tên snapshot | Xuất ngay sau mỗi lượt và kiểm bằng `python -m labkit` |
| Ngược đầu ở xe đỗ | Luôn đối chiếu camera; xe đứng yên thì lấy hướng theo đầu xe |
| Đo recall trên `_K2` | Chỉ đo trên `_T` và `_K1`, dùng `script_eval.py` |
| CVAT chậm hoặc crash | Mỗi task chỉ 6 frame, dùng cấu hình lowspec của Day 13, ngồi ghép đôi |
| Commit nhầm dữ liệu | Luôn chạy `git diff --cached --name-only` trước khi commit |

---

## 9. Ôn trước exit ticket (bài cá nhân, tự làm)

Nắm chắc ba ý sau: ngưỡng yaw của E1 (30° và 90°); cách phân loại chuyển tiếp **bắt thật / gây thêm / bỏ lọt** khi đối chiếu Gold; và vì sao "đồng thuận cao" không có nghĩa là "đúng".

Chúc cả nhóm làm tốt! 🚗📦
