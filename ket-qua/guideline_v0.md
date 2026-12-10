# Guideline v0 · Nhom99 · Cuboid VF

**Phạm vi:** tâm hộp cách LiDAR ≤ 50 m (theo mặt phẳng ngang). Mỗi vật một cuboid **Shape** trên từng frame. Lớp: Car, Truck, Bus, Cyclist, Pedestrian. Trục: x sang trái, y ra sau, z lên. Yaw tính bằng radian, đo từ +x ngược chiều kim đồng hồ.

| Rule ID | Chủ đề | Quy tắc đo được | Lỗi khi vi phạm |
| --- | --- | --- | --- |
| **R-N99-01** | Hướng đầu xe | Mũi tên hộp chỉ **đầu xe**, xác nhận bằng ảnh camera (đèn pha ở đầu, đèn hậu ở đuôi). Xe đỗ cũng lấy theo đầu xe. Lệch so với hướng đúng phải ≤ 30°. | E1 (> 90° là nặng, 30–90° là chính) |
| **R-N99-02** | Đáy chạm đường | Ở Side view, đáy hộp cách hàng điểm mặt đường quanh vật ≤ 0,3 m. Khi hạ hộp thì kéo cả hộp, không kéo cạnh đáy. | E2 |
| **R-N99-03** | Kích thước | l, w, h nằm trong khoảng của bảng dưới ± 15%. Vật bị che một phần thì vẽ theo kích thước thật ước lượng từ phần nhìn thấy và camera, không co theo phần điểm nhìn thấy. | E3 |
| **R-N99-04** | Thưa điểm | Gán nhãn nếu có ≥ 5 điểm LiDAR trong hộp **hoặc** nhìn rõ trên camera, và vật ở trong 50 m. Hộp có < 5 điểm và không thấy trên camera thì xoá. | E5 nếu thiếu, E6 nếu thừa |
| **R-N99-05** | Ranh giới Car/Truck | Bán tải, van, SUV dài ≤ 5,6 m và cao ≤ 2,4 m là **Car**. Dài > 5,6 m hoặc cao > 2,4 m, hoặc có thùng hàng tách rời, là **Truck**. Dài ≥ 9 m và cao ≥ 2,8 m, chở khách, là **Bus**. | E4 |
| **R-N99-06** | Người và xe đạp | Có người ngồi trên xe đạp hoặc xe máy là **Cyclist**, một hộp bao cả người và xe. Người đi bộ hoặc dắt xe là **Pedestrian**. | E4 (nhầm Ped ↔ Cyc là nặng) |
| **R-N99-07** | Che khuất | `occluded = 1` khi vật bị che từ 15–20% trở lên ở cả LiDAR lẫn camera (quy tắc Day 13). | E8 |
| **R-N99-08** | Tâm hộp | Tâm hộp trùng tâm cụm điểm, lệch ≤ 0,3 m ở Top view. Hộp đúng kích thước nhưng sai chỗ thì dời cả hộp. | E7 |

**Kích thước tham chiếu (m, trước khi cộng dung sai ± 15%)**

| Lớp | Dài | Rộng | Cao |
| --- | --- | --- | --- |
| Car | 3,8–5,3 | 1,7–2,1 | 1,4–2,1 |
| Truck | 2,0–16,0 | 1,5–2,6 | 0,8–4,1 |
| Bus | 10,0–18,5 | 2,5–3,1 | 3,0–3,5 |
| Cyclist | 1,6–3,5 | 0,5–1,5 | 1,4–2,0 |
| Pedestrian | 0,3–0,9 | 0,3–0,9 | 0,9–1,95 |

**Mã lỗi:** dùng E1–E8 theo bảng chung của lab, chưa thêm mã riêng. Mức lỗi ghi là `nang`, `chinh` hoặc `nhe`. E5 ở ≤ 30 m là nặng, ở 30–50 m là chính.
**Ghi nhật ký:** mỗi lỗi một dòng, cột `ghi_chu` ghi số đo và Rule ID, ví dụ "đáy cao 0,45 m ở Side [R-N99-02]".
**Đổi quy tắc:** chỉ qua `cr_form.csv` và phải được duyệt.
