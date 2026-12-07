# Nhận c1 từ Vũ — 07/12/2026

Đã nhận bốn ZIP theo tin nhắn Vũ ghi before/after. Hai file state giống hệt nhau theo SHA-256; hai file landmark cũng giống hệt nhau. Đã làm sạch owner/assignee trên bản dùng cho bài, giữ nguyên raw trên máy; mỗi ZIP chỉ có annotations.xml.

Ảnh bàn giao của Vũ nói before còn cờ tại193–194, after đã sửa. Đối chiếu hai state nhận được: frame193–194 đều có gaze=unknown, review_reason=occlusion, can_review=true; checker không còn cờ ở193–194. Vì vậy bộ state hiện có phù hợp mô tả after, chưa chứng minh được before. Bản được gửi dưới nhãn state before đã chuyển sang khu vực chờ xác minh cục bộ, chưa đưa vào submission/exports/before.

Landmark có thể giữ nguyên nếu không được sửa; giữ cả hai bản theo hai lượt Vũ đã ghi. Cần Vũ gửi lại đúng file state before đã được lưu trước khi sửa, không xuất trạng thái hiện tại rồi gọi là before. Nếu bản cũ không còn, ghi nhận trung thực thiếu bằng chứng before.

Kết quả kiểm bộ hiện có: 480 state frame, 4 ảnh/4 face, 200 điểm; normalize 0 issue; check 0 blocker, 0 error, 3 review:

- EVENT_DURATION: eyes_closed468–479, 12 frame ở cuối clip, pending.
- VISIBILITY_MIN: longmayphai ảnh LaPa có2 visible, tối thiểu3.
- VISIBILITY_MIN: matphai ảnh LaPa có0 visible, tối thiểu4.

Ba cờ này khác cờ193–194 đã nhắc trong bàn giao; cần reviewer quyết định dựa trên bằng chứng. Chưa có review sign-off. Không có gold hoặc accuracy; không dùng độ giống nhau giữa hai bản làm bằng chứng nhãn đúng hoặc đã sửa lỗi. Link localhost trong report c1 không trỏ đến server Vũ khi mở trên máy thành viên khác.
