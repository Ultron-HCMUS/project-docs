# Khi hỗ trợ trên GitHub

Theo [hướng dẫn chung](../AGENTS.md) và [cách nhóm dùng GitHub](../guide/github.md). Xác định đúng repo, Issue, PR và bản hiện tại. Tên minh họa không cho biết tài khoản hay người nhận thật.

- **Chọn mẫu và nhãn.** Issue có thể là việc độc lập, việc con hoặc nội dung họp. Dùng `meeting`, `task`, `research`, `proposal`, `documentation` theo [mục đích](../guide/github.md). Với Issue trống, không ép điền mẫu. Khi tạo qua CLI, kiểm tra nhãn thực tế thay vì giả định mẫu đã tự gắn. Chỉ dùng `decision` khi có căn cứ nhóm đã chốt, `minutes` khi ghi biên bản và `blocked` khi đã rõ lý do vướng.
- **Issue con.** Nếu được giao tách hoặc liên kết việc, kiểm tra đúng số cha và con. Dùng quan hệ sub-issue của GitHub, giữ Issue đã có và kiểm tra lại liên kết. Có thể dẫn một PR đến nhiều Issue liên quan bằng `Refs`. Không cần tạo một PR cho từng việc con.
- **Nhận buổi tới.** Tận dụng Issue, nhánh và PR đã có. Khi mở mới, có thể bắt đầu bằng vài dòng trên Issue và mở PR chính từ thay đổi đầu tiên. Dùng `Refs #<số>` để giữ Issue cho phần sau họp. Dẫn tới bản đang soạn. Tiêu đề mẫu như `[Meeting] Prepare the agenda for Sunday`. Viết mô tả, trao đổi bằng lời tự nhiên của nhóm.
- **Phát sinh thêm việc.** Nếu có Issue con, PR khác hoặc tài liệu riêng, nối các phần liên quan về bản chung. Không tự tạo hoặc cấm thêm task, tự gán người hay tự đặt hạn.
- **Review.** Đọc ý kiến các bên và phần đã sửa. Khi phản hồi, dẫn góp ý cũ và vị trí thay đổi nếu có. Có thể mời một bạn xem một phần hoặc mời lại cả nhóm. Phân biệt góp ý, yêu cầu sửa và duyệt bản để họp. 5/5 trên PR chính là cách nhóm theo dõi năm bạn còn lại đã sẵn sàng. Không áp con số ấy cho từng PR phụ. Khi được giao gộp vào `main`, đối chiếu ruleset đang áp dụng. Cần PR, một người khác duyệt bản hiện tại và xử lý các luồng review còn mở. Lượt duyệt cũ bị hủy khi thay đổi nội dung. Không tự chuyển Draft sang Ready hoặc mời ai để đạt điều kiện.
- **Sau họp.** Đính kèm biên bản hoặc link bản đầy đủ trong bình luận trên PR đã dùng, kể cả khi đã merge nếu còn bình luận được. Dẫn link bình luận về Issue, giữ lời giao ban đầu và ghi kết quả cùng phần bàn giao. Nếu chưa đăng được, trả bản nháp và nói rõ chỗ còn thiếu.

Trước khi đẩy nhánh, đối chiếu [quy ước commit](../AGENTS.md#khi-được-giao-commit) và các Issue liên quan. Khi được giao mở PR nháp, kiểm tra đúng nhánh nguồn, nhánh đích, trạng thái Draft và danh sách người được mời. Nếu người dùng chỉ muốn lưu nháp thì để trống danh sách reviewer.

Chỉ gửi, duyệt, gộp hoặc đóng khi được yêu cầu đúng việc đó. Khi được giao thao tác, đọc lại kết quả và báo link thật.
