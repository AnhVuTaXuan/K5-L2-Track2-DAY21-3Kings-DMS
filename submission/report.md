# Báo cáo Lab Day 21 — DMS Annotation & Quality Control

* **Nhóm:** 3Kings (Gói dữ liệu: `day21-g01`, `driver_id = drv-g01`)
* **Thành viên:**
  * Tạ Xuân Anh Vũ — MSV: `2A202603173` (Annotator A — `c1`, Nhóm trưởng)
  * Trần Anh Văn — MSV: `2A202603058` (Annotator B — `c2`, Overlap `c1-r2`, Reviewer)
  * Đinh Hữu Minh — MSV: `2A202603129` (Annotator C — `c3`, Data Engineer, Tổng hợp QC)
* **Quyết định QC hiện tại:** **`Hold`** (đủ dữ liệu `before`, `after`, `overlap` và báo cáo đối chứng; giữ trạng thái `Hold` do còn các ca phân xử ngữ nghĩa và kiểm tra vị trí chi tiết chưa ký chốt hoàn toàn).

---

## 1. Dữ liệu và quy trình thực hiện

Gói `day21-g01` gồm 3 clip mô phỏng trong cabin xe (`g01-c1`, `g01-c2`, `g01-c3`), mỗi clip dài 480 frame ở tốc độ 30 fps (16 giây), kèm 12 ảnh landmark (9 ảnh tổng hợp và 3 ảnh khuôn mặt thật từ dataset LaPa). Toàn bộ dữ liệu tuân thủ schema `dms-lab-v1.1` (track `face_state`, 7 cụm skeleton / 50 điểm ID `0–49` gom chung một `group_id` với box `face`).

Các thành viên gán nhãn độc lập trên CVAT theo từng clip (`c1`, `c2`, `c3`), đồng thời bản `c1-r2` được gán độc lập hoàn toàn với `c1` (chỉ gồm video `c1` và 3 ảnh tổng hợp) để đo mức độ đồng thuận giữa hai annotator. Toàn bộ 14 file ZIP xuất ra đều ở dạng annotations-only, đã xóa sạch trường `owner`/`assignee` trước khi chuẩn hóa và lưu vào repo.

---

## 2. Tổng hợp các ca khó tiêu biểu

| Clip | Ca khó / Tình huống | Cách xử lý và bằng chứng |
|---|---|---|
| **`c1`** | Mắt nhắm liên tục (`18–33`, `278–293`) | Đều dài `16` frame (`> 0,5 s` ở 30 fps) → đặt `eye = closed`, bật `eyes_closed_event = true` và trả `false` tại `end + 1`. |
| **`c1`** | Ngáp `71–109` vs `331–359` | Đoạn `71–109` dài `39` frame (≥ 30) → `yawn_event = true`; đoạn `331–359` dài `29` frame (thiếu 1 frame so với ngưỡng 30) → giữ `yawn_event = false`. |
| **`c1`** | Bất đối xứng mắt (`140–147`) | Một mắt nhắm, một mắt mở → đặt `eye = unknown`, `review_reason = asymmetric`, bật `can_review`. |
| **`c1`** | Sự kiện chạm biên cuối (`468–479`) | Dài `12` frame đến hết clip → đặt `eyes_closed_event = true`, `review_reason = partial_event` (công cụ ghi nhận `pending`). |
| **`c1r`** | Ảnh thật LaPa quay nghiêng | Chỉ gán khuôn mặt tại tâm `(336, 348)` px; các điểm bên phải bị góc nghiêng che đặt `occluded` theo đối xứng khuôn mặt. |
| **`c3`** | Mắt nhắm `15–29` (15 frame) | Đúng `0,5 s` (chưa vượt ngưỡng `> 0,5 s` tức ≥ 16 frame) → gán state `closed`, không bật `eyes_closed_event`. |
| **`c3`** | Khẩu trang (`70–99`, `349–381`) & Kính râm (`217–246`) | Gán `occluded`/`unknown` kèm `review_reason = occlusion`; ảnh `95` và `217` giữ đủ ID điểm bị che kín ở trạng thái `outside` kèm `visibility_reason` (`mask`, `sunglasses`). |
| **`c3`** | Tay che mắt trái (`164–177`, ảnh `170`) | Giữ 8 điểm mắt trái ở `occluded` + `hand` dựa trên ngữ cảnh frame `150–160` và `178–200`; reviewer xác nhận cờ `VISIBILITY_MIN` là `false_positive`. |
| **`c3r`** | Lông mày trên ảnh thật LaPa | Sau khi review xác nhận thiếu căn cứ ước lượng do tóc/góc nhìn, đã cập nhật `p0–p9` từ `occluded` sang `outside` + `hair` và xuất lại bản `after`. |

