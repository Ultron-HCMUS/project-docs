# 02 · Quân — Tương tác và quyền riêng tư

[Đề cương #6](../README.md) · [Báo cáo đầy đủ](02-interaction-report.md) · Bản nháp, chưa có kết luận của nhóm. Sẽ bổ sung sau buổi họp ngày 31/12.

**A nhắn riêng rằng chiều thứ Năm bận và cho phép dùng trạng thái này để xếp buổi review. B hỏi trong nhóm. Ultron có thể trả lời gì ở từng kênh?**

## Đề xuất chính

1. **Ba mức quyền tăng dần** cho thông tin từ chat riêng. Mức cao bao gồm mức thấp, mức thấp không kéo theo mức cao.

   | Mức | Ultron được làm gì |
   |---|---|
   | 0. Giữ riêng (mặc định) | Chỉ dùng để giúp chính A |
   | 1. Dùng | Tính tới khi làm việc chung, không nói ra |
   | 2. Tiết lộ | Nói bản rút gọn cho người nhận được phép |
   | 3. Lưu chung | Ghi bản rút gọn vào Shared Memory, về sau vẫn đọc được |

2. **Hỏi lại khi có điều mới:** cần mức cao hơn, có người nhận mới, có mục đích mới hoặc thông tin nhạy cảm. Người được hỏi là chủ thông tin. Không trả lời thì không tính là đồng ý.
3. **Kiểm tra vai trò trước, mức quyền riêng tư sau.** Trưởng nhóm có thêm quyền quản lý, nhưng không tự mở được thông tin riêng của người khác.
4. **Khi rút lại đồng ý,** Ultron ngừng dùng ngay, xóa bản đã lưu chung và viết lại các bản tóm tắt có dùng thông tin đó.

Phần này dùng [9 giả định ở PR #8](https://github.com/Ultron-HCMUS/project-docs/blob/main/docs/meetings/issue-5/shared-assumptions/README.md#summary) và giả định thêm rằng mỗi Workspace có **một Ultron dùng chung** cho mọi thành viên. Giả định thêm này cần nhóm xác nhận.

## Cùng một yêu cầu, nhiều người nhận

A cho phép mức 1: dùng trạng thái bận để xếp lịch, chưa cho nói với nhóm.

| Bước | Kênh và người nhận | Dữ liệu được dùng | Nội dung được phép trả | Cần ai đồng ý? |
|---|---|---|---|---|
| A báo lịch bận | Riêng A | Tin nhắn của A | "Mình ghi là *bận chiều thứ Năm*. Mình chỉ dùng để xếp lịch cho nhóm này, hay được nói với nhóm?" | A chọn mức quyền và xem trước bản rút gọn |
| B đề nghị tìm giờ | Nhóm | Yêu cầu của B, vai trò của B trong Workspace | "Mình sẽ tìm giờ phù hợp cho mọi người." | Chưa cần |
| Ultron cần xác nhận với A | Riêng A | Trạng thái bận, giờ đang được đề xuất | "Nhóm đang tìm giờ review. Sáng thứ Sáu bạn tham gia được không?" Chỉ hỏi thêm về quyền khi cần mức cao hơn mức 1 | A |
| Đề xuất giờ chung | Nhóm | Danh sách giờ phù hợp, không kèm lý do hay tên người bận | "Gợi ý: sáng thứ Sáu hoặc chiều thứ Sáu." | Những người tham gia xác nhận giờ |
| B hỏi lại căn cứ | Riêng B | Danh sách giờ phù hợp | "Mình chỉ gợi ý giờ phù hợp, không giải thích theo lịch của từng người." | A, nếu muốn nói rõ hơn |

Ultron cần trả lời câu cuối giống nhau trong mọi trường hợp, kể cả khi không ai bận. Nếu chỉ từ chối khi có chuyện riêng thì chính lời từ chối đã làm lộ.

## Giới hạn của hai hình thức triển khai

**Nguyên tắc chung:** giao diện chỉ hiện thông tin theo vai trò và mức quyền. Người có toàn quyền trên máy chủ vẫn có thể truy cập dữ liệu ở mức kỹ thuật, nên Ultron phải nói rõ giới hạn này, không hứa riêng tư tuyệt đối.

| Hình thức | Dữ liệu đi qua đâu | Ai vận hành | Ai thấy trong giao diện |
|---|---|---|---|
| Máy host, dùng web hoặc Telegram | Máy host. Nếu dùng Telegram thì qua cả Telegram | Người giữ máy host | Theo vai trò và mức quyền |
| App và backend | App trên máy từng người, rồi tới backend. Nơi chạy tool còn mở | Người giữ máy hoặc VPS chạy backend | Theo vai trò và mức quyền |

Nếu dùng mô hình AI bên ngoài, nội dung gửi cho mô hình còn đi qua nhà cung cấp đó. Phần so sánh hai hình thức sẽ được làm kỹ hơn.

**Sau khi A rút lại đồng ý:**

| Dữ liệu | Ai đã thấy? | Còn được sử dụng sau thu hồi? | Điều chưa thể cam kết |
|---|---|---|---|
| Tin gốc của A | A và Ultron | Chỉ để giúp riêng A, trừ khi A chọn quên hẳn | Người có toàn quyền trên máy chủ có thể đã đọc |
| Trạng thái bận đã rút gọn | Chưa ai trong nhóm nếu ở mức 1. Cả nhóm nếu đã lưu chung | Không. Xóa khỏi Shared Memory và viết lại bản tóm tắt | Bản sao lưu có thể còn trong một thời gian |
| Tin đã gửi vào nhóm | Cả nhóm | Không nhắc lại nữa | Không làm người đã đọc quên được |

Gỡ tin nhắn không đồng nghĩa với xóa khỏi bộ nhớ của Ultron. Cần có lệnh xóa riêng.

## Đối chiếu

- **Với [03 của Phú](03-core-workflows.md):** ở luồng U2, trước khi Ultron báo cho B rằng việc bị trễ, A cần duyệt đúng câu sẽ gửi và người nhận nếu A chỉ báo trong chat riêng. Bảng hiện tại chưa ghi rõ bước này. Khi A từ chối hoặc chưa trả lời, Ultron không gửi và nhắc riêng A về ảnh hưởng tới B.
- **Với [01 của Vỹ](01-user-workspace.md):** cách xác định Workspace khi nhắn riêng theo phần 01. Phần này chỉ yêu cầu Ultron hỏi lại khi chưa rõ, trước khi dùng hoặc gửi thông tin.
- **Cần nhóm Hermes kiểm tra** ở [04](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-9-hermes-research/docs/meetings/issue-5/hermes-research/04-memory.md) và [05](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-9-hermes-research/docs/meetings/issue-5/hermes-research/05-identity.md). Các đề xuất ở trên là mong muốn, chưa được kiểm chứng trên Hermes:
  - Bộ nhớ dài hạn có tách theo từng người không?
  - Có thể lọc hoặc chặn dữ liệu trước khi đưa vào mô hình và trước khi ghi vào bộ nhớ chung không?
  - Có thể nhắn riêng xin phép, chờ trả lời rồi làm tiếp không?
  - Xóa một mục bộ nhớ thì thông tin còn sót ở lịch sử chat hoặc bản tóm tắt không?

## Câu cần cả nhóm quyết định

**A bị trễ việc và không cho Ultron báo, trong khi B bị ảnh hưởng nặng. Ultron nên giữ im lặng, hay vẫn cảnh báo có rủi ro trễ mà không nêu tên và lý do?**

- Giữ im lặng: A tin tưởng Ultron hơn, nhưng B có thể biết quá muộn.
- Vẫn cảnh báo: B kịp điều chỉnh, nhưng nhóm ít người có thể đoán ra A.
