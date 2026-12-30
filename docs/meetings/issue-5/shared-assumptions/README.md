# Ultron — Giả định chung cho nghiên cứu sản phẩm

[Issue #7](https://github.com/Ultron-HCMUS/project-docs/issues/7) · [Phân công ở Issue #5](https://github.com/Ultron-HCMUS/project-docs/issues/5#issuecomment-8179870246) · [Thảo luận trên PR #8](https://github.com/Ultron-HCMUS/project-docs/pull/8) · [Bản HTML](index.html)

Vỹ, Quân và Phú đã thống nhất **9 giả định để viết các phần 01–03 ở [PR #6](https://github.com/Ultron-HCMUS/project-docs/pull/6)**. Cả ba chọn 01B, 2.2B và 2.3B. **Mục 2.1 vẫn để mở.** Cả nhóm sẽ bàn cách đăng nhập và phạm vi MVP trong buổi họp ngày 03/01/2027.

[Đề xuất tổng hợp của Vỹ](https://github.com/Ultron-HCMUS/project-docs/pull/8#issuecomment-8194063426) · [Phú xác nhận](https://github.com/Ultron-HCMUS/project-docs/pull/8#issuecomment-8210250936) · [Quân xác nhận](https://github.com/Ultron-HCMUS/project-docs/pull/8#pullrequestreview-6556810961)

<a name="summary"></a>

## 9 giả định dùng chung

| Mục | Điều cả ba dùng để nghiên cứu |
| --- | --- |
| 01 · Instance | Một bản Ultron chạy độc lập (Instance) có thể phục vụ nhiều nhóm (Workspace). |
| 02 · Người dùng | Một người có thể tham gia nhiều Instance độc lập. |
| 03 · Hồ sơ | Mỗi người có hồ sơ thành viên riêng tại từng Instance. |
| 04 · Tài khoản | Trong cùng một Instance, một tài khoản có thể tham gia nhiều Workspace. |
| 05 · Vai trò | Cùng một người có thể là trưởng nhóm ở Workspace này và là thành viên ở Workspace khác. Quyền hạn tùy từng Workspace. |
| 06 · Bộ nhớ cá nhân | Mỗi người có Personal Memory riêng tại từng Instance. Tuần này chưa xét đồng bộ bộ nhớ giữa các Instance. |
| 07 · Bộ nhớ chung | Mỗi Workspace có Shared Memory riêng. |
| 08 · Thiết bị | Một tài khoản có thể đăng nhập đồng thời trên nhiều thiết bị. |
| 09 · Quyền riêng tư | Ultron chỉ được dùng thông tin cá nhân trong phạm vi người dùng cho phép. |

### A dùng Ultron ở nhà rồi được B mời vào nhóm đồ án

Nếu cả hai nhóm cùng dùng Instance 1, A có thể dùng một tài khoản để tham gia cả hai Workspace. Nếu B tự triển khai Instance 2, A có thêm một hồ sơ tại đó. Việc A dùng lại thông tin đăng nhập hay tạo tài khoản mới ở Instance 2 vẫn đang được nghiên cứu.

```text
Cách 1 · B tạo thêm nhóm trên hệ thống A đang dùng
Instance 1 · A dùng một hồ sơ trên laptop và điện thoại
├── Workspace Gia đình · A và C
└── Workspace Đồ án · A và B

Cách 2 · B tự triển khai Ultron
A dùng laptop và điện thoại
├── Instance 1 · Hồ sơ A và bộ nhớ cá nhân tại nhà
│   └── Workspace Gia đình · A và C
└── Instance 2 · Hồ sơ A và bộ nhớ cá nhân tại dự án
    └── Workspace Đồ án · A và B
```

Đây là hai cách đặt nhóm Đồ án. Khi B nhờ tìm giờ họp, Ultron có thể dùng giờ bận mà A cho phép sử dụng cho nhóm Đồ án. Việc này không cho phép Ultron kể cho B lý do A bận hoặc tự đọc lịch từ Instance khác.

### Bốn câu hỏi trên PR #8

| Nội dung | Vỹ | Quân | Phú | Kết quả tạm |
| --- | --- | --- | --- | --- |
| [01 · Instance](#instance) | B | B | B | Một Instance có thể phục vụ nhiều Workspace. |
| [2.1 · Đăng nhập](#account) | Để mở | A trước, có thể mở rộng sang C | B | Để mở. Các luồng của Quân và Phú bắt đầu sau khi người dùng đăng nhập và tham gia nhóm thành công. |
| [2.2 · Tài khoản và nhóm](#membership) | B | B | B | Một tài khoản có thể tham gia nhiều Workspace trong một Instance. |
| [2.3 · Thiết bị](#device) | B | B | B | Có thể đăng nhập nhiều thiết bị cùng lúc. |

**Vì sao để mở mục 2.1?** [Quân](https://github.com/Ultron-HCMUS/project-docs/pull/8#issuecomment-8193404044) muốn mỗi Instance tự quản lý đăng nhập để có thể hoạt động độc lập (Local Account), sau này có thể hỗ trợ thêm dịch vụ đăng nhập bên ngoài (Hybrid). [Phú](https://github.com/Ultron-HCMUS/project-docs/pull/8#issuecomment-8192313132) muốn người dùng chỉ đăng nhập bằng một tài khoản chung (Global Account) để đỡ phải tạo tài khoản ở từng nơi. Cả hai cách đều cho phép mỗi Instance giữ hồ sơ và bộ nhớ cá nhân riêng.

## Những việc còn lại ở PR #6

- **[01 · Vỹ](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-5-agent-authority/docs/meetings/issue-5/agenda/references/01-user-workspace.md)** — So sánh bước đăng nhập khi A nhận lời mời. Mô tả cách A chọn đúng nhóm khi nhắn riêng, đổi thiết bị và rời nhóm. Đối chiếu trường hợp dùng web hoặc Telegram với trường hợp cài ứng dụng kết nối backend.
- **[02 · Quân](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-5-agent-authority/docs/meetings/issue-5/agenda/references/02-interaction.md)** — Xác định ai được xem gì, lúc nào cần hỏi lại và thông tin nào được phép gửi cho nhóm. Ví dụ, A nói riêng rằng có thể giao trễ. Khi nào Ultron được báo cho B?
- **[03 · Phú](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-5-agent-authority/docs/meetings/issue-5/agenda/references/03-core-workflows.md)** — Đối chiếu ba luồng xếp lịch và phân công, theo dõi tiến độ, bàn giao với phần 01 và 02. Làm rõ ai xác nhận ở từng bước và khi nào B chính thức nhận việc.
- **Cả nhóm** — Cân nhắc cách quản lý tài khoản, mức độ tự vận hành và phạm vi demo. Hỗ trợ nhiều Workspace vẫn cho phép thử nghiệm với một nhóm. Đăng nhập nhiều thiết bị chưa quyết định cách đồng bộ lịch sử, thông báo hay quyền dùng công cụ.

Theo [phân công tại Issue #5](https://github.com/Ultron-HCMUS/project-docs/issues/5#issuecomment-8179870246), nhóm sản phẩm gửi kết quả trước **20h ngày 01/01/2027**. Xem thêm [46 câu hỏi còn bỏ ngỏ trong phụ lục](#appendix).

## Các phương án đã cân nhắc

Các phần dưới đây giữ lại phân tích ban đầu của Codex để tra cứu. Khi viết phần riêng, dùng bảng giả định ở đầu trang. Riêng mục 2.1, đề xuất Local Account của Codex vẫn chỉ là một phương án.

- [01. Một Ultron Instance có thể phục vụ bao nhiêu Workspace?](#instance)
- [02. Người dùng, tài khoản và thiết bị được tổ chức như thế nào?](#user)
  - [2.1. Tài khoản người dùng được quản lý ở đâu?](#account)
  - [2.2. Một tài khoản có thể tham gia nhiều Workspace không?](#membership)
  - [2.3. Một tài khoản có thể sử dụng trên nhiều thiết bị không?](#device)

<a name="instance"></a>

## 01. Một Ultron Instance có thể phục vụ bao nhiêu Workspace?

### Bối cảnh

Quay lại ví dụ ban đầu của thầy. Thầy tải Ultron về, cài đặt trên máy bàn và cho 7 thành viên trong gia đình cùng sử dụng.

Sau một thời gian, thầy muốn sử dụng Ultron cho cả nhóm nghiên cứu và nhóm sinh viên mà thầy đang hướng dẫn.

**Lúc này, thầy có cần cài thêm Ultron không?**

### Làm rõ khái niệm

| Khái niệm | Ý nghĩa |
| --- | --- |
| **Ultron Instance** | Một hệ thống Ultron được cài đặt, cấu hình và vận hành độc lập. |
| **Workspace** | Không gian làm việc của một tập thể, có danh sách thành viên, công việc, tài liệu và ngữ cảnh chung. |

Workspace hiện là một khái niệm được đề xuất trong quá trình nghiên cứu. Việc Ultron có thực sự cần Workspace hay không cũng là một vấn đề cần thảo luận.

### Phương án A — Một Instance chỉ phục vụ một Workspace

```text
Máy tính của thầy
│
├── Ultron Instance 01
│   └── Gia đình
│
├── Ultron Instance 02
│   └── Nhóm nghiên cứu
│
└── Ultron Instance 03
    └── Nhóm đồ án tốt nghiệp
```

Mỗi khi muốn phục vụ một tập thể mới, thầy cần triển khai thêm một Ultron Instance.

Mỗi Instance có thể có tài khoản, cấu hình, công cụ và dữ liệu độc lập.

Với phương án này, nhóm thậm chí có thể cân nhắc bỏ khái niệm Workspace khỏi hệ thống nếu chưa có nhu cầu quản lý nhiều tập thể trong cùng một Instance.

### Phương án B — Một Instance có thể phục vụ nhiều Workspace

```text
Máy tính của thầy
│
└── Ultron Instance
    │
    ├── Workspace Gia đình
    │   └── 7 thành viên
    │
    ├── Workspace Nhóm nghiên cứu
    │   └── 4 thành viên
    │
    └── Workspace Đồ án tốt nghiệp
        └── 6 thành viên
```

Thầy chỉ cần triển khai Ultron một lần.

Khi muốn sử dụng Ultron cho một tập thể mới, thầy tạo thêm Workspace và mời các thành viên tương ứng tham gia.

Mỗi Workspace có danh sách thành viên, công việc, tài liệu và ngữ cảnh chung riêng.

### So sánh và trade-off

| Tiêu chí | A — Một Instance, một Workspace | B — Một Instance, nhiều Workspace |
| --- | --- | --- |
| Khi có thêm tập thể | Triển khai thêm Instance | Tạo thêm Workspace |
| Quản lý hệ thống | Quản lý từng Instance | Quản lý tập trung |
| Cập nhật phiên bản | Cập nhật từng Instance | Cập nhật một Instance |
| Cách ly dữ liệu | Dễ thực hiện hơn | Cần thiết kế cơ chế cách ly |
| Cấu hình công cụ | Độc lập theo Instance | Cần xác định phạm vi dùng chung và riêng |
| Phân quyền | Đơn giản hơn | Phải xét quyền theo Workspace |
| Khi hệ thống gặp sự cố | Có thể giới hạn trong một Instance | Có thể ảnh hưởng nhiều Workspace |
| Độ phức tạp khi phát triển | Thấp hơn | Cao hơn |

### Quyết định này ảnh hưởng như thế nào đến từng thành viên?

| Thành viên | Ảnh hưởng |
| --- | --- |
| Vỹ | Cách khởi tạo Ultron, tạo nhóm, quản lý tài khoản và mời thành viên. |
| Quân | Cách phân biệt ngữ cảnh, quyền truy cập và thông tin giữa các tập thể. |
| Phú | Cách xác định tập thể mà Ultron đang hỗ trợ khi tiếp nhận một yêu cầu. |

### Codex gợi ý — Phương án B

Một Instance có thể phục vụ nhiều Workspace.

Phương án này cho phép người dùng mở rộng phạm vi sử dụng Ultron mà không cần triển khai thêm hệ thống.

Tuy nhiên, việc hỗ trợ nhiều Workspace sẽ làm phát sinh thêm các bài toán về phân quyền, cách ly dữ liệu, quản lý công cụ và xác định ngữ cảnh.

Nhóm cần cân nhắc liệu những lợi ích trên có đủ lớn để đánh đổi phần phức tạp phát sinh hay không.

### Câu hỏi dành cho thành viên

- Ultron có thực sự cần khái niệm Workspace không?
- Nếu có, một Instance nên hỗ trợ một hay nhiều Workspace?
- Việc hỗ trợ nhiều Workspace có đang làm phức tạp hóa bài toán quá sớm không?
- Với phạm vi nghiên cứu tuần này, có cần giả định Ultron hỗ trợ nhiều Workspace không?

<a name="user"></a>

## 02. Người dùng, tài khoản và thiết bị được tổ chức như thế nào?

### Bối cảnh

Tiếp tục với ví dụ ở mục 01, giả sử thầy đã triển khai thành công Ultron trên máy tính cá nhân và mời Vỹ tham gia để phục vụ đồ án tốt nghiệp.

Trong khi đó, Vỹ cũng đã tự triển khai một Ultron khác tại nhà để gia đình mình sử dụng.

Lúc này, một số câu hỏi bắt đầu xuất hiện.

- Vỹ có cần tạo thêm tài khoản khi tham gia Ultron của thầy không?
- Nếu sử dụng cùng một tài khoản, Ultron của thầy có biết những thông tin mà Vỹ đã trao đổi với Ultron ở nhà không?
- Nếu thầy tạo thêm một Workspace cho nhóm nghiên cứu, Vỹ có cần đăng ký lại tài khoản để tham gia không?
- Vỹ có thể sử dụng Ultron trên laptop, điện thoại và máy tính bàn cùng lúc không?

Để trả lời những câu hỏi này, trước tiên cần làm rõ mối quan hệ giữa người dùng, tài khoản và thiết bị.

### Làm rõ khái niệm

| Khái niệm | Ý nghĩa | Ví dụ |
| --- | --- | --- |
| **User** | Người thực sự sử dụng Ultron. | Vỹ, Quân, Phú. |
| **Account** | Tài khoản giúp hệ thống nhận diện một người dùng và quản lý thông tin liên quan đến người đó. | Tài khoản của Vỹ trên Ultron. |
| **Device** | Thiết bị mà người dùng sử dụng để truy cập Ultron. | Laptop, điện thoại, máy tính bàn. |
| **Instance** | Một hệ thống Ultron được triển khai và vận hành độc lập. | Ultron do thầy cài đặt. |
| **Workspace** | Không gian làm việc của một tập thể. | Nhóm đồ án tốt nghiệp. |

Một User có thể sở hữu nhiều Account. Một Account cũng có thể được sử dụng trên nhiều Device.

Việc Ultron có cho phép những điều này hay không phụ thuộc vào mô hình mà nhóm lựa chọn.

<a name="account"></a>

### 2.1. Tài khoản người dùng được quản lý ở đâu?

#### Phương án A — Local Account

Mỗi Ultron Instance tự quản lý tài khoản của mình.

Khi Vỹ tham gia Ultron của thầy, Vỹ cần đăng ký hoặc được cấp một tài khoản mới tại Instance đó.

```text
                         Vỹ
                         │
            ┌────────────┴────────────┐
            │                         │
     Ultron của Vỹ             Ultron của thầy
            │                         │
      Account Vỹ 01             Account Vỹ 02
            │                         │
        Gia đình               Đồ án tốt nghiệp
```

Hai tài khoản này được quản lý độc lập.

Ngay cả khi Vỹ sử dụng cùng địa chỉ email để đăng ký, hai Instance cũng không mặc định biết hai tài khoản thuộc cùng một người.

Mỗi Instance có thể tự quản lý tài khoản, dữ liệu, cấu hình và quyền hạn của thành viên.

Nếu Ultron của thầy ngừng hoạt động, Vỹ vẫn có thể tiếp tục sử dụng Ultron tại nhà.

#### Phương án B — Global Account

Ultron có một hệ thống quản lý tài khoản chung.

Vỹ chỉ cần tạo tài khoản Ultron một lần và sử dụng tài khoản đó để tham gia các Instance khác nhau.

```text
                         Vỹ
                         │
                  Ultron Account
                         │
            ┌────────────┴────────────┐
            │                         │
     Ultron của Vỹ             Ultron của thầy
            │                         │
        Gia đình               Đồ án tốt nghiệp
```

Khi muốn tham gia Ultron của thầy, Vỹ sử dụng tài khoản hiện tại để đăng nhập và nhận lời mời tham gia.

Thầy vẫn có quyền quyết định Vỹ có được tham gia Instance của mình hay không.

Một vấn đề cần lưu ý là việc sử dụng chung tài khoản **không đồng nghĩa với việc chia sẻ bộ nhớ, lịch sử trò chuyện hoặc dữ liệu cá nhân giữa các Instance**.

Nhóm vẫn cần quyết định những thông tin nào được phép sử dụng chung và những thông tin nào phải được lưu trữ độc lập.

#### Phương án C — Hybrid Account

Ultron hỗ trợ nhiều hình thức quản lý tài khoản.

Người triển khai Instance có thể lựa chọn hình thức phù hợp với nhu cầu của mình.

```text
                    Ultron Instance
                           │
          ┌────────────────┼────────────────┐
          │                │                │
    Local Account    Ultron Account    External Account
          │                │                │
    Tài khoản do      Tài khoản do     Google, Microsoft,
    Instance quản lý  Ultron quản lý   tài khoản công ty...
```

Ví dụ, tùy vào nhu cầu của từng tập thể, cách đăng nhập có thể khác nhau.

- Gia đình muốn tự vận hành Ultron hoàn toàn trên máy cá nhân nên sử dụng Local Account.
- Nhóm sinh viên muốn đăng nhập thuận tiện nên sử dụng tài khoản Google.
- Doanh nghiệp muốn nhân viên sử dụng tài khoản đã được công ty cấp.

Phương án này cho phép Ultron thích nghi với nhiều đối tượng sử dụng khác nhau.

Tuy nhiên, nhóm cần giải quyết thêm các vấn đề liên quan đến việc liên kết tài khoản, quản lý danh tính và hỗ trợ nhiều phương thức đăng nhập.

#### So sánh và trade-off

| Tiêu chí | A — Local Account | B — Global Account | C — Hybrid Account |
| --- | --- | --- | --- |
| Đăng ký tài khoản | Riêng tại từng Instance | Một lần cho nhiều Instance | Tùy cấu hình |
| Khi tham gia Instance mới | Cần tài khoản tại đó | Có thể sử dụng tài khoản hiện tại | Tùy phương thức đăng nhập |
| Khả năng tự vận hành độc lập | Cao | Phụ thuộc hệ thống danh tính chung | Linh hoạt |
| Khả năng hoạt động khi không có Internet | Có thể hỗ trợ | Phụ thuộc thiết kế xác thực | Tùy cấu hình |
| Quản lý tài khoản | Theo từng Instance | Tập trung | Kết hợp |
| Trải nghiệm khi sử dụng nhiều Instance | Kém thuận tiện hơn | Thuận tiện | Linh hoạt |
| Hạ tầng cần phát triển thêm | Ít hơn | Cần hệ thống danh tính chung | Nhiều hơn |
| Độ phức tạp khi phát triển | Thấp hơn | Cao | Cao nhất |

#### Mối liên hệ với quyết định ở mục 01

Việc lựa chọn cách quản lý tài khoản có liên quan đến cách tổ chức Instance và Workspace ở mục 01.

Tuy nhiên, hai quyết định này không hoàn toàn phụ thuộc vào nhau.

| Cách tổ chức | Local Account | Global Account |
| --- | --- | --- |
| **Một Instance, một Workspace** | Mỗi tập thể quản lý tài khoản riêng. | Một tài khoản có thể tham gia nhiều Instance của các tập thể khác nhau. |
| **Một Instance, nhiều Workspace** | Một tài khoản có thể tham gia nhiều Workspace trong cùng Instance nếu được phép. | Một tài khoản có thể tham gia nhiều Workspace trên nhiều Instance nếu được phép. |

Cả bốn tổ hợp trên đều có thể triển khai.

#### Codex gợi ý — Phương án A

Mỗi Instance tự quản lý tài khoản của mình.

Một trong những định hướng hiện tại của Ultron là người dùng có thể tải mã nguồn hoặc ứng dụng về, triển khai trên máy cá nhân hoặc VPS và tự vận hành hệ thống.

Local Account phù hợp với định hướng này và giúp nhóm chưa phải xây dựng thêm một hệ thống quản lý tài khoản tập trung.

Về lâu dài, nhóm có thể cân nhắc phương án C nếu có nhu cầu hỗ trợ nhiều hình thức đăng nhập.

<a name="membership"></a>

### 2.2. Một tài khoản có thể tham gia nhiều Workspace không?

**Phần này được xét trong trường hợp nhóm lựa chọn phương án B ở mục 01.**

#### Bối cảnh

Giả sử thầy đã tạo hai Workspace trên cùng một Ultron Instance.

- Workspace Đồ án tốt nghiệp.
- Workspace Nhóm nghiên cứu.

Vỹ là thành viên của cả hai nhóm.

Trong nhóm đồ án, Vỹ là trưởng nhóm. Trong nhóm nghiên cứu, Vỹ là thành viên bình thường.

**Vậy Vỹ có cần hai tài khoản khác nhau để tham gia hai Workspace này không?**

#### Phương án A — Mỗi Account chỉ thuộc một Workspace

```text
                      Vỹ
                      │
            ┌─────────┴─────────┐
            │                   │
       Account 01          Account 02
            │                   │
     Đồ án tốt nghiệp      Nhóm nghiên cứu
            │                   │
       Trưởng nhóm           Thành viên
```

Vỹ sử dụng hai tài khoản khác nhau để tham gia hai Workspace.

Mỗi tài khoản có thể có bộ nhớ cá nhân, lịch sử tương tác và cấu hình riêng.

Khi muốn làm việc với một Workspace khác, Vỹ cần chuyển tài khoản.

#### Phương án B — Một Account có thể tham gia nhiều Workspace

```text
                       Vỹ
                       │
                   Account Vỹ
                       │
            ┌──────────┴──────────┐
            │                     │
     Đồ án tốt nghiệp        Nhóm nghiên cứu
            │                     │
       Trưởng nhóm              Thành viên
```

Vỹ chỉ cần sử dụng một tài khoản duy nhất trong Instance của thầy.

Tùy vào Workspace đang tham gia, Vỹ có thể có vai trò và quyền hạn khác nhau.

Khi muốn chuyển từ công việc đồ án sang công việc nghiên cứu, Vỹ có thể chuyển Workspace mà không cần đăng nhập lại.

#### So sánh và trade-off

| Tiêu chí | A — Một Account, một Workspace | B — Một Account, nhiều Workspace |
| --- | --- | --- |
| Số tài khoản cần quản lý | Nhiều hơn | Ít hơn |
| Chuyển đổi giữa các nhóm | Chuyển tài khoản | Chuyển Workspace |
| Quản lý vai trò | Theo tài khoản và Workspace tương ứng | Theo từng Workspace mà tài khoản tham gia |
| Tách biệt dữ liệu | Đơn giản hơn | Cần xác định rõ phạm vi dữ liệu |
| Duy trì thông tin cá nhân | Có thể bị phân mảnh | Có thể duy trì nhất quán hơn |
| Khả năng điều phối công việc cá nhân giữa nhiều nhóm | Hạn chế hơn | Thuận tiện hơn nếu được cấp quyền |

#### Một vấn đề phát sinh khi lựa chọn phương án B

Giả sử Vỹ gửi cho Ultron yêu cầu sau.

> Tổng hợp tiến độ tuần này giúp tôi.

Vỹ đang muốn xem tiến độ của nhóm đồ án hay nhóm nghiên cứu? Hay muốn xem toàn bộ công việc cá nhân trên cả hai Workspace?

Ultron có thể cần một trong những cơ chế sau.

- Người dùng chủ động lựa chọn Workspace trước khi gửi yêu cầu.
- Ultron xác định Workspace dựa trên ngữ cảnh cuộc trò chuyện.
- Ultron hỏi lại người dùng khi yêu cầu chưa đủ rõ ràng.

Đây là một trong những vấn đề cần tiếp tục nghiên cứu nếu nhóm lựa chọn phương án B.

#### Codex gợi ý — Phương án B

Một Account có thể tham gia nhiều Workspace trong cùng một Instance.

Một người có thể đồng thời tham gia nhiều tập thể và đảm nhận nhiều vai trò khác nhau.

Việc duy trì một tài khoản giúp người dùng thuận tiện hơn trong quá trình sử dụng Ultron.

Tuy nhiên, nhóm vẫn cần nghiên cứu riêng việc bộ nhớ cá nhân có được sử dụng giữa các Workspace hay không.

<a name="device"></a>

### 2.3. Một tài khoản có thể sử dụng trên nhiều thiết bị không?

#### Bối cảnh

Buổi sáng, Vỹ sử dụng Ultron trên laptop để chuẩn bị tài liệu.

Buổi chiều, Vỹ ra ngoài và muốn sử dụng Ultron trên điện thoại.

Buổi tối, Vỹ trở về nhà và tiếp tục làm việc trên máy tính bàn.

Trong thời gian đó, các thành viên khác vẫn có thể gửi yêu cầu phối hợp công việc đến Vỹ thông qua Ultron.

**Ultron sẽ nhận diện và phục vụ Vỹ trên các thiết bị này như thế nào?**

#### Phương án A — Một Account chỉ sử dụng trên một thiết bị tại một thời điểm

```text
                  Account Vỹ
                       │
                    Laptop
                       │
              Đăng nhập điện thoại
                       │
              Laptop bị đăng xuất
```

Vỹ có thể chuyển đổi thiết bị nhưng chỉ được duy trì một phiên đăng nhập tại một thời điểm.

Khi đăng nhập trên thiết bị mới, phiên đăng nhập trên thiết bị trước đó sẽ kết thúc.

#### Phương án B — Một Account có thể sử dụng đồng thời trên nhiều thiết bị

```text
                    Account Vỹ
                         │
          ┌──────────────┼──────────────┐
          │              │              │
       Laptop        Điện thoại       Máy bàn
```

Vỹ có thể đăng nhập và sử dụng Ultron trên nhiều thiết bị cùng lúc.

Ultron nhận diện đây là cùng một người dùng, bất kể yêu cầu được gửi từ thiết bị nào.

#### Phương án C — Nhiều thiết bị, có phân biệt thiết bị chính và thiết bị phụ

```text
                    Account Vỹ
                         │
          ┌──────────────┼──────────────┐
          │              │              │
       Laptop        Điện thoại       Máy bàn
          │              │              │
     Thiết bị chính   Thiết bị phụ   Thiết bị phụ
```

Vỹ có thể sử dụng nhiều thiết bị nhưng một số quyền hạn chỉ được cấp cho thiết bị chính.

Ví dụ, Vỹ có thể phân quyền cho từng thiết bị như sau.

- Điện thoại có thể nhận thông báo và phản hồi yêu cầu.
- Laptop có thể được phép truy cập tài liệu và thực thi một số công cụ.
- Việc thêm thiết bị mới có thể cần xác nhận từ thiết bị chính.

Những quyền hạn trên chỉ là ví dụ minh họa cho phương án này.

#### So sánh và trade-off

| Tiêu chí | A — Một thiết bị | B — Nhiều thiết bị | C — Thiết bị chính và phụ |
| --- | --- | --- | --- |
| Trải nghiệm sử dụng | Hạn chế | Thuận tiện | Tương đối thuận tiện |
| Quản lý phiên đăng nhập | Đơn giản | Phức tạp hơn | Phức tạp hơn |
| Đồng bộ dữ liệu | Ít trường hợp phát sinh hơn | Cần nghiên cứu | Cần nghiên cứu |
| Quản lý quyền theo thiết bị | Ít yêu cầu hơn | Cần thiết kế thêm | Có cơ chế phân cấp |
| Khi mất thiết bị | Cần khôi phục quyền truy cập | Cần hỗ trợ thu hồi từng phiên | Cần xử lý thêm trường hợp mất thiết bị chính |

#### Một vấn đề cần phân biệt

Việc một tài khoản có thể đăng nhập trên nhiều thiết bị chưa trả lời được những câu hỏi sau.

- Lịch sử trò chuyện có được đồng bộ giữa các thiết bị không?
- Bộ nhớ cá nhân được lưu ở đâu?
- Ultron có thể truy cập tài liệu trên laptop khi người dùng đang sử dụng điện thoại không?
- Một yêu cầu cần phê duyệt sẽ được gửi đến thiết bị nào?
- Nếu người dùng đã xác nhận trên điện thoại, yêu cầu trên laptop sẽ được xử lý như thế nào?

Những vấn đề này còn phụ thuộc vào hai hình thức triển khai mà nhóm đã thống nhất ở [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3#issuecomment-8143624335).

| Hình thức | Nội dung đã thống nhất |
| --- | --- |
| **Hình thức 1** | Một máy host chứa toàn bộ công cụ. Thành viên sử dụng Ultron thông qua web hoặc Telegram. |
| **Hình thức 2** | Backend được triển khai trên máy cá nhân hoặc VPS. Mỗi thành viên cài đặt ứng dụng để gửi yêu cầu đến backend. |

Đối với hình thức 2, nơi thực thi công cụ vẫn là [câu hỏi mở](https://github.com/Ultron-HCMUS/project-docs/pull/6#issuecomment-8179861711).

#### Codex gợi ý — Phương án B

Một tài khoản có thể đăng nhập và sử dụng Ultron trên nhiều thiết bị cùng lúc.

Đây là nhu cầu tương đối tự nhiên đối với một trợ lý AI được sử dụng trong công việc và sinh hoạt hằng ngày.

Trước mắt, nhóm chỉ cần giả định Ultron có khả năng nhận diện cùng một người dùng trên nhiều thiết bị.

Chưa cần mặc định toàn bộ dữ liệu, lịch sử trò chuyện và công cụ đều được đồng bộ hoặc có thể truy cập từ mọi thiết bị.

### Quyết định tại mục 02 ảnh hưởng như thế nào đến từng thành viên?

| Thành viên | Ảnh hưởng |
| --- | --- |
| **Vỹ** | Cách đăng ký, đăng nhập, tham gia nhóm, chuyển Workspace và sử dụng Ultron trên nhiều thiết bị. |
| **Quân** | Cách nhận diện người dùng, xác định quyền hạn, gửi yêu cầu xác nhận và bảo vệ thông tin cá nhân. |
| **Phú** | Cách xác định người nhận công việc, người thực hiện hành động và cách tiếp tục một công việc khi người dùng thay đổi thiết bị. |

### Tổng hợp đề xuất của Codex tại mục 02

| Vấn đề | Đề xuất |
| --- | --- |
| Quản lý tài khoản | Local Account |
| Số lượng tài khoản | Giả định mỗi người sử dụng một Account trong mỗi Instance |
| Tham gia Workspace | Một Account có thể tham gia nhiều Workspace |
| Vai trò và quyền hạn | Có thể khác nhau giữa các Workspace |
| Sử dụng thiết bị | Một Account có thể sử dụng đồng thời trên nhiều thiết bị |

### Câu hỏi dành cho thành viên

- Ultron có cần xây dựng hệ thống tài khoản toàn cục ngay từ đầu không?
- Local Account có phù hợp với định hướng phát triển Ultron của nhóm không?
- Một người có cần nhiều tài khoản trong cùng một Instance không?
- Một tài khoản có nên tham gia nhiều Workspace không?
- Việc sử dụng nhiều thiết bị có phải là một giả định cần thiết cho lần nghiên cứu này không?
- Có vấn đề nào trong mục 02 chưa cần giải quyết ở thời điểm hiện tại không?

<a name="appendix"></a>

## Phụ lục — Những câu hỏi còn bỏ ngỏ

Vỹ ghi lại 46 câu hỏi này khi tìm hiểu về tài khoản, Workspace và bộ nhớ cá nhân của Ultron. Nhóm có thể mở từng chủ đề để tham khảo khi cần. Buổi họp này chưa cần trả lời các câu hỏi trong phụ lục.

[Bản gốc trên Issue #5](https://github.com/Ultron-HCMUS/project-docs/issues/5#issuecomment-8191853011)

<details>
<summary><b>01. Danh tính và xác thực</b> · 6 câu hỏi</summary>

- Hai Instance độc lập xác thực danh tính của cùng một người dùng bằng cách nào?
- Làm thế nào để thiết lập sự tin cậy giữa hai Instance?
- Một Instance có thể xác thực người dùng khi mất kết nối Internet không?
- Nếu dịch vụ quản lý tài khoản gốc ngừng hoạt động thì các Instance còn hoạt động được không?
- Người dùng có thể chuyển từ Local Account sang Global Account mà vẫn giữ nguyên dữ liệu không?
- Làm thế nào để liên kết danh tính người dùng giữa Telegram, Google, web và ứng dụng cá nhân?

</details>

<details>
<summary><b>02. Lưu trữ và đồng bộ bộ nhớ cá nhân</b> · 7 câu hỏi</summary>

- Personal Memory được lưu trên server, thiết bị cá nhân hay Home Instance?
- Nếu người dùng sử dụng nhiều thiết bị thì đâu là nơi lưu trữ bộ nhớ chính?
- Khi hai thiết bị đồng thời cập nhật cùng một thông tin thì xử lý xung đột như thế nào?
- Nếu thiết bị lưu trữ Personal Memory đang offline thì Ultron có thể tiếp tục điều phối công việc không?
- Khi người dùng mất hoặc thay đổi thiết bị thì khôi phục Personal Memory bằng cách nào?
- Nếu người dùng chỉ sử dụng Telegram hoặc web thì thành phần nào chịu trách nhiệm quản lý Personal Memory?
- Personal Memory có thể được xuất, sao lưu và di chuyển sang Instance khác không?

</details>

<details>
<summary><b>03. Phân loại và sử dụng bộ nhớ</b> · 8 câu hỏi</summary>

- Làm thế nào để Ultron phân biệt Global Personal Memory, Instance-specific Personal Memory và Shared Memory?
- Ai quyết định một thông tin thuộc phạm vi bộ nhớ nào?
- Người dùng chủ động chỉ định, LLM tự phân loại, hệ thống sử dụng rule hay kết hợp các cách trên?
- Khi Ultron không chắc chắn về phạm vi của một thông tin thì xử lý như thế nào?
- Một thông tin có thể đồng thời thuộc nhiều phạm vi bộ nhớ không?
- Làm thế nào để tránh đưa nhầm thông tin của Workspace này vào context của Workspace khác?
- Làm thế nào để phân biệt một ghi chú nháp cá nhân với một quyết định chính thức của tập thể?
- Khi người dùng cung cấp thông tin mới mâu thuẫn với thông tin đã được ghi nhớ trước đó thì Ultron xử lý như thế nào?

</details>

<details>
<summary><b>04. Quyền riêng tư và quyền sở hữu dữ liệu</b> · 7 câu hỏi</summary>

- Làm thế nào để bảo vệ dữ liệu cá nhân trước chính người quản trị máy chủ?
- Nếu dữ liệu được mã hóa thì Ultron sẽ truy xuất và sử dụng dữ liệu đó để suy luận như thế nào?
- Ai quản lý khóa mã hóa và người dùng khôi phục quyền truy cập bằng cách nào?
- Người dùng có thể kiểm tra Ultron đang ghi nhớ những thông tin nào về mình không?
- Người dùng có thể biết thông tin cá nhân nào đã được sử dụng để trả lời người khác không?
- Làm thế nào để phân biệt quyền sử dụng thông tin và quyền tiết lộ thông tin?
- Làm thế nào để tránh việc thành viên khác suy ra những thông tin riêng tư thông qua nhiều yêu cầu liên tiếp?

</details>

<details>
<summary><b>05. Cấp quyền và thu hồi quyền</b> · 6 câu hỏi</summary>

- Personal Memory có mặc định được sử dụng trong mọi Workspace không?
- Người dùng cấp quyền theo Instance, Workspace, thành viên, loại dữ liệu hay từng mục đích sử dụng?
- Quyền được cấp có thời hạn hay tồn tại đến khi bị thu hồi?
- Khi người dùng thu hồi quyền thì dữ liệu đã được đồng bộ trước đó sẽ được xử lý như thế nào?
- Những thông tin Ultron đã tổng hợp hoặc suy luận từ dữ liệu bị thu hồi có còn được sử dụng không?
- Nếu một tác vụ đang được thực hiện mà người dùng thu hồi quyền giữa chừng thì sao?

</details>

<details>
<summary><b>06. Vòng đời tài khoản và dữ liệu</b> · 6 câu hỏi</summary>

- Khi người dùng rời một Workspace thì những dữ liệu nào được giữ lại?
- Khi người dùng rời một Instance thì Personal Memory của họ sẽ đi đâu?
- Những đóng góp của thành viên đã rời nhóm có tiếp tục tồn tại trong Shared Memory không?
- Khi một Instance bị xóa hoặc ngừng hoạt động thì người dùng có thể lấy lại dữ liệu cá nhân không?
- Người dùng có thể thay đổi Home Instance mà vẫn duy trì danh tính và bộ nhớ cá nhân của mình không?
- Khi người dùng yêu cầu xóa tài khoản, những thông tin liên quan đến công việc chung được xử lý như thế nào?

</details>

<details>
<summary><b>07. Phối hợp giữa nhiều Instance</b> · 6 câu hỏi</summary>

- Các Instance giao tiếp trực tiếp với nhau hay thông qua một dịch vụ trung gian?
- Một Instance có thể yêu cầu Instance khác cung cấp thông tin hoặc thực hiện hành động không?
- Làm thế nào để kiểm tra quyền hạn của một yêu cầu xuất phát từ Instance khác?
- Khi hai Instance có chính sách bảo mật khác nhau thì chính sách nào được ưu tiên?
- Khi một hành động ảnh hưởng đến nhiều Instance thì ai có thẩm quyền phê duyệt?
- Nếu một Instance mất kết nối giữa quá trình phối hợp thì xử lý như thế nào?

</details>
