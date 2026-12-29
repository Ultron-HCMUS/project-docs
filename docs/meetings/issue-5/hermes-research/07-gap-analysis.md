# 07 · Vượng — Đối chiếu Ultron với Hermes

[Đề cương](README.md) · [Yêu cầu buổi họp](https://github.com/Ultron-HCMUS/project-docs/issues/3#issuecomment-8143624335) · [Giả định sản phẩm](https://github.com/Ultron-HCMUS/project-docs/pull/8) · [PR chung](https://github.com/Ultron-HCMUS/project-docs/pull/6)

Các dòng dưới là câu hỏi, chưa phải kết luận về Hermes. Gắn link yêu cầu hoặc đánh dấu giả định. Nếu kết quả phụ thuộc hình thức triển khai, tách hai dòng. Hình thức dùng app và backend chưa chốt nơi thực thi công cụ.

| Điều cần đối chiếu | Nguồn kỹ thuật | Hermes làm được gì và trong điều kiện nào? | Còn thiếu gì? | Hướng và lý do |
|---|---|---|---|---|
| Tài khoản và workspace có cùng ranh giới? | [05](05-identity.md) | … | … | Investigate |
| Cùng người đổi thiết bị có tiếp tục được phiên? | [04](04-memory.md) | … | … | Investigate |
| Điều phối lịch mà không tiết lộ lý do cá nhân | [04](04-memory.md) | … | … | Investigate |
| Cập nhật tiến độ, phát hiện phụ thuộc giữa A và B | [06](06-execution.md) | … | … | Investigate |
| Hỏi đáp chung và bàn giao đúng phạm vi | [04](04-memory.md), [05](05-identity.md) | … | … | Investigate |
| Ai được dùng công cụ của ai? | [05](05-identity.md) | … | … | Investigate |
| Khi nào phải dừng để xin phép? | [06](06-execution.md) | … | … | Investigate |

## Cách chọn hướng

- **Reuse** · Dùng lại trực tiếp khi hành vi khớp yêu cầu.
- **Configure** · Nêu thiết lập cần đổi và giới hạn còn lại.
- **Extend** · Dẫn tới điểm mở rộng và mô tả phần cần bổ sung.
- **Build** · Giải thích vì sao các cơ chế đã khảo sát chưa đáp ứng được.
- **Investigate** · Chưa đủ căn cứ. Ghi điểm chưa biết và cách phân biệt các khả năng.

## Đưa về PR #6

Mỗi mục cần bàn ghi yêu cầu, bằng chứng, khác biệt, lựa chọn đề xuất và một câu hỏi cho nhóm. Phần vượt quá S1–S3 giữ ở trạng thái chưa kiểm chứng. Tình huống đổi máy, xung đột và bàn giao sau duyệt có thể dùng ở vòng sau.

| Câu hỏi còn mở | Cách kiểm chứng | Người đã nhận | Mốc cập nhật và link |
|---|---|---|---|
| … | … | Chưa phân công | … |
