# Tạo và cập nhật Issue, PR cho Ultron

Đọc [hướng dẫn chung](../AGENTS.md) và [cách nhóm dùng GitHub](../guide/github.md). Xác nhận đúng repo `Ultron-HCMUS/project-docs`, số Issue, PR và người đang nhờ. Nếu chỉ được giao soạn hoặc review, trả bản nháp. Chỉ đăng, gửi lời mời, duyệt, gộp hoặc đóng khi được giao đúng việc đó.

## Xem lại tiến độ

Đọc lời giao trên Issue, PR liên quan, bình luận và các trao đổi ngay trên dòng đã sửa. Đối chiếu với bản mới nhất của PR. Nếu chỉ có Issue, xem phần đã làm ngay trên đó. Nếu chỉ có PR, dựa vào mục đích và thay đổi trên PR.

- **Người chủ trì** cần biết phần nào đã có, góp ý nào còn chờ trả lời và bản nào cần gửi lại cho mọi người xem. Dẫn link đến đúng tệp hoặc trao đổi liên quan.
- **Người review** cần biết tác giả đang nhờ xem gì. Khi xem lại, so bản đã góp ý với bản mới nhất. Chỉ ra chỗ đã sửa, chỗ còn vướng và điều chưa kiểm được. Đừng coi một bình luận bị đánh dấu cũ là bằng chứng vấn đề đã được sửa.

Phân biệt người mới được mời review, người góp ý một phần và người xác nhận đã đọc cả bản. Dẫn link phản hồi và phiên bản tương ứng. Chưa thấy phản hồi thì ghi “chưa rõ”. Đừng suy ra ai đã đồng ý hoặc không chịu làm.

Tách câu hỏi “Đã có thể mời review chưa?” khỏi điều kiện gộp vào `main`. Nếu chỉ được hỏi tình trạng, giữ nguyên Draft, danh sách reviewer và các luồng trao đổi.

## Chọn tiêu đề, mẫu và nhãn

Dùng một tiền tố theo việc chính. Sau tiền tố, viết động từ và nội dung cụ thể bằng tiếng Anh. Mô tả và bình luận bằng tiếng Việt có dấu. Bảng này dùng cho cả Issue lẫn PR.

| Việc chính | Ví dụ tiêu đề | Nhãn chính | Mẫu Issue |
| --- | --- | --- | --- |
| Chuẩn bị buổi họp | `[Meeting] Prepare the scheduling discussion` | `meeting` | [Buổi họp](ISSUE_TEMPLATE/01-meeting.yml) |
| Theo dõi việc cụ thể | `[Task] Check the meeting slides offline` | `task` | [Công việc](ISSUE_TEMPLATE/02-task.yml) |
| Tìm hiểu một câu hỏi | `[Research] Compare ways to share availability` | `research` | [Tìm hiểu](ISSUE_TEMPLATE/03-research.yml) |
| Đưa phương án ra bàn | `[Proposal] Try private replies for scheduling` | `proposal` | [Đề xuất](ISSUE_TEMPLATE/04-proposal.yml) |
| Viết hoặc sửa tài liệu | `[Docs] Add a diagram for pending invitations` | `documentation` | [Tài liệu](ISSUE_TEMPLATE/05-documentation.yml) |

Đọc mẫu trên nhánh đích. Nếu mẫu mới chỉ có trên nhánh đang làm, dùng nội dung đó để soạn và tự điền các thông tin cần thiết. Có thể mở Issue trống hoặc bỏ các mục chưa cần. Khi tạo qua CLI, chọn nhãn trực tiếp và kiểm tra lại trên GitHub.

Thêm `minutes` khi ghi biên bản, `decision` khi có nguồn xác nhận điều đã chốt, `blocked` khi đã rõ đang chờ gì. Gỡ `blocked` khi hết vướng.

## Tạo Issue