---

## 3. Số liệu kiểm tra trước và sau (`Before` → `After`)

| Chỉ tiêu toàn nhóm | Before | After |
|---|---:|---:|
| Số file ZIP (`state` + `landmark`) | 6 | 6 |
| Tổng số frame / ảnh-face / điểm landmark | 1.440 / 12 / 600 | 1.440 / 12 / 600 |
| Số issue chuẩn hóa (`normalize`) | 0 | 0 |
| Checker (`blocker` / `error` / `review`) | 0 / 0 / 7 | 0 / 0 / 4 |
| Event dương / `pending` | 4 / 1 | 4 / 1 |

Ba cờ `review` được xử lý sạch giữa `before` và `after`:
1. **`UNKNOWN_NO_REASON` tại `c1` frame `193–194`:** đã bổ sung `review_reason = occlusion` và bật `can_review` (giảm từ `2/2` lỗi xuống `0/2`).
2. **Hai cờ `VISIBILITY_MIN` ở `c3r` (`p0–p9`):** đã chuyển sang `outside` + `visibility_reason = hair` (giảm từ `10/10` điểm lỗi xuống `0/10`).

Bốn cờ `review` còn lại trong `reports/after` đều là cờ hợp lệ có căn cứ: `partial_event` ở cuối clip `c1` (`468–479`), `VISIBILITY_MIN` ở mắt trái bị tay che (`c3` ảnh `170` — đã đánh dấu `false_positive`), và 2 cờ `VISIBILITY_MIN` ở ảnh nghiêng `c1r`.

Trên mẫu kiểm toán theo dõi lỗi (`qc/qc_input_before.yaml` → `qc/qc_input_after.yaml`):
* `A_state_frames`: `2/2` (100%) → `0/2` (0%)
* `A_landmark_points`: `10/10` (100%) → `0/10` (0%)
* `B_events` (8 ca kiểm tra thời lượng/biên): `0/8` → `0/8`
* **Quyết định của `dms_lab qc`:** **`Hold`** (do còn 1 ca `critical_unresolved` trong phân xử và chưa có gold chuẩn để suy rộng tỷ lệ lỗi toàn cục).

---

## 4. Đo đồng thuận (`compare --intersect`) và Phân xử

Đối chiếu giữa bản `after` của `c1` và bản gán độc lập `c1-r2` (`qc/agreement.json`):
* **`eye_left` & `eye_right`:** đồng thuận **100%**
* **`eye` tổng hợp:** đồng thuận **100%** trên 472 frame đánh giá được
* **`mouth`:** đồng thuận **85,83%** (114/480 frame có khác biệt ít nhất một trường)
* **Sự kiện (Event):** `TP = 2`, `FP = 0`, `FN = 1`, **`F1 = 0,8`** (`pending` ở biên không tính positive)
* **Landmark:** **147/150 điểm** nằm trong ngưỡng dung sai, **`NME = 0,006754`**

---

## 5. Hạn chế và hướng cải thiện

1. **Không có ground truth (gold):** Các chỉ số `compare` chỉ phản ánh mức độ đồng thuận giữa hai annotator (`c1` và `c1-r2`), không đại diện cho độ chính xác (accuracy) tuyệt đối.
2. **Mẫu kiểm toán theo dõi lỗi có chủ đích:** Tỷ lệ giảm lỗi `100% → 0%` chỉ áp dụng trên tập mẫu lỗi đã biết trong `qc/*_audit.csv`, không suy rộng thành tỷ lệ lỗi toàn bộ 1.440 frame.
3. **Các mục cần tiếp tục phân xử:** Một số đoạn tranh chấp ngữ nghĩa (`mouth`/`yawn` ở `c1` frame `71–109` và `331–359`), 3 vị trí landmark lệch giữa `c1` và `c1-r2`, hai cụm visibility `c1r` và các mục `A7` của `c1`/`c1r` cần được rà soát bổ sung nếu nhóm chuyển từ trạng thái `Hold` sang `Release`.

**Hoàn tất phần Minh ngày 07/12/2026:** Minh đã xác nhận rà soát thủ công nhãn hiện hành của video `c3` và bốn ảnh landmark, gồm ảnh LaPa `c3r`. Hai mục `A7` của `c3`/`c3r` được cập nhật pass theo xác nhận của chủ nhãn; kết quả review trước đó được giữ trong các cột `previous_*` của phiếu QC. Nhãn và số liệu đo giữ nguyên vì không phát sinh yêu cầu sửa thêm. Phần rà soát này không thay cho quyết định phân xử các ca `c1` của nhóm.
