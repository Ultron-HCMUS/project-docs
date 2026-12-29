# 03 · Phú — Ba luồng nghiệp vụ chính

[Đề cương #6](../README.md) · Khung tùy chỉnh, chưa có kết luận. Có thể dẫn link báo cáo riêng tại đây.

**A phụ trách Authentication, B phụ trách Payment. Hai người cùng dùng Ultron sẽ bớt được thao tác nào so với dùng lịch chung, bảng việc và trợ lý riêng?**

Dùng [giả định 01](01-user-workspace.md) và [nguyên tắc 02](02-interaction.md). Bắt đầu bằng một yêu cầu bình thường, hoàn thành từng luồng trước khi thêm ngoại lệ. Các câu dưới đây chỉ là điểm xuất phát.

## U1 · Điều phối lịch và phân công

B nhờ tìm giờ review mà cả hai đều tham gia được và nhờ A chuẩn bị tài khoản thử. Xác định lúc nào mới là đề xuất, ai xác nhận trước khi ghi lịch và thông tin riêng nào cần giữ lại.

## U2 · Tiến độ và phụ thuộc

B cần tài khoản thử trước khi kiểm thử Payment. A báo dự kiến giao muộn một ngày. Ultron lấy trạng thái từ đâu, báo cho ai, và cần ai đồng ý để đổi kế hoạch?

## U3 · Hỏi đáp và bàn giao

A bàn giao kiểm thử đăng nhập cho B. B hỏi bước tiếp theo và tài liệu liên quan. Tách hướng dẫn chung khỏi ghi chú riêng, nêu nguồn và công việc B có thể tiếp tục.

## Điền một bảng cho mỗi luồng hoặc dùng sơ đồ tương đương

| Bước | Người và kênh | Ultron làm gì | Ai xác nhận | Kết quả, người nhận |
|---|---|---|---|---|
| Điều kiện ban đầu và yêu cầu | … | … | … | … |
| Thu thập dữ liệu được phép | … | … | … | … |
| Đề xuất và xác nhận | … | … | … | … |
| Thực thi và trả kết quả | … | … | … | … |

| Luồng | Trạng thái sau khi xong | Bước giảm được so với cách hiện tại | Bằng chứng cần từ Hermes |
|---|---|---|---|
| U1 | … | … | … |
| U2 | … | … | … |
| U3 | … | … | … |

Đề xuất một luồng để demo và lý do. Chuyển từng điểm còn thiếu sang [07](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-9-hermes-research/docs/meetings/issue-5/hermes-research/07-gap-analysis.md) qua Vượng. Xung đột giữa hai lệnh ngang quyền nằm ở [phụ lục B](../validation-scenarios.md).
