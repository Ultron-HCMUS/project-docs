# Lưu tài liệu sao cho cả nhóm dễ tìm?

[Sổ tay V9](handbook.html) là một tệp HTML độc lập. Để dùng bộ ví dụ có hình và trang liên kết ở bên dưới, tải cả thư mục `examples/meetings/issue-10/` rồi mở `agenda/index.html`.

Điều cần nhất là từ Issue hay PR chính, ai cũng biết **mở tệp nào trước** và tìm được biên bản sau buổi họp. Nếu chỉ có một bộ slide, dẫn thẳng tới slide. Nếu tài liệu có hình, sơ đồ hay nhiều nguồn, có thể đặt chúng cùng thư mục và dùng một trang HTML để mở đầu.

## Ví dụ một buổi có nhiều tệp

```text
docs/
├── meetings/
│   └── issue-10/
│       ├── agenda/
│       │   ├── index.html              ← mở ở đây
│       │   ├── assets/style.css
│       │   └── references/
│       │       ├── sharing.html
│       │       └── replies.svg
│       └── minutes/summary.html         ← biên bản nếu lưu trong repo
└── decisions/                           ← quyết định cần tra lại lâu dài
```

Dùng số Issue như `issue-10` giúp giữ đường dẫn ổn định khi đổi tiêu đề. Đây là một cách sắp xếp. Chỉ tạo thư mục cần dùng. HTML, slide, PDF, văn bản hay định dạng khác đều được miễn cả nhóm mở được.

- **Có nhiều tệp phụ?** Dùng đường dẫn tương đối và gửi cả thư mục. Thử mở lại sau khi giải nén để kiểm tra hình và link.
- **Có thêm việc hoặc PR liên quan?** Dẫn đến đúng tài liệu từ bản chung. Ví dụ Phúc vẽ sơ đồ ở PR riêng, Vỹ gắn sơ đồ vào phần cả nhóm sẽ xem.
- **Dùng link ngoài?** Kiểm tra quyền xem. Nếu nội dung thay đổi thường xuyên, ghi bản đã dùng để hôm sau còn tra được.

## Mở thử một bộ có nhiều tệp

Trong gói mẫu, giải nén cả thư mục rồi mở [trang chính](../examples/meetings/issue-10/agenda/index.html). Từ đó có thể xem hai cách trả lời và hình minh họa. Mở [biên bản minh họa](../examples/meetings/issue-10/minutes/summary.html) để xem cách ghi điều đã thống nhất, câu còn mở và hướng tiếp theo.

## Tìm lại sau họp

Gửi biên bản trong bình luận trên PR chính. Nếu biên bản là một trang HTML phụ thuộc nhiều tệp, có thể dẫn tới bản đầy đủ trong repo. Đưa link bình luận vào Issue để lần sau tìm theo chủ đề là thấy cả tài liệu và kết quả. [Xem mẫu cập nhật Issue](../templates/close-issue.md).

## Nghiên cứu độc lập

Ví dụ Phúc nhận tìm cách kiểm tra Ultron có nhớ đúng thông tin của từng người không.

1. Trên Issue `[Research] Compare memory evaluation methods`, Phúc ghi câu hỏi, phạm vi và hẹn thứ Tư gửi kết quả đầu tiên. Lần này chỉ thử hai người có lịch gần giống nhau.
2. Phúc dùng hai lịch giả, ghi nguồn, cách thử và giới hạn theo [mẫu nghiên cứu](../templates/nghien-cuu.md). Nếu cần nhiều tệp, có thể bắt đầu từ `docs/research/memory-evaluation/README.md` và dẫn link từ Issue.
3. Phúc gửi bản thử qua PR để các bạn làm lại. Giả sử cả hai cách đều tìm đúng giờ nhưng chưa phân biệt được ai được xem. Ghi rõ điều đã kiểm tra và vì sao chưa chọn được cách nào.
4. Nếu đã trả lời đến hết phạm vi ban đầu, dẫn kết quả về Issue rồi đóng, kể cả khi chưa tìm ra giải pháp. Nếu còn thiếu phép thử đã hẹn thì giữ mở và hẹn lần cập nhật tiếp. Không cần họp riêng.

Cùng câu hỏi thì bổ sung vào tài liệu cũ và ghi ngày. Có câu hỏi mới, chẳng hạn cách kiểm tra quyền xem, có thể mở Issue khác và dẫn lại kết quả trước.

## Quyết định cần tra lại

Chỉ ghi những điều có căn cứ và cần dùng lâu dài. Mỗi dòng dẫn tới nơi giải thích lý do. Khi thay đổi, giữ dòng cũ, đánh dấu **Đã thay thế** và dẫn tới bản mới. Đề xuất còn bàn tiếp nằm ở Issue. Nếu cần giải thích dài, dùng [mẫu quyết định](../templates/quyet-dinh.md) trong `docs/decisions/`.

| Nội dung | Trạng thái | Nguồn |
| --- | --- | --- |
| Gộp vào `main` qua PR, cần một người khác duyệt và giải quyết các luồng review | Đang áp dụng | [Cấu hình ghi ở Issue #1](https://github.com/Ultron-HCMUS/project-docs/issues/1#issuecomment-7924350977) · [Quy tắc đang dùng](https://github.com/Ultron-HCMUS/project-docs/rules/30152278) |

## Khi sửa sổ tay

Sửa quy ước ở [CONTRIBUTING.md](../CONTRIBUTING.md), thao tác ở [hướng dẫn GitHub](../guide/github.md), lời nhờ ở [hướng dẫn agent](../guide/work-with-agents.md) và mẫu ở `templates/` hoặc `.github/`. Sau đó đối chiếu ví dụ và mục tương ứng trong [sổ tay dùng offline](handbook.html). Thử mở riêng HTML để chắc rằng người tải một tệp vẫn đọc được bản mới.
