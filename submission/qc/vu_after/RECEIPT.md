# Nhận c1 từ Vũ — 07/12/2026

Đã nhận đủ before/after c1. State before lấy từ nhánh vu, commit `e70f4d351cfd120225c8e200b69e03d94aa1fd68`, được giữ nguyên trong submission. Các bản tải Downloads trước đó trùng bản after, nên chỉ giữ làm lịch sử nhận file. Landmark before/after không đổi.

## Đối chiếu dữ liệu

Chỉ frame193 và194 thay đổi thuộc tính:

| Thuộc tính | Before | After |
|---|---|---|
| review_reason | none | occlusion |
| can_review | false | true |

Mỗi lượt có480 state frame,4 ảnh/4 face,200 điểm và0 issue chuẩn hóa. Checker: before0 blocker/0 error/4 review; after0 blocker/0 error/3 review. Cờ `UNKNOWN_NO_REASON-0c3a8fa7e1` tại193–194 đã hết. Không có cờ mới.

Ba cờ còn lại chờ reviewer:

- EVENT_DURATION: eyes_closed468–479,12 frame ở cuối clip, pending.
- VISIBILITY_MIN: longmayphai ảnh LaPa có2 visible, tối thiểu3.
- VISIBILITY_MIN: matphai ảnh LaPa có0 visible, tối thiểu4.

Metadata owner/assignee trên ZIP dùng cho bài đã sạch; mỗi ZIP chỉ có annotations.xml, không có media. Normalize/check được chạy từ chính XML của các bộ nhãn này. Chưa có review sign-off thay Văn; số cờ đã hết không đồng nghĩa tỉ lệ lỗi hoặc accuracy so gold. Link localhost trong report c1 không trỏ đến server Vũ khi mở trên máy khác.
