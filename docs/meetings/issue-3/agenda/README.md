# Buổi họp tới · Hiểu hệ thống trước, rồi chọn tình huống

Quân chủ trì · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · Lịch họp chưa chốt

## Vì sao họp buổi này?

Nhóm cần làm rõ hai vấn đề: trợ lý đa người dùng phù hợp với miền ứng dụng nào, và phạm vi hỗ trợ của Ultron tới đâu, chỉ quản lý công việc và tài liệu hay tham gia hỗ trợ trực tiếp trong dự án. Mỗi bạn tìm hiểu một chủ đề để cả nhóm có đủ căn cứ trước khi chọn.

## Đọc gì trước buổi họp?

Cả sáu đọc hết các tệp dưới đây. Cột kết luận được bổ sung khi mỗi bạn gửi kết quả.

| # | Chủ đề | Người phụ trách | Kết luận trong một câu |
| --- | --- | --- | --- |
| 1 | [Ứng dụng của trợ lý dùng chung](references/01-applications.md) | Phú | chưa có |
| 1B · Đề xuất | [Mô hình triển khai và vận hành](references/01b-deployment-model.md) · [HTML](references/01b-deployment-model.html) | Vỹ | Ultron chạy ở đâu và ai có thể đọc dữ liệu riêng trên máy đó? |
| 2 | [Mức hỗ trợ](references/02-assistance-level.md) | Vỹ | chưa có |
| 3 | [Hệ thống có sẵn và bảo mật](references/03-existing-systems.md) | Vượng | chưa có |
| 4 | [Bộ nhớ](references/04-memory.md) | Phát | chưa có |
| 5 | [Multi-tenant, multi-user và phân quyền](references/05-access-control.md) · [HTML trình chiếu](references/05-access-control.html) | Phúc | Đề xuất demo phân quyền trong một Workspace. |
| 6 | [Riêng tư](references/06-privacy.md) | Quân | chưa có |

## Trong buổi họp

1. **Trình bày, khoảng 75 phút.** Mỗi chủ đề 7–8 phút, thêm 4–5 phút hỏi đáp.
2. **Chọn hướng, khoảng 45 phút.** Nêu các tình huống có thể dùng Ultron. Với mỗi tình huống, thử hỏi: nếu mỗi người dùng một trợ lý riêng thì có làm được không?

## Những điểm còn khác ý

Chưa có. Bổ sung khi mọi người góp ý trên PR.

## Cuối buổi cần chốt

- Ultron phục vụ ai trước và giải quyết vấn đề gì.
- 3 tình huống cốt lõi, trong đó có một tình huống để demo.
- Trong từng tình huống, Ultron tự làm gì, phải hỏi ai và không được chia sẻ gì.
- Câu hỏi còn mở, ai tìm hiểu tiếp, khi nào cập nhật và xem ở đâu.

## Để sau khi chốt use case

Các nội dung dưới đây thuộc giai đoạn thiết kế, chưa cần tìm hiểu cho buổi này.

- **Ứng dụng:** vai trò cụ thể của Ultron trong từng use case.
- **Mức hỗ trợ:** ma trận tác vụ và mức độ tự chủ, thẩm quyền phê duyệt, phạm vi hỗ trợ cho cá nhân so với cho nhóm, cơ chế chủ động (proactivity).
- **Hệ thống có sẵn và bảo mật:** phân tích các mối đe dọa (prompt injection, memory poisoning, lạm dụng quyền của công cụ), chiến lược phát triển (fork, tích hợp hay tự xây dựng phần lõi).
- **Bộ nhớ:** mô hình dữ liệu, vòng đời, xử lý thông tin mâu thuẫn, điều kiện chuyển từ bộ nhớ cá nhân sang bộ nhớ chung và truy vết nguồn gốc (provenance).
- **Phân quyền:** mức cách ly dữ liệu, mô hình RBAC, ABAC hay ReBAC, các điểm kiểm tra quyền, danh tính của Ultron khi thực hiện hành động.
- **Riêng tư:** tách các quyền sử dụng, tiết lộ, lưu trữ và hành động, rò rỉ qua suy luận, cơ chế bảo vệ, chỉ số và bộ kiểm thử.
