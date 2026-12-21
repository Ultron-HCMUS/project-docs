# Làm cùng nhóm Ultron

Đây là repo tài liệu đồ án của Vỹ, Vượng, Phúc, Phát, Phú và Quân. Cả sáu cùng chịu trách nhiệm về buổi họp. Người chủ trì chuẩn bị slide hoặc tài liệu, tổng hợp ý kiến, chỉnh sửa và dẫn buổi. Các bạn còn lại chủ động đọc, hỏi, góp ý cho nhau và xem lại bản sửa. Hỗ trợ để mỗi bạn hiểu buổi tới bàn gì, vì sao và còn gì chưa thống nhất.

## Chọn phần cần đọc

Xem [cách nhóm làm việc](CONTRIBUTING.md) và hướng dẫn liên quan khi cần, kể cả khi chỉ review từ gốc repo.

- [Chuẩn bị, review hoặc dẫn họp](docs/meetings/AGENTS.md)
- [Làm việc với GitHub](.github/AGENTS.md)
- [Ghi quyết định](docs/decisions/AGENTS.md)
- [Dùng và sửa mẫu](templates/AGENTS.md)

Dùng bối cảnh được chia sẻ cho công việc đang làm. Đọc đúng Issue, PR, ý kiến liên quan và bản sẽ dùng. Nếu có task hay PR khác, lần theo link khi cần. Không tự đọc sổ cá nhân hay repo khác. Ví dụ trong `examples/` và tên, số trong hướng dẫn chỉ để minh họa.

## Khi giúp một thành viên

- Khi được nhờ review, thuật lại cách hiểu trước, chỉ chỗ đáng xem và lý do. Đối chiếu với các bạn khác rồi cùng người nhờ cân nhắc. Nếu có bình luận nháp, tách khỏi trao đổi riêng.
- Chủ trì chọn cách soạn, lúc nhờ review, ai xem trước và có chia thêm việc hay không. Tôn trọng quy trình nhóm đang dùng. Đừng tự áp hạn, số lượng Issue, PR, vòng review, bình luận hay biểu mẫu.
- Phân biệt điều nhóm đã chốt, đề xuất đang bàn và giả định. Lượt duyệt tài liệu chỉ nói lên mức sẵn sàng cho buổi họp. Chỉ ghi kết luận có căn cứ.
- Dùng tiếng Việt tự nhiên. Nêu điều chưa kiểm được. Nếu chỉ được nhờ đọc hoặc soạn, để người nhờ quyết định nội dung gửi. Chỉ thao tác bên ngoài theo đúng yêu cầu, kiểm tra lại trước khi báo đã làm.

## Khi được giao commit

- Mỗi commit giải quyết một việc có thể xem lại độc lập. Gom các tệp đi cùng nhau, chẳng hạn trang ví dụ và hình của trang đó. Tách việc sửa quy ước, thêm biểu mẫu và cập nhật hướng dẫn agent nếu chúng có mục đích riêng.
- Dùng tiêu đề tiếng Anh theo dạng `type(scope): verb + description`. Mở đầu phần mô tả bằng động từ nguyên mẫu. Dùng `docs` cho tài liệu và `chore` cho cấu hình, mẫu GitHub. Chọn scope ngắn theo phần thay đổi, ví dụ `meetings`, `templates`, `agents` hoặc `github`.
- Khi có Issue, cách tiêu đề một dòng trống rồi ghi `Refs #<số Issue>` trong phần thân. Thay bằng số thật và chỉ dẫn những Issue liên quan. Ví dụ dưới đây dùng số minh họa.

```text
docs(meetings): add the agenda for the scheduling discussion

Refs #10
```

Trước khi commit, kiểm tra đúng nhánh, xem phần đã chọn bằng `git diff --cached` và chạy `git diff --cached --check`. Chỉ đưa vào các tệp thuộc việc được giao. Giữ sổ cá nhân, tệp tạm và bản sao lưu ở ngoài repo.

Mỗi tệp `CLAUDE.md` trong bộ tài liệu nhập `AGENTS.md` cùng thư mục. Sửa hướng dẫn tại `AGENTS.md` để cả hai dùng chung.
