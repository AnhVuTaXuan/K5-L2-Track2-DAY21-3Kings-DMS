# Báo cáo Day21 — 3Kings / g01

**07/12/2026: đủ before, after và overlap; QC: Hold.** Phần sửa c3 và tổng hợp của C đã hoàn tất. Các ca phân xử/kiểm vị trí còn mở được giữ trong hồ sơ.

## Dữ liệu và cách thực hiện

Gói g01 gồm ba video 480 frame,30 fps; mỗi clip có ba ảnh tổng hợp và một ảnh LaPa. Dùng driver_id=drv-g01,50 ID/bảy skeleton và guideline dms-lab-v1.1. C3 chỉ gán mặt LaPa gần tâm(343,394). Media/gold không đưa vào repo.

C3 được nhập, lưu và export trên CVAT local 2.81.0. Lượt hiệu chỉnh sau review và tổng hợp QC có Codex hỗ trợ: sửa đúng visibility B xác nhận, nhập CVAT rồi tải export server mới. Đối chiếu export cho thấy state c3 không đổi; landmark chỉ đổi visibility p0–p9 trên LaPa, giữ tọa độ và các nhãn khác. Bản chia sẻ xóa giá trị owner/assignee; raw giữ riêng trên máy.

B dùng CVAT Online với Codex hỗ trợ từ pixel/video được cung cấp, không dùng gold hoặc dịch vụ nhận diện ngoài. C2 và c1-r2 đã nhập/export từ server. Hai ZIP overlap chốt SHA256 trước so sánh; bản nộp vẫn khớp nguyên byte với hash Văn chốt.

## Ca khó c3

| Ca | Quyết định và bằng chứng |
|---|---|
| Mắt nhắm15–29 | 15 frame=0,5 s: state closed nhưng không có eyes_closed dương vì cần≥16 frame. |
| Khẩu trang70–99,349–381 | Mouth occluded; event liên quan unknown+occlusion. Ảnh95 giữ ID vùng mất căn cứ ở outside+mask. |
| Blur 127–135; kính râm217–246 | Unknown/occluded có lý do; ảnh217 giữ16 ID mắt ở outside+sunglasses. Không suy gaze từ hướng đầu. |
| Tay che164–177, ảnh170 | B chấp nhận tám điểm mắt trái occluded+hand nhờ frame 150–160 và 178–200. Cờ checker giữ với quyết định false_positive. |
| Ngáp282–311 | 30 frame: yawn_event true, trả false ở312. |
| Lông mày LaPa | B xác nhận thiếu căn cứ ước lượng; C đổi p0–p9 từ occluded sang outside+hair. Import Finished, export after mới đủ200 điểm/bốn ảnh; hết hai cờ. |

## Số liệu trước/sau

| Chỉ tiêu toàn nhóm | Before | After |
|---|---:|---:|
| ZIP state+landmark | 6 | 6 |
| Frame / ảnh-face / điểm | 1.440 /12 /600 | 1.440 /12 /600 |
| Issue chuẩn hóa | 0 | 0 |
| Checker blocker/error/review | 0/0/7 | 0/0/4 |
| Event dương/pending theo nhãn hiện tại | 4/1 | 4/1 |

Ba flag hết: UNKNOWN_NO_REASON c1:193–194 do Vũ sửa reason/review flag, và hai cụm lông mày c3 do C sửa visibility. Đó là hai frame và mười điểm lỗi đã xác nhận, không phải ba lỗi cùng đơn vị. Bốn flag còn lại gồm hai visibility c1r chưa phân xử, event c1 cắt cuối clip được giữ pending và mắt bị tay che c3 được B chấp nhận có căn cứ. Số event dương do normalize đếm chưa giải quyết bất đồng ngữ nghĩa ngáp c1.

QC dùng cùng **mẫu theo dõi lỗi đã biết**, liệt kê từng đơn vị trong qc/*_audit.csv; không dùng số kiểm cấu trúc toàn bộ làm mẫu số đánh giá ngữ nghĩa:

| Tầng / phạm vi mẫu | Lỗi before/mẫu | Lỗi after/mẫu |
|---|---:|---:|
| Reason/review flag c1:193,194 | 2/2 | 0/2 |
| Visibility c3r: p0–p9 | 10/10 | 0/10 |
| Tám ca thời lượng/biên EV01, EV03–EV09 | 0/8 | 0/8 |

Tỷ lệ frame/điểm trong mẫu sửa giảm100%→0%. Đây là mẫu chọn theo lỗi đã phát hiện, **không suy rộng thành tỷ lệ lỗi toàn nhóm hoặc accuracy**. EV02 ngáp c1:71–109 chưa phân xử, bị loại khỏi mẫu số và ghi một critical unresolved. EV04 thống nhất event false vì29 frame nhưng mouth vẫn tranh chấp. Chưa kiểm đủ vị trí theo reference hoặc chứng minh recall mọi sự kiện. CLI sinh **Hold→Hold** vì reference chưa phân xử đầy đủ và còn critical unresolved.

## Đồng thuận, phân xử và hạn chế

Compare --intersect giữa after và c1-r2: mắt trái/phải 100%; mắt tổng hợp100% trên472 frame đánh giá được; mouth 85,83%; 114/480 frame khác ít nhất một trường. Event TP2/FP0/FN1, F1=0,8; pending không tính positive. Landmark147/150 điểm trong dung sai, NME 0,006754. Reference là annotator A nên đây là đồng thuận, không phải accuracy so gold.

B giữ gaze unknown khi mắt nhắm; overlap được bảo toàn để phép đo độc lập không đổi. Còn chờ B/Vũ phân xử mouth/yawn71–109, mouth 331–359, ba vị trí landmark và hai visibility c1r. Phiếu QC giữ các A7 chưa hoàn tất kiểm vị trí, gồm c3. C chỉ xác minh sửa visibility, không ký thay B. Bộ bàn giao đủ cấu trúc để xem xét; quyết định hiện tại là Hold. Vũ chốt tag/LMS sau khi nhóm xử lý hoặc chấp thuận rõ giới hạn còn mở.
