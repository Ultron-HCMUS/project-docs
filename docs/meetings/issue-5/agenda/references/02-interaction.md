# 02 · Quân — Tương tác và quyền riêng tư

[Đề cương #6](../README.md) · Khung tùy chỉnh, chưa có kết luận. Có thể dẫn link báo cáo riêng tại đây.

**A nhắn riêng rằng chiều thứ Năm bận và cho phép dùng trạng thái này để xếp buổi review. B hỏi trong nhóm. Ultron có thể trả lời gì ở từng kênh?**

## Cùng một yêu cầu, nhiều người nhận

Dẫn giả định tài khoản từ [01](01-user-workspace.md) và kết luận Privacy ở [#3](https://github.com/Ultron-HCMUS/project-docs/issues/3). Viết câu Ultron sẽ nói, gồm cả câu hỏi xin phép khi thiếu đồng thuận.

| Bước | Kênh và người nhận | Dữ liệu được dùng | Nội dung được phép trả | Cần ai đồng ý? |
|---|---|---|---|---|
| A báo lịch bận | Riêng A | … | … | … |
| B đề nghị tìm giờ | Nhóm | … | … | … |
| Ultron cần xác nhận với A | Riêng A | … | … | … |
| Đề xuất giờ chung | Nhóm | … | … | … |
| B hỏi lại căn cứ | Riêng B | … | … | … |

## Giới hạn của hai hình thức triển khai

Nêu nguyên tắc chung trước. Với từng hình thức, phân biệt dữ liệu đi qua máy nào, ai vận hành máy đó và ai thấy kết quả trong giao diện. Với app và backend, ghi giả định nơi chạy tool nếu ảnh hưởng đến nội dung truyền đi.

| Dữ liệu | Ai đã thấy? | Còn được sử dụng sau thu hồi? | Điều chưa thể cam kết |
|---|---|---|---|
| Tin gốc của A | … | … | … |
| Trạng thái bận đã rút gọn | … | … | … |
| Tin đã gửi vào nhóm | … | … | … |

## Đối chiếu

- Cung cấp cho [Phú](03-core-workflows.md) quy tắc hỏi và trả lời cho từng luồng. Phú mô tả các bước nghiệp vụ.
- Đối chiếu nguồn dữ liệu ở [04](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-9-hermes-research/docs/meetings/issue-5/hermes-research/04-memory.md) và quyền truy cập ở [05](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-9-hermes-research/docs/meetings/issue-5/hermes-research/05-identity.md). Phân biệt mong muốn của Ultron với điều đã kiểm tra trên Hermes.
- Nêu một câu cần cả nhóm quyết định. Dành kiểm thử thu hồi chi tiết cho vòng sau.
