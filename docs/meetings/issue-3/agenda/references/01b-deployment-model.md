# 01B · Mô hình triển khai và vận hành Ultron

Vỹ · Đề xuất bổ sung sau mục 01 của Phú · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Đề cương](../README.md) · [Tải bản HTML để trình chiếu](./01b-deployment-model.html)

**Mục tiêu của buổi họp** — Chọn cách thử Ultron đầu tiên và nêu rõ những gì cách đó chưa kiểm chứng được.

- Nếu có 5 phút, xem các mục **01 → 02 → 06 → 07 → 09 → 11**.
- Dùng các mục còn lại khi cần so sánh kỹ hơn.
- Các phương án dưới đây là đề xuất để thảo luận. Nhóm chưa chốt kiến trúc.

## 01 · Bảy người dùng Ultron có cần bảy máy tính?

- Bố cài Ultron trên máy bàn ở nhà. Bảy người trong gia đình muốn dùng chung trợ lý này.
- Mẹ dùng điện thoại. Ông và bà dùng chung một máy tính bảng.

```text
Điện thoại của mẹ ──────────┐
                            ├── Máy bàn chạy Ultron ── Lịch cá nhân, mô hình AI
Máy tính bảng của ông bà ───┘                           (tùy quyền đã cấp)
```

| Cần phân biệt | Trong ví dụ gia đình | Trong nhóm đồ án |
| --- | --- | --- |
| Ai đang dùng? | Mỗi người có tài khoản riêng. | Sáu thành viên có sáu tài khoản. |
| Dùng thiết bị nào? | Ông bà có thể dùng chung máy tính bảng. | Mỗi bạn có thể dùng laptop hoặc điện thoại. |
| Ultron chạy ở đâu? | Một máy bàn có thể phục vụ cả nhà. | Cả nhóm có thể kết nối tới cùng một máy chủ. |

Cả nhà có thể dùng chung một máy chạy Ultron. Mỗi người đăng nhập bằng tài khoản của mình.

> **Cùng bàn** — Nếu bố tắt máy bàn, mẹ còn nhờ Ultron nhắc lịch được không?

## 02 · Máy nào phải bật để Ultron làm việc?

- Máy chạy Ultron nhận yêu cầu, theo dõi việc đang chờ và gọi các công cụ khi cần.
- Giả sử cả nhà muốn nhận lời nhắc lúc 7 giờ sáng, kể cả khi bố tắt máy bàn.

| Cách triển khai | Thuận lợi | Đánh đổi |
| --- | --- | --- |
| Máy cá nhân của một thành viên | Dùng ngay máy sẵn có để thử. | Khi máy ngủ, Ultron trên máy đó cũng dừng. |
| Máy riêng của gia đình hoặc nhóm | Có thể chạy liên tục mà không cần mở laptop cá nhân. | Nhóm phải lo điện, cập nhật và sao lưu. |
| Máy chủ thuê trên mạng | Thành viên ở xa vẫn có thể kết nối khi máy ở nhà đã tắt. | Nhóm lo chi phí thuê và vận hành máy chủ. |
| Dịch vụ do bên phát triển vận hành | Người dùng chỉ cần đăng nhập. | Cả nhóm phụ thuộc vào dịch vụ bên ngoài. |
| Chia việc giữa nhiều thiết bị | Mỗi thiết bị có thể xử lý phần dữ liệu riêng. | Nhóm phải lo đồng bộ khi một thiết bị mất kết nối. |

Có thể kết hợp các cách trên. Một máy chung giữ lịch nhắc, còn mỗi điện thoại tự kiểm tra lịch riêng.

> **Cùng bàn** — Bản đầu chỉ cần chạy khi cả nhóm thử nghiệm hay phải nhắc việc cả ngày?

