# 03 · Phú — Ba luồng nghiệp vụ chính

[Đề cương #6](../README.md) · [Bản HTML đọc trên web](03-core-workflows.html) · Đã có bản nháp ban đầu theo 9 giả định tạm ở [PR #8](https://github.com/Ultron-HCMUS/project-docs/pull/8), chờ nhóm đối chiếu thêm với mục 01, 02 và nhóm kỹ thuật.

**A phụ trách Authentication, B phụ trách Payment. Hai người cùng dùng Ultron sẽ bớt được thao tác nào so với dùng lịch chung, bảng việc và trợ lý riêng?**

Dùng [giả định 01](01-user-workspace.md) và [nguyên tắc 02](02-interaction.md). Các luồng dưới đây mô tả trường hợp bình thường trước khi xét ngoại lệ ở [phụ lục](../validation-scenarios.md).

## Tiền điều kiện đã thống nhất (theo PR #8)

- **Người dùng và quyền trong Workspace:** A và B đã xác thực và có hồ sơ thành viên riêng trong cùng một Workspace dự án (`workspace_id`), với vai trò và quyền hạn gắn theo từng Workspace.
- **Một người dùng nhiều Workspace và thiết bị:** Mỗi tài khoản có thể tham gia nhiều Workspace khác nhau trên cùng Instance và đăng nhập đồng thời trên nhiều thiết bị (laptop, điện thoại).
- **Tách biệt bộ nhớ:** **Personal Memory** gắn riêng theo từng Instance (tạm chưa đồng bộ xuyên Instance), chỉ dùng cho Workspace khi được cho phép; **Shared Memory** được cô lập chặt theo từng `workspace_id`.
- **Nguyên tắc riêng tư:** Dữ liệu cá nhân chỉ dùng đúng phạm vi đã đồng ý, không tự động tiết lộ lý do cá nhân ra nhóm hay sang Workspace khác.

## U1 · Điều phối lịch và phân công

B nhờ tìm giờ review mà cả hai đều tham gia được và nhờ A chuẩn bị tài khoản thử.

| Bước | Người và kênh | Ultron làm gì | Ai xác nhận | Kết quả, người nhận |
|---|---|---|---|---|
| Điều kiện ban đầu và yêu cầu | B nhắn trên kênh chung của Workspace (hoặc chat riêng có gắn ngữ cảnh Workspace dự án). | Xác định đúng `workspace_id`, kiểm tra B là thành viên hợp lệ; nếu B nhắn riêng mà chưa rõ Workspace thì hỏi lại trước khi dùng hoặc gửi thông tin; nhận diện hai ý: (1) tìm giờ review chung A–B, (2) đề nghị A tạo tài khoản thử. | Chưa cần xác nhận (mới là yêu cầu khởi tạo). | Hệ thống ghi nhận yêu cầu đang chờ thu thập dữ liệu. |
| Thu thập dữ liệu được phép | Ultron gửi hỏi riêng cho A (trên thiết bị A đang online) nếu A chưa bật quyền đọc trạng thái bận sẵn cho Workspace này. | Đọc lịch/trạng thái bận trong Personal Memory tại Instance của A và B (chỉ lấy khung giờ bận/rảnh, **không đọc lý do cá nhân**); kiểm tra tải việc hiện tại của A trong Shared Memory của Workspace. | A chọn mức quyền dùng trạng thái bận (ví dụ Mức 1: chỉ dùng để xếp lịch, không nói ra) và xác nhận có nhận làm tài khoản thử hay không. | Ultron tổng hợp được các khung giờ trống chung và trạng thái sẵn sàng của A. |
| Đề xuất và xác nhận | Ultron trả đề xuất vào kênh chung (hoặc gửi riêng cho A và B duyệt trên laptop/điện thoại). | Gợi ý 2–3 khung giờ phù hợp chung (ví dụ 15:00 thứ Năm; nếu A mới cho Mức 1 thì **không nêu đích danh ai bận giờ nào**) và đề xuất gán task "Chuẩn bị tài khoản thử" cho A với mốc hạn trước giờ review. **Đây mới là đề xuất, chưa ghi lịch/task chính thức.** | Cả A và B xác nhận khung giờ; riêng A xác nhận nhận đầu việc tài khoản thử. | Chốt được khung giờ và người nhận việc. |
| Thực thi và trả kết quả | Ultron phản hồi trên kênh chung của Workspace và gửi nhắc nhẹ cho A, B. | Ghi lịch review vào lịch chung của Workspace, tạo/cập nhật đầu việc cho A trong Shared Memory (`workspace_id`), gắn liên kết phụ thuộc tới việc kiểm thử của B. | Không cần xác nhận thêm (đã duyệt ở bước 3). | A và B nhận xác nhận lịch + task; **lý do bận riêng tư của A và B hoàn toàn không bị lộ** ra kênh chung. |

## U2 · Tiến độ và phụ thuộc

B cần tài khoản thử trước khi kiểm thử Payment. A báo dự kiến giao muộn một ngày.

| Bước | Người và kênh | Ultron làm gì | Ai xác nhận | Kết quả, người nhận |
|---|---|---|---|---|
| Điều kiện ban đầu và yêu cầu | A nhắn trên chat riêng với Ultron (hoặc cập nhật trên kênh chung): *"Phần tài khoản thử chắc mai mình mới xong, trễ một ngày."* | Xác định `workspace_id` liên quan đến đầu việc của A; nếu A nhắn ở chat riêng và chưa rõ Workspace thì hỏi lại trước khi dùng hoặc gửi thông tin. | A xác nhận cập nhật tiến độ cho đúng đầu việc thuộc Workspace dự án. | Ghi nhận thông tin thay đổi dự kiến từ A. |
| Thu thập dữ liệu được phép | Ultron tự đối chiếu trong bộ nhớ hệ thống (không hỏi thêm người ngoài). | Đọc **Shared Memory** của `workspace_id` để tìm các đầu việc đang phụ thuộc vào "tài khoản thử" của A → phát hiện task "Kiểm thử Payment" của B bị ảnh hưởng trực tiếp và lịch review ở U1 có nguy cơ trễ. | Chưa cần xác nhận (mới là bước phát hiện phụ thuộc). | Xác định chính xác người bị ảnh hưởng là B (và người chủ trì lịch review nếu có). |
| Đề xuất và xác nhận | Trước tiên Ultron nhắn riêng cho A; chỉ sau khi A duyệt mới gửi bản rút gọn sang cho B (trên thiết bị B đang dùng). | Nếu A chỉ báo trễ trong chat riêng (Mức 0), Ultron soạn sẵn bản rút gọn (*"Tài khoản thử giao trễ 1 ngày, mốc kiểm thử Payment có thể cần dời tương ứng"*, **không nêu lý do riêng**) để A duyệt trước **đúng câu sẽ gửi và người nhận (B)**. Nếu A từ chối hoặc chưa trả lời, Ultron **không gửi sang B**, chỉ nhắc riêng A về ảnh hưởng tới B (xem thêm câu hỏi mở ở [mục 02](02-interaction.md#câu-cần-cả-nhóm-quyết-định)). Sau khi A duyệt, gửi cho B để đề xuất dời mốc kiểm thử/review. | **Bước 1:** A duyệt đúng câu sẽ gửi và người nhận B. **Bước 2:** A và B cùng đồng ý phương án dời kế hoạch (nếu ảnh hưởng cả nhóm thì cần người chủ trì/nhóm xác nhận). | Thống nhất được mốc thời gian mới hoặc giữ nguyên; nếu A không duyệt gửi thì giữ trạng thái chờ và tiếp tục nhắc riêng A. |
| Thực thi và trả kết quả | Ultron cập nhật trên kênh chung của Workspace (theo mức thông tin được phép công khai). | Cập nhật hạn mới của task trong Shared Memory (`workspace_id`), dời lịch review nếu đã được duyệt và lưu lịch sử thay đổi để tiện tra lại. | Đã được các bên liên quan duyệt ở bước 3. | A và B (cùng nhóm nếu cần) nắm trạng thái mới đồng bộ, không ai bị bất ngờ khi sát giờ kiểm thử. |

## U3 · Hỏi đáp và bàn giao

A bàn giao kiểm thử đăng nhập cho B. B hỏi bước tiếp theo và tài liệu liên quan.

| Bước | Người và kênh | Ultron làm gì | Ai xác nhận | Kết quả, người nhận |
|---|---|---|---|---|
| Điều kiện ban đầu và yêu cầu | A thông báo bàn giao trên kênh chung (hoặc giao việc trên Workspace); sau đó B hỏi Ultron: *"Mình nhận phần kiểm thử đăng nhập từ A, giờ cần làm tiếp gì và xem tài liệu ở đâu?"* | Kiểm tra hồ sơ thành viên của B tại `workspace_id` để xác nhận B có vai trò/quyền tiếp nhận công việc này; xác định phạm vi câu hỏi thuộc công việc chung của Workspace. | A xác nhận bàn giao đầu việc kiểm thử đăng nhập cho B. | Hệ thống ghi nhận B là người phụ trách mới của đầu việc này. |
| Thu thập dữ liệu được phép | Ultron truy xuất dữ liệu trong `workspace_id`. | Đọc **Shared Memory** của Workspace (biên bản chốt phương án, tài liệu thiết kế, danh sách test case đã chạy, đầu việc còn mở của A). **Tuyệt đối tách rời và loại bỏ Personal Memory** của A (như ghi chú nháp, hội thoại riêng A chưa đồng ý chia sẻ). | Không cần hỏi lại cho các tài liệu đã thuộc Shared Memory; nếu có phần A mới ghi nháp riêng nhưng cần dùng để bàn giao thì hỏi A đồng ý chuyển sang Shared Memory. | Tập hợp đủ ngữ cảnh chung hợp lệ để B tiếp tục công việc. |
| Đề xuất và xác nhận | Ultron trả lời trực tiếp cho B (trên kênh chung hoặc chat riêng của B). | Tổng hợp bản bàn giao ngắn gọn gồm: (1) những gì A đã làm xong, (2) bước tiếp theo B cần làm, (3) link tài liệu/nguồn liên quan trong Workspace, kèm trích dẫn nguồn. | B xác nhận đã nắm được bước tiếp theo (hoặc hỏi lại đúng chỗ còn thiếu để Ultron chuyển cho A bổ sung). | B sẵn sàng tiếp quản công việc mà không phải đọc lại toàn bộ lịch sử chat dài của A. |
| Thực thi và trả kết quả | Ultron cập nhật trạng thái bàn giao trong Workspace. | Chuyển quyền phụ trách task sang hồ sơ của B trong `workspace_id`; cập nhật Shared Memory về người giữ việc hiện tại. *(Nếu A rời Workspace sau này, quyền đọc Shared Memory của A bị thu hồi nhưng Personal Memory của A không bị ảnh hưởng.)* | Đã xác nhận bàn giao. | B tiếp tục được công việc ngay; ranh giới giữa tài liệu chung của nhóm và ghi chú riêng của A vẫn được giữ sạch. |

## Tổng hợp giá trị và đối chiếu kỹ thuật

| Luồng | Trạng thái sau khi xong | Bước giảm được so với cách hiện tại | Bằng chứng cần từ Hermes |
|---|---|---|---|
| U1 | Lịch review đã ghi vào lịch chung; task tạo tài khoản thử đã gán cho A; không lộ lý do bận riêng. | B không cần nhắn hỏi từng người giờ rảnh rồi tự đối chiếu thủ công với lịch cá nhân và bảng việc; tránh việc trợ lý riêng của A và B không tự nhìn thấy tải việc của nhau. | Cách lưu trạng thái đồng thuận theo từng Workspace và tách lý do riêng khỏi trạng thái bận (đối chiếu S1–S2). |
| U2 | Mốc hạn mới được cập nhật đồng bộ trong Shared Memory; B nắm kịp thay đổi trước khi bắt đầu kiểm thử. | A không phải tự rà xem việc của mình chậm có ảnh hưởng ai; giảm độ trễ phát hiện nghẽn cổ chai so với việc chờ tới buổi họp mới báo. | Khả năng đọc Shared Memory để suy ra phụ thuộc chéo khi cập nhật tiến độ, thay vì chỉ ghi tệp thành công (đối chiếu S3). |
| U3 | B nắm được bước tiếp theo + link nguồn chuẩn; quyền phụ trách task chuyển sang B. | B không cần tự lục lại hàng chục tin nhắn/file rời rạc hay hỏi lại A từng bước; trợ lý riêng của A không tự chuyển được ngữ cảnh chung sang cho B mà vẫn giữ sạch ghi chú riêng. | Cơ chế phân tách dữ liệu phiên, Personal Memory riêng và Shared Memory theo `workspace_id` khi đọc/bàn giao (đối chiếu S2 và S3b). |

## Đề xuất luồng demo và điểm cần nhóm chốt thêm

- **Đề xuất chọn U3 (hoặc chuỗi U2 → U3) để demo:** Dễ trình diễn trực quan trên một kịch bản thực tế của nhóm (chuyển giao công việc khi thành viên bận/đổi vai trò), thấy rõ ngay hai giá trị cốt lõi của Ultron là **duy trì bộ nhớ chung xuyên suốt** và **tách sạch ghi chú riêng khỏi tài liệu bàn giao** — điều mà 6 trợ lý cá nhân rời rạc khó làm gọn được.
- **Điểm cần đối chiếu thêm với [mục 02 của Quân](02-interaction.md) và chuyển sang [bảng 07](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-9-hermes-research/docs/meetings/issue-5/hermes-research/07-gap-analysis.md):**
  1. Ở U1 và U2, khi một thành viên nhắn ở chat riêng (và tham gia nhiều Workspace), cách nào ít phiền nhất để Ultron xác định đúng `workspace_id`?
  2. Ở U2, khi A báo trễ trên chat riêng, Ultron cần A xác nhận ở mức nào trước khi gửi cảnh báo sang cho B?
  3. Xung đột giữa hai lệnh ngang quyền ở U1–U2 (ví dụ hai người cùng yêu cầu dời/hủy lịch) được tách riêng sang [phụ lục B](../validation-scenarios.md).
