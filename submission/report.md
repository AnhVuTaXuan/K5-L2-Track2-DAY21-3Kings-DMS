# Báo cáo Day21 — 3Kings / g01

**Bản nháp ngày 07/12/2026: có before c3 và bộ c1 Vũ bàn giao; state before c1 chưa xác minh. Chưa chốt QC nhóm và chưa sẵn sàng nộp.**

## Dữ liệu và cách thực hiện

Gói g01 có ba video tổng hợp 16 giây, 30 fps; mỗi video đi cùng ba ảnh tổng hợp và một ảnh LaPa. Phần C dùng video `g01-c3` và bốn ảnh liên quan; `driver_id=drv-g01`, face UID phân biệt `g01-c3-drv` và `g01-c3r-drv`. Ảnh LaPa chỉ gán mặt được chỉ định gần tâm (343,394). Video/ảnh ở lại máy, không đưa vào bài nộp.

Codex hỗ trợ gán từ quan sát các ảnh được cung cấp, contact sheet và frame liền trước/sau các thay đổi nhìn thấy. Không dùng gold, nhãn gốc LaPa hoặc dịch vụ nhận diện bên ngoài. Nhãn được chuyển thành XML nhập vào hai task CVAT thật, sau đó export lại annotations-only. Chuẩn hóa và checker chạy từ ZIP export đã làm sạch metadata, không từ XML nhập.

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

Ba cờ `VISIBILITY_MIN` liên quan mắt trái anchor 170 và hai cụm lông mày LaPa. Chúng là yêu cầu xem lại nhãn ước lượng, chưa phải ba lỗi đã xác nhận. Danh sách bằng chứng đã chuẩn bị cho reviewer; chưa ghi quyết định hoặc ký tên thay Văn.

## Đồng thuận, QC và hạn chế

Vũ đã gửi bốn ZIP c1 dưới hai nhãn before/after. Kiểm SHA-256 của ZIP và XML cho thấy hai file state giống hệt nhau và hai file landmark giống hệt nhau. Cả hai bộ chuẩn hóa có 480 frame/200 điểm; checker 0 blocker, 0 error, 3 review. Tuy nhiên ảnh bàn giao mô tả state before còn cờ193–194, after đã sửa; dữ liệu hiện có đều không còn cờ193–194. Vì vậy tạm nhận bộ hiện có làm after như mô tả, giữ state before ở khu vực chờ xác minh, không tính đây là bằng chứng cải thiện trước/sau. Landmark không nhất thiết phải khác nhau nếu không được sửa. Cần Vũ gửi đúng state before đã lưu trước sửa.

Còn chờ state before c1 thật, before c2, after c2/c3 và overlap c1-r2 độc lập. Chưa chạy so đồng thuận hoặc tính tỉ lệ lỗi trước/sau của nhóm. Quyết định QC cuối còn chờ coverage đầy đủ, phân xử và phiếu review. Số mẫu frame, điểm và event phải tính riêng; không dùng số flag làm số lỗi đã xác nhận.

Nhãn do công cụ hỗ trợ vẫn cần thành viên kiểm lại, nhất là visibility của tóc/che khuất và đoạn blur. Checker chỉ kiểm quy tắc/cấu trúc; chưa có accuracy so gold. Dữ liệu tổng hợp không đại diện cho hệ thống lái xe thực tế. Khi nhận đủ ZIP, cập nhật bảng số liệu, kết quả compare --intersect, cách phân xử và quyết định Release/Hold/Rework có bằng chứng.
