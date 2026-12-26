# Mức hỗ trợ của Ultron

Vỹ · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Đề cương](../README.md) · [Bản trình chiếu](./02-assistance-level.html)

## 1. Phạm vi hỗ trợ dừng ở mức nào?

**a) Quản lý** — Theo dõi tiến độ, nhắc hạn, lưu trữ và tra cứu tài liệu.

**b) Hỗ trợ chuyên môn** — Phân tích yêu cầu, soạn tài liệu, tổng hợp báo cáo.

**c) Thực thi** — Trực tiếp viết code, kiểm thử, cập nhật hệ thống của dự án.

Theo cách mình hiểu đề bài, Ultron là một trợ lý AI đa năng dùng chung cho nhiều người. **Ultron sẽ hỗ trợ cả a, b, c và nhiều việc khác như duyệt web, đặt hàng.**

Mình đề xuất dùng lại mã nguồn của OpenClaw, Hermes hoặc kết hợp tính năng của cả hai. Ngay từ bản đầu (MVP), mục tiêu là hỗ trợ ít nhất những việc mà nền tảng nhóm chọn đã làm được.

**Để tìm hiểu sau** — OpenClaw và Hermes đã làm được những gì? Nhóm có thể dùng lại phần nào và cần tự phát triển thêm phần nào?

## 2. Những loại tác vụ nào cần con người phê duyệt trước khi thực hiện?

### 2.1 Vì sao cùng một việc lại cần hỏi hai người?

Cả nhà dùng chung Ultron. Một buổi sáng, bà nhắn riêng cho trợ lý.

> “Ultron ơi, nhà mình sắp hết gạo rồi. Lo giúp bà nhé.”

**Bà muốn nhờ gì?**

Có thể bà muốn thêm gạo vào danh sách đi chợ. Cũng có thể bà muốn đặt giao tận nhà. Ultron nên hỏi bà trước khi chọn một trong hai cách.

**Nếu bà muốn đặt ngay?**

Ultron có thể tìm loại gạo nhà hay mua và tính tổng tiền. Đến bước trả tiền bằng thẻ của mẹ, Ultron cần biết mẹ đã cho phép dùng thẻ trong trường hợp nào.

**Nếu mẹ chưa cho phép?**

Ultron gửi mẹ thông tin đơn hàng để xin duyệt. Trong lúc chờ, Ultron báo cho bà biết đơn chưa được đặt.

> **Có hai lý do để Ultron dừng lại.** Hỏi bà để hiểu đúng việc cần làm. Hỏi mẹ để được phép dùng thẻ. Bà xác nhận muốn mua vẫn chưa đủ để Ultron thanh toán.

### 2.2 Cùng là mua gạo, Ultron được tự làm đến đâu?

Giả sử gia đình có ghi lại lượng gạo còn trong nhà. Mình dùng năm mức dưới đây để minh họa cách gia đình có thể giao dần công việc cho Ultron.

| Mức độ tự chủ | Ultron làm gì? |
| --- | --- |
| 1. Trả lời khi được hỏi | Bà hỏi còn bao nhiêu gạo. Ultron trả lời “Nhà mình còn khoảng 2 kg ạ.” |
| 2. Chủ động nhắc | Khi lượng gạo xuống dưới mức đã đặt, Ultron nhắc bà sắp đến lúc mua thêm. |
| 3. Đề xuất | Ultron gợi ý mua một túi 5 kg ở cửa hàng quen và báo giá cho bà. |
| 4. Chuẩn bị, chờ duyệt | Ultron chuẩn bị đơn hàng. Mẹ xem tổng tiền và xác nhận trước khi Ultron đặt. |
| 5. Tự làm trong giới hạn | Mẹ đã cho phép mua đúng loại gạo quen với hạn mức mỗi đơn. Nếu đủ điều kiện, Ultron tự đặt và báo lại cho bà. |

> **Gia đình có thể chọn mức khác nhau cho từng việc.** Mẹ có thể để Ultron tự mua gạo hằng tháng nhưng vẫn muốn xem từng đơn mua đồ điện.

