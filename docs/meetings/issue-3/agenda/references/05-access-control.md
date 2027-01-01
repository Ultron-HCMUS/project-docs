# Tìm hiểu · Multi-tenant, multi-user và phân quyền

[Tải HTML trình chiếu](05-access-control.html) · [Nội dung bổ trợ buổi 31/12](#bổ-trợ-trình-bày-ngày-3112)

Tải tệp HTML về và mở bằng trình duyệt để trình chiếu.

**Cập nhật bối cảnh để trình bày.** Bên dưới giữ đề xuất gốc của Phúc về một nhóm cho MVP. Phần bổ trợ 31/12 đối chiếu đề xuất đó với giả định sản phẩm mới nhất ở PR #8 và bản U3 của Phú trên PR #6.

Phúc phụ trách · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Trang mở đầu](../README.md)

**Trạng thái:** đã có đề xuất ban đầu, chờ góp ý trên PR.

## Câu hỏi nhóm đang vướng

1. Đồ án cần hỗ trợ multi-user, multi-tenant hay cả hai?
2. Lựa chọn đó ảnh hưởng thế nào tới độ phức tạp và phạm vi của MVP?

**Mình đề xuất hỗ trợ nhiều người dùng trong một nhóm duy nhất (multi-user, single-tenant) cho MVP**, với giả định người dùng đầu tiên là một nhóm dự án.

- **Multi-user** nghĩa là nhiều người cùng dùng Ultron. Ví dụ, sáu thành viên có thể có hội thoại, ngữ cảnh và bộ nhớ riêng. Cả nhóm cùng tra cứu những kết luận đã được chia sẻ trong một không gian làm việc chung.
- **Multi-tenant** nghĩa là nhiều đơn vị độc lập cùng dùng dịch vụ. Ví dụ, nếu mỗi nhóm đồ án là một tenant thì mỗi nhóm quản lý danh sách thành viên và bộ nhớ chung của mình. Ultron phải cách ly dữ liệu giữa các nhóm, đồng thời vẫn kiểm tra quyền của từng người trong nhóm.

## Mình đã đọc hoặc thử gì?

