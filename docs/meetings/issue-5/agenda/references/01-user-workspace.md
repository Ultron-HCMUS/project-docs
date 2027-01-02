# 01. Khởi tạo và thiết lập Ultron

Vỹ · [Issue #5](https://github.com/Ultron-HCMUS/project-docs/issues/5) · [Đề cương PR #6](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-5-agent-authority/docs/meetings/issue-5/agenda/README.md)

> **Phạm vi nghiên cứu**
>
> Trong phần này, mình tiếp cận Ultron dưới góc nhìn của người sử dụng, bao gồm cả người trực tiếp cài đặt hệ thống và những thành viên được mời tham gia.
>
> Mục tiêu là hình dung người dùng cần làm gì, trải qua những bước nào và Ultron cần đáp ứng những gì trong quá trình sử dụng.
>
> Các vấn đề kỹ thuật chỉ được đề cập khi chúng ảnh hưởng trực tiếp đến trải nghiệm người dùng. Việc lựa chọn kiến trúc và giải pháp triển khai cụ thể nằm ngoài phạm vi nghiên cứu của phần này.

## Phần I. Khởi tạo Ultron

### 1. Bối cảnh

Trong ví dụ ban đầu của thầy, thầy cài Ultron trên máy tính bàn để cả 7 thành viên trong gia đình cùng sử dụng.

Thời điểm bắt đầu dùng chung có thể khác nhau tùy người cài đặt.

- **Dùng một mình trước.** Thầy cần một trợ lý cá nhân. Sáu tháng sau, thầy mới muốn mời cả nhà cùng dùng.
- **Dùng chung ngay từ đầu.** Thầy cài Ultron để cả nhà cùng quản lý lịch và công việc.
- **Cài hộ người khác.** Công ty giao cho phòng IT triển khai Ultron cho các phòng ban. Người cài có thể không sử dụng trợ lý.

Vấn đề cần làm rõ là bước nào bắt buộc khi cài đặt và bước nào có thể để đến khi người dùng cần làm việc chung.

### 2. Khi cài Ultron, người dùng đang khởi tạo gì?

**Thầy cài Ultron trên máy bàn** để vận hành một hệ thống Ultron độc lập. Hệ thống này được gọi là một **Instance**.

**Mẹ cài ứng dụng Ultron trên điện thoại** để kết nối với hệ thống thầy đã thiết lập. Cả nhà vẫn dùng chung một Instance.

Các khái niệm dưới đây dựa trên [9 giả định nghiên cứu ở PR #8](https://github.com/Ultron-HCMUS/project-docs/blob/main/docs/meetings/issue-5/shared-assumptions/README.md#summary).

| Thành phần | Ý nghĩa |
|---|---|
| **Instance** | Một hệ thống Ultron được triển khai và vận hành độc lập. |
| **AI Assistant** | Trợ lý AI mà người dùng tương tác, có khả năng sử dụng mô hình AI, bộ nhớ và công cụ. |
| **Account** | Tài khoản dùng để xác thực người sử dụng. |
| **Instance Administrator** | Người có quyền quản trị hệ thống Ultron. |
| **Personal Memory** | Bộ nhớ cá nhân của từng người trong Instance. |
| **Workspace** | Không gian làm việc của một tập thể. |
| **Shared Memory** | Bộ nhớ chung của một Workspace. |

### 3. Ba phương án thiết lập ban đầu

Giả sử thầy dùng Ultron một mình trong sáu tháng đầu. Điểm khác nhau giữa ba phương án là **khi nào Workspace đầu tiên xuất hiện và ai tạo ra nó**.

#### Phương án A — Bắt đầu từ trợ lý cá nhân

Thầy có thể dùng Ultron ngay sau khi thiết lập trợ lý. Chỉ khi muốn mời thêm người, thầy mới cần tạo Workspace.

##### Trải nghiệm lần đầu

1. Cài đặt Ultron.
2. Thiết lập tài khoản và quyền quản trị.
3. Cấu hình nhà cung cấp mô hình AI.
4. Kết nối các công cụ cần thiết.
5. Bắt đầu sử dụng.

```text
Máy tính của thầy
└── Ultron Instance
    │
    ├── AI Assistant
    ├── Cấu hình hệ thống
    │
    ├── Người dùng
    │   └── Thầy
    │       ├── Personal Memory
    │       ├── Conversations
    │       └── Personal Tools
    │
    └── Workspaces
        └── Chưa có
```

Thầy có thể yêu cầu Ultron viết code, duyệt web, quản lý lịch trình, đọc tài liệu, đặt hàng và thực hiện những công việc cá nhân khác.

##### Sáu tháng sau

Thầy tạo Workspace Gia đình và mời sáu thành viên còn lại.

```text
Ultron Instance
│
├── AI Assistant
│
├── Người dùng
│   ├── Thầy ─── Personal Memory
│   ├── Mẹ ───── Personal Memory
│   ├── Chị ──── Personal Memory
│   └── ...
│
└── Workspaces
    └── Gia đình
        ├── Danh sách thành viên
        ├── Shared Memory
        ├── Công việc chung
        └── Lịch chung
```

##### Ưu điểm

- Người dùng cá nhân có thể sử dụng đầy đủ khả năng của Ultron.
- Không cần tìm hiểu khái niệm Workspace ngay từ đầu.
- Phù hợp với định hướng kế thừa OpenClaw và Hermes.
- Người dùng có thể mở rộng nhu cầu từ cá nhân sang tập thể theo thời gian.

##### Hạn chế và bài toán phát sinh

Trong sáu tháng dùng riêng, thầy có thể đã cấp cho Ultron các quyền sau.

- Truy cập toàn bộ thư mục trên máy tính.
- Đọc và gửi Gmail cá nhân.
- Truy cập tài khoản mua sắm.
- Thực thi các câu lệnh trên máy.

Khi thầy mời cả nhà, Ultron cần phân biệt quyền thầy đã cấp cho công việc cá nhân với quyền được dùng trong nhóm. Ví dụ, thầy đã kết nối Gmail của mình để gửi thư riêng. Việc thêm mẹ vào nhóm Gia đình không đồng nghĩa với việc mẹ được gửi thư từ tài khoản của thầy.

#### Phương án B — Bắt đầu từ một Workspace

Ultron yêu cầu thầy tạo Workspace đầu tiên trước khi sử dụng, kể cả khi nhóm chỉ có một người.

##### Trải nghiệm lần đầu

1. Cài đặt Ultron.
2. Thiết lập tài khoản quản trị.
3. Cấu hình mô hình AI.
4. Tạo Workspace đầu tiên.
5. Đặt tên Workspace là Gia đình.
6. Mời các thành viên hoặc sử dụng một mình trước.

```text
Ultron Instance
│
├── AI Assistant
│
├── Người dùng
│   └── Thầy
│       └── Personal Memory
│
└── Workspaces
    └── Gia đình
        ├── Owner: Thầy
        ├── Thành viên: 1
        └── Shared Memory
```

##### Ưu điểm

- Thể hiện rõ mục đích sử dụng chung của sản phẩm.
- Thuận lợi khi tổ chức công việc và dữ liệu theo nhóm.
- Có thể thiết lập các chính sách của Workspace ngay từ đầu.
- Phù hợp với doanh nghiệp hoặc nhóm dự án.

##### Hạn chế và bài toán phát sinh

Người dùng cá nhân phải tạo nhóm dù chưa có nhu cầu. Nếu thầy chỉ muốn nhờ Ultron viết một đoạn code cho dự án riêng, thầy vẫn phải đặt tên nhóm. Hệ thống cũng cần phân biệt đoạn code riêng của thầy với tài liệu của nhóm Gia đình.

#### Phương án C — Tự động tạo Personal Workspace

Khi thầy bắt đầu sử dụng, Ultron tự tạo **Personal Workspace**. Thầy mở mục Cá nhân và làm việc ngay, không phải đặt tên nhóm hay mời ai.

```text
Ultron Instance
│
├── AI Assistant
│
└── Thầy
    ├── Personal Memory
    │
    └── Personal Workspace
        ├── Conversations
        ├── Tasks
        ├── Documents
        └── Tools
```

##### Sáu tháng sau

Sáu tháng sau, thầy tạo thêm Workspace Gia đình. Mỗi thành viên tham gia có một Personal Workspace riêng. Sau này, thầy có thể tạo thêm nhóm nghiên cứu và nhóm đồ án trên cùng Instance.

```text
Ultron Instance
│
├── Personal Workspaces
│   ├── Cá nhân của thầy
│   ├── Cá nhân của mẹ
│   └── Cá nhân của chị
│
└── Shared Workspaces
    ├── Gia đình
    ├── Nhóm nghiên cứu
    └── Nhóm đồ án
```

Sơ đồ trên cho thấy các không gian trong cả hệ thống. Còn khi thầy mở ứng dụng, thầy chỉ thấy mục Cá nhân của mình và những nhóm thầy tham gia.

```text
┌────────────────────────────────────────────┐
│ ULTRON                                     │
├──────────────────┬─────────────────────────┤
│                  │                         │
│ ● Cá nhân        │  Xin chào thầy!         │
│                  │                         │
│ WORKSPACES       │  Hôm nay tôi có thể     │
│                  │  giúp gì cho thầy?      │
│ ○ Gia đình       │                         │
│ ○ Nghiên cứu     │                         │
│ ○ Đồ án          │                         │
│                  │                         │
│ + Tạo Workspace  │  [Nhắn cho Ultron...]   │
└──────────────────┴─────────────────────────┘
```

##### Ưu điểm

- Trải nghiệm ban đầu đơn giản tương tự phương án A.
- Người dùng dễ nhận biết mình đang làm việc trong không gian nào.
- Có thể dùng chung cách tổ chức cuộc trò chuyện, công việc, tài liệu và công cụ cho cả cá nhân lẫn tập thể.
- Thuận lợi khi mở rộng thêm các Workspace.

##### Hạn chế và bài toán phát sinh

Phương án C mở rộng định nghĩa Workspace ở PR #8. Ngoài không gian chung của một tập thể, mỗi người có thêm một không gian riêng.

- **Personal Workspace** là nơi thầy mở lại tài liệu, lịch và các cuộc trò chuyện cá nhân.
- **Personal Memory** là những gì Ultron nhớ về thầy, chẳng hạn thầy thích bản tóm tắt có gạch đầu dòng.

Khi phối hợp công việc, Ultron cần tôn trọng phạm vi chia sẻ mà mỗi người đã cho phép. Ví dụ, thầy đồng ý cho nhóm nghiên cứu dùng thông tin thầy bận chiều thứ Sáu để tìm giờ họp. Lý do thầy bận vẫn là thông tin riêng.

### 4. So sánh ba phương án

Với A và C, thầy đều có thể dùng Ultron ngay. Điểm khác nhau nằm ở cách tổ chức công việc. Với A, tài liệu riêng gắn với hồ sơ người dùng. Với C, tài liệu nằm trong một Workspace mà Ultron tạo riêng cho thầy.

| Tiêu chí | A. Cá nhân trước | B. Workspace trước | C. Personal Workspace |
|---|---|---|---|
| Sử dụng cá nhân ngay | Có | Sau khi tạo nhóm | Có |
| Workspace bắt buộc | Không | Có | Có, tự động tạo |
| Thao tác thiết lập ban đầu | Ít | Nhiều hơn | Ít |
| Công việc cá nhân | Thuộc người dùng | Cần xác định phạm vi | Thuộc Personal Workspace |
| Tổ chức dữ liệu | Hai phạm vi riêng | Ưu tiên Workspace | Có thể dùng chung mô hình |
| Khả năng kế thừa thiết kế Personal Assistant | Thuận lợi | Cần điều chỉnh | Cần đánh giá |
| Bài toán nổi bật | Phân tách quyền cá nhân và tập thể | Trải nghiệm sử dụng độc lập | Phân biệt và kết hợp các không gian |
| Mức độ phù hợp với giả định PR #8 | Cao | Cao | Cần mở rộng định nghĩa Workspace |

### 5. Người cài đặt Ultron có mặc định là người sử dụng không?

Dù chọn A, B hay C, nhóm vẫn cần phân biệt người vận hành hệ thống, người sử dụng trợ lý và người quản lý Workspace.

#### Hướng 1 — Người cài đặt đồng thời là người sử dụng

```text
Thầy
├── Instance Administrator
├── Ultron User
└── Workspace Owner
```

Cách này thuận tiện cho cá nhân, gia đình và nhóm sinh viên. Nếu có người cài hộ, nhóm cần bàn giao quyền quản lý Workspace cho đúng người.

#### Hướng 2 — Tách biệt người quản trị và người sử dụng

```text
Ultron Instance
│
├── System Administrator
│   └── Nhân viên IT
│
├── Workspace Marketing
│   └── Trưởng phòng Marketing
│
└── Workspace Nhân sự
    └── Trưởng phòng Nhân sự
```

Ở công ty, trưởng từng phòng quản lý thành viên và công việc của phòng mình.

Nhân viên IT có thể cấu hình mô hình AI, quản lý tài nguyên và vận hành hệ thống mà không cần tham gia Workspace của phòng ban.

| Tiêu chí | Gộp vai trò | Tách vai trò |
| --- | --- | --- |
| Thiết lập ban đầu | Người cài có thể bắt đầu dùng ngay. | Cần chỉ định người quản lý nhóm nếu người khác cài hộ. |
| Gia đình | Thuận tiện khi thầy tự cài và quản lý nhóm. | Thầy vẫn có thể đảm nhiệm cả ba vai trò. |
| Doanh nghiệp | IT cần bàn giao nhóm sau khi cài đặt. | IT vận hành hệ thống, trưởng phòng quản lý nhóm. |
| Thay người quản trị | Cần rà lại cả quyền trong nhóm. | Có thể thay quản trị viên mà vẫn giữ nguyên trưởng nhóm. |

### 6. Quan điểm của Vỹ

**Mình chọn phương án C.** Người dùng có thể bắt đầu ngay, kể cả khi họ chỉ muốn sử dụng Ultron một mình. Khi cần cộng tác, họ tạo thêm Workspace chung và vẫn giữ nguyên không gian cá nhân.

Phương án A cũng đáp ứng được trải nghiệm này. Mình nghiêng về C vì khi phát triển thêm tính năng như quản lý công việc, nhóm có thể dùng lại cách tổ chức danh sách việc cho cả cá nhân và tập thể. Mức độ dùng lại được đến đâu vẫn cần kiểm chứng.

Mình bỏ B vì người dùng phải tạo nhóm ngay cả khi chưa có nhu cầu cộng tác.

**Về quản trị, mình chọn hướng 2.** Mỗi vai trò có quyền riêng. Một người có thể kiêm nhiều vai trò.

| Tình huống | Cách thiết lập mình đề xuất |
| --- | --- |
| Thầy dùng một mình trước | Thầy thiết lập Instance, bắt đầu dùng trong mục Cá nhân. Sáu tháng sau, thầy tạo nhóm Gia đình. Mục Cá nhân vẫn riêng tư. |
| Cả nhà dùng ngay | Thầy tạo nhóm Gia đình ngay sau khi thiết lập. Sáu người còn lại kết nối tới cùng Instance. Mỗi người có mục Cá nhân của mình. |
| IT cài cho công ty | IT thiết lập Instance và bàn giao quyền tạo nhóm cho người phụ trách. Nhân viên IT không cần tham gia các Workspace đó. |

Đây là đề xuất cá nhân của mình để nhóm xem xét.

## Phần II. Từ sử dụng cá nhân đến sử dụng chung

### 1. Sáu tháng sau, thầy muốn mời cả nhà

Giả sử mình đi tiếp với phương án C ở phần I. Thầy đã dùng Ultron được sáu tháng. Trong mục Cá nhân có thư đang viết dở, tài liệu nghiên cứu, lịch hẹn và danh sách đồ cần mua.

Trước đây, mỗi lần có ai nhắn “nhà hết sữa rồi”, thầy lại tự thêm sữa vào danh sách. Bây giờ thầy muốn cả nhà cùng cập nhật. Ai mua xong món nào thì đánh dấu món đó để người sau khỏi mua trùng.

Danh sách đã có sẵn trong mục Cá nhân, bên cạnh nhiều tài liệu riêng. Thầy muốn cho cả nhà cùng sửa danh sách đó mà vẫn giữ kín phần còn lại.

**Việc đầu tiên cần phân biệt là mời một người vào nhóm và chia sẻ một nội dung đã có.** Trong ví dụ này, thầy muốn sáu người cùng dùng một danh sách. Những tài liệu nằm cạnh danh sách đó vẫn là việc riêng của thầy.

### 2. Ba cách đưa công việc đang làm riêng sang làm chung

#### Cách 1 — Chuyển cả không gian cá nhân thành nhóm

Thầy đổi tên mục Cá nhân thành Gia đình rồi mời mọi người vào. Danh sách mua sắm đã ở đó nên thầy có thể dùng tiếp.

Cách này có vẻ tiện nếu trước giờ thầy chỉ dùng Ultron để ghi việc nhà. Nhưng sau sáu tháng, thầy còn có thư nháp, tài liệu nghiên cứu và những cuộc trò chuyện riêng.

Nếu mọi người được xem nội dung cũ, thầy phải rà lại từng mục trước khi mời. Nếu mặc định giấu tất cả nội dung cũ, thầy vẫn phải chọn lại danh sách cần chia sẻ. Lúc đó, việc chuyển cả không gian thành nhóm còn gây thêm một thắc mắc là từ nay thầy sẽ lưu việc riêng ở đâu.

#### Cách 2 — Giữ mục Cá nhân và tạo nhóm Gia đình

Thầy tạo một Shared Workspace tên Gia đình. Khi mở danh sách mua sắm cũ, thầy chọn đưa danh sách này sang nhóm.

Trước khi xác nhận, thầy cần nhìn thấy ba thông tin.

| Nội dung | Điều thầy cần kiểm tra |
| --- | --- |
| Chia sẻ mục nào | Danh sách mua sắm. |
| Chia sẻ với ai | Các thành viên của nhóm Gia đình. |
| Mọi người được làm gì | Xem, thêm món và đánh dấu món đã mua. |

```text
Một Ultron Instance trên máy bàn
├── Cá nhân của thầy
│   ├── Thư nháp
│   ├── Tài liệu nghiên cứu
│   └── Lịch hẹn riêng
└── Nhóm Gia đình
    ├── 7 thành viên
    └── Danh sách mua sắm
```

Sau đó, mẹ đánh dấu đã mua sữa. Khi chị mở danh sách của nhóm, chị thấy món này đã được mua. **Cả nhà cần cùng cập nhật một danh sách.** Nếu mỗi người nhận một bản sao độc lập, vấn đề mua trùng vẫn còn.

Thầy mất thêm bước chọn nội dung, nhưng có thể kiểm tra chính xác thứ mình sắp chia sẻ. Những kết nối cá nhân như Gmail của thầy cũng không tự trở thành công cụ chung của gia đình.

#### Cách 3 — Chia sẻ một dự án

Với một danh sách, cách 2 khá đơn giản. Bây giờ thay danh sách mua sắm bằng một dự án phần mềm mà mình đã làm riêng ba tháng. Mình muốn mời Quân vào làm tiếp.

Trong ba tháng đó, mình đã có nhiều cuộc trò chuyện, ghi lại quyết định thiết kế, lưu tài liệu và thử vài hướng rồi bỏ. Nếu phải chọn từng tệp, mình dễ bỏ sót lý do đằng sau một quyết định mà Quân cần biết.

Nếu Ultron có khái niệm Project, mình có thể chọn cả dự án rồi kiểm tra phạm vi chia sẻ trước khi đưa sang nhóm.

| Trong dự án của Vỹ | Khi Quân tham gia |
| --- | --- |
| Tài liệu mô tả chức năng | Quân cần đọc để tiếp tục công việc. |
| Quyết định đã chọn và lý do | Quân cần biết để tránh thử lại những hướng đã loại. |
| Ghi chú nháp và hội thoại riêng | Mình cần xem lại trước khi chia sẻ. |
| Những gì Ultron ghi nhớ về dự án | Cần phân biệt kiến thức dùng chung với thông tin cá nhân xuất hiện trong lúc làm việc. |

Cách này tiện hơn khi có nhiều nội dung liên quan. Đổi lại, nhóm phải làm rõ một dự án bao gồm những gì và người chia sẻ có thể xem trước những gì người nhận sẽ thấy.

### 3. Quan điểm của Vỹ

Mình không chọn cách 1 vì thầy sẽ phải kiểm tra lại cả không gian riêng mỗi khi muốn bắt đầu cộng tác.

Mình chọn **cách 2**. Mục Personal Workspace luôn dành cho một người. Khi cần cộng tác, mình tạo hoặc tham gia một nhóm rồi chọn nội dung muốn chia sẻ.

Mình vẫn muốn giữ **cách 3** để nghiên cứu sau. Hai cách này có thể đi cùng nhau. Cách 2 xác định nơi mọi người làm việc chung. Cách 3 cho phép chọn cả một dự án thay vì chọn từng tài liệu.

Đến đây, thầy đã biết mình muốn chia sẻ gì và với ai. Phần còn lại là làm thế nào để sáu người kia mở được danh sách trên thiết bị của họ.

## Phần III. Các thành viên khác sử dụng Ultron bằng cách nào?

### 1. Từ phía người nhận lời mời

Mẹ đang ở siêu thị, chỉ có điện thoại bên mình. Thầy vừa tạo nhóm Gia đình và gửi lời mời. Mẹ muốn mở danh sách để biết còn thiếu món gì.

Thầy đã cài Ultron trên máy bàn ở nhà. **Mẹ có cần cài Ultron trên điện thoại nữa không?**

Câu trả lời phụ thuộc vào cách gia đình kết nối với Ultron. [Biên bản buổi họp ở Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3#issuecomment-8143624335) ghi nhận hai hình thức triển khai. Mình sẽ đi qua cùng một việc ở cả hai hình thức, từ lúc thầy thiết lập cho tới khi mẹ đánh dấu đã mua sữa.

### 2. Hình thức 1 — Máy chủ chạy Ultron, thành viên dùng Web hoặc Telegram

Thầy chọn một máy để chạy Ultron và đặt các công cụ trên máy đó. Mỗi thành viên sử dụng trình duyệt hoặc nhắn cho Ultron qua Telegram.

```text
Máy bàn của thầy
└── Ultron Instance
    ├── Trợ lý, bộ nhớ và công cụ
    ├── Web ────────── Trình duyệt của chị
    └── Bot Telegram ─ Điện thoại của mẹ
```

#### Thầy cần làm gì?

1. Chọn máy chạy Ultron và thiết lập quyền quản trị.
2. Cấu hình mô hình AI và những công cụ gia đình cần dùng.
3. Nếu dùng Web, thiết lập địa chỉ mà người nhà truy cập được. Nếu dùng Telegram, kết nối bot với Ultron.
4. Tạo nhóm Gia đình, đưa danh sách mua sắm vào nhóm và gửi lời mời.

Chi tiết “mẹ đang ở siêu thị” có ảnh hưởng tới cách thiết lập. Nếu địa chỉ Web chỉ mở được khi dùng Wi-Fi ở nhà thì mẹ chưa thể xem danh sách bằng mạng di động. Thầy cần tính đến việc truy cập từ bên ngoài ngay khi chọn cách cho cả nhà kết nối.

#### Mẹ cần làm gì?

| Bước | Qua Web | Qua Telegram |
| --- | --- | --- |
| Nhận lời mời | Mở đường dẫn bằng trình duyệt. | Mở cuộc trò chuyện với bot của Ultron. |
| Xác nhận danh tính | Đăng nhập hoặc tạo tài khoản theo lời mời. | Liên kết danh tính Telegram với hồ sơ của mẹ trên Ultron. |
| Tham gia | Kiểm tra đúng nhóm Gia đình rồi nhận lời mời. | Xác nhận lời mời vào nhóm Gia đình qua bot. |
| Sử dụng | Mở danh sách và đánh dấu đã mua sữa. | Nhắn “Mẹ mua sữa rồi” để Ultron cập nhật đúng danh sách. |

Hai cột trên minh họa trải nghiệm có thể thiết kế. Cách đăng nhập cụ thể vẫn còn mở. Việc mẹ dùng Telegram cũng chưa đồng nghĩa cả nhà phải trò chuyện trong một nhóm chat chung.

#### Ưu điểm

- Mẹ có thể dùng trình duyệt có sẵn hoặc Telegram nếu mẹ đã quen dùng.
- Thầy thiết lập các công cụ trên máy chủ một lần.
- Với Web, nhóm có thể tự thiết kế màn hình hiển thị nhóm, danh sách và công việc.

#### Hạn chế và bài toán phát sinh

- Người triển khai phải bảo đảm thành viên có thể kết nối từ nơi họ cần dùng.
- Trên Telegram, nhóm cần tìm cách để người dùng biết mình đang cập nhật danh sách của nhóm nào.
- Công cụ ở máy chủ chỉ thao tác được với những tài nguyên mà máy chủ có quyền truy cập. Một tệp chỉ nằm trên laptop của chị chưa tự xuất hiện trên máy thầy.

### 3. Hình thức 2 — Thành viên cài ứng dụng Ultron

Thầy vẫn vận hành một hệ thống chung. Điểm khác là trên mỗi thiết bị, thành viên cài ứng dụng Ultron và kết nối tới hệ thống đó.

```text
Máy bàn hoặc VPS
└── Ultron Backend
    ├── Ứng dụng trên laptop của thầy
    ├── Ứng dụng trên điện thoại của mẹ
    └── Ứng dụng trên laptop của chị
```

#### Thầy cần làm gì?

1. Chọn máy chạy Backend, thiết lập quyền quản trị và cấu hình mô hình AI.
2. Chuẩn bị địa chỉ để các ứng dụng kết nối đúng hệ thống.
3. Tạo nhóm Gia đình và gửi lời mời. Một cách có thể làm là đưa thông tin kết nối vào đường dẫn hoặc mã QR để người nhà không phải tự nhập địa chỉ máy chủ.

#### Mẹ cần làm gì?

1. Mở lời mời và cài ứng dụng Ultron nếu chưa có.
2. Mở lại đường dẫn trong ứng dụng hoặc quét mã QR để kết nối tới Instance của thầy.
3. Xác nhận danh tính và kiểm tra đúng nhóm Gia đình.
4. Nhận lời mời, mở danh sách và đánh dấu đã mua sữa.

Nếu sau này mẹ đổi điện thoại, mẹ cần kết nối lại với hệ thống của thầy. Việc đổi điện thoại không tạo thêm một nhóm Gia đình mới.

#### Ưu điểm

- Nhóm có thể thiết kế giao diện riêng cho điện thoại và máy tính.
- Ứng dụng có thể tích hợp thông báo, lịch hoặc tệp trên thiết bị khi người dùng cấp quyền.
- Có thể phát triển thêm khả năng thực hiện công việc trực tiếp trên thiết bị cá nhân.

#### Hạn chế và bài toán phát sinh

- Người dùng phải cài ứng dụng trước khi làm được việc đầu tiên.
- Nhóm cần hỗ trợ các hệ điều hành đã chọn và duy trì khả năng kết nối khi ứng dụng hoặc máy chủ được cập nhật.
- Cài ứng dụng chưa đủ để Ultron đọc tệp hay chạy lệnh. Thiết bị còn cần có công cụ phù hợp và người dùng phải cho phép.

### 4. So sánh từ góc nhìn người sử dụng

| Tiêu chí | Web | Telegram | Ứng dụng Ultron |
| --- | --- | --- | --- |
| Lần đầu sử dụng | Mở đường dẫn. | Mở bot và liên kết danh tính. | Cài ứng dụng và kết nối máy chủ. |
| Xem danh sách mua sắm | Xem trực tiếp trên trang. | Hỏi qua tin nhắn hoặc dùng nút do bot cung cấp. | Mở danh sách trong ứng dụng. |
| Chuyển giữa các nhóm | Có thể thiết kế bộ chọn nhóm. | Cần cho người dùng biết cuộc trò chuyện đang gắn với nhóm nào. | Có thể hiển thị nhóm đang chọn ngay trên màn hình. |
| Thao tác trên thiết bị | Phụ thuộc chức năng trình duyệt và quyền người dùng cấp. | Nhắn tin cho bot chưa cấp quyền vào máy cá nhân. | Có thể hỗ trợ qua công cụ cài trên thiết bị. |
| Việc cần duy trì | Trang Web và máy chủ. | Kết nối giữa bot và Ultron. | Máy chủ và các phiên bản ứng dụng. |

### 5. Quan điểm của Vỹ

Mình muốn **cho phép nhiều cách truy cập cùng một Instance**. Mẹ có thể dùng Telegram, chị dùng Web, còn thầy cài ứng dụng trên laptop. Cả ba vẫn xem cùng danh sách của nhóm Gia đình.

Với việc mua sắm, mình chưa thấy lý do buộc cả nhà cài thêm ứng dụng. Nhưng giả sử chị muốn Ultron sửa trực tiếp một tệp chỉ nằm trên laptop của chị. Đến đây, việc chọn giao diện vẫn chưa cho biết Ultron có làm được hay không.

Mình thử đặt vấn đề tương tự với dự án phần mềm của nhóm mình.


## Phần IV. Ultron thực hiện công việc trên máy nào?

### 1. Ultron ở máy Quân, còn mã nguồn ở laptop của Vỹ

Quân cài Ultron trên máy của Quân và mời mình vào nhóm đồ án. Mình cài ứng dụng trên laptop, kết nối tới hệ thống của Quân rồi nhắn cho Ultron.

> Sửa lỗi đăng nhập trong dự án mình đang mở, sau đó chạy kiểm thử giúp mình.

Dự án có một số thay đổi mình vừa viết, chưa đẩy lên GitHub. Bản mới nhất chỉ nằm trên laptop của mình.

```text
Máy Quân
└── Ultron Instance
    └── Công cụ trên máy chủ

Laptop Vỹ
├── Ứng dụng Ultron
├── Mã nguồn vừa sửa
└── Môi trường kiểm thử
```

Nếu Ultron tải code từ GitHub về máy Quân và chạy kiểm thử thành công, kết quả đó chỉ cho biết bản trên GitHub đã qua kiểm thử. Mình vẫn chưa biết đoạn code vừa sửa có hoạt động hay không. Mở lại dự án trên laptop, mình cũng chưa thấy bản sửa của Ultron.

Đây là lý do mình tách hai việc.

- **Nơi mình gửi yêu cầu** là ứng dụng Ultron trên laptop.
- **Nơi công cụ cần làm việc** là thư mục chứa bản mã nguồn hiện tại của mình, cùng môi trường kiểm thử trên laptop đó.

### 2. Codex CLI và Claude Code xử lý việc này thế nào?

Khi dùng một trợ lý lập trình trên laptop, mình có thể chọn mô hình AI chạy trên máy chủ của nhà cung cấp. Dù vậy, mình vẫn thấy tệp trên máy mình thay đổi và có thể theo dõi kết quả kiểm thử ngay tại đó.

Để hiểu vì sao, mình xem trường hợp **Codex CLI và Claude Code chạy cục bộ**. Hai công cụ này còn có những cách chạy khác. Ở đây mình chỉ xét trường hợp gần với ví dụ của Vỹ.

| Bước | Với yêu cầu sửa lỗi đăng nhập |
| --- | --- |
| 1. Nhận yêu cầu | Ứng dụng gửi yêu cầu, ngữ cảnh cần thiết và thông tin về các công cụ có thể dùng tới mô hình. |
| 2. Chọn việc tiếp theo | Mô hình có thể yêu cầu đọc tệp xử lý đăng nhập. |
| 3. Gọi công cụ | Phần mềm trên laptop kiểm tra quyền rồi dùng công cụ đọc tệp trong thư mục dự án. |
| 4. Xử lý kết quả | Kết quả cần thiết được gửi lại cho mô hình để xác định chỗ cần sửa. |
| 5. Sửa và kiểm tra | Các bước trên lặp lại khi sửa tệp, chạy kiểm thử và xem kết quả. |

Lớp phần mềm quản lý các bước này được gọi là harness. Có thể hình dung mô hình đề nghị đọc một tệp, còn phần mềm trên máy quyết định yêu cầu đó có được thực hiện với quyền hiện tại hay không.

OpenAI mô tả [vòng lặp giữa Codex và API](https://openai.com/index/speeding-up-agentic-workflows-with-websockets/) và [cách giới hạn lệnh trên máy người dùng](https://openai.com/index/inside-the-codex-sandbox/). Anthropic giải thích sự khác nhau giữa giao diện nhập yêu cầu và môi trường chạy công cụ trong [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works).

**Điểm mình rút ra cho Ultron** là nhóm có thể tách nơi mô hình suy luận khỏi nơi công cụ đọc tệp hoặc chạy lệnh. Tệp nằm trên laptop cũng chưa bảo đảm mọi dữ liệu đều ở lại laptop. Nội dung được đưa vào yêu cầu hoặc kết quả công cụ có thể được gửi đi. Nhóm còn cần làm rõ phần dữ liệu nào được phép gửi.

### 3. Áp dụng vào ứng dụng Ultron

Với hình thức 1 ở phần III, nhóm đã xét trường hợp các công cụ nằm trên máy chủ. Với hình thức 2, [Vượng vẫn để mở nơi chạy công cụ](https://github.com/Ultron-HCMUS/project-docs/pull/6#issuecomment-8179861711). Vì vậy mình gọi hai cách dưới đây là **2A** và **2B**.

#### 2A — Ứng dụng gửi yêu cầu, công cụ chạy trên máy chủ

```text
Vỹ gửi yêu cầu từ laptop
          ↓
Ultron Instance trên máy Quân
├── Đọc bản code trên máy Quân
└── Chạy kiểm thử tại đó
          ↓
Vỹ nhận kết quả trên laptop
```

Cách này phù hợp nếu cả nhóm muốn kiểm tra cùng một bản code đã đưa lên máy chủ. Quân có thể chuẩn bị môi trường kiểm thử một lần cho cả nhóm.

Với yêu cầu ban đầu của mình, máy Quân chưa có những thay đổi mới nhất. Muốn dùng 2A, mình cần cung cấp đúng bản code, sau đó nhận và áp dụng phần sửa vào dự án trên laptop. Nếu hai môi trường khác nhau, mình còn cần chạy lại kiểm thử trên máy mình.

#### 2B — Instance điều phối, công cụ có thể chạy trên laptop của thành viên

```text
Vỹ gửi yêu cầu từ ứng dụng
          ↓
Ultron Instance trên máy Quân
          ↓
Laptop Vỹ nhận yêu cầu
├── Kiểm tra quyền với thư mục đã chọn
├── Sửa bản code đang mở
└── Chạy kiểm thử trên laptop Vỹ
          ↓
Gửi kết quả được phép về Ultron
```

Trong trường hợp này, mình chọn thư mục dự án mà Ultron được phép thao tác. Khi Ultron cần sửa tệp, ứng dụng trên laptop kiểm tra quyền trước khi chạy công cụ. Nếu yêu cầu nằm ngoài phạm vi đã cho phép thì ứng dụng cần dừng hoặc hỏi lại.

Sau khi hoàn thành, mình mở lại dự án và thấy thay đổi ngay trong bản đang làm. Kết quả kiểm thử cũng phản ánh đúng môi trường của mình.

Việc Quân quản trị Instance không tự cấp cho Quân hoặc thành viên khác quyền yêu cầu laptop của mình đọc một thư mục bất kỳ.

### 4. So sánh hai cách

| Tiêu chí | 2A · Chạy trên máy chủ | 2B · Có thể chạy trên laptop |
| --- | --- | --- |
| Bản code được kiểm thử | Bản máy chủ truy cập được. | Bản trong thư mục Vỹ cho phép trên laptop. |
| Môi trường kiểm thử | Nhóm có thể chuẩn bị một môi trường chung. | Có thể dùng môi trường hiện có của từng thành viên. |
| Sau khi sửa | Vỹ cần nhận và áp dụng thay đổi nếu hai bản tách biệt. | Vỹ kiểm tra thay đổi ngay tại thư mục đã chọn. |
| Điều kiện | Máy chủ có đủ tệp, công cụ và quyền. | Laptop cần kết nối được, có công cụ và cho phép thao tác. |
| Điểm cần quản lý | Quyền truy cập vào tài nguyên trên máy chủ. | Thêm việc nhận diện đúng thiết bị, giới hạn thư mục và quyền chạy lệnh. |

### 5. Quan điểm của Vỹ

Mình muốn Ultron có thể thực hiện cả hai loại công việc. Nếu nhóm nhờ kiểm thử bản code chung trên máy chủ thì 2A phù hợp. Nếu mình nhờ sửa bản code chưa đẩy lên GitHub trên chính laptop của mình thì mình chọn **2B**.

Cách mình kiểm tra 2B là tạo một thay đổi chỉ có trên laptop, yêu cầu Ultron xử lý rồi kiểm tra lại đúng tệp và kết quả chạy trên máy đó.

Đề xuất này xác định điều người dùng cần làm được. Vị trí đặt harness và cách truyền yêu cầu giữa hai máy vẫn cần nghiên cứu kỹ thuật.

## Phần V. Khi Instance ngừng hoạt động

### 1. Công cụ vẫn còn trên laptop

Hôm qua Ultron sửa code và chạy kiểm thử thành công trên laptop của mình theo cách 2B. Hôm nay Quân tắt máy đang chạy Ultron. Laptop mình vẫn có Internet, ứng dụng vẫn mở được và mình vẫn tự chạy kiểm thử được.

Mình gửi yêu cầu mới “Sửa tiếp lỗi hôm qua giúp mình”.

**Nếu công cụ đã có sẵn trên laptop, mình có còn cần máy của Quân không?**

Để chạy kiểm thử, laptop chỉ cần có dự án và công cụ phù hợp. Để Ultron hiểu yêu cầu, tìm lại ngữ cảnh hôm qua và quyết định bước tiếp theo, ứng dụng còn cần một nơi xử lý những việc đó. Đây là điểm khác nhau giữa hai hướng vận hành dưới đây.

### 2. Hướng A — Ultron cần kết nối tới Instance

Ứng dụng báo mất kết nối với hệ thống của nhóm. Mình vẫn mở được dự án trong trình soạn thảo và có thể tự sửa code. Muốn giao một yêu cầu mới cho Ultron, mình chờ máy của Quân hoạt động trở lại.

| Thành phần | Khi máy Quân tắt |
| --- | --- |
| Mã nguồn trên laptop | Vẫn nằm trên máy mình. |
| Công cụ kiểm thử | Mình vẫn có thể tự chạy nếu dự án không phụ thuộc dịch vụ đang tắt. |
| Yêu cầu mới gửi Ultron | Ứng dụng báo chưa gửi được. |
| Dữ liệu cá nhân và dữ liệu nhóm trên Instance | Tạm thời không thể truy cập qua Ultron. |

Ưu điểm là cả nhóm có một nơi duy trì trạng thái công việc. Đổi lại, nếu máy chủ ngừng hoạt động thì mọi người cùng bị gián đoạn, kể cả người chỉ muốn nhờ trợ lý làm việc riêng.

### 3. Hướng B — Cho phép trợ lý cá nhân tiếp tục hoạt động

Muốn tiếp tục sửa lỗi khi máy Quân tắt, ứng dụng trên laptop cần đủ khả năng tự xử lý yêu cầu. Chẳng hạn, ứng dụng có thể kết nối tới mô hình AI, quản lý các bước làm việc và sử dụng công cụ đã được cấp quyền.

Ngay cả khi đáp ứng được các điều kiện đó, câu “Sửa tiếp lỗi hôm qua” vẫn phụ thuộc vào nơi lưu cuộc trò chuyện hôm qua. Nếu ngữ cảnh chỉ có ở Instance, có thể mình phải mô tả lại lỗi.

Với Personal Memory, nhóm cần xác định phần nào có sẵn trên thiết bị. Với Shared Memory, vấn đề còn liên quan tới những người khác.

#### Ví dụ về lịch họp chung

Trước khi mất kết nối, lịch họp của nhóm là thứ Sáu. Trong lúc máy chủ ngừng hoạt động, mình muốn dời cuộc họp sang thứ Bảy. Phú lại muốn hủy cuộc họp đó. Nếu ứng dụng cho phép cả hai cùng sửa, khi máy chủ hoạt động trở lại sẽ có hai thay đổi trái nhau.

| Cách xử lý bộ nhớ chung khi mất kết nối | Trải nghiệm của thành viên | Điều cần đánh đổi |
| --- | --- | --- |
| Tạm ngừng truy cập | Có thể tiếp tục việc riêng nếu đủ dữ liệu. Muốn xem hoặc sửa lịch nhóm thì chờ kết nối lại. | Đơn giản hơn nhưng không tra cứu được lịch chung. |
| Chỉ cho đọc bản lưu gần nhất | Vẫn thấy lịch thứ Sáu kèm thời điểm cập nhật cuối. | Có thể đọc phải dữ liệu đã cũ nếu chỉ một thiết bị mất kết nối. |
| Cho sửa rồi đồng bộ sau | Vỹ và Phú đều có thể ghi lại thay đổi trên thiết bị của mình. | Nhóm cần xử lý hai thay đổi trái nhau và thông báo lịch cuối cùng cho các thành viên. |

Ba lựa chọn này chỉ cần xét sâu nếu nhóm muốn hỗ trợ làm việc độc lập khi mất kết nối.

### 4. Quan điểm của Vỹ

Mình chọn **hướng A**. Ultron là hệ thống do cá nhân hoặc tập thể tự vận hành. Mình chấp nhận điều kiện Instance phải hoạt động để nhận yêu cầu mới.

Nếu chỉ dùng trong giờ làm việc, nhóm có thể chạy Ultron trên máy tính của một thành viên. Nếu cả nhà cần sử dụng ngay cả khi thầy tắt máy bàn, thầy có thể chuyển Ultron sang một máy luôn bật tại nhà hoặc thuê VPS.

Điều này vẫn phù hợp với lựa chọn 2B ở phần IV. **Máy Quân điều phối yêu cầu. Laptop Vỹ thực hiện thao tác được phép.** Khi máy Quân tắt, laptop vẫn có công cụ, nhưng Ultron chưa thể nhận việc mới.

Việc một lệnh đang chạy dở sẽ được xử lý thế nào nếu mất kết nối giữa chừng là trường hợp khác. Phần này mới xét lúc người dùng gửi yêu cầu mới.

## Phần VI. Tổng kết

### 1. Quay lại gia đình bảy người

Nếu ghép các đề xuất của mình, ngày đầu tiên thầy chỉ cần thiết lập Ultron và bắt đầu dùng ở mục Cá nhân. Sáu tháng sau, thầy tạo nhóm Gia đình, đưa danh sách mua sắm vào nhóm rồi mời sáu người còn lại.

Mẹ có thể mở danh sách trên điện thoại. Chị có thể mở cùng danh sách trên laptop. Khi mẹ đánh dấu đã mua sữa, chị nhìn thấy thay đổi đó. Thư nháp và tài liệu nghiên cứu của thầy vẫn ở mục Cá nhân.

Nếu chị muốn Ultron sửa tệp chỉ có trên laptop, chị cần kết nối công cụ trên máy đó và cấp quyền cho thư mục cần dùng. Hệ thống chung vẫn phải hoạt động để tiếp nhận yêu cầu.

### 2. Những lựa chọn mình đề xuất

| Nội dung | Đề xuất của Vỹ | Lý do |
| --- | --- | --- |
| I · Lần đầu sử dụng | **C.** Tự tạo Personal Workspace. | Dùng được ngay cả khi chưa có nhóm. |
| I · Quản trị | **Hướng 2.** Tách vai trò, cho phép kiêm nhiệm. | Thầy có thể tự quản lý ở nhà. IT có thể cài hộ mà không tham gia nhóm. |
| II · Chia sẻ | **Cách 2.** Giữ mục Cá nhân riêng tư và chọn nội dung đưa sang nhóm. | Mời người khác cùng làm một việc không nên mở toàn bộ lịch sử cá nhân. |
| III · Truy cập | Cho phép nhiều cách kết nối tới cùng một Instance. | Người chỉ cần hỏi đáp có thể dùng Web hoặc Telegram. |
| IV · Chạy công cụ | Hỗ trợ công cụ trên máy chủ và **2B** khi cần thao tác trực tiếp trên thiết bị. | Bản code đang làm có thể chỉ tồn tại trên laptop cá nhân. |
| V · Vận hành | **Hướng A.** Instance cần hoạt động để nhận yêu cầu mới. | Nhóm chủ động chọn nơi vận hành và chấp nhận phụ thuộc vào hệ thống chung. |

### 3. Những điểm còn cần cả nhóm thống nhất

[PR #8](https://github.com/Ultron-HCMUS/project-docs/pull/8) đã thống nhất các giả định tạm để ba thành viên có thể tiếp tục nghiên cứu. Những lựa chọn trong bảng trên là đề xuất của mình. Có ba điểm ảnh hưởng trực tiếp đến cách nhóm mô tả sản phẩm và chuẩn bị bản thử đầu tiên.

- **Không gian cá nhân.** Nếu chọn C, nhóm cần mở rộng định nghĩa Workspace ở PR #8. Nếu giữ A, người dùng vẫn có thể làm việc riêng trước khi tham gia nhóm.
- **Phạm vi thử nghiệm.** Một danh sách mua sắm dùng chung có thể kiểm chứng việc nhiều người cùng cập nhật dữ liệu. Để kiểm chứng khả năng thao tác trên thiết bị cá nhân, cần thử thêm trường hợp tệp chỉ có trên laptop của một thành viên.
- **Điều kiện vận hành.** Nếu nhóm cần trợ lý tiếp tục nhận việc khi máy chủ ngừng hoạt động, cần xem lại hướng B ở phần V và cách xử lý bộ nhớ khi mất kết nối.

Các vấn đề như chia sẻ cả một Project, nơi đặt harness và xử lý tác vụ đang chạy dở có thể tiếp tục nghiên cứu sau khi nhóm thống nhất nhu cầu.

### 4. Từ thiết lập hệ thống sang tài khoản

Trong ví dụ gia đình, thầy là người cài hệ thống và gửi lời mời. Bây giờ mình đổi vai. Thầy nhận lời mời tham gia nhóm nghiên cứu của một trường khác. Trường đó đã tự cài một Instance riêng.

**Thầy dùng lại tài khoản ở nhà hay cần tạo tài khoản mới ở trường?**

Đây là [mục 2.1 còn mở ở PR #8](https://github.com/Ultron-HCMUS/project-docs/blob/main/docs/meetings/issue-5/shared-assumptions/README.md#account). Phần tiếp theo sẽ so sánh các cách đăng nhập khi nhận lời mời, sau đó đi qua việc chọn nhóm, đổi thiết bị và rời nhóm.

Khi đối chiếu với các phần khác trên PR #6, mình sẽ dùng tình huống A đã sử dụng Ultron ở nhà và được B mời vào nhóm đồ án.

- Với [Quân](02-interaction-report.md) và [Phú](03-core-workflows.md), xác định nhóm mà A đang nói tới khi nhắn riêng cho Ultron.
- Với [Phúc](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-9-hermes-research/docs/meetings/issue-5/hermes-research/05-identity.md), đối chiếu cách Hermes nhận diện người gửi.
- Với [Phát](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-9-hermes-research/docs/meetings/issue-5/hermes-research/04-memory.md), đối chiếu dữ liệu mà A có thể truy cập khi chuyển thiết bị.
