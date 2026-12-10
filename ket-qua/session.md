# Session · Day 24 · Nhom99

- Mã nhóm: Nhom99
- SEED: <ghi SEED Coach cấp>
- Danh sách frame: `local/frames.txt`, 30 frame, 6 frame × 5 phần việc, theo thứ tự nhóm nộp
- SHA256 danh sách frame: `276c1335c5c15a3ab6e2b46546d5acd7620d7d1edd5897405421f908a44acb36`
- Ghi chú: bản gốc có `s05f02` lặp hai lần; dòng 21 được thay bằng `s05f25` để đủ 30 frame khác nhau.
- Lịch: `schedule.csv` (vòng 1), `schedule_r2.csv` (vòng 2, giữ tác giả và frame, đổi chỗ K1/K2)

## Thành viên và vai phụ trách

| STT | Bí danh | Vai phụ trách |
| :-: | :-: | --- |
| 1 | TA | Điều phối, lịch chuyền, nộp bài |
| 2 | TB | Script lead |
| 3 | TC | Audit lead |
| 4 | TD | QA lead |
| 5 | TE | Guideline owner |

## Vòng 1

| Phần | Frame | T | K1 | K2 | Task ID CVAT |
| --- | --- | :-: | :-: | :-: | --- |
| L1 | s02f11 s02f37 s02f55 s03f23 s03f41 s03f56 | TA | TB | TC | 32 |
| L2 | s04f20 s04f37 s04f55 s05f02 s05f19 s05f43 | TB | TC | TD | 33 |
| L3 | s01f19 s01f45 s02f00 s02f35 s03f00 s03f53 | TC | TD | TE | 34 |
| L4 | s04f02 s04f36 s05f25 s05f48 s02f33 s04f56 | TD | TE | TA | 35 |
| L5 | s05f32 s01f24 s01f42 s02f13 s02f36 s03f44 | TE | TA | TB | 36 |

## Vòng 2 (16:25)

| Phần | T | K1 | K2 |
| --- | :-: | :-: | :-: |
| L1 | TA | TC | TB |
| L2 | TB | TD | TC |
| L3 | TC | TE | TD |
| L4 | TD | TA | TE |
| L5 | TE | TB | TA |

Thay đổi trước vòng 2: <ghi đơn đổi yêu cầu của Coach và mã ĐX đã duyệt>

Ghi chú: cả 5 task được tạo trên CVAT local của máy TA (task 32–36) vì các máy khác chưa chạy được CVAT; người kiểm sang máy TA để kiểm.

## Công cụ hỗ trợ và AI (khai báo)

- Trước vòng 1, nhóm review bản pre-label r0 của cả 5 phần (150 hộp bị script gắn cờ được xem bằng camera và LiDAR). Kết quả gộp thành danh sách kết luận theo hộp: 101 hộp lỗi thật, 13 cờ nhầm, 31 chưa kết luận, 5 hộp hai người review kết luận ngược nhau.
- Lượt tác giả vòng 1 dùng script `ap_sua.py` (viết với trợ giúp của AI) để áp **chỉ các sửa đã được review xác nhận**: xoá hộp ma E6, xoay 180° hộp ngược đầu E1, dời cả hộp theo khe đáy đo từ LiDAR E2 (> 0,3 m), đổi lớp E4 khi review ghi rõ lớp đích. Script chỉ sửa hộp còn nguyên như r0; hộp còn ý kiến "chưa kết luận" hoặc mâu thuẫn để tác giả tự quyết.
- Sau khi chạy script, tác giả tự kiểm trên CVAT, tự thêm vật thiếu (E5), chỉnh kích thước/tâm, bật `occluded`, rồi mới xuất `r1_Lk_T.csv`. K1 và K2 kiểm thủ công trên CVAT như quy trình lab. Log từng hộp script đã sửa: `ap_sua_log_Lk.csv` (lưu local).
- Luật `checks.py` được viết với trợ giúp của AI; cách kiểm lại: so cờ với kết luận review của người (xem `script_report.md`).
