# Cùng agent chuẩn bị và review

Ví dụ Vỹ chủ trì buổi tới. #10 và #14 là số minh họa. Chọn lời nhờ phù hợp rồi thay bằng link thật hoặc tài liệu đã chia sẻ.

## Khi mới nhận buổi tới

```text
Mình là Vỹ. Tụi mình vừa hiểu yêu cầu đề bài, chưa biết buổi sau nên bàn gì.
Đọc #10 và biên bản gần nhất. Cùng mình nghĩ xem nên bắt đầu từ đâu, vì sao và
có thể đem ví dụ nào ra bàn. Soạn thử khung trên bản đang có ở #14. Chưa đăng gì nhé.
```

## Khi Vỹ cần tổng hợp ý kiến

```text
Đọc #10, #14 và những PR có tài liệu liên quan. Phú và Phát đang hiểu khác nhau ở đâu?
Giúp mình đặt hai ví dụ cạnh nhau trên slide. Chỉ ra điều đã sửa và phần còn cần hỏi lại.
Soạn lời mời mọi người xem bản mới để mình đọc trước.
```

## Khi Vượng được nhờ xem khung

```text
Vỹ nhờ mình xem khung ở #14. Kể lại Vỹ định bàn gì và vì sao.
Có câu nào đang đi quá xa hoặc thiếu ví dụ không? Cùng mình cân nhắc rồi
viết một bình luận ngắn. Đây mới là lần xem khung.
```

## Khi Phúc xem lại

```text
Đối chiếu góp ý cũ của mình với mục “Đổi phiên” trên #14 và sơ đồ ở PR liên quan.
Mình đã kiểm tra được cả hai lời mời chưa? Chỉ đúng chỗ đã sửa và điều còn vướng.
Tách trao đổi riêng với mình khỏi lời nhắn dự định gửi cho Vỹ.
```

## Khi có bản để họp và sau họp

- “Đọc tài liệu và trao đổi của cả nhóm. Mình hiểu buổi tới sẽ bàn lúc nào Ultron được báo bận. Xem mình hiểu thiếu ý nào, điều gì đã chốt và chỗ nào còn khác ý.”
- “Dựa vào ghi chú buổi vừa rồi, giúp mình soạn biên bản, lời nhắn đính kèm trên PR chính và phần cập nhật Issue. Đừng điền kết luận nào chưa có trong ghi chú.”

## Đặt hướng dẫn ở đâu?

Nhóm dùng chung nội dung trong `AGENTS.md`. Bên cạnh mỗi tệp có một `CLAUDE.md` chỉ chứa `@AGENTS.md`. Khi sửa hướng dẫn, cập nhật `AGENTS.md` ở đúng thư mục. Claude Code nhập nội dung từ đó.

| Thư mục | Khi nào cần xem hướng dẫn? |
| --- | --- |
| Gốc repo | Hiểu mục tiêu và tìm hướng dẫn đúng việc. |
| `docs/meetings/` | Chuẩn bị, review, dẫn họp và ghi biên bản. |
| `.github/` | Làm việc với Issue, PR và bình luận. |
| `docs/decisions/` | Ghi điều nhóm đã thực sự thống nhất. |
| `templates/` | Chọn và chỉnh mẫu. |

Nếu công cụ chưa đọc hướng dẫn của phần đang làm, có thể chỉ thẳng tên tệp. Ví dụ “Đọc AGENTS.md ở gốc và docs/meetings/AGENTS.md rồi xem PR cùng mình.” Các tệp hướng dẫn không tự cấp quyền GitHub hay gửi bình luận.

Xem [hướng dẫn Codex](https://developers.openai.com/codex/guides/agents-md/) và [cách Claude Code đọc AGENTS.md và CLAUDE.md](https://code.claude.com/docs/en/memory#agents-md).
