# Day21 — 3Kings, nhóm 21, gói g01

**Đủ dữ liệu và báo cáo — QC: HOLD.** Có 6 ZIP before, 6 ZIP after và 2 ZIP overlap độc lập. C3 after đã export lại từ CVAT sau sửa. Các ca c1 và kiểm vị trí còn mở; chưa chốt Release/tag nộp bài.

## Phiên bản và đóng góp

CVAT local 2.81.0, Python 3.11.7, dms_lab 1.1.0, guideline dms-lab-v1.1. B dùng CVAT Online, Python 3.11.18; phiên bản server Online chưa xác minh. Tác vụ CVAT của C dùng phiên Chrome đã đăng nhập; không tuyên bố CLI auth/preflight on đạt. Kiểm thử ở TEST_RESULTS.md.

| Thành viên | Đóng góp |
|---|---|
| A — Vũ | C1 before/after; bổ sung state before từ e70f4d3, sửa reason/review flag 193–194; kiểm cuối, tag, LMS theo phân công. |
| B — Văn | C2 before/after và c1-r2 độc lập trên CVAT Online với Codex hỗ trợ; chốt hash overlap; review_log 7 dòng, adjudication 4 ca, qc_form 54 dòng; giữ unresolved khi thiếu căn cứ. |
| C — Minh | C3 và export CVAT; sửa p0–p9 theo review, export after mới; tổng hợp nhóm, normalize/check, compare, kiểm toán mẫu, QC, báo cáo/đóng gói. Lượt hiệu chỉnh/tổng hợp có Codex hỗ trợ; không ký thay reviewer. |

Nguồn bàn giao: Vũ e70f4d3, Văn e33b9cc; điểm tích hợp đầu lượt C là bef7fe8. Commit hoàn thiện C là commit chứa cập nhật này.

## Sản phẩm và kết quả

- manifest/: hai CSV từ gói; task_id trong frame_map để trống để chuyển máy. Bốn task_frame ảnh c3 cập nhật về 0–3 đúng export task riêng; giữ ánh xạ source_frame/image_name và các cột khác.
- exports/before, after, overlap: 14 ZIP annotations-only, không có owner/assignee/media/credential. Hash overlap khớp qc/overlap_frozen_sha256.json.
- normalized/: toàn bộ after, 1.440 frame/600 điểm/12 face, 0 issue. qc/before và qc/after: 0 blocker/0 error, review 7→4.
- qc/review_log.csv: giữ người/quyết định B ban đầu; hai ca c3 fixed có fixed_by/fixed_at/fix_evidence của C. qc_form.csv: C3r A6 được C xác minh pass, lưu review cũ; A7 chưa đủ kiểm vị trí vẫn fail.
- qc/agreement.json: mouth 85,83%, eventF1=0,8, landmark 147/150 trong dung sai; đây là đồng thuận với annotator.
- qc/qc_input_before.yaml, qc_input_after.yaml và ba bảng *_audit.csv: mẫu có chủ đích 2 frame/10 điểm/8 ca sự kiện. Một ngáp unresolved nằm ngoài mẫu số sự kiện. qc_summary.json: Hold trước/sau; không suy rộng tỷ lệ mẫu sửa thành accuracy.
- report.md: ca khó, số liệu, phân xử, hạn chế. MINH_HANDOFF.md ở gốc repo ghi việc còn lại.

Các mục minh_before, vu_*, van_*, qc_input_pending.yaml, candidates và van_handoff.txt là hồ sơ cũ. Nguồn kết quả hiện hành là qc/before, qc/after, hai YAML before/after và QC summary; không dùng ghi chú thiếu c3 trong hồ sơ cũ làm trạng thái hiện tại.

## Chạy lại

Từ gốc repo, sau khi cài requirements. Dùng Python trong venv. Windows đặt PYTHONUTF8=1, PYTHONIOENCODING=utf-8, OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1.

```sh
python -m dms_lab normalize --input submission/exports/before --out work/reproduce_before --manifest submission/manifest
python -m dms_lab check --input work/reproduce_before --out reports/reproduce_before
python -m dms_lab normalize --input submission/exports/after --out work/reproduce_after --manifest submission/manifest
python -m dms_lab check --input work/reproduce_after --out reports/reproduce_after
python -m dms_lab normalize --input submission/exports/overlap --out work/reproduce_overlap --manifest submission/manifest
python -m dms_lab compare --ref work/reproduce_after --pred work/reproduce_overlap --intersect --out qc/reproduce_agreement.json
python -m dms_lab qc --input submission/qc/qc_input_after.yaml --before submission/qc/qc_input_before.yaml --out qc/reproduce_qc_summary.json
```

Overlap chỉ có c1/ba ảnh nên ghi chú thiếu c2/c3 là dự kiến. Hai lượt đủ nhóm không được thiếu coverage. Đóng gói từ thư mục làm việc bằng python scripts/minh_workflow.py package; script kiểm hash overlap và bỏ mapping server cục bộ khỏi manifest.

## Điều kiện chốt

B/Vũ phân xử các ca c1 trong qc/adjudication.csv, hai visibility c1r trong review_log và A7 còn mở. Nếu sửa reference, export after mới rồi chạy lại pipeline; giữ nguyên overlap. Chỉ cập nhật QC theo bằng chứng/người chịu trách nhiệm. Vũ kiểm SUBMISSION.md, chốt quyết định nhóm, tạo tag day21-submission và nộp LMS; lượt C này chưa thay bước chốt đó.
