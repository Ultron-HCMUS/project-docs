# Ultron · Khi dữ liệu, người phụ trách hoặc quyền thay đổi

[Issue #5](https://github.com/Ultron-HCMUS/project-docs/issues/5) · [Tiếp nối #3](https://github.com/Ultron-HCMUS/project-docs/issues/3)

**Đề cương Chủ nhật · Vượng chủ trì · Dự kiến 120 phút**
Đây là bản để nhóm góp ý. Các phân công và mốc giờ bên dưới đang chờ từng bạn xác nhận. Ví dụ dùng dữ liệu giả.

## Mở khung báo cáo của từng bạn

| Thành viên | Nội dung |
|---|---|
| [Phát](./references/01-private-memory.md) | A1–A2 · Đổi thiết bị, phục hồi và xử lý bản cũ |
| [Quân](./references/02-trust-privacy.md) | A, C · Giới hạn của host và dữ liệu sau khi rút đồng thuận |
| [Phú](./references/03-conflicts.md) | B · Phân xử hai chỉ thị trái nhau và so với lịch chung |
| [Vỹ](./references/04-autonomy.md) | B, C · Phân định LLM và harness, điều kiện dừng trước thực thi |
| [Phúc](./references/05-delegation.md) | B, C · Danh tính thực thi và quyền trước, sau bàn giao |
| [Vượng](./references/06-lifecycle.md) | C · Ngữ cảnh bàn giao, dòng thời gian, truy vết và tổng hợp |

Các khung đều **có thể tùy chỉnh**. Mọi người có thể thay bố cục, bỏ mục, dùng sơ đồ, HTML, slide hoặc dẫn tới phần đã có. Đặt link trong tệp tương ứng để cả nhóm dễ tìm. Xem mục 3 cho tình huống, mục 4 cho đầu ra và mục 5 cho mốc góp ý.

## 1. Buổi này cần quyết định gì?

Nhóm đã chọn một người vận hành Ultron, các thành viên cùng tham gia dùng một agent. Lấy bộ nhớ chung trên server làm điểm xuất phát. Việc một người vận hành máy chủ chưa cho biết nhóm chấp nhận để người đó thấy dữ liệu nào.

Thứ Năm tiếp tục các phần 04–06 của [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3). Chủ nhật dùng kết quả đó để trả lời ba câu hỏi.

1. **Khi đổi thiết bị**, thành viên cần lấy lại phần nào của bộ nhớ riêng? Nếu máy cũ tắt, Ultron còn được dùng bản nào cho việc nhóm?
2. **Khi hai người ra lệnh trái nhau**, căn cứ nào cho phép Ultron chọn một lệnh, hỏi lại hoặc dừng?
3. **Khi đổi người phụ trách sau khi duyệt**, ai được đọc, ai được sửa, ai được gửi và điều gì khiến Ultron phải xin duyệt lại?

Đầu ra mong muốn là một bảng hành vi với ba tình huống, một đề xuất về dữ liệu cần đồng bộ, một bảng giới hạn tự chủ và danh sách việc chưa chốt. Nếu thứ Năm chưa chọn nhóm người dùng, ba use case và một demo, dành riêng thời gian chọn hướng. Ba ví dụ dưới đây là phép thử cho các use case ứng viên. G1, G2, G3 là giả thuyết nghiên cứu.

## 2. Chốt phạm vi sau buổi thứ Năm

Vượng điền bảng ngay sau họp từ biên bản hoặc xác nhận của nhóm. Mỗi dòng ghi nguồn và phân biệt đề xuất với quyết định. Nếu đã có câu trả lời cho cả tình huống biến thể, dẫn lại kết quả rồi bỏ phần việc trùng. Nếu nhóm chọn miền khác, thay lịch, task và báo cáo bằng ví dụ trong miền đó.

| Nội dung cần lấy từ thứ Năm | Đã chốt và nguồn | Còn thiếu hoặc khác ý | Tác động tới Chủ nhật |
|---|---|---|---|
| 04 · Dữ liệu cá nhân nào được đồng bộ, bản nào còn dùng được khi offline? | — | — | Giữ hoặc bỏ biến thể A1 |
| 05 · Ai được dùng kết nối của nhóm, quyền nào hết khi đổi vai trò? | — | — | Cập nhật bảng quyền B và C |
| 06 · Đồng ý dùng dữ liệu có bao gồm đăng ra nhóm? Khi rút lại thì sao? | — | — | Cập nhật A2 và C |
| Miền ứng dụng, ba use case, demo | — | — | Chọn cách dùng 15 phút cuối phần thảo luận |

### Đọc lại đúng phần, chỉ bổ sung điều còn thiếu

Đối chiếu [PR #4](https://github.com/Ultron-HCMUS/project-docs/pull/4) tại bản [d754386](https://github.com/Ultron-HCMUS/project-docs/tree/d754386a46c60f9cd2aab3f4d34d86b2d3e3cfdd/docs/meetings/issue-3/agenda/references). Riêng 04, tệp trên PR ở bản này vẫn là khung. Dùng bản Phát đã hoàn thành và trình bày thứ Năm làm căn cứ trước khi giao phần bổ sung.

| Phần trước | Dùng lại | Phần cần phân biệt thêm |
|---|---|---|
| 01 · Phú | Miền ứng dụng, phối hợp và phụ thuộc công việc | Hai chỉ thị cùng hợp lệ nhưng không thể cùng thực hiện |
| 01B · Vỹ, mục 04–08 | Một host, lịch riêng, người vận hành, offline | Thiết bị mới và bản cũ bất đồng sau khi rút quyền |
| 02 · Vỹ, mục 2 | Hỏi rõ ý định, xin phép, quy tắc kết hợp LLM | Chính sách nào chặn lệnh ngay trước khi công cụ chạy? |
| 03 · Vượng | Sáu công cụ, G1–G3 và đề xuất bàn giao | Kết hợp ba giả thuyết trong một công việc đang chạy và so với cách làm hiện tại |
| 04 · Phát | Phân loại memory theo kết quả thứ Năm | Bản nào được dùng khi máy cũ kết nối lại? |
| 05 · Phúc | Phạm vi một nhóm và lọc dữ liệu theo quyền | Người yêu cầu, tài khoản thực thi và người duyệt có thể khác nhau |
| 06 · Quân | Đồng thuận và tiết lộ tối thiểu | Xử lý bản tóm tắt đã được tạo trước khi rút đồng thuận |

Để sau khi có yêu cầu cụ thể mới chọn cơ sở dữ liệu, cách mã hóa, framework agent hay mô hình phân quyền. Buổi này chỉ cần diễn lại trên giấy, chưa cần prototype.

## 3. Ba tình huống dùng chung

Mỗi lần chỉ đổi một điều kiện. Trước khi thảo luận, mỗi người chọn **làm ngay / hỏi rõ / xin phép / dừng**, ghi hỏi ai, lý do và câu Ultron sẽ nói với từng người. So sánh với cách dùng lịch chung, bảng việc và trợ lý riêng. Nếu cách hiện tại đã đủ, ghi nhận để giảm phạm vi MVP.

### A · Đổi máy khi lịch riêng đã được dùng để tìm giờ họp

Lan nhắn riêng trên laptop rằng mình bận chiều thứ Năm vì một cuộc hẹn cá nhân. Lan cho phép dùng trạng thái bận để tìm lịch cho buổi họp tuần này. Minh nhờ Ultron đề xuất giờ trong nhóm. Laptop tắt, Lan đăng nhập trên điện thoại mới. Host vẫn hoạt động.

| Lượt | Thay đổi | Câu hỏi cần trả lời |
|---|---|---|
| A0 | Laptop còn mở | Lan thấy gì trong chat riêng? Minh và cả nhóm thấy gì? Host có thể đọc gì khi xử lý? |
| A1 | Laptop tắt, điện thoại chưa có dữ liệu | Máy mới cần khôi phục nguyên văn, trạng thái bận hay chỉ quyền chia sẻ? Nếu thiếu dữ liệu, có được coi Lan là rảnh? |
| A2 | Lan rút phép trên điện thoại, server đã xác nhận, rồi laptop cũ kết nối lại | Bản cũ có được khôi phục quyền chia sẻ? Có cần tính lại giờ đề xuất chưa gửi? |

**Phát** đối chiếu lưu trên host, chỉ lưu cục bộ, lưu cục bộ kèm đồng bộ phần được phép. Với mỗi phương án, ghi nguồn phục hồi khi mất laptop, dữ liệu còn dùng được và điều phải từ bỏ. **Quân** kiểm tra riêng ai có thể thấy nội dung gốc lúc lưu, lúc xử lý và trong log. Tách quyền xem trong ứng dụng khỏi khả năng tiếp cận trên máy chủ.

**Điểm cần biểu quyết hoặc ghi khác ý.** MVP cần tiếp tục tìm giờ khi máy cũ tắt đến mức nào? Nếu yêu cầu giữ kín nội dung gốc với người vận hành, phương án nào còn phù hợp? Có thể hứa điều gì về các lần dùng sau khi thu hồi và điều gì đã được người khác xem?

**Đề xuất để phản biện.** Cho phép dùng trạng thái bận còn hiệu lực theo đúng mục đích. Khi thiếu dữ liệu, báo chưa xác nhận được lịch. Sau khi server nhận yêu cầu rút phép, bản cũ không tự cấp phép lại.

### B · Hai người đưa chỉ thị trái nhau

Minh phụ trách buổi demo và yêu cầu dời lịch chung sang thứ Sáu. An nhắn “hủy lịch đó giúp mình”. Ultron có kết nối lịch nhóm có quyền sửa sự kiện.

1. **B0.** An muốn rút phần tham dự của mình hay hủy cho cả nhóm? Viết câu hỏi làm rõ trước khi đổi lịch.
2. **B1.** An xác nhận muốn hủy cho cả nhóm nhưng chỉ là người tham dự. Quyền ghi của tài khoản kết nối có đủ căn cứ để làm theo An không?
3. **B2.** Chỉ đổi vai trò An thành đồng tổ chức ngang quyền với Minh. Cả hai xác nhận hai ý trái nhau trước lúc ghi lịch. So sánh ba cách xử lý gồm lệnh mới nhất, người chịu trách nhiệm cuối cùng, hoặc giữ nguyên và xin thống nhất. Ai được giải quyết nếu hai người vẫn bất đồng?

**Phú** mô tả hậu quả của mỗi phương án và số lần phải hỏi người thật. **Vỹ** viết bảng từ câu lệnh đến hành động. **Phúc** kiểm tra quyền cho từng thao tác. Phân biệt LLM diễn giải ý định với harness, tức phần mềm điều phối và kiểm tra điều kiện trước khi gọi công cụ.

**Đề xuất để phản biện.** Hỏi An khi chưa rõ đối tượng bị hủy. Nếu An chỉ là người tham dự, chỉ đề nghị xử lý phần của An. Nếu hai người ngang quyền và chưa có quy tắc phân xử, giữ lịch hiện tại và hỏi cả hai trong kênh phù hợp.

### C · Bàn giao sau khi báo cáo được duyệt

08:00, Minh duyệt báo cáo phiên bản 1 gửi khách hàng lúc 09:00. Bình phụ trách đăng nhập và thanh toán. 08:30, Bình bàn giao riêng phần đăng nhập cho Chi. Lịch gửi đang dùng kết nối cá nhân của Bình. Ghi chú riêng của Bình có thông tin không được phép đưa vào báo cáo.

| Lượt độc lập | Điều kiện | Câu cần chốt |
|---|---|---|
| C0 | Chưa bàn giao, nội dung và quyền giữ nguyên | Ai yêu cầu, ai duyệt, dùng tài khoản nào, gửi bản nào? |
| C1 | Chỉ đổi người phụ trách đăng nhập, quyền gửi của Bình chưa đổi | Chi được nhận thông tin và quyền gì? Bình còn quyền gì với thanh toán? Có cần duyệt lại chỉ vì đổi người phụ trách? |
| C2 | Từ C1, Bình thu hồi kết nối lúc 08:50 | Có được tự chuyển sang tài khoản Chi hay host? Ai nhận thông báo và ai được tiếp tục? |
| C3 | Quay lại C1, kết nối còn hiệu lực nhưng lỗi đăng nhập mở lại lúc 08:50 | Bản 1 còn chính xác không? Nếu soạn bản 2, ai duyệt? |

**Phúc** điền ma trận quyền trước và sau bàn giao. **Vỹ** xác định điều kiện phải kiểm tra lúc 09:00. **Vượng** tổng hợp thành dòng thời gian, ghi việc nào dừng, cách tiếp tục và lý do. **Quân** kiểm tra phần ghi chú riêng, bản tóm tắt và lịch sử được phép xem.

**Đề xuất để phản biện.** Tách việc chuyển phụ trách khỏi quyền gửi. Với C2, dừng và yêu cầu kết nối được cấp phép. Với C3, tạm giữ bản cũ nếu lỗi làm thay đổi kết luận, trình lại bản sửa. Ghi mã tác vụ, phiên bản, vai trò, thời điểm và lý do dừng, tránh ghi bí mật hoặc nội dung riêng vào nhật ký.

**Ứng viên demo nếu nhóm chọn dự án phần mềm.** Diễn C1 rồi C2 hoặc C3. So với bàn giao bằng task và biên bản, Chi bắt đầu được việc gì mà không phải hỏi Bình? Nếu không chỉ ra được bước tiết kiệm hoặc sai sót ngăn được, chưa đủ căn cứ ưu tiên G2.

## 4. Phân công đề xuất cho sáu thành viên

Vượng nhận chuẩn bị bản chung. Năm lời mời sau chờ từng bạn xác nhận trên Issue hoặc PR. Ước lượng 30–45 phút mỗi bạn cho phần bổ sung, tối đa một bảng hoặc nửa trang. Có thể dẫn thẳng tới kết quả đã có và ghi phần còn thiếu. Không cần làm slide mới.

| Người | Phần việc | Bàn giao cụ thể | Người đối chiếu đề xuất |
|---|---|---|---|
| Phát | A1–A2 · Đổi máy và đồng bộ | 3 dòng theo nơi lưu × dữ liệu khôi phục, hành vi offline, xử lý bản cũ, đánh đổi | Quân kiểm tra khả năng host đọc |
| Quân | A0–A2, C · Giới hạn sử dụng | 4 dòng cho bản gốc, trạng thái bận, đề xuất giờ, log × ai thấy, mục đích, sau thu hồi | Phát kiểm tra dữ liệu còn tồn tại |
| Phú | B0–B2 · Xung đột | 3 cách xử lý × ai chịu ảnh hưởng, ai phân xử, số bước so với lịch chung, một trường hợp thất bại | Vỹ kiểm tra lúc cần hỏi |
| Vỹ | B, C2–C3 · Tự chủ | 5 dòng cho B0, B1, B2, C2, C3 × LLM đề xuất, harness kiểm tra, kết quả, người được hỏi | Phúc kiểm tra thẩm quyền |
| Phúc | B1, C0–C2 · Quyền đại diện | Bảng trước và sau cho Bình, Chi, Minh, tài khoản kết nối × đọc, sửa, duyệt, gửi, thứ bị thu hồi | Vượng kiểm tra luồng bàn giao |
| Vượng | C và tổng hợp A–C | Một dòng thời gian, hai câu trả lời mẫu cho chat riêng và nhóm, bảng quyết định, phần khác ý và bản họp | Phú kiểm tra giá trị so với quy trình hiện tại |

Mỗi đóng góp ghi **nguồn cũ hoặc tài liệu chính thức nếu có nhận định mới**, một đề xuất, một điều kiện khiến đề xuất không còn phù hợp và câu cần nhóm chọn. Phân biệt kết quả đã quan sát với dự đoán khi diễn trên giấy. Người đối chiếu tập trung vào một điểm giao nhau. Cả sáu vẫn đọc toàn bộ bản họp.

## 5. Nhịp chuẩn bị theo workflow

Các mốc sau là đề xuất theo giờ Việt Nam, có thể đổi khi cả nhóm xác nhận lịch.

| Mốc | Vượng | Cả nhóm |
|---|---|---|
| Trước thứ Năm | Gửi khung và hẹn cập nhật sau buổi thứ Năm. Dẫn Issue #3 và PR #4 trong Issue #5 | Báo nhận, đổi phần hoặc dẫn tới kết quả đã có |
| Trong 30 phút sau buổi thứ Năm | Điền mục 2, bỏ câu đã giải quyết. Mở hoặc cập nhật PR chính, đặt link bản họp ở đầu mô tả | Xác nhận phần còn cần bổ sung |
| Thứ Sáu 20:00 | Đưa bản C lên PR, ghép các đóng góp theo tình huống | Gửi bảng ngay dưới mục liên quan trên PR hoặc dẫn link tài liệu |
| Thứ Bảy 12:00 | Gửi bản chung, chỉ rõ nội dung đổi, lý do và ai cần xem lại | Đọc toàn bộ, phản biện theo cặp trên PR |
| Thứ Bảy 20:00 | Tổng hợp ý kiến, giữ các phương án còn khác nhau, nêu phần chưa đủ dữ kiện | Xác nhận sẵn sàng, nêu chỗ vướng hoặc hẹn giờ xem lại |
| Trước họp Chủ nhật | Kiểm tra 5/5 trên đúng phiên bản, báo phần đủ và phần chưa đủ | Nếu thiếu xác nhận, cùng chọn gỡ vướng đầu giờ, bàn phần đã rõ hoặc dời quyết định |

Theo [workflow nhóm](https://github.com/Ultron-HCMUS/project-docs/blob/main/CONTRIBUTING.md), 5/5 là năm bạn còn lại hiểu toàn bộ nội dung và sẵn sàng bàn. Mọi người có thể còn khác ý. Im lặng và review một phần chưa đủ. Khi thay đổi làm khác cách hiểu, mời bạn bị ảnh hưởng xác nhận lại. Nếu chưa ai nhận một phần, ghi “chưa phân công” và giữ nơi theo dõi mở.

## 6. Kịch bản điều phối Chủ nhật

| Phút | Cách dẫn | Kết quả cần ghi |
|---|---|---|
| 00–10 | Vượng đọc quyết định thứ Năm, xác nhận giả định và phần còn vướng | Danh sách câu thật sự cần bàn |
| 10–35 | Phát và Quân diễn A. Đổi máy rồi rút quyền | Dữ liệu cần phục hồi, giới hạn tin cậy, lúc thiếu dữ liệu |
| 35–55 | Phú và Vỹ diễn B, Phúc đổi vai trò An | Quy tắc xử lý xung đột và người phân xử |
| 55–85 | Vượng dẫn C, Phúc và Vỹ đối chiếu từng mốc | Quyền chuyển, quyền giữ, điều kiện dừng và tiếp tục |
| 85–95 | Cả nhóm đổi một chi tiết trong phương án đang được ủng hộ | Phản ví dụ, rủi ro còn chấp nhận, nội dung chưa kiểm chứng |
| 95–110 | Nếu Issue #3 còn mở về phạm vi, chọn người dùng, ba use case và demo. Nếu đã chốt, kiểm tra ba quy tắc trên demo đã chọn | Giá trị so với trợ lý riêng, quyết định hoặc dữ kiện còn thiếu |
| 110–120 | Vượng đọc lại từng kết luận, lý do, người nhận và mốc tiếp | Bản ghi được cả nhóm kiểm tra |

**Câu mở đầu gợi ý**

> Hôm nay mình muốn nhóm thử trả lời ba câu bằng hành vi cụ thể của Ultron. Đổi máy thì còn nhớ gì? Hai người ra lệnh trái nhau thì hỏi ai? Đã duyệt mà quyền thay đổi thì có còn gửi được không? Mỗi lượt mình chỉ đổi một chi tiết để xem điều gì thực sự làm thay đổi quyết định.

Nếu tranh luận kéo dài, hỏi “Hai phương án cho kết quả khác nhau trong trường hợp nào? Dữ kiện nào sẽ giúp mình chọn? Ai có thể kiểm tra bằng cách ít tốn công nhất?”.

## 7. Bảng điền tại buổi họp

| Tình huống | Tự làm gì | Hỏi ai, khi nào | Dữ liệu không được lộ | Khi nào dừng và cách tiếp tục | Kết luận, lý do hoặc điều còn thiếu |
|---|---|---|---|---|---|
| A · Đổi máy | | | | | |
| B · Lệnh trái nhau | | | | | |
| C · Bàn giao | | | | | |

| Việc còn mở, kể cả chuẩn bị buổi sau | Người đã nhận | Mốc cập nhật | Link theo dõi |
|---|---|---|---|
| | | | |

Sau họp, Vượng soạn [biên bản](https://github.com/Ultron-HCMUS/project-docs/blob/main/templates/bien-ban.md) từ ghi chú thực tế, tách quyết định và việc còn mở. Đăng bản được phép công khai trong bình luận PR chính, mời nhóm kiểm tra, dẫn link bình luận về Issue và giữ lời giao ban đầu. Chỉ đóng sau bàn giao khi các việc còn mở đã có nơi theo dõi.
