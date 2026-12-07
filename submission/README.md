# Day21 — 3Kings, nhóm 21, gói g01

**BẢN NHÁP — HOLD, CHƯA ĐỦ BÀI NHÓM ĐỂ NỘP.** Đã đủ 6 ZIP before, 4 ZIP after (c1/c2) và 2 ZIP overlap c1-r2. Còn thiếu after c3 và phân xử các ca c1. `qc/qc_summary.json` là Hold tạm thời, không có tỷ lệ lỗi nhóm cuối cùng.

## Phiên bản đã dùng

- CVAT Community 2.81.0, local cổng 8090 (phiên Chrome đã đăng nhập).
- Python 3.11.7; `dms_lab` 1.1.0; guideline `dms-lab-v1.1`.
- Phần Văn: CVAT Online qua UI, Python 3.11.18, cùng toolkit/guideline; không xác minh phiên bản server Online, không tuyên bố CLI auth/preflight on đã đạt.
- Nguồn toolkit: fork `AnhVuTaXuan/K5-L2-Track2-DAY21-3Kings-DMS`; ghi commit cuối khi chốt bài.

## Trạng thái đóng góp

| Thành viên | Đóng góp |
|---|---|
| A — Vũ | Đã bàn giao c1 before/after, bổ sung đúng state before qua GitHub `e70f4d3`. Đã đối chiếu thay đổi review_reason/can_review tại193–194; checker giảm4→3 cờ review. Còn chờ reviewer chốt các ca khó. |
| B — Văn | Đã quan sát pixel, đặt state/landmark và nhập/export thật trên CVAT Online: c2 before/after (480 frame, 4 ảnh/200 điểm); overlap c1-r2 độc lập (480 frame, 3 ảnh/150 điểm). Giữ nguyên overlap trước khi đo; lập agreement, review_log 7 dòng, adjudication và phiếu QC 54 dòng. Chưa ký phân xử các ca thiếu căn cứ; nhờ chủ clip xử lý các mục còn mở. |
| C — Minh | Phần C được Codex hỗ trợ gán c3 từ quan sát pixel; đã tạo task, nhập và export thật, làm sạch ZIP, normalize/check c3; chuẩn bị workflow Data Engineer và báo cáo nháp. Cần thành viên C kiểm lại nhãn và nắm cách làm. |

Dùng mã thành viên khi chốt bản public. Bảng này phân biệt phần đã có bằng chứng với kế hoạch chưa nhận sản phẩm.

## Lệnh đã chạy với dữ liệu c3 thật

```powershell
$env:PYTHONUTF8 = '1'
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
.\.venv\Scripts\python.exe -m dms_lab prepare --manifest data/manifests/clips.csv --out data/prepared --seed 21
.\.venv\Scripts\python.exe -m dms_lab preflight --config config/lab.yaml --cvat off
.\.venv\Scripts\python.exe -m dms_lab create-tasks --clips c3
.\.venv\Scripts\python.exe -m dms_lab normalize --input exports/before --out work/minh_before
.\.venv\Scripts\python.exe -m dms_lab check --input work/minh_before --out reports/minh_before
.\.venv\Scripts\python.exe -m dms_lab qc --form-template qc/qc_form.csv
```

Hai task được tạo/nhập/export bằng UI CVAT do CLI chưa có credential. State export `CVAT for video 1.1`, landmark export `CVAT for images 1.1`; Save images tắt. Gói bàn giao chỉ dùng ZIP đã xóa giá trị owner/assignee; không chứa media. Không tuyên bố đã qua `preflight --cvat on`.

## Lệnh dùng tiếp khi đủ dữ liệu nhóm

```powershell
.\.venv\Scripts\python.exe scripts/minh_workflow.py status
.\.venv\Scripts\python.exe scripts/minh_workflow.py before
.\.venv\Scripts\python.exe scripts/minh_workflow.py after
.\.venv\Scripts\python.exe scripts/minh_workflow.py agreement
.\.venv\Scripts\python.exe scripts/minh_workflow.py qc
.\.venv\Scripts\python.exe scripts/minh_workflow.py package
```