*Tham khảo* · [OpenClaw · Dùng máy chủ từ xa](https://docs.openclaw.ai/gateway/remote)

## 03 · Nếu ông bà dùng chung một thiết bị thì sao?

- Ultron cần biết ai đang trò chuyện trước khi mở lịch riêng hoặc nhận lệnh thay mặt người đó.

| Cách dùng | Điểm thuận tiện | Việc phải giải quyết |
| --- | --- | --- |
| Mỗi người dùng thiết bị riêng | Mỗi người có thể giữ phiên đăng nhập của mình. | Nếu mất điện thoại, người dùng cần đăng xuất được từ xa. |
| Nhiều người dùng chung một thiết bị | Ông bà không cần mua thêm máy. | Đổi người dùng phải ẩn lịch sử, thông báo và cuộc trò chuyện của người trước. |
| Một người dùng nhiều thiết bị | Có thể bắt đầu trên laptop rồi trả lời trên điện thoại. | Khi rút quyền, phải áp dụng thay đổi trên mọi phiên còn mở. |

Khi ông và bà đổi lượt, Ultron cần khóa phiên cũ. Muốn mở tin nhắn riêng, ông cần xác nhận danh tính.

> **Cùng bàn** — MVP có cần chuyển tài khoản nhanh trên máy chung hay đăng xuất rồi đăng nhập lại là đủ?

*Tham khảo* · [OWASP · Quản lý phiên đăng nhập](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)

## 04 · Lịch riêng của mẹ nằm ở đâu?

- Mẹ muốn Ultron tìm giờ ăn tối cho cả nhà. Mẹ đồng ý cho kiểm tra lịch trống, nhưng muốn giữ kín nội dung các cuộc hẹn.

| Nơi lưu lịch | Ultron tìm giờ trống thế nào? | Đánh đổi |
| --- | --- | --- |
| Trên máy chủ chung | Máy chủ kiểm tra lịch kể cả khi điện thoại tắt. | Máy chủ phải được tin cậy khi xử lý lịch riêng. |
| Chỉ trên điện thoại của mẹ | Điện thoại kiểm tra các giờ đề xuất rồi trả về giờ phù hợp. | Khi điện thoại không phản hồi, Ultron phải chờ. |
| Lịch gốc trên điện thoại, giờ trống trên máy chủ | Máy chủ chỉ giữ giờ trống có thời hạn. | Bản lưu có thể cũ nếu lịch vừa thay đổi. |

Lưu trên một máy chủ vẫn có thể tách bộ nhớ riêng của từng người và bộ nhớ chung của nhóm.

> **Cùng bàn** — Ultron có cần trả lời khi điện thoại của mẹ không kết nối được không?

## 05 · Cài Ultron ở nhà có giữ mọi dữ liệu ở nhà không?

- Còn tùy nơi chạy mô hình AI và những dịch vụ Ultron gọi.
- Mỗi lần gửi yêu cầu đến một dịch vụ bên ngoài, nhóm cần biết chính xác dữ liệu nào đi theo.

| Cách xử lý | Lợi ích | Đánh đổi |
| --- | --- | --- |
| Chạy mô hình tại nhà | Có thể xử lý nội dung ngay trên máy của gia đình. | Tốc độ và khả năng chạy mô hình phụ thuộc phần cứng. |
| Gọi mô hình qua API | Có thể thử nhiều mô hình mà không cần mua máy mạnh. | Nhà cung cấp nhận nội dung được gửi. Nhóm phụ thuộc mạng và chi phí sử dụng. |
| Kết hợp hai cách | Có thể tính giờ trống tại chỗ rồi chỉ gửi giờ đã chọn để soạn lời mời. | Nhóm phải kiểm tra dữ liệu gửi đi trong từng trường hợp. |

Để soạn lời mời ăn tối, mô hình chỉ cần biết giờ hẹn và nội dung lời mời. Lý do mẹ bận không cần đi theo.

> **Cùng bàn** — Trong MVP, dữ liệu nào được phép gửi ra ngoài máy chủ của nhóm?

*Tham khảo* · [OpenClaw · Chạy mô hình tại chỗ](https://docs.openclaw.ai/gateway/local-models)

## 06 · Bố cài Ultron thì bố có đọc được tin riêng của mẹ?

- Trong ứng dụng, nhóm có thể quy định chỉ mẹ được mở cuộc trò chuyện của mẹ.
- Nếu bố còn quản trị cả máy chủ, nhóm cần xem nội dung được giải mã ở đâu.

| Cách bảo vệ | Bảo vệ được gì? | Giới hạn cần nói rõ |
| --- | --- | --- |
| Phân quyền trong Ultron | Bố không được mở chat riêng của mẹ bằng tài khoản của bố. | Người quản trị máy vẫn có thể tiếp cận dữ liệu trên máy. |
| Mã hóa khi lưu, giải mã trên máy chủ | Bản sao dữ liệu khó đọc nếu người lấy được nó không có khóa. | Nếu máy chủ giải mã để xử lý, quản trị viên có thể tiếp cận nội dung lúc đó. |
| Giữ khóa và xử lý trên thiết bị riêng | Máy chủ chung chỉ nhận kết quả mà thiết bị của mẹ cho phép gửi. | Cần ứng dụng và thiết bị đáng tin cậy. Phải tính cách khôi phục khi mất máy. |

Nếu mẹ nhập tin nhắn trên máy bố quản trị, mã hóa dữ liệu lưu trữ chưa bảo vệ được nội dung lúc mẹ gõ.

> **Cùng bàn** — Nếu không tin người quản trị máy chủ, dữ liệu nào bắt buộc phải ở lại thiết bị riêng?

*Tham khảo* · [Microsoft · Quyền của quản trị viên](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/debug-privilege) · [OWASP · Mã hóa dữ liệu lưu trữ](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) · [Apple · Khóa trên thiết bị cá nhân](https://support.apple.com/en-us/102651)

## 07 · Có cần ghi “Mẹ bận sáng thứ Năm” vào bộ nhớ chung?

- Mẹ cho phép Ultron dùng lịch cá nhân để tìm giờ cả nhà cùng rảnh.
- Mẹ có thể đồng ý cho dùng lịch mà vẫn muốn giữ kín giờ bận.

| Điều cần so sánh | A · Lưu giờ bận đã được chia sẻ | B · Tra lịch khi cần |
| --- | --- | --- |
| Nhóm biết gì? | “Mẹ bận sáng thứ Năm.” | “Cả nhà cùng rảnh lúc 19 giờ.” |
| Khi lịch thay đổi | Cần cập nhật bản đã lưu. | Có thể kiểm tra lịch mới nhất nếu truy cập được nguồn. |
| Khi điện thoại tắt | Vẫn dùng được bản đã lưu nếu còn hiệu lực. | Vẫn tra được nếu nguồn lịch còn trực tuyến. |
| Khi mẹ rút quyền | Kiểm tra cả bản rút gọn lẫn các tóm tắt cũ. | Dừng tra lịch và kiểm tra kết quả đã lưu. |
| Chi phí xử lý | Đọc lại nhanh nhưng phải đồng bộ. | Có thể phải hỏi nhiều nguồn mỗi lần xếp lịch. |

Ở cách B, nhóm chỉ thấy giờ gợi ý. Máy chủ vẫn có thể biết giờ bận nếu nguồn lịch trả về thông tin đó.

Vỹ đề xuất tra lịch khi cần. Chỉ lưu giờ bận vào bộ nhớ chung khi mẹ đồng ý cho lưu và chỉ rõ ai được xem.

> **Cùng bàn** — Nếu ai đó liên tục thử từng khung giờ, họ có thể suy ra lịch riêng đến mức nào?

*Tham khảo* · [Google Calendar · FreeBusy](https://developers.google.com/workspace/calendar/api/v3/reference/freebusy/query)

## 08 · Nếu một thiết bị tắt, Ultron còn làm được gì?

- Giả sử máy chủ chung giữ lịch nhắc và điện thoại của mẹ là nơi duy nhất có lịch riêng.
- Cả nhà đã nhờ Ultron tìm giờ ăn tối và đặt bàn sau khi mẹ xác nhận.

| Điều xảy ra | Việc còn làm được | Việc phải chờ |
| --- | --- | --- |
| Điện thoại mẹ mất mạng | Ultron xem lịch của những người còn lại. | Báo “Chưa kiểm tra được lịch của mẹ”. Không coi mẹ đang rảnh. |
| Máy chủ chung tắt | Điện thoại vẫn có thể báo các nhắc nhở đã lưu sẵn trên máy. | Việc chỉ chạy trên máy chủ sẽ dừng đến khi máy bật lại. |
| Mất Internet nhưng mạng nhà vẫn hoạt động | Có thể mở lịch chung nội bộ nếu ứng dụng hỗ trợ truy cập tại nhà. | Chưa thể gọi mô hình hoặc dịch vụ đặt bàn trên mạng. |
| Kết nối trở lại sau giờ hẹn | Ultron kiểm tra lại trạng thái đơn và thời gian. | Chờ xác nhận nếu đã quá giờ hẹn. |

Mỗi lời nhắc cần có nơi thực sự chạy nó. Mỗi việc đang chờ cần có cách báo lại cho người dùng.

> **Cùng bàn** — Khi chưa đủ thông tin, Ultron có được đề xuất giờ tạm thời hay phải chờ đủ cả nhà?

## 09 · Nhóm muốn kiểm chứng điều gì trước?

- Cả ba cách đều cho phép các thành viên đăng nhập riêng vào cùng một Ultron.

| Phương án | Khi nào nên chọn? | Đánh đổi chính |
| --- | --- | --- |
| 1 · Một máy cá nhân chạy Ultron | Nhóm muốn thử ngay với laptop có sẵn. | Tắt laptop thì những việc đang chờ cũng dừng. |
| 2 · Máy chủ riêng chạy liên tục | Nhóm cần nhắc việc khi người cài đã tắt laptop. | Nhóm chịu chi phí vận hành và vẫn phải tin quản trị viên. |
| 3 · Máy chủ và thiết bị riêng cùng xử lý | Nhóm muốn giữ lịch gốc trên thiết bị của chủ lịch. | Cần xử lý khi mất thiết bị hoặc mất mạng. |

Cách 1 giúp kiểm tra việc phối hợp. Cách này chưa chứng minh được Ultron có thể giữ kín tin nhắn trước người quản trị máy.

Vỹ đề xuất thử cách 1 với dữ liệu giả. Nếu cần giữ kín lịch gốc trước quản trị viên, nhóm nên thử cách 3 ngay từ đầu.

> **Cùng bàn** — Nếu Ultron phải chủ động nhắc việc cả ngày, nhóm có sẵn máy nào đáp ứng được không?

## 10 · Đổi một điều kiện, Ultron phải làm gì khác?

- Trong gia đình, mẹ muốn tìm giờ ăn tối. Trong nhóm đồ án, một bạn muốn tìm giờ họp.
- Cùng một phép thử có thể dùng cho cả hai bối cảnh.

| Tình huống thử | Kết quả mong đợi | Liên quan đến phần nào? |
| --- | --- | --- |
| Một người cho dùng lịch nhưng chưa cho lưu chung. | Nhóm nhận giờ gợi ý mà không lưu lịch riêng vào bộ nhớ chung. | Phát và Quân · Bộ nhớ, riêng tư |
| Người đó rút quyền trước lần xếp lịch tiếp theo. | Ultron ngừng dùng lịch đó, kể cả khi có bản tóm tắt cũ. | Phúc và Quân · Quyền truy cập |
| Nhóm đổi người phụ trách buổi họp. | Người mới thấy lịch đã chốt nhưng không thấy tin riêng của người cũ. | Vượng và Phú · Bàn giao |
| Một thành viên chưa xác nhận giờ đề xuất. | Ultron phân biệt giờ đang đề xuất với lịch đã chốt. | Vỹ · Mức tự chủ |

Đây là tình huống để thảo luận. Nhóm chưa chạy thử và chưa phân công thêm việc.

> **Cùng bàn** — Nếu lịch chung và trợ lý riêng đã giải quyết được việc này, Ultron giúp nhóm bớt bước nào?

## 11 · Nhóm muốn thử phương án nào trước?

Chọn những điều nhóm tạm thống nhất. Giữ “Chưa chốt” nếu còn thiếu căn cứ.

| Nội dung | Các lựa chọn gợi ý | Ý kiến của nhóm |
| --- | --- | --- |
| Nơi chạy Ultron | Máy của một thành viên / Máy riêng của nhóm / Máy chủ thuê / Dịch vụ do bên phát triển vận hành | Chưa chốt |
| Thời gian hoạt động | Chỉ khi chạy thử / Cần nhắc việc cả ngày | Chưa chốt |
| Thiết bị truy cập | Thiết bị riêng / Thiết bị dùng chung / Hỗ trợ cả hai | Chưa chốt |
| Dữ liệu riêng | Máy chủ chung / Thiết bị cá nhân / Kết hợp hai nơi | Chưa chốt |
| Mô hình AI | Chạy tại chỗ / Gọi API với dữ liệu đã lọc / Kết hợp hai cách | Chưa chốt |
| Người quản trị máy | Chấp nhận tin cậy khi thử với dữ liệu giả / Phải giữ kín nội dung gốc trước quản trị viên | Chưa chốt |
| Xếp lịch | Lưu giờ bận sau khi xin phép / Tra lịch khi cần / Cho từng người lựa chọn | Chưa chốt |
| Khi thiếu lịch | Đợi đủ dữ liệu / Đề xuất tạm và ghi rõ còn thiếu ai | Chưa chốt |

**Còn vướng gì? Ai tìm hiểu tiếp và khi nào báo lại?**

| Vấn đề còn mở | Người nhận | Mốc báo lại | Cách kiểm tra |
| --- | --- | --- | --- |
| Chưa ghi | Chưa phân công | Chưa hẹn | Chưa chọn |

Xem thêm [mức hỗ trợ](./02-assistance-level.md), [bộ nhớ](./04-memory.md), [phân quyền](./05-access-control.md) và [quyền riêng tư](./06-privacy.md).
