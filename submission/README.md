# Day21 — 3Kings, nhóm 21, gói g01

**BẢN NHÁP — CHƯA ĐỦ BÀI NHÓM ĐỂ NỘP.** Đã có before c3 và bộ c1 Vũ bàn giao. Hai cặp ZIP c1 giống hệt nhau, trong khi Vũ mô tả state before còn cờ193–194 và after đã sửa. Chỉ giữ state c1 ở after, chờ đúng bản state before; landmark before/after giữ như đã nhận. Chưa có số liệu cải thiện hoặc đồng thuận của nhóm.

## Phiên bản đã dùng

- CVAT Community 2.81.0, local cổng 8090 (phiên Chrome đã đăng nhập).
- Python 3.11.7; `dms_lab` 1.1.0; guideline `dms-lab-v1.1`.
- Nguồn toolkit: fork `AnhVuTaXuan/K5-L2-Track2-DAY21-3Kings-DMS`; ghi commit cuối khi chốt bài.

## Trạng thái đóng góp

| Thành viên | Đóng góp |
|---|---|
| A — Vũ | Đã gửi bốn ZIP c1 dưới nhãn before/after và ghi chú đã sửa cờ193–194. Hai bộ nhận được giống hệt; bộ state hiện có phù hợp mô tả after, chưa xác minh được state before. Còn chờ đúng bản before và review. |
| B — Văn | Theo phân công: c2, c1-r2 độc lập, review/phân xử và phiếu QC. Chưa nhận ZIP/quyết định review. |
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

C1 nhận từ Vũ: normalize 480 frame/4 ảnh/200 điểm, 0 issue; checker 0 blocker, 0 error, 3 review. Frame193–194 không còn cờ trong cả hai file state đã tải. Không dùng phép so hai bản giống nhau làm bằng chứng đã sửa lỗi. Xem `qc/vu_after/RECEIPT.md`.
