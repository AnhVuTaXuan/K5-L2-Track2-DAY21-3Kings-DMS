# Prompt bàn giao Lab21 — 3Kings, nhóm 21, gói g01

Gửi đúng phần dưới đây cho từng thành viên hoặc dán vào một chat Codex riêng trên máy của người đó. Chưa cần tạo tag nộp bài. Nhánh bàn giao: <https://github.com/AnhVuTaXuan/K5-L2-Track2-DAY21-3Kings-DMS/tree/minh>.

## 1. Prompt cho Vũ — c1 và nhóm trưởng

```text
Tôi là Vũ, thành viên A và nhóm trưởng 3Kings, nhóm 21, làm Lab Day21 DMS. Hãy thực hiện phần việc của tôi trên máy này đến khi hoàn tất các bước có đủ đầu vào.

Repo chung: https://github.com/AnhVuTaXuan/K5-L2-Track2-DAY21-3Kings-DMS
Nhánh bàn giao của Minh: minh. Mã dữ liệu là g01, driver_id=drv-g01; không đổi thành g21.

Trước tiên kiểm tra repo/môi trường/CVAT hiện có và đọc AGENTS.md, STUDENT_LAB.md, RULES.md, SUBMISSION.md, MINH_HANDOFF.md, HANDOFF_PROMPTS.md. Nếu chưa có repo, clone nhánh minh; làm việc trên nhánh vu tạo từ origin/minh. Nếu đã có repo, bảo toàn thay đổi hiện tại rồi fetch và chọn nhánh phù hợp. Tìm gói day21-g01-package trên máy hoặc hỏi đường dẫn nếu chưa có. Mỗi máy có CVAT/task ID/cổng riêng, không sao chép .env hoặc tasks.json của Minh.

Phần Minh đã có trên nhánh minh: hai ZIP annotations-only before c3 trong submission/exports/before/, báo cáo riêng c3 trong submission/qc/minh_before/, danh sách đề nghị review trong submission/qc/minh_review_candidates.csv, script scripts/minh_workflow.py và README/report bản nháp. Kết quả c3 là 480 frame, 4 ảnh, 200 điểm; normalize 0 issue, check 0 blocker/0 error/3 review visibility. Đây chưa phải bài nhóm hoàn chỉnh hoặc quyết định Release.

Việc của tôi:
Cập nhật bàn giao: đã nhận đủ c1 before/after, gồm state before Vũ push tại e70f4d3. Kiểm lại cho thấy cờ UNKNOWN_NO_REASON193–194 đã hết, checker4→3 review và0 blocker/0 error. Đọc submission/qc/vu_after/RECEIPT.md và submission/qc/vu_comparison để dùng đúng dữ liệu đã bàn giao. Nếu c1 đã gán xong thì kiểm và dùng lại, không làm lại chỉ vì các bước mô tả bên dưới; tiếp tục review các ca còn lại và vai nhóm trưởng khi đủ đầu vào.
1. Setup môi trường và CVAT local; prepare gói thật, kiểm preflight. Không nhầm đăng nhập Chrome với auth CLI; nếu CLI chưa có credential nhưng Chrome đã đăng nhập, có thể dùng UI và ghi rõ cách thực hiện.
2. Chạy dry-run python -m dms_lab create-tasks --clips c1, rồi --clips c1 --apply. Tôi cho phép tạo task và nhập/sửa nhãn trong phần c1 của lab này; giữ đúng phạm vi day21-g01, không đụng task khác. Dùng lại task đúng dữ liệu nếu đã tồn tại.
3. Gán video c1 và 4 ảnh landmark theo guideline, dựa trên pixel, không tra gold. role=driver, driver_id=drv-g01. Landmark face_uid=g01-c1-drv; ảnh thật g01-c1r-drv, chỉ gán mặt gần tâm (336,348). Đủ 7 skeleton/50 ID cùng group với face box; visibility và event phải có căn cứ.
4. Save và export before annotations-only. Bàn giao đúng day21-g01-state-g01-c1.zip và day21-g01-landmark-g01-c1.zip. Giữ raw riêng, làm sạch owner/assignee trên bản chia sẻ, normalize/check từ đúng ZIP sạch. Không gửi nhãn c1 cho Văn xem trước khi hoàn tất việc đo đồng thuận với bản c1-r2 độc lập; chuyển qua Minh và bảo toàn tính độc lập.
5. Khi nhận kết luận review, sửa lỗi thật c1 trên CVAT, Save và export hai ZIP after mới; không lấy before đổi tên thành after.
6. Commit phần việc và nhãn sạch vào nhánh vu, với đường dẫn submission/exports/before và after đúng lượt. Không ghi đè README/report tổng của Minh bằng nội dung chỉ có c1; ưu tiên ghi bàn giao riêng để tránh xung đột. Không commit .env, ảnh/video, gói đề, raw chứa thông tin cá nhân hoặc tasks.json.
7. Vai nhóm trưởng: sau khi đủ sản phẩm của mọi người, review và merge các nhánh minh/vu/van, giải quyết xung đột, kiểm đủ 6 ZIP before + 6 ZIP after + 2 ZIP overlap, normalized after, báo cáo before/after, review_log, agreement, qc_form, qc_summary, README và report theo SUBMISSION.md. Chỉ cập nhật dòng đóng góp theo việc có bằng chứng.
8. Sau khi bài đủ và nhóm chốt, commit/push bài cuối lên main, xác minh tag day21-submission trỏ đúng commit. Nếu chưa đủ đầu vào thì ghi rõ thiếu gì, chưa gắn tag. Việc nộp link trên LMS do tôi thực hiện sau khi kiểm tra.

Tuyệt đối không bịa số liệu, độ chính xác hoặc review/sign-off. Giữ bản xuất trước sửa, ghi trung thực mức hỗ trợ của công cụ. Cuối cùng trả bảng: việc đã làm, lệnh/kết quả thật, vị trí ZIP sạch, nhánh/commit đã push và các đầu vào còn chờ. Không gửi tin cho thành viên khác thay tôi.
```

