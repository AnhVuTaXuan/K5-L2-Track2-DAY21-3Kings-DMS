# Day 21 — DMS Annotation & Quality Lab (Nhóm 3Kings · Gói g01)

Bài nộp hoàn chỉnh của **Nhóm 3Kings** cho gói dữ liệu **`day21-g01`** (`driver_id = drv-g01`). Toàn bộ dữ liệu gán nhãn gồm 3 clip (`g01-c1`, `g01-c2`, `g01-c3`), 12 ảnh landmark (9 ảnh tổng hợp + 3 ảnh thật LaPa) và bản gán độc lập `c1-r2` đã được xuất annotations-only, làm sạch thông tin cá nhân (`owner`/`assignee`), chuẩn hóa và kiểm tra chất lượng theo quy trình `dms_lab`.

## Thành viên nhóm và bảng đóng góp

| Thành viên | Mã sinh viên | Vai trò | Đóng góp |
|---|---|---|---|
| **Tạ Xuân Anh Vũ** | `2A202603173` | Nhóm trưởng / Annotator A (`c1`) | Thiết lập repo nhóm, tạo task và gán nhãn `c1` (video state + 4 ảnh landmark gồm ảnh thật LaPa), sửa lỗi `review_reason`/`can_review` tại frame `193–194` cho lượt `after`, rà soát cấu trúc bài nộp và gắn tag `day21-submission`. |
| **Trần Anh Văn** | `2A202603058` | Annotator B (`c2`) / Overlap (`c1-r2`) / Reviewer | Gán nhãn `c2` (video + 4 ảnh landmark), gán độc lập bản overlap `c1-r2` (video + 3 ảnh tổng hợp), thực hiện review các cờ trong `qc/review_log.csv` (7 dòng), lập bảng phân xử `qc/adjudication.csv` (4 ca) và điền phiếu `qc/qc_form.csv` (54 dòng). |
| **Đinh Hữu Minh** | `2A202603129` | Annotator C (`c3`) / Data Engineer / Report | Gán nhãn `c3` (video + 4 ảnh landmark), sửa visibility `p0–p9` trên ảnh LaPa `c3r` theo kết quả review và xuất lại `c3 after`; đã rà soát thủ công, xác nhận nhãn hiện hành và hoàn tất A7 của `c3`/`c3r`. Gom đủ 14 ZIP toàn nhóm, chạy pipeline `normalize`/`check`/`compare`/`qc` và tổng hợp số liệu báo cáo. |

## Phiên bản công cụ

* **Guideline:** `dms-lab-v1.1`
* **Toolkit:** `dms_lab 1.1.0`
* **CVAT:** `2.74.1` / `2.81.0` (local) và CVAT Online
* **Python:** `3.11` / `3.12` (kiểm thử: `pytest` 84 passed, 1 skipped; `demo rehearse --mode offline` PASS)

## Cấu trúc sản phẩm trong `submission/`

* `manifest/`: `clips.csv`, `frame_map.csv` (đã bỏ `task_id` cục bộ để tái lập trên mọi máy).
* `exports/before/` (6 ZIP), `exports/after/` (6 ZIP), `exports/overlap/` (2 ZIP `c1-r2`): tổng 14 file ZIP annotations-only, không chứa media hay thông tin cá nhân.
* `normalized/`: đầu ra chuẩn hóa từ 6 ZIP `after` (`1.440` frame state, `600` điểm landmark, `12` face, `0` lỗi chuẩn hóa).
* `qc/before/` & `qc/after/`: báo cáo kiểm tra tự động của cả nhóm (`0` blocker, `0` error; flag `review` giảm từ `7` xuống `4`).
* `qc/review_log.csv`, `qc/adjudication.csv`, `qc/qc_form.csv`, `qc/agreement.json`, `qc/qc_summary.json`: hồ sơ review, phân xử bất đồng, đo đồng thuận và quyết định QC (**`Hold`**).
* `qc/qc_input_before.yaml`, `qc/qc_input_after.yaml`, ba bảng `*_audit.csv` và `qc/overlap_frozen_sha256.json`: đầu vào tái lập QC, bằng chứng theo từng mẫu và hash bảo toàn bản gán độc lập.
* `report.md`: báo cáo chi tiết ca khó, số liệu trước/sau, đồng thuận và hạn chế.

## Lệnh chạy lại để tái lập kết quả

Từ thư mục gốc repo (sau khi kích hoạt `.venv` và cài `requirements.txt`):

```sh
python -m dms_lab normalize --input submission/exports/before --out work/reproduce_before --manifest submission/manifest
python -m dms_lab check --input work/reproduce_before --out reports/reproduce_before
python -m dms_lab normalize --input submission/exports/after --out work/reproduce_after --manifest submission/manifest
python -m dms_lab check --input work/reproduce_after --out reports/reproduce_after
python -m dms_lab normalize --input submission/exports/overlap --out work/reproduce_overlap --manifest submission/manifest
python -m dms_lab compare --ref work/reproduce_after --pred work/reproduce_overlap --intersect --out qc/reproduce_agreement.json
python -m dms_lab qc --input submission/qc/qc_input_after.yaml --before submission/qc/qc_input_before.yaml --out qc/reproduce_qc_summary.json
```
