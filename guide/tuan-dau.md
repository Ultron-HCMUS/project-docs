# Một tuần cả sáu cùng chuẩn bị

Vỹ nhận soạn tài liệu và dẫn buổi tới. Từ lúc có #10, cả sáu cùng theo dõi, góp ý cho nhau và xem lại chỗ đã sửa. Đến hôm họp, thử hỏi Phú hay Quân thì bạn nào cũng kể được nhóm sắp bàn gì. Các lời thoại, số Issue và PR dưới đây là ví dụ.

## Cuối buổi · Vỹ nhận #10 và mở luôn PR

Cả nhóm mới làm rõ yêu cầu của đề tài. Ultron là một trợ lý phục vụ nhiều người, có thông tin riêng và chung, có phân quyền. Chưa ai chắc nên khảo sát, vẽ kiến trúc hay thử một tình huống trước.

```text
[Meeting] Prepare the agenda for Sunday
Tụi mình họp lại lúc 20 giờ Chủ nhật.
Hôm nay tụi mình mới chốt cách hiểu đề.
Vỹ nhận chuẩn bị nội dung và dẫn buổi sau.
Tối thứ Hai mình gửi khung đầu tiên. Nếu còn bí, mình ghi câu hỏi lên đây.
```

Vỹ tạo nhánh `docs/issue-10-scheduling-agenda` từ `main`, thêm một trang đầu tiên có mục tiêu buổi họp, commit rồi đẩy lên GitHub. Vỹ mở PR #14 từ nhánh đó vào `main`, ghi `Refs #10` và gắn đường dẫn PR lên đầu #10.

Ví dụ phần Vỹ đưa lên PR #14 lúc mới nhận việc.

```text
[Meeting] Draft the agenda for Sunday

Refs #10
Mình đang chuẩn bị cho buổi 20 giờ Chủ nhật. Mình sẽ cập nhật tài liệu ở đây.
Mở trước · docs/meetings/issue-10/agenda/index.html
```

Muốn biết tuần này nhóm định làm gì thì xem #10. Muốn đọc bản mới nhất và góp ý từng chỗ thì mở #14. Vỹ có thể làm hết trên đó. Nếu nhóm tách thêm task hoặc PR, Vỹ dẫn lại phần liên quan để cả sáu cùng xem.

**Nếu Vỹ chưa kịp gửi khung thì sao?** Vỹ có thể báo ngay trên #10 “Mình mới nghĩ được chuyện hẹn lịch, chưa biết thử bằng cách nào. Có bạn nào xem cùng mình tối mai được không?”. Nếu quá hẹn mà chưa có tin, Quân có thể hỏi trước, đề nghị làm cùng hoặc nhận thay nếu nhóm thống nhất.

## Thứ Hai · Vỹ muốn nhờ Vượng xem khung trước

Đây là một cách làm. Vỹ có thể đưa thẳng khung này vào tệp chính trên PR.

```text
1. Mình vừa chốt được gì từ đề bài?
2. Tuần này nên thử một luồng hẹn lịch hay bàn kiến trúc luôn?
3. Nếu chọn hẹn lịch, Ultron sẽ xử lý từng bước ra sao?
4. Mình dùng kết quả nào để biết lúc nào bắt đầu so sánh kiến trúc?
```

Vỹ chọn Vượng ở mục Reviewers và nói rõ mình đang muốn được góp ý về điều gì.

> **Vỹ** — Vượng ơi, bạn xem giúp mình cái khung này ổn chưa? Có phần nào nên đưa lên trước, phần nào thừa hoặc thiếu không? Mình đang viết tiếp, bạn cứ comment thôi nhé.

> **Vượng** — Mình thấy thiếu chỗ nói cuối buổi tụi mình sẽ có gì. Nếu chỉ đi qua bốn câu này thì có khi họp xong vẫn chưa biết làm gì tiếp.

> **Vỹ** — Ừ, mình thêm một sơ đồ và bảng ai được xem gì. Mình định lấy ba trường hợp cho mọi người thử, bạn xem lại giúp mình khi mình cập nhật nhé.

Vỹ thêm tài liệu rồi nhờ Vượng xem lại trên #14. Vượng có thể hỏi tiếp. Một lời nhờ xem khung không biến Vượng thành người phải làm phần đó.

## Hoặc Vỹ viết xong rồi mới nhờ cả năm người xem

Vẫn là PR #14 đã mở lúc nhận việc. Vỹ có thể tự làm cùng agent từ đầu đến cuối, không cần đợi người khác duyệt khung. Khi đã có bản đủ để mọi người xem, Vỹ gửi yêu cầu review tới Vượng, Phúc, Phát, Phú và Quân.

