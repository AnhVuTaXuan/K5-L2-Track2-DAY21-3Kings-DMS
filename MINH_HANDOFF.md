# Bàn giao Minh — Day21 / 3Kings / g01

Cập nhật07/12/2026 sau khi nhận phần Văn e33b9cc đã gộp main. **C3 after và tổng hợp/đóng gói của Minh đã xong; QC: Hold.**

## Đã hoàn tất

- Setup Python 3.11.7, toolkit 1.1.0, CVAT local 2.81.0. Prepare ba clip 480 frame, CFR 30; preflight offline 0 FAIL. CVAT dùng Chrome đã đăng nhập; chưa tuyên bố CLI auth/preflight on đạt.
- Đủ 6 ZIP before+6 after+2 overlap. Raw giữ trên máy; bản chia sẻ đã xóa owner/assignee, không có media.
- Theo review Văn, sửa LaPa c3 p0–p9 từ occluded sang outside+hair. Import CVAT Finished, export after mới xác nhận200 điểm/bốn ảnh, chỉ10 visibility đổi, tọa độ/nhãn khác giữ nguyên. State c3 after 480 frame không đổi nhãn. Lượt hiệu chỉnh/tổng hợp có Codex hỗ trợ.
- Normalize/check mỗi lượt1.440 frame/600 điểm/12 face, 0 issue; 0 blocker/0 error, review 7→4. Hai cờ lông mày c3 và cờ reason c1 hết. Mắt tay che c3 giữ cờ với false_positive do B có bằng chứng.
- Compare --intersect; overlap khớp nguyên byte SHA256 Văn chốt. EventF1=0,8, mouth 85,83%,147/150 điểm trong dung sai; đây là đồng thuận.
- QC mẫu trước/sau cùng2 frame reason c1,10 điểm visibility c3r,8 ca thời lượng/biên. Mẫu chọn theo lỗi đã biết, không đại diện lỗi cả nhóm. Ngáp c1 EV02 chưa phân xử, loại khỏi mẫu số và giữ critical unresolved. CLI: Hold→Hold.
- submission/ đủ manifest,14 ZIP, normalized after, báo cáo before/after, review_log, agreement, qc_form, qc_summary, README/report. Giữ review B gốc, bổ sung bằng chứng sửa của C, không ký thay B.

## Chạy lại

Lệnh đầy đủ dùng bản nộp/manifest chuyển máy ở submission/README.md. Với thư mục làm việc hiện tại:

```powershell
$env: PYTHONUTF8='1'
$env: PYTHONIOENCODING='utf-8'
$env: OPENBLAS_NUM_THREADS='1'
$env: OMP_NUM_THREADS='1'
.\.venv\Scripts\python.exe scripts/minh_workflow.py status
.\.venv\Scripts\python.exe scripts/minh_workflow.py before
.\.venv\Scripts\python.exe scripts/minh_workflow.py agreement
.\.venv\Scripts\python.exe scripts/minh_workflow.py qc
.\.venv\Scripts\python.exe scripts/minh_workflow.py package
```

Agreement đã normalize/check after, normalize overlap rồi compare. Package dừng nếu overlap khác hash chốt; không ingest để đóng gói lại overlap frozen. Nhận sửa mới phải cập nhật audit/YAML theo bằng chứng.

## Cần B/Vũ chốt

1. C1 mouth/yawn71–109(critical), mouth 331–359, ba điểm landmark khác nhau: xem submission/qc/adjudication.csv.
2. C1r longmayphai/matphai thiếu căn cứ ước lượng: Vũ cung cấp bằng chứng hoặc sửa visibility, export after mới.
3. Reviewer hoàn tất A7 còn fail, gồm c3/c3r. C3r A6 visibility đã được C xác minh pass; chưa thay cho kiểm tọa độ đầy đủ.
4. Nếu sửa nhãn, giữ before/overlap, lấy after mới, chạy lại QC/báo cáo. Không sửa overlap theo reference để tăng agreement.
5. Vũ kiểm SUBMISSION.md, thống nhất quyết định nhóm, chốt tag day21-submission và LMS. Chưa coi Hold là Release; lượt này chưa chốt tag/LMS.

## Tin nhắn bàn giao có thể gửi

> Minh đã tích hợp phần Văn trên main, sửa10 điểm lông mày c3 theo review, export lại đủ2 ZIP after. Nhóm đủ 6before+6after+2overlap; normalize0 issue, checker0 blocker/0 error, review 7→4. Báo cáo/QC/normalized đã đóng gói trong submission. QC đang Hold do các ca c1 và kiểm vị trí còn mở. Nhờ Văn cùng Vũ chốt adjudication.csv, hai visibility c1r và A7 còn fail; nếu sửa gửi after mới để chạy lại. Overlap đã frozen, giữ nguyên. Sau đó Vũ kiểm cấu trúc, chốt tag/LMS.
