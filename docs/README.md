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