## 2. Prompt cho Văn — c2, overlap độc lập và reviewer

```text
Tôi là Văn, thành viên B, annotator c2, người gán overlap c1-r2 độc lập và reviewer/QC của nhóm 3Kings, nhóm 21, Lab Day21 DMS. Hãy thực hiện phần việc của tôi trên máy này, bảo toàn tính độc lập của overlap.

Nhánh minh hiện có nhãn c1 Vũ bàn giao trong submission/. Không mở/đọc/so sánh bất kỳ nhãn c1 của Vũ trước khi hoàn tất gán độc lập và đo đồng thuận; khi khảo sát repo tránh phân tích các ZIP đó. Đọc source guideline và gói ảnh/video để tự gán c1-r2.

Repo chung: https://github.com/AnhVuTaXuan/K5-L2-Track2-DAY21-3Kings-DMS
Nhánh bàn giao của Minh: minh. Mã gói g01, driver_id=drv-g01; không đổi thành g21.

Kiểm tra repo/môi trường/CVAT sẵn có; đọc AGENTS.md, STUDENT_LAB.md, RULES.md, SUBMISSION.md, MINH_HANDOFF.md, HANDOFF_PROMPTS.md. Nếu chưa có repo thì clone nhánh minh; làm việc trên nhánh van tạo từ origin/minh. Nếu đã có, giữ thay đổi hiện tại trước khi fetch/chuyển nhánh. Tìm gói day21-g01-package trên máy hoặc hỏi vị trí nếu thiếu. Không dùng .env, cổng hoặc tasks.json của máy Minh như thông tin của máy này.

Phần Minh sẵn có: hai ZIP sạch before c3 tại submission/exports/before/; báo cáo c3 ở submission/qc/minh_before/; ba cờ đề nghị review ở submission/qc/minh_review_candidates.csv. Kết quả c3: 480 frame, 200 điểm/4 ảnh, normalize 0 issue, checker 0 blocker/0 error/3 review. File CSV đề nghị review chưa phải quyết định đã ký của tôi.

Thứ tự thực hiện:
1. Setup, prepare và preflight theo đề. CLI auth khác phiên đăng nhập trình duyệt; có thể dùng CVAT UI nếu phiên đã đăng nhập và ghi rõ thao tác thật.
2. Dry-run rồi tạo task bằng python -m dms_lab create-tasks --clips c2 --apply và python -m dms_lab create-tasks --clips c1 --replica 2 --apply. Tôi cho phép tạo/nhập/sửa nhãn cho c2 và bản c1-r2 của lab này, trong phạm vi day21-g01; không sửa task không liên quan.
3. Tự gán c2: video distraction và 4 ảnh landmark. driver_id=drv-g01; face_uid=g01-c2-drv, ảnh LaPa g01-c2r-drv; chỉ gán mặt gần tâm (262,302). Đúng 7 skeleton/50 ID/group, visibility, unknown/reason và ngưỡng event của guideline.
4. Tự gán c1-r2: video c1 và chỉ 3 ảnh tổng hợp của c1, không có ảnh LaPa. Giữ clip/driver/face UID gốc theo gói, hậu tố -r2 thuộc tên task. Không xem, tải vào công cụ phân tích hoặc sao chép nhãn c1 của Vũ trước khi đo đồng thuận. Chỉ dùng pixel và guideline, không dùng gold.
5. Save và xuất riêng: replica 1 vào exports/before, replica 2 vào exports/overlap. Đầu ra là day21-g01-state-g01-c2.zip, day21-g01-landmark-g01-c2.zip và hai ZIP day21-g01-state-g01-c1-r2.zip, day21-g01-landmark-g01-c1-r2.zip. Chỉ annotations.xml, không Save images; giữ raw riêng và làm sạch owner/assignee trước khi chia sẻ. Không trộn overlap vào before/after.
6. Giữ bản overlap độc lập đã xuất, không chỉnh theo Vũ để tăng agreement. Chuyển ZIP qua Minh để tính compare --intersect đúng quy trình. Sau khi có số liệu đồng thuận mới xem/phân xử bất đồng c1; ghi rõ reference là annotator, không phải gold/accuracy.
7. Review c3 của Minh và các flag trong báo cáo gộp khi Minh cung cấp. Ba cờ hiện có là mắt trái ảnh source frame170 bị tay che và hai cụm lông mày LaPa bị tóc/kính che. Kiểm chứng từ ảnh, nhãn và bằng chứng; không tự đánh false_positive chỉ để đủ ba dòng, không đổi điểm thành visible để xóa flag. URL localhost trong báo cáo chỉ hoạt động trên máy Minh; phối hợp xem trên máy Minh hoặc tạo task review local/import ZIP riêng khi cần, không trộn export review c3 vào sản phẩm c2/overlap của mình.
8. Điền qc/review_log.csv ít nhất 3 flag khác nhau bằng status hợp lệ, decision và evidence_ref cụ thể; phân biệt confirmed, fixed, false_positive, unresolved. Chỉ xác nhận nội dung thực sự đã kiểm; không ký thay người khác. Bàn giao lỗi cho chủ clip sửa. Với c2, sửa lỗi thật trên CVAT và xuất hai ZIP after mới; giữ before nguyên vẹn.
9. Hoàn thiện qc/qc_form.csv A1–A8/B1–B7 theo clip; ảnh thật chỉ A6–A8. Điền result, issue_id nếu có, evidence, reviewer, reviewed_at theo bằng chứng. Phối hợp Minh chốt số mẫu/lỗi đã xác nhận theo từng tầng frame/điểm/event và Release/Hold/Rework; không lấy số flag thay số lỗi, không dùng số ví dụ trong đề.
10. Commit/push phần việc vào nhánh van. Đưa ZIP sạch vào đúng submission/exports/before, after, overlap; bàn giao review/phiếu QC qua vị trí rõ ràng. Bảo toàn tài liệu tổng của nhóm; không chép đè bằng báo cáo chỉ có phần mình. Không commit media, .env, gói đề, raw có PII hoặc tasks.json. Tag cuối do Vũ chốt sau khi đủ bài.

Nếu thiếu dữ liệu/thẩm định thì ghi rõ đang chờ, không bịa kết quả. Ghi trung thực sự hỗ trợ của coding agent. Cuối cùng trả bảng sản phẩm thực tế, số liệu/lệnh đã chạy, vị trí ZIP, nhánh/commit trên GitHub và việc còn chờ. Không gửi tin cho thành viên khác thay tôi.
```

## 3. Tin nhắn ngắn để gửi kèm

```text
Mình đã đưa phần Minh lên nhánh minh của repo 3Kings. Hai ZIP before c3 và báo cáo riêng đã có trong submission/. C3 đủ 480 frame/4 ảnh/200 điểm, checker 0 blocker, 0 error; còn 3 cờ visibility cần Văn review. Chưa có after hoặc QC cuối.

Mọi người mở HANDOFF_PROMPTS.md trên nhánh minh, lấy prompt đúng tên mình để làm tiếp. Vũ làm c1 và chốt repo; Văn làm c2 + c1-r2 độc lập và review/QC. Nhớ dùng gói g01, drv-g01. Văn chưa xem nhãn c1 của Vũ trước khi đo đồng thuận. Gửi Minh ZIP sạch đúng lượt để gom; dữ liệu ảnh/video và tài khoản giữ trên máy. Các nhánh cá nhân là vu/van, tag nộp bài để Vũ chốt sau khi đủ sản phẩm.
```
