# Dùng GitHub để cả nhóm cùng chuẩn bị

Ví dụ Vỹ nhận buổi tới ở #10 và mở PR #14. Thay các số này bằng số thật khi dùng. Nhóm có thể mở thêm task và PR tùy công việc phát sinh.

**Repo đang công khai.** Người chưa đăng nhập cũng có thể mở [tệp đính kèm](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files). Kiểm tra nội dung trước khi tải lên, kể cả ảnh chụp và biên bản. Nếu bản gốc cần giới hạn người xem, lưu riêng và chỉ đăng phần được phép chia sẻ công khai.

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

Khi có tiến triển hoặc đổi người nhận, cập nhật ngay trên Issue để ai quay lại cũng thấy **đã làm tới đâu, còn chờ gì, ai làm tiếp và khi nào báo lại**. Nếu vừa thống nhất qua chat riêng, chỉ ghi lại phần đã được phép chia sẻ. Cập nhật tiến độ bằng bình luận là đủ.

## Khi nào nên tách Issue con?

Nếu chỉ cần hỏi hoặc sửa nhanh, cứ bình luận tại chỗ. Nếu một phần có kết quả riêng cần theo dõi, có thể tách ra. **Issue con dùng được cho mọi loại việc.** Một việc độc lập không cần Issue cha.

Ví dụ #10 là buổi họp về quyền chia sẻ. Phúc muốn thử xem khi người dùng đổi phiên, Ultron có nhầm hai lời mời không. Phúc có thể mở một Issue nghiên cứu riêng, gắn vào #10 rồi dẫn lại kết quả trên PR chuẩn bị buổi họp.

- **Tạo mới** — Trong Issue cha, chọn **Create sub-issue**.
- **Gắn việc đã có** — Mở menu cạnh **Create sub-issue**, chọn **Add existing issue**. Cách này cũng dùng được khi muốn mở bằng một mẫu trước rồi mới gắn vào Issue cha.

Có thể tách tiếp nếu cần. Không cần thêm nhãn để đánh dấu việc con. [Xem hướng dẫn Issue con của GitHub](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues).

## Khi nhận chuẩn bị một buổi họp

1. Ghi trên Issue ai nhận chủ trì, điều vừa chốt, chỗ còn bí và mốc cập nhật đầu tiên. Lịch họp có thể bổ sung sau.
2. Từ `main`, tạo nhánh như `docs/issue-10-scheduling-agenda`, thêm bản đầu rồi đẩy lên. [Mở PR](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request) vào `main`. Bản đầu có thể chỉ là mục tiêu và vài câu hỏi.
3. Ghi `Refs #10` trong mô tả PR và đặt link tới PR trên Issue. Giữ Issue mở để ghi kết quả sau họp. Khi có tài liệu, chỉ rõ tệp nào nên mở trước.

Nhánh mới dùng `docs/issue-<số>-<tên-ngắn>` cho tài liệu, `chore/issue-<số>-<tên-ngắn>` cho cấu hình. Tên ngắn bằng tiếng Anh, chữ thường, nối bằng dấu gạch ngang. Nếu đã dùng nhánh `issue-10` thì giữ nguyên. Thư mục tài liệu vẫn là `docs/meetings/issue-10/`.

Ở mục **04 · Lịch tuần** trong sổ tay, điền nguyên tên nhánh đã có hoặc nhập tên ngắn nếu định tạo nhánh mới. Điền đường dẫn thật tới tệp cần mở trước. Chưa biết tên nhánh hay chưa có tệp thì cứ để trống, bản sao chép sẽ bỏ qua dòng đó.

Mỗi commit gói gọn một việc, tiêu đề tiếng Anh theo dạng `type(scope): verb + description`. Dùng `docs` cho tài liệu, `chore` cho cấu hình và mẫu GitHub. Khi có Issue, cách tiêu đề một dòng trống rồi ghi `Refs` cùng số Issue như dưới đây.

```text
docs(meetings): add the agenda for the scheduling discussion

Refs #10
```

## Khi mọi người cùng review

- Muốn hỏi một câu, cứ bình luận trên Issue hoặc PR. Khi nói đến một chỗ cụ thể, dẫn link, tên mục hoặc số slide để bạn khác tìm được ngay.
- Muốn nhờ ai xem, có thể chọn **Reviewers** hoặc gọi tên trong bình luận. Nói rõ cần xem khung, một phần hay cả bản và lúc nào mong nhận phản hồi. Sửa xong, dẫn lại góp ý cũ và [mời xem lại](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/requesting-a-pull-request-review) khi cần.
- Có thêm task hay PR thì dẫn phần liên quan về bản chung. Ví dụ, nếu sơ đồ nằm ở PR khác, đưa link đúng bản vào mục đang nói về sơ đồ.
- **Comment** để hỏi hoặc góp ý. **Request changes** khi cần sửa trước khi dùng. **Approve** trên PR đề cương khi đã đọc và thấy đủ nội dung để đem ra bàn. Nếu chưa rõ, cứ nói chỗ còn vướng để cùng gỡ.