> **Vỹ** — Mình làm xong bản để họp rồi. Mọi người xem giúp hướng này ổn chưa, thiếu gì, thừa gì, phần nào hỏi hơi sớm? Nhờ mọi người phản hồi trước tối thứ Bảy. Đủ để bàn thì duyệt giúp mình nhé. Còn vướng hoặc chưa kịp đọc thì báo mình biết với.

Hai cách trên đều được. Vỹ cũng có thể hỏi Quân về một chỗ khó, sửa xong nhờ Phúc xem lại rồi mới mời đủ năm bạn. Không có thứ tự bắt buộc.

## Tuần này Vỹ bận, cả nhóm chia nhau chuẩn bị thế nào?

Vỹ soạn khung. Vượng tìm hiểu Ultron cần nhớ gì về từng người, Phúc xem thông tin nào được báo cho cả nhà. Phát vẽ sơ đồ, Phú thử tìm chỗ dễ hiểu nhầm. Quân nhận ghi biên bản để Vỹ tập trung dẫn buổi họp.

**Mọi người cần đọc gì?** Vỹ gom kết quả vào bản chung trên PR #14. Cả sáu đọc hết bản này, kể cả khi chỉ phụ trách một phần. Nếu cần xem thêm sơ đồ để hiểu hai lời mời đang chờ, Vỹ dẫn thẳng tới sơ đồ và ghi rõ chỗ cần xem. Các ghi chú nghiên cứu còn lại để ai muốn tìm hiểu sâu hơn đọc thêm.

## Cả nhóm tiếp tục góp ý trên #10 và #14

> **Quân, dưới Issue** — Sao mình chưa bàn số agent luôn? Mình muốn biết làm xong phần hẹn lịch thì sẽ dùng nó thế nào.

> **Vỹ** — Mình muốn dùng cùng một tình huống để so hai cách tổ chức hệ thống. Nếu chưa rõ trường hợp nào Ultron cần hỏi lại, tụi mình khó biết kiến trúc nào phù hợp. Mình vừa bổ sung ý này vào #10 và trong bản để chiếu.

> **Phúc, trên PR** — Nếu có hai lời mời cùng chờ mà mình sang phiên khác rồi nói “được” thì Ultron sẽ cập nhật lời mời nào?

> **Vỹ** — Phúc ơi, mình vừa sửa mục “Đổi phiên” theo góp ý của bạn. Mình thêm hai lời mời, một của gia đình, một của nhóm. Bạn xem lại giúp mình nhé.

> **Phúc, xem lại** — Mình thấy hai lời mời rồi. Nhưng nếu mình xác nhận đi ăn, lời mời họp có bị đổi theo không? Sơ đồ đang dừng ngay lúc mình trả lời.

> **Vỹ** — Mình thêm bước kiểm tra cả hai lời mời sau khi trả lời. Mình để link tới bản vừa sửa ngay dưới góp ý cũ. Phúc xem lại giúp mình đoạn cuối nhé.

> **Phúc** — Mình đã thử đi lại theo sơ đồ. Giờ mình kiểm tra được từng lời mời rồi. Phần này ổn, mình đọc tiếp các mục còn lại.

> **Phát** — Câu “mình bận” thì báo cả nhà là không đi được thôi nhỉ? Đâu cần nói lý do.

> **Phú, trả lời Phát** — Khoan, nếu mình chỉ tâm sự với Ultron là mình bận thì sao? Lúc đó mình chưa nhờ báo cả nhà mà.

> **Phát** — Ừ, mình lại đang nghĩ tới trường hợp đã nhờ báo giúp. Vỹ ơi, đưa hai câu đó cạnh nhau để hôm họp mình thử được không?

> **Vỹ** — Mình thêm cả hai rồi. Mọi người xem mục “Quyền chia sẻ” trên #14 nhé. Mình để mở câu khi nào Ultron cần hỏi lại.

Phú góp ý thẳng với Phát. Vỹ đưa hai cách hiểu vào tài liệu để ai mở lên cũng thấy nhóm đang vướng gì. Ai thấy thiếu có thể góp ý tiếp. Một người đã nêu đúng ý thì các bạn khác cứ đọc và kiểm tra, không cần lặp lại cho đủ lượt.

## Trước buổi họp · Hỏi thử Phú xem Chủ nhật họp gì

> **Phú** — Tụi mình sẽ thử một lần hẹn cả nhà đi ăn. Cần xem lúc nào Ultron được báo bận, khi nào phải chờ và làm sao biết mình vừa trả lời lời mời nào. Hiểu mấy chỗ đó rồi mới có cơ sở bàn kiến trúc. Riêng chuyện có cần hỏi lại trước khi báo bận thì tụi mình còn khác ý, Chủ nhật sẽ thử cả hai cách.

