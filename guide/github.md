# Dùng GitHub để cả nhóm cùng chuẩn bị

Ví dụ Vỹ nhận buổi tới ở #10 và mở PR #14. Thay các số này bằng số thật khi dùng. Nhóm có thể mở thêm task và PR tùy công việc phát sinh.

## Mở Issue cho việc gì?

Có thể mở Issue bất kỳ lúc nào, kể cả khi chưa có buổi họp. Chọn mẫu gần với việc đang làm hoặc dùng **Blank issue** nếu chỉ cần vài dòng. Các ô gợi ý đều có thể bỏ qua.

| Mình cần làm gì? | Mẫu để bắt đầu | Nhãn gắn sẵn |
| --- | --- | --- |
| Chuẩn bị slide, đề cương và nội dung cả nhóm sẽ bàn | Chuẩn bị buổi họp tiếp theo | `meeting` |
| Theo dõi một việc cụ thể, độc lập hoặc thuộc một việc lớn hơn | Theo dõi một việc | `task` |
| Tìm nguồn, kiểm tra giả định, so sánh các lựa chọn | Tìm hiểu một câu hỏi | `research` |
| Có một hướng muốn cả nhóm phản biện trước khi chọn | Đề xuất một hướng đi | `proposal` |
| Viết hoặc sửa tài liệu, bổ sung hình hay ví dụ | Viết hoặc sửa tài liệu | `documentation` |

Ba nhãn còn lại có thể thêm khi cần. Dùng `blocked` khi đang chờ thông tin, quyền truy cập hoặc một việc khác. Ghi ngắn gọn đang chờ gì, gỡ nhãn khi làm tiếp được. Dùng `minutes` cho biên bản và `decision` khi đã có kết luận kèm nguồn. Ví dụ, nhóm có thể ghi kết luận ngay trên Issue đề xuất rồi đổi nhãn từ `proposal` sang `decision`.

## Khi nào nên tách Issue con?

Nếu chỉ cần hỏi hoặc sửa nhanh, cứ bình luận tại chỗ. Nếu một phần có kết quả riêng cần theo dõi, có thể tách ra. **Issue con dùng được cho mọi loại việc.** Một việc độc lập không cần Issue cha.

Ví dụ #10 là buổi họp về quyền chia sẻ. Phúc muốn thử xem khi người dùng đổi phiên, Ultron có nhầm hai lời mời không. Phúc có thể mở một Issue nghiên cứu riêng, gắn vào #10 rồi dẫn lại kết quả trên PR chuẩn bị buổi họp.

- **Tạo mới** — Trong Issue cha, chọn **Create sub-issue**.
- **Gắn việc đã có** — Mở menu cạnh **Create sub-issue**, chọn **Add existing issue**. Cách này cũng dùng được khi muốn mở bằng một mẫu trước rồi mới gắn vào Issue cha.

Có thể tách tiếp nếu cần. Không cần thêm nhãn để đánh dấu việc con. [Xem hướng dẫn Issue con của GitHub](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues).

## Khi nhận chuẩn bị một buổi họp

1. Tạo Issue, chọn người chủ trì. Chỉ cần vài dòng về điều vừa chốt, chỗ còn bí và lịch nếu đã biết.
2. Từ `main`, tạo nhánh như `issue-10`, thêm bản đầu rồi đẩy lên. [Mở PR](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request) vào `main`. Bản đầu có thể chỉ là mục tiêu và vài câu hỏi.
3. Ghi `Refs #10` trong mô tả PR và đặt link tới PR trên Issue. Giữ Issue mở để ghi kết quả sau họp. Khi có tài liệu, chỉ rõ tệp nào nên mở trước.

## Khi mọi người cùng review

- Muốn hỏi một câu, cứ bình luận trên Issue hoặc PR. Khi nói đến một chỗ cụ thể, dẫn link, tên mục hoặc số slide để bạn khác tìm được ngay.
- Muốn nhờ ai xem, có thể chọn **Reviewers** hoặc gọi tên trong bình luận. Nói rõ cần xem khung, một phần hay cả bản. Sửa xong, dẫn lại góp ý cũ và [mời xem lại](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/requesting-a-pull-request-review) khi cần.
- Có thêm task hay PR thì dẫn phần liên quan về bản chung. Ví dụ, nếu sơ đồ nằm ở PR khác, đưa link đúng bản vào mục đang nói về sơ đồ.
- **Comment** để hỏi hoặc góp ý. **Request changes** khi cần sửa trước khi dùng. **Approve** trên PR đề cương khi đã đọc và thấy đủ nội dung để đem ra bàn. Nếu chưa rõ, cứ nói chỗ còn vướng để cùng gỡ.

Các bạn có thể xem cách nhóm từng trao đổi qua nhiều vòng ở [Issue #177](https://github.com/2609-AWAD-23-3/leetkob/issues/177) và [PR #178 của LeeTKOB](https://github.com/2609-AWAD-23-3/leetkob/pull/178).

## Khi nào được gộp vào main?

[Quy tắc Protect main](https://github.com/Ultron-HCMUS/project-docs/rules/30152278) áp dụng cho cả admin. Thay đổi đi qua PR, cần ít nhất **một người khác Approve** và phải giải quyết các luồng review còn mở. Khi phần thay đổi trên PR được sửa, GitHub bỏ lượt duyệt cũ để mọi người xem lại bản mới. Nhánh `main` được bảo vệ khỏi force-push và xóa.

**5/5 cho đề cương** giúp nhóm biết năm bạn còn lại đã sẵn sàng tham gia bàn. GitHub không tự kiểm tra mốc này. Một PR sửa lỗi chính tả vẫn cần một người khác duyệt, còn phương án của đồ án do cả nhóm quyết định khi họp.

## Sau họp, gửi biên bản ở đâu?

Mở lại PR chính, vào **Conversation** và [đính kèm biên bản trong bình luận](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files). Có thể kéo tệp PDF vào ô bình luận hoặc dán link tới bản đã lưu. Nếu PR đã merge mà phần trao đổi vẫn mở, cứ gửi bình luận tại đó. Nếu cuộc trao đổi bị khóa, đặt biên bản ở Issue để cả nhóm đọc được và dẫn lại trên PR khi có thể.

Kiểm tra tệp mở được, sao chép link bình luận về Issue, bổ sung kết quả và hướng đi tiếp. [Xem mẫu sau họp](../templates/close-issue.md).

[Mở danh sách nhãn](https://github.com/Ultron-HCMUS/project-docs/labels) · [Mẫu PR](../.github/pull_request_template.md) · [Mẫu trao đổi](mau-trao-doi.md)
