# Hệ thống có sẵn và bảo mật

Vượng · v1.0 · 25/12/2026 · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Trang mở đầu](../README.md) · [Bản HTML chuyên sâu](./03-existing-systems.html)

## Câu hỏi nhóm đang vướng

Các công cụ hỗ trợ nhiều người đến đâu? Ultron có thể giúp gì thêm khi nhóm đổi người phụ trách?

## Mình đã đọc hoặc thử gì?

Khảo sát tài liệu công khai, chưa chạy thử. Muse và Duet giúp đối chiếu với phương án mỗi người có trợ lý riêng.

| Hệ thống | Cách cộng tác | Điểm cần lưu ý về quyền |
| --- | --- | --- |
| [OpenClaw](https://docs.openclaw.ai/concepts/multi-user#assigning-an-owner) | Cùng làm trong một phiên. | Đổi người phụ trách không tự đổi quyền. Một [Gateway](https://docs.openclaw.ai/gateway/security/trust-model#scope-one-trust-boundary-per-gateway) giả định các bên tin cậy nhau. |
| [Hermes Agent](https://hermesagent.com/docs/user-guide/sessions#shared-vs-isolated-group-sessions) | Bot chung có thể tách phiên theo người gửi. | [Bộ nhớ tích hợp vẫn dùng chung theo agent](https://github.com/NousResearch/hermes-agent/issues/52900#issuecomment-4817283413). [Đề xuất tách theo danh tính](https://github.com/NousResearch/hermes-agent/issues/21574) là hướng thảo luận. |
| [ClickUp Super Agents](https://help.clickup.com/hc/en-us/articles/36926065055127-Super-Agent-privacy-security-and-permissions#:~:text=Transparent%20privacy%20handling) | Giao task và bình luận. | Câu trả lời có thể lộ dữ liệu cho người không được mở nguồn. |
| [Claude Tag](https://claude.com/docs/claude-tag/concepts/personal-connectors#review-results-before-posting) | Cùng làm trong luồng Slack. | Có thể duyệt trước khi đăng kết quả từ kết nối cá nhân. [Kết nối của kênh](https://claude.com/docs/claude-tag/concepts/personal-connectors#what-claude-tag-connectors-in-a-channel-can-reach) có phạm vi riêng. |
| [Muse Network](https://muse.ai/blog/how-we-built-muse-network#:~:text=A%20reviewer%20at%20the%20exit) | Trợ lý trao đổi theo cặp. | Kiểm tra tin gửi theo người nhận. Chưa rõ cách thu hồi theo nhiệm vụ. |
| [Claude Duet](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet#h_6eeea210dc) | Duet theo dõi việc cá nhân, người dùng chia sẻ kết quả. | Chưa rõ người khác có thể tiếp quản việc đang chờ trong Tasks hay không. |

## Mình rút ra điều gì?

**Đổi người phụ trách chưa đủ để xác định ai được đọc dữ liệu và duyệt hành động.** Một ví dụ đối soát chi phí gợi ra ba giả thuyết cần kiểm chứng.

- [G1 · Chia sẻ chọn lọc](./03-existing-systems.html#gap-1) — A gửi hóa đơn. Làm sao để B thấy từng khoản, nhóm chỉ thấy số dư và địa chỉ của A vẫn được giữ kín?
- [G2 · Bàn giao](./03-existing-systems.html#gap-2) — C thay B đối soát. C cần biết vì sao một khoản còn vướng mà không đọc tin riêng của B. Làm sao để B ngừng nhận chi tiết mới nhưng vẫn phụ trách backend?
- [G3 · Hiệu lực phê duyệt](./03-existing-systems.html#gap-3) — B đã duyệt báo cáo 450.000 đồng. A sửa số liệu còn 420.000 đồng trước giờ gửi. Nếu C vừa tiếp quản, ai cần duyệt lại?

**[Đề xuất bàn G2 trước](./03-existing-systems.html#de-xuat-g2)** nếu nhóm thường mất ngữ cảnh khi đổi người. G1 giới hạn thông tin được chuyển. G3 xác định quyết định cần duyệt lại. Nếu chỉ thiếu quyền mở tài liệu, bảng phân quyền có thể đã đủ.

**Gợi ý demo nếu chọn nhóm phần mềm.** Khi bàn giao module, bước nào khiến người mới vẫn phải hỏi lại dù đã có task, biên bản và trợ lý riêng?

[So sánh ba hướng](./03-existing-systems.html#so-sanh-gaps) · Tải tệp HTML và mở bằng trình duyệt để xem đầy đủ.