Xem `MINH_HANDOFF.md` về lệnh ingest/làm sạch ZIP và điều kiện mỗi bước. Các lệnh nhóm dừng khi thiếu export. Khi chốt, bổ sung lệnh chính xác đã chạy cùng số liệu thật; gom đủ cấu trúc trong `SUBMISSION.md`.

## Kiểm chứng hiện tại

`prepare` và preflight offline đạt; pytest 84 passed, 1 skipped; diễn tập demo offline PASS (chỉ chứng minh pipeline fixture). Dữ liệu c3 export thật: 480 state frame, 200 điểm/4 ảnh, normalize 0 issue; check 0 blocker, 0 error, 3 cờ review visibility. Chưa có gold hoặc accuracy.

C1 nhận từ Vũ: mỗi lượt normalize 480 frame/4 ảnh/200 điểm, 0 issue. Before có4 review, after có3 review; cả hai0 blocker/0 error. Cờ UNKNOWN_NO_REASON tại193–194 đã hết sau khi review_reason đổi none→occlusion, can_review đổi false→true. Không có accuracy so gold hoặc sign-off thay Văn. Xem `qc/vu_after/RECEIPT.md` và `qc/vu_comparison/comparison.json`.

## Cập nhật phần Văn — 07/12/2026

- Before đủ nhóm: 1.440 frame, 12 ảnh/600 điểm, normalize 0 issue, checker 0 blocker/0 error/7 review; báo cáo ở `qc/before/`.
- C2 before và after: mỗi lượt 480 frame, 4 ảnh/200 điểm, normalize 0 issue, checker 0 flag. After là yêu cầu export mới từ CVAT sau tự review, không đổi nhãn vì chưa xác nhận lỗi c2; giữ before nguyên vẹn.
- Overlap đã được chốt độc lập trước khi đọc/so nhãn Vũ. `qc/agreement.json`: mắt khớp 100%; mouth 85,83%; 114/480 frame khác ít nhất một trường; event F1 0,8; landmark 147/150 điểm trong dung sai, NME 0,006754. Đây là đồng thuận với annotator, không phải accuracy. Không sửa overlap sau đo.
- Review c3: giữ mắt bị tay che ở occluded nhờ bằng chứng video trước/sau; đề nghị Minh đổi 10 điểm lông mày LaPa thiếu căn cứ ước lượng sang outside + hair. Chưa sửa CVAT của Minh, chưa tạo after c3.
- `qc/review_log.csv` ghi người thực hiện là `B - Van`. `qc/adjudication.csv` giữ các mục thiếu căn cứ ở unresolved. Phiếu QC ghi fail cho điều kiện chưa đạt; không đồng nhất fail quy trình với số lỗi annotation.
- `qc/qc_input_pending.yaml` dùng sample_n=0 cho mẫu kiểm toán nhóm cuối chưa có, không có nghĩa là không có lỗi. Quyết định Hold từ CLI có rates=null. Minh phải thay bằng mẫu số/lỗi đã xác nhận sau khi đủ after/phân xử.

Lệnh chạy lại, từ gốc repo và có gói dữ liệu tại `data/`:

```sh
python -m dms_lab normalize --input submission/exports/before --out work/group_before --manifest data/manifests
python -m dms_lab check --input work/group_before --out reports/group_before
python -m dms_lab normalize --input submission/exports/overlap --out work/van_overlap --manifest data/manifests
python -m dms_lab normalize --input submission/exports/after --out work/partial_after --manifest data/manifests
python -m dms_lab compare --ref work/partial_after --pred work/van_overlap --intersect --out qc/agreement.json
python -m dms_lab qc --input submission/qc/qc_input_pending.yaml --out qc/qc_summary.json
```

`partial_after` hiện chỉ có c1/c2; phép đo đồng thuận chỉ dùng phần c1 chung, không chứng minh đủ coverage after nhóm. Bản agreement đã lưu dùng đúng reference c1 after và overlap độc lập. Sau khi bổ sung after c3 và phân xử c1, Minh chạy lại workflow nhóm trước khi Vũ chốt tag.
