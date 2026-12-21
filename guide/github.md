# Dùng GitHub để cả nhóm cùng chuẩn bị

Ví dụ Vỹ nhận buổi tới ở #10 và mở PR #14. Thay các số này bằng số thật khi dùng. Nhóm có thể mở thêm task và PR tùy công việc phát sinh.

## Khi vừa nhận việc

1. Tạo Issue, chọn người chủ trì. Chỉ cần vài dòng về điều vừa chốt, chỗ còn bí và lịch nếu đã biết.
2. Từ `main`, tạo nhánh như `issue-10`, thêm bản đầu rồi đẩy lên. [Mở PR](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request) vào `main`. Bản đầu có thể chỉ là mục tiêu và vài câu hỏi.
3. Ghi `Refs #10` trong mô tả PR và đặt link tới PR trên Issue. Giữ Issue mở để ghi kết quả sau họp. Khi có tài liệu, chỉ rõ tệp nào nên mở trước.

## Khi mọi người cùng review

- Muốn hỏi một câu, cứ bình luận trên Issue hoặc PR. Khi nói đến một chỗ cụ thể, dẫn link, tên mục hoặc số slide để bạn khác tìm được ngay.
- Muốn nhờ ai xem, có thể chọn **Reviewers** hoặc gọi tên trong bình luận. Nói rõ cần xem khung, một phần hay cả bản. Sửa xong, dẫn lại góp ý cũ và [mời xem lại](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/requesting-a-pull-request-review) khi cần.
- Có thêm task hay PR thì dẫn phần liên quan về bản chung. Ví dụ, nếu sơ đồ nằm ở PR khác, đưa link đúng bản vào mục đang nói về sơ đồ.
- **Comment** để hỏi hoặc góp ý. **Request changes** khi cần sửa trước khi dùng. **Approve** trên PR đề cương khi đã đọc và thấy đủ nội dung để đem ra bàn. Nếu chưa rõ, cứ nói chỗ còn vướng để cùng gỡ.

Các bạn có thể xem cách nhóm từng trao đổi qua nhiều vòng ở [Issue #177](https://github.com/2609-AWAD-23-3/leetkob/issues/177) và [PR #178 của LeeTKOB](https://github.com/2609-AWAD-23-3/leetkob/pull/178).

## Sau họp, gửi biên bản ở đâu?

Mở lại PR chính, vào **Conversation** và [đính kèm biên bản trong bình luận](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files). Có thể kéo tệp PDF vào ô bình luận hoặc dán link tới bản đã lưu. Nếu PR đã merge mà phần trao đổi vẫn mở, cứ gửi bình luận tại đó. Nếu cuộc trao đổi bị khóa, đặt biên bản ở Issue để cả nhóm đọc được và dẫn lại trên PR khi có thể.

Kiểm tra tệp mở được, sao chép link bình luận về Issue, bổ sung kết quả và hướng đi tiếp. [Xem mẫu sau họp](../templates/close-issue.md).

## Khi đưa bộ tài liệu lên GitHub

Đặt nội dung của bộ tài liệu ở gốc repo, gồm cả thư mục `.github/`. Nếu repo đã có mẫu, đối chiếu và giữ lại phần nhóm đang dùng. [Mẫu PR](../.github/pull_request_template.md) và các mẫu Issue chỉ giúp soạn nhanh. Mọi người có thể dùng ngay cách làm này với tính năng bình luận và review sẵn có.
