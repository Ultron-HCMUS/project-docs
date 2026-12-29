# Ultron — Thống nhất giả định chung trước khi nghiên cứu

[Issue #7](https://github.com/Ultron-HCMUS/project-docs/issues/7) · [Phân công ở Issue #5](https://github.com/Ultron-HCMUS/project-docs/issues/5#issuecomment-8179870246) · [Thảo luận trên PR #8](https://github.com/Ultron-HCMUS/project-docs/pull/8)

**Thành viên phụ trách** · Vỹ, Quân, Phú

Đọc trực tiếp trên GitHub hoặc tải [index.html](index.html) về và mở bằng trình duyệt để xem sơ đồ.

## Mục đích của tài liệu

Trước khi bắt đầu nghiên cứu phần cá nhân, cả ba thành viên cần có một cách hình dung tương đối thống nhất về Ultron.

Ví dụ, nếu Vỹ đang nghiên cứu theo hướng một Ultron phục vụ nhiều tập thể, trong khi Quân và Phú lại hình dung mỗi tập thể sử dụng một Ultron độc lập, kết quả nghiên cứu có thể thiếu nhất quán khi tổng hợp.

Tài liệu này được xây dựng nhằm giải quyết vấn đề đó.

> **Lưu ý về nội dung**
>
> Các khái niệm, phương án, phân tích và đề xuất dưới đây do Codex gợi ý trong quá trình brainstorm cùng Vỹ.
>
> Vỹ cũng chưa mặc định đồng ý với các đề xuất này.
>
> Cả ba thành viên cần trực tiếp đọc, đánh giá và đưa ra quan điểm cá nhân. Nếu đồng ý, hãy giải thích lý do. Nếu chưa đồng ý, hãy chỉ ra vấn đề hoặc đề xuất phương án khác.
>
> Mọi người hoàn toàn có thể phản biện ngay cả câu hỏi được đặt ra nếu cảm thấy chưa cần thiết hoặc đang phức tạp hóa bài toán.

Những đề xuất dưới đây đều là **giả định tạm phục vụ việc nghiên cứu tuần này**. Các quyết định chính thức sẽ được thảo luận trong buổi họp Chủ nhật.

## Mục lục

- [01. Một Ultron Instance có thể phục vụ bao nhiêu Workspace?](#instance)
- [02. Người dùng, tài khoản và thiết bị được tổ chức như thế nào?](#user)
  - [2.1. Tài khoản người dùng được quản lý ở đâu?](#account)
  - [2.2. Một tài khoản có thể tham gia nhiều Workspace không?](#membership)
  - [2.3. Một tài khoản có thể sử dụng trên nhiều thiết bị không?](#device)
- [Tổng kết và xác nhận ý kiến](#summary)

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

<a name="summary"></a>

## Tổng kết — Thống nhất giả định chung

### Sơ đồ tổng hợp mô hình Codex đề xuất

```text
Ultron Instance
│
├── Accounts
│   ├── Account A ── Laptop, điện thoại
│   ├── Account B ── Laptop
│   └── Account C ── Điện thoại
│
├── Workspace Gia đình
│   └── A, C
│
└── Workspace Đồ án
    └── A, B
```

Trong ví dụ này, A chỉ có một tài khoản và tham gia cả hai nhóm. B chỉ tham gia nhóm đồ án. C chỉ tham gia nhóm gia đình.

### Bảng tổng hợp ý kiến thành viên

| Nội dung | Codex gợi ý | Vỹ | Quân | Phú | Thống nhất |
| --- | --- | --- | --- | --- | --- |
| [01. Instance và Workspace](#instance) | B — Nhiều Workspace | — | — | — | — |
| [2.1. Quản lý Account](#account) | A — Local Account | — | — | — | — |
| [2.2. Account và Workspace](#membership) | B — Nhiều Workspace | — | — | — | — |
| [2.3. Account và Device](#device) | B — Nhiều thiết bị | — | — | — | — |

Dấu **—** nghĩa là chưa có ý kiến được ghi nhận hoặc chưa thống nhất. Nếu chọn phương án A ở mục 01, có thể ghi “Không áp dụng” ở mục 2.2.

### Hướng dẫn thảo luận

Mỗi thành viên đọc toàn bộ tài liệu và đưa ra ý kiến cá nhân trên [PR #8](https://github.com/Ultron-HCMUS/project-docs/pull/8).

- Bạn lựa chọn phương án nào ở từng mục? Vì sao?
- Có phương án nào khác chưa được đề cập không?
- Có vấn đề nào đang bị phức tạp hóa quá mức không?
- Những giả định trên đã đủ để bạn bắt đầu nghiên cứu phần cá nhân chưa? Nếu chưa thì còn thiếu gì?

Sau khi cả ba thống nhất, Vỹ sẽ cập nhật lại bảng tổng hợp và sơ đồ tương ứng với kết quả thảo luận.
