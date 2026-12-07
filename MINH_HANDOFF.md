# Lab21 — bàn giao phần Minh, nhóm 21 / gói g01

Ngày thực hiện: 07/12/2026, UTC+7. Đây là bàn giao phần C và chuẩn bị quy trình Data Engineer. Chưa đủ bài nhóm để nộp.

## Bản bàn giao trên GitHub

Hai ZIP sạch before c3 nằm tại `submission/exports/before/`, báo cáo c3 tại `submission/qc/minh_before/` và danh sách cờ chờ duyệt tại `submission/qc/minh_review_candidates.csv`. Prompt riêng cho Vũ/Văn ở `HANDOFF_PROMPTS.md`.

Cập nhật nhận c1: Vũ đã bổ sung đúng state before qua nhánh vu, commit e70f4d3; đã đối chiếu với after và nhận đủ bốn ZIP vào bài nháp. Before có review_reason=none/can_review=false tại193–194; after đổi thành occlusion/true. Checker giảm4→3 cờ review, cờ UNKNOWN_NO_REASON193–194 đã hết; không có blocker/error. Các bản tải Downloads cũ vẫn trùng nhau và được giữ làm lịch sử nhận file, không dùng làm bằng chứng before. Xem `submission/qc/vu_after/RECEIPT.md` và `submission/qc/vu_comparison/`.

Các đường dẫn `localhost` dưới đây chỉ mở được trên máy Minh. Máy thành viên khác phải setup CVAT/data riêng. Nếu cần dựng lại thư mục làm việc từ bản clone mới, sau setup có thể nhận hai ZIP c3 bằng `python scripts/minh_workflow.py ingest --stage before --source submission/exports/before` trong venv; không nhận raw chứa thông tin cá nhân.

## Đã thực hiện

- Clone fork `AnhVuTaXuan/K5-L2-Track2-DAY21-3Kings-DMS`; cài `.venv` Python 3.11.7 và thư viện.
- Dùng CVAT local 2.81.0 đang chạy tại `http://localhost:8090`, phiên Chrome đã đăng nhập sẵn. Không cần tạo tài khoản mới.
- `prepare`: ba clip 480 frame, CFR 30/1, hash khớp manifest; preflight `--cvat off`: 24 PASS, 0 FAIL, 0 WARN.
- Tạo project state/landmark theo schema v1.1, task c3 thật; nhập nhãn rồi xuất lại ZIP từ CVAT, không dùng XML tự tạo thay cho export server.
- State: <http://localhost:8090/tasks/37/jobs/36>. Landmark: <http://localhost:8090/tasks/38/jobs/37>.
- `exports/before/`: hai ZIP annotations-only c3, metadata owner/assignee đã làm sạch; raw gốc được giữ riêng trong `exports/raw_cvat_minh_before/`.
- `work/minh_before/`: 480 state frame, 1 event ngáp, 16 khoảng unknown, 200 điểm, 4 face.
- `reports/minh_before/`: 0 blocker, 0 error, 3 review (`VISIBILITY_MIN`). Không phải kết quả accuracy.
- `qc/minh_review_candidates.csv`: ba cờ và bằng chứng đề nghị Văn review; chưa có chữ ký/quyết định thay Văn.
- `qc/qc_form.csv`: 54 dòng mẫu theo manifest, chưa điền thay reviewer.

Nhãn được Codex hỗ trợ từ quan sát pixel của chính gói đề và các frame biên. Không tra gold/nhãn gốc LaPa, không gọi dịch vụ nhận diện bên ngoài. Thành viên C cần đọc, hiểu và kiểm lại trước khi nhóm chốt.

## Trạng thái xác thực

Chrome đăng nhập và thao tác CVAT thành công. `.env` trỏ đúng cổng 8090, nhưng chưa có credential cho CLI; vì vậy chưa đạt `preflight --cvat on`. Đăng nhập trình duyệt và xác thực CLI là hai phiên riêng. Hiện vẫn xem/sửa/export được bằng Chrome.

## Các ca cần Văn xem