- [Microsoft – Tenancy Models](https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/considerations/tenancy-models#decide-which-model-to-use) nêu các yếu tố cần cân nhắc như quy mô, chi phí và khả năng vận hành. [AWS – Tenant Isolation](https://d1.awsstatic.com/whitepapers/saas-tenant-isolation-strategies.pdf#page=7) giải thích vì sao đăng nhập và phân quyền theo vai trò vẫn chưa đủ để cách ly dữ liệu giữa các tenant.
- [OpenFGA – RAG Authorization](https://openfga.dev/docs/modeling/agents/rag-authorization#post-filtering) minh họa cách kiểm tra quyền đọc từng tài liệu tìm được và loại tài liệu ngoài quyền trước khi đưa vào mô hình ngôn ngữ.
- [Shared Selective Persistent Memory](https://arxiv.org/pdf/2607.09493#page=1) nghiên cứu cách chọn thông tin hữu ích để giữ lại qua nhiều phiên. [Collaborative Memory](https://arxiv.org/html/2505.18279v1#S1) đề xuất tách bộ nhớ riêng và chung, lưu nguồn của thông tin để kiểm tra lại khi quyền thay đổi.
- [PiSAs, mục 5.3](https://arxiv.org/pdf/2607.05318#page=9) ghi nhận trợ lý dễ tiết lộ chi tiết riêng tư đi kèm thông tin hữu ích. Ví dụ giả định, một thành viên cho phép dùng trạng thái bận để xếp lịch. Ultron có thể đề xuất giờ khác mà vẫn giữ kín lý do người đó bận.

## Mình rút ra điều gì?

**Đánh đổi.** Ngay trong một nhóm, chúng ta đã có thể kiểm tra liệu Ultron có tổng hợp được thông tin từ nhiều người mà vẫn giữ kín phần riêng tư hay không. MVP sẽ chưa phục vụ nhiều tổ chức độc lập trên cùng dịch vụ. Nếu cần hỗ trợ nhiều tenant ngay, nhóm phải quản lý thành viên từng đơn vị và kiểm thử cách ly cả tài liệu, lịch sử trò chuyện lẫn bộ nhớ AI.

**Các bước mình đề xuất**

1. **Trong MVP**, cho người dùng chọn lưu riêng hoặc chia sẻ với nhóm. Ultron có thể gợi ý nội dung cần nhớ để người dùng xác nhận. Với lịch và công việc, nhóm có thể bắt đầu bằng truy vấn cơ sở dữ liệu theo quyền của người hỏi.
2. **Nếu cần hỏi đáp trên nhiều tài liệu**, thử RAG, tức là tìm phần liên quan để mô hình dựa vào đó trả lời. [AWS](https://aws.amazon.com/what-is/retrieval-augmented-generation/) giải thích cách này không đòi hỏi huấn luyện lại mô hình. [OpenAI File Search](https://developers.openai.com/api/docs/guides/tools-file-search) hỗ trợ tìm kiếm trên tệp đã tải lên. Nhóm vẫn phải xác định ai được đọc gì và kiểm tra quyền trước khi mô hình nhận nội dung.

**Phần chưa kiểm chứng.** Mình mới đọc tài liệu, chưa chạy thử. Sau khi chốt tình huống, mình đề xuất dùng hai tài khoản và một tài liệu giả để hỏi cùng một câu trước và sau khi thu hồi quyền đọc của một tài khoản. Cần kiểm tra cả câu trả lời từ bản tóm tắt cũ, rồi so sánh chi phí, thời gian tích hợp và kiến thức cần bổ sung trước khi chọn công cụ.

**Mình muốn cả nhóm bàn** xem có tình huống nào bắt buộc phải phục vụ hai tổ chức độc lập ngay trong MVP không. Trong cùng một nhóm, khi nào Ultron cần xin phép trước khi dùng thông tin riêng cho việc chung? Nếu chủ tài liệu rút quyền chia sẻ, phần tóm tắt đã lưu nên được xử lý thế nào?

## Bổ trợ trình bày ngày 31/12

**Thứ Năm 31/12/2026, 20h–22h · Vượng chủ trì.** Buổi này tiếp tục ba phần **bộ nhớ, phân quyền và riêng tư** của Issue #3. Phần chính của Phúc là **mục 05 về multi-user, multi-tenant và phân quyền trên PR #4**.

**Hai việc cùng số 05.** Tài liệu này và bản HTML đi kèm dùng cho **Issue #3 / PR #4, buổi 31/12**. Phần **nhận diện người gửi, xác thực và quyền gọi tool** của **Issue #9 / PR #10** chuẩn bị cho **03/01**. Buổi 31/12 chỉ dùng kết quả Hermes làm ví dụ bổ trợ nếu được hỏi. [Issue #9](https://github.com/Ultron-HCMUS/project-docs/issues/9) · [Agenda 03/01](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-5-agent-authority/docs/meetings/issue-5/agenda/README.md#4-agenda-chủ-nhật)

[Mở mục 05 dùng cho buổi 31/12](https://github.com/Ultron-HCMUS/project-docs/blob/b082a0785a241e61deb1ad0cbf8d85788ab38a3d/docs/meetings/issue-3/agenda/references/05-access-control.md) · [Biên bản 27/12 và các chủ đề còn mở](https://github.com/Ultron-HCMUS/project-docs/issues/3#issuecomment-8143624335)

[Bản HTML trình chiếu](05-access-control.html) · [Mục lục nguồn để đọc và đối chiếu](#nguồn-để-đọc-và-đối-chiếu)

### Tóm tắt để đọc nhanh

| Trạng thái | Nội dung |
| --- | --- |
| **Nhóm đã thống nhất ngày 27/12** | Thử nghiệm và demo với nhóm dự án khoảng 4–10 người. Dùng Hermes làm nền. Một đặc trưng là hỏi đáp bộ nhớ chung và bàn giao trong phạm vi được phép. [Biên bản 27/12](https://github.com/Ultron-HCMUS/project-docs/issues/3#issuecomment-8143624335) |
| **Đề xuất của Phúc** | Demo phân quyền trong một Workspace. Khi A bàn giao, hiện trước phần việc và thông tin B sẽ nhận. B dùng tài liệu chung mình đã có quyền xem. Mục cần chia sẻ mới được đưa vào bước xác nhận của người có thẩm quyền. [Mục 05 trên PR #4](https://github.com/Ultron-HCMUS/project-docs/blob/b082a0785a241e61deb1ad0cbf8d85788ab38a3d/docs/meetings/issue-3/agenda/references/05-access-control.md) · [Đề xuất U3](https://github.com/Ultron-HCMUS/project-docs/pull/6#discussion_r5089805505) |
| **Đã khảo sát Hermes** | Hai DM giả lập có khóa phiên riêng. Cùng cấu hình Telegram có cùng toolset. Bài thử riêng cho thấy route theo ID có thể chọn cấu hình profile khác. Policy `deny` trả về chặn và `read_file` đọc được tệp giả qua backend local trong hai bài thử tách biệt. [Kết quả mục 05 đã gửi trên PR #10](https://github.com/Ultron-HCMUS/project-docs/pull/10#issuecomment-8194853351) · [Nội dung Vượng nhờ đối chiếu thêm](https://github.com/Ultron-HCMUS/project-docs/pull/10#issuecomment-8195838507) |
| **Còn mở** | Quyền đi theo người hay theo vai trò khi đổi người phụ trách, xử lý nội dung đã tóm tắt sau thu hồi, và kết quả của lượt S3b qua Telegram với hai tài khoản thử. [Góp ý của Vượng](https://github.com/Ultron-HCMUS/project-docs/pull/4#pullrequestreview-6520324927) · [Kịch bản S3b](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-9-hermes-research/docs/meetings/issue-5/hermes-research/README.md#cùng-theo-dõi-một-yêu-cầu) |

### Lời mở đầu

> Buổi trước nhóm đã thống nhất demo Ultron với một nhóm dự án khoảng 4–10 người. Phần của mình là trong một nhóm như vậy, Ultron dựa vào đâu để biết **ai được xem gì**, nhất là khi dùng chung một trợ lý hoặc khi một người bàn giao việc cho người khác.
>
> Mình đề xuất dùng một nhóm để kiểm chứng phân quyền cho MVP. Ví dụ, 6 thành viên cùng dùng Ultron, mỗi người có chat và ghi chú riêng, còn nhóm có tài liệu và kết luận dùng chung. Chỉ riêng bối cảnh đó đã có đủ tình huống để xem Ultron tôn trọng quyền của từng người chưa.

### Nói rõ phạm vi MVP

| Khái niệm | Ví dụ để trình bày | Câu hỏi cần quyết định |
| --- | --- | --- |
| **Multi-user** | A và B cùng dùng Ultron trong nhóm Đồ án. A có ghi chú riêng. B xem các kết luận đã chia sẻ với nhóm. | Ultron xác định đúng người đang hỏi và kiểm tra quyền của người đó ở đâu? |
| **Multi-tenant** | Nhiều tổ chức độc lập dùng chung một dịch vụ. Mỗi tổ chức có thành viên, quản trị và dữ liệu riêng. | Có use case demo nào cần kiểm chứng cách ly giữa hai tổ chức ngay trong MVP không? |

**Đề xuất của Phúc** là dùng một Workspace cho phần demo phân quyền. Biên bản 27/12 đã chọn nhóm dự án nhỏ hoặc vừa làm đối tượng thử nghiệm. Sau đó Vỹ, Quân và Phú dùng giả định **một Instance có thể phục vụ nhiều Workspace** để nghiên cứu sản phẩm. PR #8 đã merge bản tổng hợp và ghi rõ cách đăng nhập cùng phạm vi MVP còn bàn ngày 03/01. Quân cũng đề xuất demo một Workspace, với dữ liệu mang `workspace_id` để dễ mở rộng. [Biên bản 27/12](https://github.com/Ultron-HCMUS/project-docs/issues/3#issuecomment-8143624335) · [Bản giả định đã merge](https://github.com/Ultron-HCMUS/project-docs/blob/2347985b0405551b68ebd4eccbb9c29215e2197a/docs/meetings/issue-5/shared-assumptions/README.md#summary) · [Góp ý của Quân](https://github.com/Ultron-HCMUS/project-docs/pull/8#issuecomment-8193404044)

### Đối chiếu với phần của các thành viên

| Hướng đang bàn | Mức độ phù hợp và ảnh hưởng đến phần trình bày |
| --- | --- |
| **Vỹ, Quân, Phú · Một Instance có thể có nhiều Workspace** | Ví dụ diễn ra trong **Workspace Đồ án**. Dữ liệu chung và quyền của B gắn với Workspace này. Nếu sau này demo thêm nhóm khác, cần kiểm chứng cách ly dữ liệu giữa hai Workspace. Quân nghiêng về Local Account trước, Phú từng đề xuất Global Account, còn tổng hợp của Vỹ để mở quyết định đăng nhập. U3 bắt đầu sau khi A và B đã đăng nhập và tham gia đúng nhóm, nên phần của Phúc chưa cần chọn cách đăng nhập. [Bản giả định đã merge](https://github.com/Ultron-HCMUS/project-docs/blob/2347985b0405551b68ebd4eccbb9c29215e2197a/docs/meetings/issue-5/shared-assumptions/README.md#summary) |
| **Phú · U3 đọc dữ liệu chung mà B có quyền** | Phú cho A xác nhận chuyển đầu việc và dùng tài liệu chung hợp lệ cho B. Điểm Phúc thêm là hiện trước **phần việc và thông tin B sẽ nhận**. Một tài liệu B đã có quyền xem có thể được dùng ngay. Mục cần chia sẻ mới phải được người có thẩm quyền xác nhận và gắn với đúng người nhận. Câu này cần nhóm thống nhất để tránh thêm một bước duyệt lặp. [U3 của Phú tại commit 02e0b9d](https://github.com/Ultron-HCMUS/project-docs/blob/02e0b9daf0e3901690968cf0cc1c239a5f4a0514/docs/meetings/issue-5/agenda/references/03-core-workflows.md#u3--hỏi-đáp-và-bàn-giao) · [Góp ý U3 của Phúc](https://github.com/Ultron-HCMUS/project-docs/pull/6#discussion_r5089805505) |
| **Quân và Phát · Tách riêng thông tin cá nhân với bộ nhớ chung** | Quân đề xuất bốn trạng thái của dữ liệu từ chat riêng: **0 giữ riêng, 1 dùng, 2 tiết lộ bản rút gọn, 3 lưu chung**. Phát đề xuất một Ultron trung tâm cho MVP và để việc nối agent local vào giai đoạn mở rộng. Với thông tin riêng cho việc chung, Phát đặt câu hỏi lúc nào lưu bản rút gọn và lúc nào giữ riêng rồi truy vấn theo quyền. Bản bàn giao của Phúc mô tả kết quả B được xem. Cách lưu, nơi đặt bộ nhớ riêng và quyền của quản trị viên máy chủ còn cần bàn. [Các mức quyền của Quân](https://github.com/Ultron-HCMUS/project-docs/blob/e2c3c2ed773b91e6e7e46c6e12c725696dbc8ee5/docs/meetings/issue-5/agenda/references/02-interaction.md#đề-xuất-chính) · [Phần bộ nhớ mới của Phát](https://github.com/Ultron-HCMUS/project-docs/blob/9ebed57603cacad70c7d8635d8f3021f4b6689c7/docs/meetings/issue-3/agenda/references/04-memory.md#6-đề-xuất--câu-hỏi-nhóm-cần-thảo-luận) |
| **Vượng · Bàn giao khi đổi người** | Nếu A chia sẻ đích danh cho B, C thay B cần được xét quyền lại. Nếu chia sẻ theo vai trò, cần ghi tài nguyên và phạm vi đi theo vai trò. Đồng thời xác định B còn được nhận gì sau khi chuyển việc. Đây là câu hỏi để họp, chưa có lựa chọn chung. [Góp ý của Vượng](https://github.com/Ultron-HCMUS/project-docs/pull/4#pullrequestreview-6520324927) |

### Ví dụ chính · A bàn giao ca kiểm thử cho B

**Tình huống.** A đã kiểm thử đăng nhập bằng email và lưu kết quả. Ca đặt lại mật khẩu còn dang dở. A giao ca đó cho B. B hỏi Ultron mình cần làm tiếp gì.

| Nội dung | Ultron xử lý theo đề xuất để thảo luận |
| --- | --- |
| **Đầu việc chuyển sang B** | Giao ca kiểm thử đặt lại mật khẩu. |
| **Kết quả A đã làm** | Hiện trước trạng thái và kết quả kiểm thử email mà B sẽ nhận, kèm nguồn gốc. Dùng ngay phần B đã có quyền xem. Nếu cần cấp quyền mới, người có thẩm quyền xác nhận cụ thể nội dung và phạm vi người nhận. |
| **Ghi chú riêng của A** | Giữ phạm vi hiện tại. Nếu B cần một chi tiết trong ghi chú, hỏi người có thẩm quyền và xác định phần được phép gửi riêng cho B hay đưa vào bộ nhớ chung. |

> Khi A xác nhận bàn giao, Ultron hiện rõ **B sẽ tiếp tục ca đặt lại mật khẩu** và **B sẽ được xem trạng thái cùng kết quả kiểm thử đăng nhập bằng email nào**. Tài liệu mà B đã có quyền được dùng ngay. Nếu cần chia sẻ thêm, người có quyền duyệt đúng mục và người nhận. B có thể mở lại nguồn mà Ultron dùng để trả lời.

Đây là phương án Phúc đã đưa ra để cả nhóm phản biện trên U3. [Góp ý U3 trên PR #6](https://github.com/Ultron-HCMUS/project-docs/pull/6#discussion_r5089805505)

### Ba câu để cả nhóm thảo luận

1. **C thay B thì quyền nào chuyển theo?** Nếu A chỉ cấp cho B, phải kiểm tra quyền của C và xin cấp mới nếu C chưa có quyền. Nếu quyền đi theo vai trò kiểm thử, cần chỉ rõ tài nguyên và phạm vi mà vai trò đó nhận được. Kiểm tra riêng quyền B còn giữ với tư cách thành viên và quyền đi kèm ca kiểm thử sau khi chuyển việc. [Góp ý của Vượng về B và C](https://github.com/Ultron-HCMUS/project-docs/pull/4#pullrequestreview-6520324927)
2. **Khi nào cần hỏi thêm về thông tin riêng?** Nếu A chỉ cấp **mức 1** để xếp lịch, Ultron trả giờ gợi ý và giữ kín tên người bận, khung giờ bận riêng và lý do. Nếu muốn gửi bản rút gọn cho người khác hoặc lưu vào bộ nhớ chung, xác định người nhận, mục đích và mức quyền cần xin. Nhóm vẫn cần chọn khi nào giữ riêng để truy vấn và khi nào lưu bản rút gọn. [Đề xuất của Quân](https://github.com/Ultron-HCMUS/project-docs/blob/e2c3c2ed773b91e6e7e46c6e12c725696dbc8ee5/docs/meetings/issue-5/agenda/references/02-interaction.md) · [Phần bộ nhớ của Phát](https://github.com/Ultron-HCMUS/project-docs/blob/9ebed57603cacad70c7d8635d8f3021f4b6689c7/docs/meetings/issue-3/agenda/references/04-memory.md)
3. **Sau khi thu hồi, bản tóm tắt cũ dùng được đến đâu?** Quân đề xuất ngừng dùng dữ liệu đã thu hồi, xóa phần đã lưu chung và viết lại bản tóm tắt liên quan. Phát đặt câu hỏi có trường hợp nào giữ được bản đã ẩn danh hay phải ẩn hoặc xóa cả dữ liệu phái sinh. Trong ví dụ, cần quyết định Ultron trả gì khi B hỏi lại, và hệ thống truy được bản tóm tắt hoặc chỉ mục nào có nguồn từ tài liệu đã bị thu hồi. Đây vẫn là câu hỏi thiết kế và kiểm chứng của Ultron. [Phương án của Quân](https://github.com/Ultron-HCMUS/project-docs/blob/e2c3c2ed773b91e6e7e46c6e12c725696dbc8ee5/docs/meetings/issue-5/agenda/references/02-interaction.md#giới-hạn-của-hai-hình-thức-triển-khai) · [Câu hỏi của Phát](https://github.com/Ultron-HCMUS/project-docs/blob/9ebed57603cacad70c7d8635d8f3021f4b6689c7/docs/meetings/issue-3/agenda/references/04-memory.md)

### Nếu được hỏi Hermes hỗ trợ tới đâu

> Hermes có điểm kiểm tra ai được nhắn với bot, công cụ nào khả dụng và lời gọi có được chạy hay không. Hai người dùng cùng profile và cấu hình có thể thấy cùng danh sách tool. Route theo ID có thể đưa họ vào các profile có cấu hình khác nhau. Để trả đúng bản bàn giao cho B, Ultron vẫn cần biết **B được xem tài liệu cụ thể nào**.

Phần đọc mã Hermes v1.1.2 và bốn bài kiểm tra cục bộ đã có kết quả. Lượt S3b từ hai tài khoản Telegram thật đến phản hồi cho B vẫn chưa kiểm chứng. Đây là phần nghiên cứu **mục 05 trên PR #10**, dùng làm đầu vào cho Gap Analysis.

[Kết quả đã gửi trên PR #10](https://github.com/Ultron-HCMUS/project-docs/pull/10#issuecomment-8194853351) · [Nội dung Vượng nhờ đối chiếu thêm](https://github.com/Ultron-HCMUS/project-docs/pull/10#issuecomment-8195838507)

### Dùng lại cho buổi Chủ nhật 03/01

Agenda xếp phần của Phúc vào **phút 70–85 tính từ lúc họp bắt đầu**, gồm hỏi đáp. Trọng tâm hôm đó là **Hermes nhận diện người gửi, chọn toolset và kiểm tra quyền ở đâu**. Dùng lại tình huống A và B, trả lời bằng mã nguồn và kết quả cục bộ, rồi chuyển cho Vượng phần theo dấu lời gọi thực tế. Mốc gửi kết quả trên PR #10 và phản hồi bản chung là **20h ngày 02/01, giờ Việt Nam**. [Agenda Chủ nhật](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-5-agent-authority/docs/meetings/issue-5/agenda/README.md#4-agenda-chủ-nhật) · [PR #6](https://github.com/Ultron-HCMUS/project-docs/pull/6)

### Nguồn để đọc và đối chiếu

| Câu muốn tra | Nội dung nguồn hỗ trợ | Mở đúng đoạn |
| --- | --- | --- |
| Nhóm đã chốt phạm vi nào? | Phạm vi demo, ba đặc trưng và các chủ đề dời sang 31/12. | [Biên bản 27/12 trên Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3#issuecomment-8143624335) |
| Tách nhiều người dùng và nhiều tenant thế nào? | Phần của Phúc đề xuất demo trong một nhóm. Microsoft giải thích cách xác định tenant và đánh đổi khi dùng chung hạ tầng. | [Mục 05 trên PR #4 tại commit b082a07](https://github.com/Ultron-HCMUS/project-docs/blob/b082a0785a241e61deb1ad0cbf8d85788ab38a3d/docs/meetings/issue-3/agenda/references/05-access-control.md) · [Microsoft Learn · Define a tenant](https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/considerations/tenancy-models#define-a-tenant) |
| Ai cấp quyền khi bàn giao, khi đổi người? | Đề xuất U3 mô tả bước xem trước và xác nhận. Góp ý PR #4 đặt câu hỏi cấp đích danh hay cấp theo vai trò. Cả hai là đề xuất thảo luận. | [Góp ý U3 của Phúc](https://github.com/Ultron-HCMUS/project-docs/pull/6#discussion_r5089805505) · [Ví dụ B chuyển việc cho C của Vượng](https://github.com/Ultron-HCMUS/project-docs/pull/4#pullrequestreview-6520324927) |
| Kiểm tra quyền ở đâu nếu dùng RAG? | OpenFGA minh họa hai cách lọc theo quyền. Cả hai chỉ cung cấp cho mô hình tài liệu người hỏi được phép xem. Đây là mẫu thiết kế tham khảo. | [OpenFGA · Filtering approaches](https://openfga.dev/docs/modeling/agents/rag-authorization#filtering-approaches) |
| Bộ nhớ riêng và chung cần lưu gì để kiểm tra lại? | Bài nghiên cứu đề xuất tách bộ nhớ riêng và chung, đồng thời lưu thông tin nguồn để áp dụng quyền hiện tại khi đọc. | [Collaborative Memory, mục 3.2–3.3](https://arxiv.org/html/2505.18279v1#S3.SS2) |
| Cùng bot thì danh sách tool có luôn giống nhau không? | Mã Hermes v1.1.2 cho thấy route dùng ID người gửi để chọn profile. Danh sách tool lấy từ cấu hình hiệu lực. Quyền trên tài liệu cần xét ở lớp liên quan đến tài nguyên. | [Định tuyến profile](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/run.py#L3765-L3815) · [Chọn toolset](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/run_turn.py#L389-L412) · [Giới hạn phép thử S3b](https://github.com/Ultron-HCMUS/project-docs/pull/10#issuecomment-8194853351) |

#### Câu hỏi mẫu khi đưa file này cho AI

> Tóm tắt tài liệu này để tôi chuẩn bị họp. Với mỗi ý chính, cho biết đó là quyết định của nhóm, đề xuất, kết quả kiểm tra cục bộ hay câu hỏi còn mở. Dẫn link nguồn tương ứng và mở đúng mục được nêu trong bảng. Nếu không mở được link, nói rõ nguồn nào chưa truy cập được. Sau đó nêu hai điểm tôi có thể phản biện trong tình huống A bàn giao ca đặt lại mật khẩu cho B.
