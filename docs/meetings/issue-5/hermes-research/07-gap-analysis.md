# 07 · Đối chiếu Ultron với Hermes

Vượng · v1.1 · 01/01/2027 · [Issue #9](https://github.com/Ultron-HCMUS/project-docs/issues/9) · [Đề cương](README.md) · [Giả định sản phẩm](https://github.com/Ultron-HCMUS/project-docs/pull/8) · [PR chung](https://github.com/Ultron-HCMUS/project-docs/pull/6) · [Bản HTML chuyên sâu](./06-execution.html#doi-chieu)

## Câu hỏi nhóm đang vướng

Phần nào của Ultron dùng lại được từ Hermes, phần nào nhóm phải tự làm?

## Mình đã đọc hoặc thử gì?

Ghép nhu cầu ở mục 01–03 với mã nguồn, tài liệu Hermes v1.1.2 và [kết quả S3c ở mục 06](06-execution.md). Hướng ở cột cuối là đề xuất. Các dòng có dấu * cần Phát hoặc Phúc xác nhận.

| Điều cần đối chiếu | Hermes có gì? | Còn thiếu gì? | Hướng |
| --- | --- | --- | --- |
| Tài khoản và Workspace có cùng ranh giới? * | Allowlist theo bot. Profile tách cấu hình, nhưng [không phải tenant](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/SECURITY.md?plain=1#L214-L225). | Workspace, vai trò, một tài khoản ở nhiều Workspace. | **Build** |
| Cùng người đổi thiết bị có tiếp tục được phiên? * | [Khóa phiên](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/session.py#L752-L798) của tin riêng dựa vào `chat_id`. | Nối danh tính giữa web, app và Telegram. | **Investigate** |
| Điều phối lịch mà không lộ lý do cá nhân * | [`session_search`](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/apps/docs/content/en/user-guide/sessions.mdx?plain=1#L1067) đọc được mọi chat của cùng agent. | Tách “bận” khỏi “lý do”, lưu trạng thái đồng ý chia sẻ. | **Build** |
| Cập nhật tiến độ, phụ thuộc giữa A và B | [Kanban](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/apps/docs/content/en/user-guide/features/kanban.md?plain=1#L131-L139) có liên kết cha–con, người nhận việc là agent. | Phụ thuộc giữa người với người, biết B bị ảnh hưởng. | **Investigate**, nghiêng về Build |
| Hỏi đáp chung và bàn giao đúng phạm vi * | [Bộ nhớ tích hợp](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/apps/docs/content/en/user-guide/features/memory.md?plain=1#L13-L24) nhỏ, theo agent. Có thể nối memory provider ngoài. | Phạm vi theo Workspace, nguồn trích dẫn, quyền xem. | **Extend** |
| Ai được dùng công cụ của ai? * | [Hook trước khi gọi công cụ](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/apps/docs/content/en/user-guide/features/hooks.md?plain=1#L580-L588) và [điểm chọn toolset theo nguồn](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/platforms/base.py#L4532-L4535). | Quyền theo từng người trong cùng profile. | **Extend** |
| Khi nào phải dừng để xin phép? | [Quy tắc theo công cụ](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/apps/docs/content/en/user-guide/security.md?plain=1#L215-L238) và [người duyệt độc lập](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/apps/docs/content/en/user-guide/security.md?plain=1#L500-L509). | Nhiều người cùng đồng ý, duyệt theo phiên bản, [xét người duyệt trên web/app](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/apps/docs/content/en/user-guide/security.md?plain=1#L499). | **Configure** cho công cụ, **Build** cho việc chung |

Reuse là dùng thẳng. Configure là đổi thiết lập. Extend là viết thêm ở điểm mở rộng. Build là tự làm. Investigate là chưa đủ căn cứ.

## Mình rút ra điều gì?

**Nên tách hai loại đồng ý.** Hermes giữ quyền *chạy công cụ*. Backend Ultron giữ quyền *thay đổi việc chung*, gồm ai bị ảnh hưởng, ai phải đồng ý và đồng ý cho phiên bản nào.

- [Vì sao backend phải tự kiểm tra quyền?](./06-execution.html#hai-lop) — [Hook gặp lỗi thì Hermes vẫn chạy tiếp](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/agent/tool_executor.py#L644-L658). Hermes cũng [không biết ai đang bấm trên web/app](./06-execution.html#web-app). Với app trên máy từng người, cổng phê duyệt trên máy cũng không bảo vệ được dữ liệu chung.
- [Khi A giao trễ làm B bị ảnh hưởng](./06-execution.html#tinh-huong) — Hermes mặc định chỉ chờ 5 phút và một người trả lời là xong. Việc chờ B, nhắc và chuyển cho trưởng nhóm cần nằm ở backend.
- [Mỗi người một profile có đủ không?](./06-execution.html#ranh-gioi) — [Định tuyến theo người gửi](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/apps/docs/content/en/user-guide/multi-profile-gateways.md?plain=1#L886-L912) làm được, nhưng bộ nhớ chung cũng bị tách và profile vẫn không phải ranh giới bảo mật.

**Phần chưa kiểm chứng.** Mình chưa có kết quả S1, S2 của mục 04 và chưa thấy lượt S3b chạy qua Telegram của mục 05. Hai kết quả này có thể đổi hướng ở các dòng có dấu *.

**Mình muốn cả nhóm bàn** sáu điểm ở buổi 03/01.

| Câu hỏi | Mình nghiêng về |
| --- | --- |
| A giao trễ khiến B phải dời mốc, ai đồng ý? | A tự báo hạn của A, B quyết mốc của B. Trưởng nhóm chỉ quyết khi B im lặng hoặc hai bên không thống nhất. |
| Chờ B bao lâu? | 24 giờ, nhắc một lần. Im lặng không tính là đồng ý. |
| Web/app gọi Hermes bằng cách nào? | Chỉ qua backend Ultron, khóa API không rời máy chủ. |
| Admin có được tự duyệt yêu cầu của mình? | Không, nếu ảnh hưởng người khác. Hermes hiện cho phép. |
| MVP có bật `terminal` cho agent chung? | Tắt, để không có đường vòng quanh bước duyệt. |
| Demo trên Windows hay Linux? | Linux hoặc container, cho tới khi rõ lỗi ghi đè. |