Phú có thể duyệt bản để họp dù vẫn còn khác ý với Phát. Cả sáu đều cần hiểu buổi tới ở mức đó. Đây là cách tự kiểm tra, không cần đăng bài tóm tắt riêng. Nếu Vỹ sửa phần khiến mọi người có thể hiểu khác đi, Vỹ nhắn lại để các bạn xem chỗ vừa đổi.

**Nếu gần giờ họp mà chưa đủ 5/5**, Vỹ có thể nhắn “Phú chưa đọc xong phần quyền chia sẻ. Quân ơi, bạn xem được đến đâu rồi? Tối nay tụi mình thử phần xác nhận trước nhé. Chuyện báo bận để khi cả nhóm hiểu hai trường hợp rồi hãy chốt.” Cả nhóm cùng xem có cần đổi lịch không.

## Hôm họp · Vỹ mở bản cả nhóm đã xem

Trong ví dụ này, cả năm bạn đã duyệt đề cương trên #14. Vỹ mở sơ đồ, bảng quyền và ba tình huống. Vỹ mời một bạn đi theo sơ đồ để thử.

| Tình huống | Tụi mình cần kiểm tra gì? |
| --- | --- |
| Nói riêng “mình đi khám” | Ultron được báo bận không? Ai được biết lý do? |
| Lịch trống nhưng chưa trả lời | Chỗ nào giữ trạng thái chờ? Khi nào được coi là đã đồng ý? |
| Hai lời mời đang chờ, đổi phiên rồi trả lời “được” | Chưa rõ thì hỏi lại thế nào? Sau khi xác nhận đi ăn, lời mời họp có còn ở trạng thái chờ không? |

Nếu mọi người giải thích được cả ba tình huống, tuần sau có thể so sánh quy trình viết sẵn với cách để trợ lý chọn công cụ hoặc gọi agent. Dùng cùng ba trường hợp để kiểm tra quyền, cách giữ trạng thái, chi phí và độ trễ. Nếu vẫn chưa rõ quyền chia sẻ thì ưu tiên làm rõ bằng ví dụ trước. Chọn hướng nào là việc của buổi họp.

## Sau buổi họp · Đính kèm biên bản trên #14 rồi cập nhật #10

Ví dụ lần này nhóm thống nhất lịch trống chưa đủ để coi là nhận lời. Việc tự báo bận khi chưa được phép vẫn còn mở. Vượng nhận chuẩn bị buổi tiếp theo ở #15, sẽ mang hai trường hợp ra so sánh vào thứ Ba.

Vỹ mở **Conversation của PR #14** đã dùng để chuẩn bị, viết bình luận dưới đây rồi kéo tệp biên bản vào ô bình luận. Cách này vẫn dùng được khi #14 đã merge và cuộc trao đổi còn mở.

```text
Biên bản họp Chủ nhật · Issue #10

Mình đính kèm biên bản của buổi vừa rồi. Tụi mình đã thử ba tình huống.
Đã thống nhất · Lịch trống chưa có nghĩa là nhận lời.
Còn mở · Khi nào Ultron được báo bận mà không cần hỏi lại?
Buổi tới · Vượng chuẩn bị hai ví dụ ở #15, gửi vào thứ Ba.
Mọi người xem giúp mình ghi đúng ý chưa, có gì thiếu cứ trả lời ở đây nhé.
```

Vỹ kiểm tra tệp mở được, sao chép link bình luận đó sang #10 rồi đổi tiêu đề Issue thành **[Meeting] Discuss when Ultron can share availability**. Bổ sung kết quả, lý do, việc còn mở, link bản đã dùng và #15. Giữ lời giao ban đầu. Bàn giao xong mới đóng #10.

Nếu Vượng mới góp ý chứ chưa nhận, Vỹ ghi “So sánh hai trường hợp báo bận · chưa phân công · cả nhóm xem lại tối thứ Ba tại #10”. Lúc này #10 vẫn mở.

**Muốn xem nhóm từng review thế nào?** Trong [Issue #177 của LeeTKOB](https://github.com/2609-AWAD-23-3/leetkob/issues/177) có link tới từng lượt review trên [PR #178](https://github.com/2609-AWAD-23-3/leetkob/pull/178). Người sửa dẫn lại góp ý cũ, chỉ rõ bản mình vừa sửa và mời bạn kia kiểm tra tiếp. Ví dụ của Phúc và Vỹ ở trên áp dụng cách trao đổi đó cho tài liệu họp.
