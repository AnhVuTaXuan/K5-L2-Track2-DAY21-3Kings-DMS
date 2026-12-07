# So sánh c1 before/after đã xác minh

Nguồn before: commit e70f4d3 của Vũ. Nguồn after: bộ ZIP Vũ đã bàn giao, giữ trong submission/exports/after. Các bản Downloads trùng nhau trước đây không được dùng làm before.

| Chỉ tiêu | Before | After |
|---|---:|---:|
| State frame | 480 | 480 |
| Ảnh / điểm landmark | 4 / 200 | 4 / 200 |
| Issue chuẩn hóa | 0 | 0 |
| Blocker / error / review | 0 / 0 / 4 | 0 / 0 / 3 |

Thay đổi chỉ tại193–194: review_reason none→occlusion, can_review false→true. Đã hết1 cờ UNKNOWN_NO_REASON, không sinh cờ mới, còn3 cờ review. Xem comparison.json để ghép issue_id và các thay đổi cụ thể. Chưa có sign-off thay Văn.

Đây là so sánh QC trước/sau của cùng phần c1, không phải agreement c1 vs c1-r2. Không có accuracy so gold và chưa có kết luận Release cho nhóm. Before c1+c3 đã đủ960 frame/400 điểm, còn chờ c2 để kiểm gộp đầy đủ.
