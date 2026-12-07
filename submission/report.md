# Báo cáo Day21 — 3Kings / g01

**Bản nháp ngày 07/12/2026: đủ before nhóm, after c1/c2 và overlap độc lập; còn thiếu after c3/phân xử cuối. QC: Hold tạm thời.**

## Dữ liệu và cách thực hiện

Gói g01 có ba video tổng hợp 16 giây, 30 fps; mỗi video đi cùng ba ảnh tổng hợp và một ảnh LaPa. Phần C dùng video `g01-c3` và bốn ảnh liên quan; `driver_id=drv-g01`, face UID phân biệt `g01-c3-drv` và `g01-c3r-drv`. Ảnh LaPa chỉ gán mặt được chỉ định gần tâm (343,394). Video/ảnh ở lại máy, không đưa vào bài nộp.

Thành viên C gán nhãn thủ công trên CVAT theo guideline dms-lab-v1.1. Trạng thái và biên sự kiện được xác định bằng cách xem video, kiểm tra các frame chuyển tiếp. Trên mỗi ảnh, thành viên đặt face box và 50 điểm thuộc bảy cụm skeleton, đồng thời xác định visibility. Nhãn sau khi lưu được xuất annotations-only, làm sạch metadata rồi chạy normalize/check.

Phần B (c2 và c1-r2): Codex hỗ trợ tạo task lên cvat online. Đã gán từ quan sát các ảnh được cung cấp, contact sheet và frame liền trước/sau các thay đổi nhìn thấy. Không dùng gold, nhãn gốc LaPa hoặc dịch vụ nhận diện bên ngoài. Nhãn được chuyển thành XML nhập vào hai task CVAT thật, sau đó export lại annotations-only. Chuẩn hóa và checker chạy từ ZIP export đã làm sạch metadata, không từ XML nhập.

## Các ca khó của c3

| Ca | Xử lý và bằng chứng |
|---|---|
| Mắt nhắm ở frame 15–29 | 15 frame = 0,5 s; state closed nhưng eyes_closed_event=false vì đề yêu cầu >0,5 s, tức ít nhất 16 frame. Frame 14 và 30–32 được gán half. |
| Khẩu trang 70–99 và 349–381 | mouth=occluded, yawn_event=unknown, bật review và lý do occlusion. Trên ảnh anchor 95, các điểm mũi dưới/môi mất căn cứ được giữ ID với outside + mask. |
| Blur 127–135 | eye/mouth/gaze và event liên quan dùng unknown + blur theo cách gán thận trọng; đầu vẫn quan sát được ở hướng front. Cần nhóm xác nhận cách diễn giải đoạn mờ. |
| Tay che mắt trái 164–177 | eye_left=occluded, eye tổng hợp=occluded; không suy đoán gaze. Anchor 170 giữ 8 điểm mắt trái ở occluded + hand, cần reviewer xem căn cứ ước lượng. |
| Kính râm 217–246 | Hai mắt occluded, gaze unknown; anchor 217 giữ 16 ID mắt ở outside + sunglasses. |
| Ngáp 282–311 | 30 frame liên tục = 1 giây; yawn_event=true trong đoạn, trả false ở frame 312. |
| LaPa có tóc và kính | Mắt nhìn qua tròng kính trong; hai đường lông mày khó thấy được ước lượng occluded + hair. Môi ngoài và môi trong được gán riêng theo ảnh há miệng. |

## Kết quả đã đo

| Chỉ tiêu | Before c3 | After nhóm |
|---|---:|---|
| State frame xuất/chuẩn hóa | 480 | Chưa có |
| Ảnh landmark / face | 4 / 4 | Chưa có |
| Điểm landmark | 200 | Chưa có |
| Event dương trong export | 1 yawn, 282–311 | Chưa có |
| Issue chuẩn hóa | 0 | Chưa có |
| Blocker / error / review từ checker | 0 / 0 / 3 | Chưa có |

Ba cờ `VISIBILITY_MIN` đã được review trong `qc/review_log.csv`: mắt trái anchor 170 giữ occluded + hand nhờ frame 150–160 và 178–200; hai cụm lông mày LaPa không có contour đủ để xác nhận ước lượng, đề nghị Minh đổi 10 điểm sang outside + hair và xuất after mới. Đây là kết luận visibility từ ảnh, không phải sai số so gold. Chưa đánh dấu fixed khi Minh chưa sửa trên server.

## Đồng thuận, QC và hạn chế

Các ZIP c1 tải lần đầu trùng nhau nên không được dùng làm bằng chứng cải thiện. Sau đó Vũ bổ sung state before trên nhánh vu, commit e70f4d3. Đối chiếu bản này với after cho thấy chỉ frame193–194 thay đổi hai thuộc tính: review_reason từ none sang occlusion và can_review từ false sang true. Landmark giữ nguyên là phù hợp với việc không sửa phần đó. Mỗi lượt đủ480 frame/200 điểm, normalize0 issue; before có4 review và after có3, đều0 blocker/0 error. Cờ UNKNOWN_NO_REASON tại193–194 đã hết; ba cờ về event cắt biên và visibility LaPa còn chờ reviewer. Đây là số cờ checker, chưa phải tỉ lệ lỗi đã xác nhận hoặc accuracy.

Đã nhận c2 before/after từ CVAT Online, mỗi lượt 480 frame và 200 điểm/4 ảnh; normalize 0 issue và checker 0 flag. Sau tự review chưa xác nhận lỗi c2 nên after giữ nhãn và được export mới từ server. Before đủ nhóm có 1.440 frame/600 điểm, 0 issue, 7 review. Sau cùng toàn nhóm chưa có vì thiếu after c3; không tính tỷ lệ cải thiện nhóm từ phần after c1/c2.

Overlap c1-r2 được gán từ pixel và chốt ZIP trước khi so với c1 của Vũ. Đo `compare --intersect` với c1 after cho mắt trái/phải/tổng hợp agreement 100%, mouth 85,83%, event F1 0,8, landmark 147/150 điểm trong dung sai (NME 0,006754); 114/480 frame khác ít nhất một trường. Các số này đo đồng thuận annotator, không phải accuracy. Khác biệt miệng nằm ở 71–109 (yawn/talk) và 331–359 (other_open/yawn); gaze khác ở các đoạn mắt nhắm. Giữ reference gaze unknown vì không nhìn được hướng mắt; giữ nguyên overlap để bảo toàn phép đo. Miệng/event và 3 vị trí landmark lệch còn chờ người phân xử, không chọn một nhãn chỉ vì xuất hiện ở reference.

Phiếu QC 54 dòng và review_log 7 dòng đã có, các điều kiện chưa đạt được ghi fail/unresolved có bằng chứng. CLI cho Hold tạm thời với sample_n=0/rates=null do mẫu kiểm toán nhóm cuối và reference phân xử chưa hoàn tất; không diễn giải 0 như không có lỗi. Minh cần xuất after c3, cùng Vũ phân xử các ca c1 và cập nhật mẫu số frame/điểm/event riêng trước khi quyết định QC cuối. Không lấy số flag làm số lỗi đã xác nhận.

Việc gán nhãn thủ công có thể có sai khác ở các vùng bị tóc che, kính che và đoạn video mờ. Các ca này cần reviewer đối chiếu với ảnh/video. Checker chỉ kiểm quy tắc và cấu trúc, chưa đánh giá độ chính xác so với gold.