*Tham khảo về mức độ tự chủ* · [Levels of Autonomy for AI Agents](https://arxiv.org/html/2506.12469v2#S3) · [Future of Work with AI Agents](https://arxiv.org/html/2506.06576v2#S2.SS2)

### 2.3 Dựa vào đâu để biết khi nào phải hỏi?

Giá tiền chỉ là một tiêu chí. Gửi nhầm lịch riêng của bố vào nhóm gia đình không tốn tiền, nhưng mọi người có thể đã đọc trước khi Ultron kịp thu hồi.

| Điều cần xem xét | Câu hỏi trước khi làm |
| --- | --- |
| Mức độ rõ ràng | Ultron đã hiểu người dùng muốn gì hay vẫn phải đoán? |
| Quyền đã giao | Ai đã cho phép làm việc này? Lần này có còn đúng điều kiện đã thống nhất không? |
| Chi phí | Tổng tiền thực trả, kể cả phí giao hàng, có vượt hạn mức không? |
| Quyền riêng tư | Thông tin của ai sẽ được chia sẻ? Người đó đã đồng ý cho ai xem? |
| Ảnh hưởng đến người khác | Ultron có đang nhận lời hoặc thay đổi kế hoạch thay cho ai không? |
| Hậu quả nếu làm sai | Ai sẽ chịu thiệt hại và thiệt hại lớn đến đâu? |
| Khả năng hoàn tác | Nếu làm nhầm, có thể khôi phục như cũ không? |

> **Chưa rõ ý thì hỏi người yêu cầu.** Đã rõ ý nhưng chưa được phép thì hỏi người có quyền. Với việc khó khắc phục, mình đề xuất xác nhận lại ngay trước khi làm.

*Tham khảo về việc giao quyền* · [Intelligent AI Delegation](https://arxiv.org/html/2602.11865v1#S2)

### 2.4 Ai có quyền nói “đồng ý”?

Bố cài Ultron trên máy tính ở nhà. Bà, bố, mẹ và các con đều dùng được. Khi một người nhờ Ultron làm việc liên quan đến người khác, lời đồng ý của ai mới có giá trị?

**Dùng tiền của mẹ**

Bà muốn đặt gạo bằng thẻ của mẹ. Nếu đơn vượt hạn mức, Ultron hỏi riêng mẹ. Bà chỉ cần biết đơn đã được đặt hay chưa.

**Xem lịch của bố**

Con hỏi vì sao bố bận tối thứ Sáu. Bố chỉ cho phép chia sẻ giờ rảnh và giờ bận. Ultron có thể báo bố bận. Nếu cần biết thêm, con phải được bố đồng ý.

**Nhận lời thay người khác**

Mẹ nhờ Ultron hỏi xem anh Hai có thể đón bà lúc 5 giờ không. Ultron chuyển lời cho anh Hai. Chỉ khi anh đồng ý, Ultron mới báo mẹ là đã có người đón bà.

> **Người cài Ultron, người đưa ra yêu cầu và người có quyền quyết định có thể là ba người khác nhau.** Khi cần xin phép, Ultron phải biết hỏi đúng người và chỉ chia sẻ phần thông tin cần thiết.

### 2.5 Ultron dựa vào quy tắc hay để AI tự đánh giá?

Mẹ cho phép tự mua một túi gạo 5 kg loại nhà thường dùng, tối đa 150.000 đồng cả phí giao hàng. Hôm nay cửa hàng hết loại đó và đề xuất một loại khác giá 130.000 đồng.

**Dùng quy tắc (rule-based)**

Nhóm viết chương trình kiểm tra mã sản phẩm, số lượng và tổng tiền. Mẹ chọn loại gạo và đặt hạn mức trong phần cài đặt.

Mã sản phẩm khác nên Ultron hỏi mẹ. Cách này dễ kiểm tra, nhưng nếu cửa hàng chỉ đổi mã thì mẹ vẫn phải duyệt lại.

**Để mô hình ngôn ngữ (LLM) quyết định**

Mô hình đọc lời dặn của mẹ và so sánh mô tả hai sản phẩm. Nó tự quyết định có cần hỏi mẹ hay không.

Cách này linh hoạt khi tên hàng thay đổi. Rủi ro là mô hình có thể coi hai loại gạo gần giống nhau là một và tự đặt nhầm.

**Kết hợp cả hai (hybrid)**

Chương trình xác định đơn mới nằm ngoài phạm vi mẹ đã cho phép. Mô hình tìm điểm khác biệt và giải thích ngắn gọn để mẹ dễ quyết định.

Ultron có thể đề xuất loại thay thế. Chỉ mẹ mới được đồng ý đổi loại gạo.

> **Đánh đổi khi kết hợp** — Nhóm phải viết thêm phần kiểm tra quyền và xử lý các trường hợp thiếu dữ liệu. Đổi lại, mô hình có thể giúp mẹ cân nhắc mà không được tự ý thay đổi điều kiện mẹ đã đặt.

### 2.6 OpenClaw và Hermes đang làm gì?

Nhóm có thể học hai điều từ các nền tảng này. Người dùng chọn lúc nào trợ lý phải hỏi. Trong nhóm, người gửi yêu cầu chưa chắc có quyền duyệt.

**OpenClaw**

OpenClaw cho chọn mức tự chủ theo từng phiên. Khi chạy lệnh, `guarded` hỏi người dùng nếu lệnh chưa nằm trong danh sách cho phép. Với `workspace`, mô hình có thể cho chạy, từ chối hoặc hỏi người dùng.

Chế độ `read-only` chặn chạy lệnh. Chế độ `full` bỏ qua bước duyệt lệnh thông thường.

**Hermes**

Hermes cho giới hạn người được duyệt lệnh nguy hiểm trong nhóm. Khi gặp lệnh có rủi ro, `manual` hỏi người dùng. Với `smart`, một mô hình khác có thể cho chạy, chặn hoặc chuyển cho người dùng duyệt.

Với từng công cụ, người dùng có thể cho phép (`allow`), bắt buộc hỏi (`ask`) hoặc cấm (`deny`). Hai quy tắc sau vẫn áp dụng khi bật `YOLO`.

**Khi thêm công cụ mới**

Một máy chủ MCP có thể cung cấp nhiều công cụ. Khi dùng MCP qua Codex ở chế độ `auto`, OpenClaw xét thông tin do máy chủ khai báo. Hermes cho chọn từng công cụ khi kết nối.

> **Điều Ultron cần làm thêm** — Một skill có thể hướng dẫn cách mua hàng. Công cụ cho phép đặt đơn. Ultron vẫn phải kiểm tra ai được dùng thẻ của mẹ và được phép mua những gì.

*Nguồn* · [OpenClaw · Quyền trong một phiên](https://github.com/openclaw/openclaw/blob/de420107c6724e63349c4b5ef8a23814bb34bfe8/docs/gateway/permission-modes.md#L10-L38) · [Hermes · Duyệt lệnh](https://github.com/NousResearch/hermes-agent/blob/c0611437c386a7fc8b883c98be419be6e78d0847/apps/docs/content/en/user-guide/security.md#L28-L63) · [Quy tắc cho công cụ](https://github.com/NousResearch/hermes-agent/blob/c0611437c386a7fc8b883c98be419be6e78d0847/apps/docs/content/en/user-guide/security.md#L215-L238) · [Quyền duyệt trong nhóm](https://github.com/NousResearch/hermes-agent/blob/c0611437c386a7fc8b883c98be419be6e78d0847/apps/docs/content/en/user-guide/security.md#L447-L465) · [OpenClaw · MCP qua Codex](https://github.com/openclaw/openclaw/blob/de420107c6724e63349c4b5ef8a23814bb34bfe8/src/agents/mcp-codex-tool-approval.ts#L93-L113) · [Hermes · Chọn công cụ MCP](https://github.com/NousResearch/hermes-agent/blob/c0611437c386a7fc8b883c98be419be6e78d0847/apps/docs/content/en/user-guide/features/mcp.md#L113-L142)

### 2.7 Trong bản đầu, Ultron nên tự làm đến đâu?

Mình đề xuất kết hợp quy tắc và mô hình ngôn ngữ (hybrid). Mô hình giúp hiểu lời nhờ. Trước mỗi hành động, chương trình kiểm tra quyền mà từng thành viên đã giao.

Khi cần xin phép, Ultron nêu rõ việc sắp làm và chờ phản hồi. Nếu mẹ chỉ duyệt một lần, Ultron không được dùng câu trả lời đó cho đơn sau.

| Cách xử lý | Áp dụng khi nào? |
| --- | --- |
| Tự làm | Tra cứu thông tin được phép xem, nhắc việc hoặc chuẩn bị bản nháp. Có thể tự đặt đơn nếu thỏa tất cả điều kiện đã được duyệt trước. |
| Hỏi cho rõ | Lời nhờ còn nhiều cách hiểu hoặc thiếu thông tin. Ultron hỏi lại người yêu cầu trước khi làm tiếp. |
| Xin phép đúng người | Nếu chưa được ủy quyền, Ultron hỏi trước khi chi tiền, chia sẻ thông tin riêng hoặc nhận lời thay người khác. Với việc khó hoàn tác như xóa dữ liệu vĩnh viễn, mình đề xuất hỏi mỗi lần. |
| Từ chối | Nếu chủ tài khoản đã cấm dùng thẻ để mua hàng, Ultron từ chối dùng thẻ đó. Người nhờ mua không thể tự bỏ lệnh cấm. |

> **Câu hỏi cho nhóm** — Trong bản đầu, mẹ có thể cho phép Ultron tự mua gạo theo điều kiện đã đặt, hay mẹ phải duyệt từng đơn?

*Tham khảo về các cách phản hồi* · [DelegationBench](https://arxiv.org/abs/2610.05532)