1. Tìm theo chủ đề và các link đã có để tránh trùng. Mô tả Issue nêu vấn đề, mục tiêu và link tài liệu. Ghi tiến độ, chỗ còn vướng, người đã nhận và mốc cập nhật họ hẹn, kể cả khi chưa có lịch họp. Nếu chưa có phương án, bắt đầu từ câu hỏi đang bí.
2. Với Issue con, dùng quan hệ **sub-issue** của GitHub khi được giao liên kết. Kiểm tra đúng cha và con, tận dụng Issue có sẵn. Mọi loại việc đều có thể đứng riêng hoặc làm việc con. Số Issue con và số PR tùy cách nhóm làm.
3. Nếu được giao chuẩn bị cả buổi, có thể mở PR chính ngay khi có bản đầu. Trên Issue, đặt link đến PR và ghi rõ tệp nào nên mở trước. Nếu có nhiều PR, dẫn lại các phần liên quan để cả sáu tìm được bản chung.

## Tạo hoặc cập nhật PR

- Kiểm tra nhánh nguồn và nhánh đích. Xem [cách đặt tên nhánh](../AGENTS.md#khi-được-giao-việc-trên-github) và [quy ước commit](../AGENTS.md#khi-được-giao-commit). Mặc định mở vào `main`. Nếu có PR cho nhánh đó, đối chiếu phạm vi và tiếp tục trên PR đúng việc.
- Xem [mẫu PR](pull_request_template.md). Tiêu đề nói đúng phần thay đổi trên PR. Ví dụ Issue chuẩn bị buổi họp dùng `[Meeting]`, PR riêng bổ sung sơ đồ có thể dùng `[Docs]`.
- Dẫn Issue chính trước, mỗi Issue liên quan một dòng `Refs #<số>`. Nếu chưa có Issue, bỏ dòng này. Với Issue họp, giữ mở để ghi biên bản và bàn giao. Tránh từ khóa tự đóng như `Closes` và `Fixes` hoặc liên kết tự đóng trong Development.
- Đầu mô tả PR ghi tệp cần mở trước, phần vừa đổi, lý do và ai cần xem lại mục nào. Khi có thay đổi quan trọng, cập nhật ngay tại đó. Ghi cách xem, kết quả kiểm tra và phần còn thiếu. Giữ các link và thông tin cũ còn đúng.
- Trong Issue, PR và lời bàn giao, dẫn tới tài liệu đang sửa bằng tên nhánh nguồn. Chưa có nhánh hay tệp thì bỏ dòng tương ứng. Sau khi gộp, dùng `main` cho tài liệu chung. Khi cần đối chiếu lịch sử, dẫn tới đúng commit.
- Khi được yêu cầu tạo nháp, dùng `--draft`. Khi cập nhật PR nháp, giữ Draft. Nếu được dặn không mời ai, bỏ tùy chọn reviewer và không gọi tên tài khoản hoặc đội để nhờ review trong mô tả hay bình luận.

## Gán người và thông tin theo dõi

| Trường | Cách chọn |
| --- | --- |
| Labels | Gắn nhãn chính theo bảng trên. PR cùng việc thường dùng nhãn của Issue chính. Với PR chỉ xử lý một phần, chọn theo thay đổi thực tế. Giữ nhãn phụ còn phù hợp. |
| Assignees | Issue họp gán người chủ trì, việc khác gán người đã nhận. PR gán người phụ trách phần thay đổi nếu đã xác nhận. Dùng cùng assignee với Issue khi đúng cùng người. Nếu chưa biết tài khoản, để trống và báo lại. Không suy đoán từ tên trong ví dụ. |
| Milestone, Project | Đối chiếu Issue chính và kế hoạch nhóm. Dùng lại khi PR thực sự thuộc cùng mốc hoặc dự án. Nếu chưa có thì để trống. Không tự tạo mới, chuyển mốc hay thay người đã được gán. |
| Reviewers | Người nhận việc và người review là hai vai trò riêng. Chỉ mời đúng người hoặc đội được chỉ định. Không tự mời năm bạn còn lại, không mời lại sau mỗi lần push. |

## Khi review và sau họp

- Dùng bình luận để trao đổi, dẫn lại góp ý cũ và chỗ vừa sửa. Khi gửi review, chọn **Comment** để góp ý, **Request changes** khi cần sửa trước khi dùng hoặc **Approve** khi đã xem và thấy đủ. Với đề cương, 5/5 nghĩa là cả năm bạn còn lại xác nhận đã sẵn sàng họp. Cả nhóm quyết định phương án khi họp.
- Người phụ trách PR chọn lúc gộp. Giữ PR chính mở khi còn chuẩn bị và review, đến khi chủ trì xác định bản sẽ dùng. Nếu đã gộp trước khi đủ 5/5, dẫn đúng bản đó và ghi ai còn cần xem.
- GitHub giữ lượt Approve khi push. Nếu chỉ sửa trình bày, không cần mời lại. Khi sửa nội dung quan trọng, người sửa chủ động mời những bạn liên quan review lại. Agent chỉ gửi lời mời khi được giao. Với đề cương, chờ các bạn đó xác nhận lại trước khi tính vào 5/5.
- Khi được nhờ gộp, kiểm tra quy tắc hiện hành của `main`. Cần ít nhất một người khác Approve và giải quyết các luồng review còn mở. Kiểm tra cả yêu cầu sửa đang chặn gộp, dù luồng trao đổi đã được giải quyết. Không tự đổi Draft, mời người hay bỏ yêu cầu sửa để đạt điều kiện.
- Sau họp, đính kèm biên bản hoặc link bản đầy đủ trong bình luận trên PR chính, kể cả khi đã merge nếu còn bình luận được. Dẫn link bình luận về Issue. Nếu PR bị khóa, gửi biên bản trên Issue và bổ sung link trên PR khi có thể.
- Khi [hoàn thiện Issue](../templates/close-issue.md), giữ tiền tố gốc, lời giao và link cũ. Với việc riêng như sửa tài liệu, kiểm tra và gửi link kết quả, không cần biên bản. Ghi kết quả, việc tiếp theo, ai đã nhận, mốc cập nhật và nơi theo dõi. Nếu chưa ai nhận, ghi “chưa phân công” và giữ việc đó ở một Issue đang mở. Chỉ đóng khi đã bàn giao và được giao đóng.

## Kiểm tra trên GitHub

Sau khi tạo, sửa hoặc push, đọc lại mục vừa làm trên GitHub. Thay `10` và `14` bằng số thật. Nếu có Issue con, kiểm tra cả hai chiều.

```sh
gh issue view 10 --repo Ultron-HCMUS/project-docs --json number,url,state,title,body,labels,assignees,milestone,projectItems,parent,subIssues
gh pr view 14 --repo Ultron-HCMUS/project-docs --json number,url,state,title,body,baseRefName,headRefName,headRefOid,isDraft,labels,assignees,milestone,projectItems,reviewRequests,closingIssuesReferences
```

Đối chiếu với yêu cầu, mẫu, Issue chính và thông tin có trước khi sửa. Kiểm tra link, số Issue và nguy cơ tự đóng nhầm. Khi push, đối chiếu `headRefOid` với `git rev-parse HEAD`. PR chỉ lưu nháp, không mời ai thì cần thấy `isDraft: true` và `reviewRequests: []`.

Sửa sai sót trong phạm vi được giao rồi đọc lại. Nếu thiếu quyền đọc Project hoặc chưa xác định đúng người, kiểm tra tiếp các trường còn lại và nói rõ phần chưa xác minh. Trả link Issue, PR, nhánh, trạng thái Draft hay Ready, nhãn, người được gán, mốc, reviewer và kết quả kiểm tra liên quan.
