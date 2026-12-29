# Một người, hai nhóm. Ultron sẽ giúp A làm việc với từng nhóm thế nào?

[Issue con #7](https://github.com/Ultron-HCMUS/project-docs/issues/7) · [Phân công ở Issue #5](https://github.com/Ultron-HCMUS/project-docs/issues/5#issuecomment-8179870246) · [Tình huống A và B của nhóm Hermes](https://github.com/Ultron-HCMUS/project-docs/issues/5#issuecomment-8176737849)

Vỹ, Quân và Phú thử theo chân A và B từ lúc tham gia nhóm đến khi hẹn lịch họp. Mục tiêu là tìm ra vài điều cả ba cần hiểu giống nhau để viết phần của mình.

> **Đây chỉ là gợi ý của Codex.** Vỹ, Quân và Phú chưa xác nhận phương án nào. Cả ba hãy đọc, nêu ý kiến riêng trên PR và giải thích vì sao mình đồng ý hoặc muốn sửa. Nếu thấy câu nào chưa cần bàn, cứ đề xuất bỏ.

Đọc ngay bên dưới hoặc tải [index.html](index.html) về và mở bằng trình duyệt để xem sơ đồ hai nhóm.

## 01. Muốn dùng Ultron cho hai nhóm, A có cần cài hai lần?

A đã cài Ultron cho gia đình. Bây giờ A muốn mời B vào làm đồ án. Cả hai muốn xem công việc của nhóm mà không lẫn với lịch sinh hoạt gia đình.

Một **Instance** là một hệ thống Ultron chạy độc lập. **Workspace** là nơi một nhóm quản lý thành viên, công việc và thông tin chung. Tạo thêm một nhóm có nhất thiết phải chạy thêm một hệ thống?

### Cách 1 · Mỗi nhóm dùng một bản Ultron riêng

A triển khai thêm một bản cho nhóm đồ án. Hai nhóm có thể vận hành độc lập, nhưng A phải cấu hình và cập nhật từng bản.

### Cách 2 · Một bản Ultron có nhiều workspace

A tạo thêm workspace Đồ án rồi mời B vào đó. A chỉ quản lý một bản Ultron, nhưng hệ thống phải tách được dữ liệu và quyền của từng nhóm.

**Codex gợi ý** · Thử cách 2 để A chỉ cần cài một lần. Giả sử A và B cùng hỏi “Nhóm mình tuần này có việc gì?”. Cả hai đang xem nhóm Đồ án nên Ultron chỉ lấy việc của nhóm đó.

**Nếu chỉ xét nhóm đồ án, Quân hoặc Phú có gặp bước nào buộc phải biết A còn tham gia nhóm khác không?**

## 02. Khi nào A cần tài khoản mới?

Buổi sáng A dùng laptop. Buổi chiều A mở Ultron trên điện thoại. Hôm sau, B mời A vào một hệ thống Ultron khác do B tự cài.

**Tài khoản** giúp Ultron nhận ra ai đang gửi yêu cầu. **Thiết bị** là máy người đó dùng để truy cập. Đổi điện thoại và chuyển sang một hệ thống khác là hai việc riêng.

### Cách 1 · Mỗi hệ thống quản lý tài khoản riêng

A dùng lại tài khoản khi vào workspace khác trên cùng hệ thống. Khi sang hệ thống của B, A cần tài khoản ở đó. Từng hệ thống tự quản lý được người dùng, nhưng A có thể phải quản lý nhiều tài khoản.

### Cách 2 · Dùng chung một tài khoản ở nhiều hệ thống

A đăng nhập qua một dịch vụ danh tính mà cả hai hệ thống cùng chấp nhận. A đỡ phải tạo tài khoản mới. Mỗi hệ thống vẫn cần kiểm tra xem A đã được mời vào nhóm nào.

**Còn khi đổi máy?** Có thể chỉ cho dùng một máy tại một thời điểm, hoặc cho phép nhiều máy cùng đăng nhập. Cách thứ hai tiện cho A hơn, nhưng A cần biết mình đã đăng nhập ở đâu và có thể đăng xuất máy cũ.

**Codex gợi ý** · Thử cách 1 để từng nhóm có thể tự vận hành Ultron. Trong cùng một hệ thống, A dùng một tài khoản trên cả laptop lẫn điện thoại. B có tài khoản riêng. Chưa cần giả định rằng mọi cuộc trò chuyện và công cụ đều có sẵn trên cả hai máy.

**Nếu A nhận lời mời trên laptop rồi phản hồi bằng điện thoại, phần của hai bạn có cần biết thêm gì ngoài việc Ultron nhận ra đúng A không?**

## 03. Khi B nhờ xếp lịch họp, Ultron cần biết gì về A?

B muốn họp đồ án lúc 19h thứ Sáu. A đã có lịch ăn tối với gia đình. A đồng ý cho Ultron dùng thông tin rảnh hoặc bận để xếp lịch, nhưng muốn giữ riêng lý do.

Cùng một yêu cầu, phạm vi thông tin Ultron được dùng sẽ làm thay đổi câu trả lời cho B.

### Cách 1 · Chỉ xem lịch của nhóm đồ án

Ultron chưa biết A có rảnh hay không nên cần hỏi A. Cách này dễ mô tả, nhưng A phải trả lời lại dù đã cho phép dùng lịch cá nhân.

### Cách 2 · Dùng thêm giờ rảnh, bận mà A cho phép

Ultron có thể đề nghị tìm giờ khác mà không kể chuyện gia đình. Quân cần làm rõ A cho phép dùng thông tin gì và B được biết đến đâu.

### Cách 3 · Phối hợp trực tiếp với nhóm gia đình

Nếu được cấp quyền, Ultron có thể đề nghị đổi giờ ăn tối. Lúc này phải xét thêm ai bên gia đình được nhận đề nghị và ai có quyền đổi lịch.

**Codex gợi ý** · Thử cách 2. Trong ví dụ này, chỉ xét việc xếp lịch cho nhóm đồ án. A có thể cung cấp giờ bận trực tiếp, nên chưa cần giả định Ultron có quyền đọc hoặc sửa lịch gia đình.

**Phú có thể viết các bước xếp lịch nếu chưa chọn kênh trao đổi không? Quân cần biết thêm gì để xác định lúc nào Ultron phải hỏi A?**

## Ba đứa có thể bắt đầu viết từ ví dụ nào?

> A và B có tài khoản riêng trên cùng một hệ thống Ultron. Cả hai đã tham gia nhóm Đồ án. A cho phép dùng giờ bận để xếp lịch. B nhờ Ultron tìm giờ họp.

- **Vỹ** thử kể lại A đã tạo nhóm và mời B bằng cách nào.
- **Quân** thử chỉ ra Ultron cần hỏi ai và B được biết những gì.
- **Phú** thử giữ nguyên hai người A và B khi mô tả ba việc ở Issue #3. Có bước nào cần thêm giả định không?

Nếu ví dụ trên đã đủ, từng người xác nhận trên PR và nêu lý do. Nếu chưa đủ, hãy chỉ ra bước nào đang vướng. Chuyện có cần nhiều workspace, có chat chung hay công cụ chạy ở đâu vẫn có thể để cả nhóm bàn vào Chủ nhật.

## Kết quả đang chờ xác nhận

| Người đọc | Có thể dùng ví dụ này để viết tiếp chưa? | Lý do hoặc điều cần bổ sung |
| --- | --- | --- |
| Vỹ | Chưa xác nhận | — |
| Quân | Chưa xác nhận | — |
| Phú | Chưa xác nhận | — |

Sau khi trao đổi, ghi lại giả định cả ba cùng dùng và câu hỏi cần đưa về [PR #6](https://github.com/Ultron-HCMUS/project-docs/pull/6).
