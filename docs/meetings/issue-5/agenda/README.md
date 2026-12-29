# Ultron · Từ nhu cầu của nhóm đến khả năng của Hermes

**Chủ nhật 03/01/2027 · Vượng chủ trì · Dự kiến 120 phút · Giờ bắt đầu chờ nhóm thống nhất**

[Phân công đã chốt](https://github.com/Ultron-HCMUS/project-docs/issues/5#issuecomment-8179870246) · [Góp ý bản chung](https://github.com/Ultron-HCMUS/project-docs/pull/6) · [Kết quả 27/12](https://github.com/Ultron-HCMUS/project-docs/issues/3#issuecomment-8143624335)

**Mở phần của bạn để viết. Khi review, đọc cả hai nhóm và mục 07.**

## 1. Hai nhóm làm song song

| Mục | Thành viên | Đầu ra và nơi cập nhật |
|---|---|---|
| 01 | Vỹ | [Tài khoản, thiết bị, workspace](references/01-user-workspace.md) · Từ tạo hệ thống đến lần đầu tham gia nhóm |
| 02 | Quân | [Tương tác và riêng tư](references/02-interaction.md) · Ai thấy gì, khi nào cần hỏi |
| 03 | Phú | [Ba luồng nghiệp vụ](references/03-core-workflows.md) · Từ yêu cầu tới kết quả người dùng nhận được |
| 04 | Phát | [Phiên, bộ nhớ và ngữ cảnh](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-9-hermes-research/docs/meetings/issue-5/hermes-research/04-memory.md) · Nguồn dữ liệu của A và B |
| 05 | Phúc | [Danh tính và quyền](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-9-hermes-research/docs/meetings/issue-5/hermes-research/05-identity.md) · Xác thực người gửi và giới hạn dùng tool |
| 06 | Vượng | [Thực thi và phê duyệt](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-9-hermes-research/docs/meetings/issue-5/hermes-research/06-execution.md) · Lần gọi tool, người duyệt và kết quả thật |
| 07 | Vượng | [Gap Analysis](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-9-hermes-research/docs/meetings/issue-5/hermes-research/07-gap-analysis.md) · Đối chiếu yêu cầu với bằng chứng của nhóm kỹ thuật |

- **Sản phẩm · 01–03.** Cùng đọc [giả định của Vỹ](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-7-shared-assumptions/docs/meetings/issue-5/shared-assumptions/README.md), trao đổi trên [PR #8](https://github.com/Ultron-HCMUS/project-docs/pull/8). Ghi lựa chọn tạm vào từng báo cáo ở nhánh `docs/issue-5-agent-authority` của PR #6. Gắn link tới điểm chưa thống nhất để cả nhóm quyết định.
- **Kỹ thuật · 04–06.** Theo [kịch bản S1–S3](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-9-hermes-research/docs/meetings/issue-5/hermes-research/README.md), gửi kết quả một lần trên [PR #10](https://github.com/Ultron-HCMUS/project-docs/pull/10). Đối chiếu Hermes v1.1.2 theo cùng commit. Phân biệt tài liệu, mã nguồn và quan sát khi chạy thử.
- **Tổng hợp · 07.** Vượng ghép hai nguồn trong [một bảng duy nhất](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-9-hermes-research/docs/meetings/issue-5/hermes-research/07-gap-analysis.md). Với mỗi yêu cầu, nêu bằng chứng, điểm còn thiếu và lý do chọn Reuse, Configure, Extend, Build hoặc Investigate. Khi thiếu căn cứ, ghi phép thử tiếp theo.

Có thể đổi bố cục, dùng sơ đồ, HTML hoặc dẫn link tài liệu riêng ngay trong tệp của mình. Chỉ dùng ví dụ giả và nội dung được phép công khai.

## 2. Câu hỏi chung

Nhóm chọn Hermes cho MVP dùng thử trong nhóm dự án 4–10 người. Theo biên bản 27/12, ở hình thức 1, một máy host chứa tool, mọi người dùng web hoặc Telegram. Ở hình thức 2, mỗi người cài app gửi yêu cầu đến backend trên máy cá nhân hoặc VPS. [Nơi chạy tool trong hình thức 2 còn mở](https://github.com/Ultron-HCMUS/project-docs/pull/6#issuecomment-8179861711).

Dùng A phụ trách Authentication và B phụ trách Payment để nối hai phần. Ví dụ dưới đây chỉ minh họa, chưa phải quyết định thiết kế.

| Luồng | Phía sản phẩm cần mô tả | Phía kỹ thuật cần đối chiếu |
|---|---|---|
| U1 · Điều phối lịch và phân công | B nhờ tìm giờ review. A chỉ đồng ý dùng trạng thái bận. B và nhóm thấy gì? | S1–S2 giúp tìm nguồn ngữ cảnh. Cần bằng chứng riêng về đồng thuận và lý do cá nhân. |
| U2 · Theo dõi tiến độ | B cần tài khoản thử trước khi kiểm thử. Ai được báo khi công việc của A chậm? | S3 giúp xác định khả năng đọc và ghi. Ghi tệp thành công chưa chứng minh agent phát hiện phụ thuộc. |
| U3 · Hỏi đáp và bàn giao | B nhận lại việc kiểm thử từ A. Phần chung nào B cần để tiếp tục? | So S2 trước khi tạo tệp với S3b khi đọc tệp. Phân biệt dữ liệu phiên, memory và tệp dùng chung. |

**Sau buổi thứ Năm 31/12**, Vượng bổ sung link kết luận Memory, Access Control và Privacy từ [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) hoặc [PR #4](https://github.com/Ultron-HCMUS/project-docs/pull/4) và đánh dấu giả định nào phải sửa. Nếu một câu đã được trả lời, chỉ dẫn lại nguồn.

## 3. Chuẩn bị và review

- **Thứ Sáu 01/01, 20h** · Nhóm sản phẩm gửi kết quả hoặc link cho mục 01–03.
- **Thứ Bảy 02/01, 12h** · Vượng tổng hợp luồng U1–U3, các điểm khác ý và mục 07. Ghi ở đầu PR #6 ai cần xem lại phần nào.
- **Thứ Bảy 02/01/2027, 20h** · Nhóm kỹ thuật gửi kết quả hoặc link cho mục 04–06 trên PR #10 (Issue #9). Cả nhóm phản hồi về bản chung trên PR #6. Nêu rõ phần đã hiểu, một điểm cần bàn hoặc thời gian có thể xem lại. Các mốc tính theo giờ Việt Nam.

| Mục | Khi nào hoàn thành? |
|---|---|
| [Issue #5](https://github.com/Ultron-HCMUS/project-docs/issues/5) | Trên bot, Lead hoặc Owner xác nhận từng người sau khi họ phản hồi đề cương và xác nhận phần việc. Trên GitHub, giữ Issue mở đến khi bàn giao biên bản và nơi theo dõi việc còn mở. |
| [PR #6](https://github.com/Ultron-HCMUS/project-docs/pull/6) | Mỗi người đọc cả bản mới, nêu điểm còn vướng hoặc xác nhận sẵn sàng. Vượng tổng hợp 5/5 trước buổi họp. Phản hồi bản cũ cần xem lại nếu phần liên quan đổi nội dung. |
| [Issue #7](https://github.com/Ultron-HCMUS/project-docs/issues/7) | Vỹ, Quân và Phú thống nhất giả định tạm đủ để viết 01–03, ghi rõ chỗ còn khác ý. |
| [PR #8](https://github.com/Ultron-HCMUS/project-docs/pull/8) | Quân và Phú góp ý từng giả định, Vỹ tổng hợp lựa chọn và chuyển câu còn mở về #6. |
| [Issue #9](https://github.com/Ultron-HCMUS/project-docs/issues/9) | Mỗi người bàn giao kết luận có bằng chứng hoặc câu hỏi còn thiếu căn cứ kèm cách kiểm tra tiếp. |
| [PR #10](https://github.com/Ultron-HCMUS/project-docs/pull/10) | Phát và Phúc đối chiếu các điểm giao nhau với Vượng, ghi nhận giới hạn và đưa kết quả vào 07. |

5/5 là năm người còn lại sẵn sàng bàn theo [workflow nhóm](https://github.com/Ultron-HCMUS/project-docs/blob/main/CONTRIBUTING.md). Nếu chưa đủ, chủ trì nêu phần còn thiếu để nhóm chọn nội dung có thể bàn và dời quyết định chưa đủ căn cứ.

## 4. Agenda Chủ nhật

| Phút | Chủ trì phần | Đầu ra cần ghi |
|---|---|---|
| 00–10 | Vượng | Đọc kết luận #3, rà soát giả định #7 và điểm chưa rõ |
| 10–25 | Vỹ | Mô tả đường đi từ khởi tạo đến tham gia trên hai thiết bị |
| 25–40 | Quân | Xác định kênh, người nhận và phạm vi đồng thuận |
| 40–55 | Phú | Đi qua U1–U3, chỉ ra bước Ultron giúp nhóm |
| 55–70 | Phát | Chỉ nguồn context và giới hạn cách ly trong S1–S2 |
| 70–85 | Phúc | Phân biệt nhận diện người gửi với quyền dùng tool |
| 85–100 | Vượng | Theo dấu S3, chỉ ra điểm phê duyệt và kết quả |
| 100–115 | Cả nhóm | Chọn hướng sơ bộ cho từng dòng 07, ghi câu chưa kiểm chứng |
| 115–120 | Vượng | Đọc lại quyết định, lý do, người nhận, mốc cập nhật và nơi theo dõi |

Mỗi lượt đã gồm hỏi đáp. [Ba ngoại lệ A, B, C](validation-scenarios.md) dành cho vòng kiểm chứng sau. Không cần xử lý cả ba để hoàn thành đợt này.

## 5. Bàn giao sau họp

Dùng [mẫu biên bản](https://github.com/Ultron-HCMUS/project-docs/blob/main/templates/bien-ban.md). Đăng phần được phép chia sẻ trong bình luận PR #6, dẫn bình luận về #5 và giữ riêng các việc chưa phân công.

| Quyết định hoặc câu còn mở | Lý do và nguồn | Người nhận | Mốc cập nhật | Link theo dõi |
|---|---|---|---|---|
| … | … | … | … | … |