Mỗi đợt sửa quan trọng, người sửa cập nhật đầu mô tả PR rồi chủ động mời những bạn liên quan review lại. Ví dụ “Mình thêm bước kiểm tra cả hai lời mời sau khi xác nhận. Phúc xem lại mục 2 và 3 giúp mình nhé.” Chỉ sửa trình bày thì không cần mời lại.

Dùng link theo nhánh của PR cho tài liệu đang sửa trên Issue, mô tả PR và lời bàn giao. Sau khi gộp, dùng link theo nhánh chính cho tài liệu chung. Khi cần xem lại đúng phiên bản đã góp ý, dùng link commit.

Các bạn có thể xem cách nhóm từng trao đổi qua nhiều vòng ở [Issue #177](https://github.com/2609-AWAD-23-3/leetkob/issues/177) và [PR #178 của LeeTKOB](https://github.com/2609-AWAD-23-3/leetkob/pull/178).

## Khi nào được gộp vào main?

**Người phụ trách PR** chọn thời điểm gộp và tự gộp hoặc nhờ một bạn có quyền thực hiện. Với PR chính của buổi họp, người chủ trì giữ PR mở trong lúc cả nhóm còn soạn và review. Khi đã chọn bản sẽ dùng và đủ điều kiện GitHub thì có thể gộp. Nếu đã gộp khi chưa đủ 5/5, ghi link bản dùng để họp, ai còn cần xem và phần nào còn chờ trên Issue.

[Quy tắc Protect main](https://github.com/Ultron-HCMUS/project-docs/rules/30152278) áp dụng cho cả admin. Thay đổi đi qua PR, cần ít nhất **một người khác Approve** và phải giải quyết các luồng review còn mở. GitHub giữ lượt Approve khi push thêm commit. Lượt duyệt cũ không cho biết người duyệt đã xem phần vừa đổi hay chưa. Nhánh `main` được bảo vệ khỏi force-push và xóa.

Nếu [Request changes vẫn chặn gộp](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets#require-a-pull-request-before-merging), nhờ chính người yêu cầu sửa xem lại và duyệt. Bấm **Resolve conversation** chỉ khép lại luồng trao đổi.

**5/5 cho đề cương** là xác nhận của năm bạn đã đọc cả bản và sẵn sàng bàn. GitHub không tự kiểm tra mốc này. Sau khi sửa, xử lý theo mức ảnh hưởng.

- **Chỉ sửa chính tả, trình bày hoặc link tới cùng nội dung** · Kiểm tra lại điều kiện gộp của GitHub. Không cần cả năm xác nhận lại việc đã hiểu.
- **Đổi giả định, ví dụ, phương án hoặc kết luận** · Nêu rõ chỗ đổi và mời những bạn bị ảnh hưởng đọc lại trước khi tính họ đã sẵn sàng. Nếu gần giờ họp vẫn chưa đủ, báo nhóm để chọn phần có thể bàn và phần cần chờ.

Khi khó theo dõi, dùng [mẫu cập nhật trên PR chính](mau-trao-doi.md#cập-nhật-trên-pr-chính-trước-buổi-họp) để ghi bản sẽ họp, chỗ đã đổi, ai đã sẵn sàng và ai còn cần xem phần nào.

## Sau họp, gửi biên bản ở đâu?

Mở lại PR chính, vào **Conversation** và [đính kèm biên bản trong bình luận](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files). Có thể kéo tệp PDF vào ô bình luận hoặc dán link tới bản đã lưu. Nếu PR đã merge mà phần trao đổi vẫn mở, cứ gửi bình luận tại đó. Nếu cuộc trao đổi bị khóa, đặt biên bản ở Issue để cả nhóm đọc được và dẫn lại trên PR khi có thể.

Kiểm tra tệp mở được, sao chép link bình luận về Issue, bổ sung kết quả và hướng đi tiếp. Giữ lời giao và các link cũ. Mỗi việc còn mở cần có nơi theo dõi, người đã nhận và lần cập nhật tới. Nếu chưa ai nhận, ghi “chưa phân công”, giữ Issue theo dõi mở và hẹn lúc nhóm xem lại. [Xem mẫu sau họp](../templates/close-issue.md).

Với việc riêng, chọn **Tài liệu, task độc lập hoặc task con** ở mục **05 · Sau họp**. Kiểm tra và gửi link kết quả trên Issue. Khi đổi tiêu đề, giữ tiền tố gốc. Để trống tiêu đề mới nếu chỉ cần sao chép phần cập nhật.

[Mở danh sách nhãn](https://github.com/Ultron-HCMUS/project-docs/labels) · [Mẫu PR](../.github/pull_request_template.md) · [Mẫu trao đổi](mau-trao-doi.md)