1. `g01-c3_f00170.png`, source frame 170, task frame 1: mắt trái theo ảnh bị tay che, 8 điểm `occluded`, lý do `hand`; đề nghị xác nhận căn cứ ước lượng.
2. Ảnh LaPa, task frame 3: `longmaytrai` 0–4 ước lượng `occluded`, lý do `hair`; cần xác nhận vị trí/visibility.
3. Cùng ảnh LaPa: `longmayphai` 5–9 ước lượng `occluded`, lý do `hair`; cần xác nhận vị trí/visibility.

Không chuyển các điểm thành visible chỉ để hết cờ. Sau review, Minh sửa lỗi thật trên CVAT, Save, export bản mới vào `exports/after/`.

## Nhận ZIP và chạy quy trình nhóm

Mở PowerShell ở gốc repo. Các lệnh dùng trực tiếp Python trong venv, không cần activate.

```powershell
$env:PYTHONUTF8 = '1'
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
.\.venv\Scripts\python.exe scripts/minh_workflow.py status
```

Nhận hai ZIP before của Vũ và hai ZIP before của Văn qua kênh riêng. Ví dụ thay đường dẫn bên dưới bằng thư mục thực:

```powershell
.\.venv\Scripts\python.exe scripts/minh_workflow.py ingest --stage before --source 'C:\duong-dan\Vu-before' --source 'C:\duong-dan\Van-before'
.\.venv\Scripts\python.exe scripts/minh_workflow.py before
```

Script kiểm tên task/ZIP, chỉ nhận `annotations.xml`, giữ raw riêng và làm sạch owner/assignee trước khi đưa vào thư mục dùng cho bài. Nếu đã có ZIP khác phiên bản cùng tên, script dừng để tránh ghi đè lịch sử.

Đủ 6 ZIP mới sinh `work/before/` và `reports/before/`. Reviewer Văn lập `qc/review_log.csv` từ `reports/before/issues.csv`, xem từng flag và điền quyết định/bằng chứng. Các chủ clip sửa và xuất lại; không coi các bản before là after khi chưa review.

```powershell
.\.venv\Scripts\python.exe scripts/minh_workflow.py ingest --stage after --source 'C:\duong-dan\after'
.\.venv\Scripts\python.exe scripts/minh_workflow.py after
.\.venv\Scripts\python.exe scripts/minh_workflow.py ingest --stage overlap --source 'C:\duong-dan\overlap'
.\.venv\Scripts\python.exe scripts/minh_workflow.py agreement
```

`agreement` yêu cầu đủ 6 ZIP after và 2 ZIP overlap; chạy đúng `compare --intersect`. Không đo đồng thuận khi chỉ có c3.

Sau khi Văn review/phân xử, Minh lập `qc/qc_input_before.yaml` và `qc/qc_input_after.yaml` từ số mẫu và lỗi đã xác nhận theo từng tầng. Dùng mẫu trong `STUDENT_LAB.md`; không chép số minh họa thành kết quả nhóm, không lấy số flag làm số lỗi.

```powershell
.\.venv\Scripts\python.exe scripts/minh_workflow.py qc
.\.venv\Scripts\python.exe scripts/minh_workflow.py package
```

Hai tài liệu trong `submission/` hiện là bản nháp có dữ liệu c3. Hoàn thiện số liệu nhóm, đóng góp và quyết định QC trước khi giao Vũ kiểm cấu trúc, commit/push/tag và nộp LMS.

## Còn chờ

- 2 ZIP before c2 để chạy kiểm gộp đủ nhóm.
- Review của Văn, sửa nếu cần và 4 ZIP after c2/c3; bộ c1 đã nhận nhưng chưa có sign-off review.
- 2 ZIP overlap c1-r2 độc lập của Văn.
- Số mẫu/lỗi đã xác nhận, phiếu QC và quyết định cuối.

Không có `agreement.json` hoặc quyết định Release giả để lấp phần còn thiếu. Không commit media, `.env`, raw export có metadata cá nhân hoặc `tasks.json`.
