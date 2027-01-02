# Báo cáo phần 02 · Tương tác và quyền riêng tư

[Đề cương #6](../README.md) · [Bản tóm tắt để họp](02-interaction.md)

**Người thực hiện:** Quân
**Cập nhật:** 30/12/2026
**Trạng thái:** bản nháp, đã trình bày 3/9 câu

Báo cáo này trả lời các câu hỏi về riêng tư của Ultron, dùng cho phần 02 của buổi họp Chủ nhật 03/01/2027. Các đề xuất bên dưới là ý kiến cá nhân, chờ nhóm góp ý.

## Tiến độ

| Câu | Nội dung | Trạng thái |
|---|---|---|
| 1 | Dùng, tiết lộ và lưu chung khác nhau thế nào? | Bản nháp |
| 2 | Khi nào phải xin phép? | Bản nháp |
| 3 | Rút lại đồng ý thì dữ liệu cũ xử lý ra sao? | Bản nháp |
| 4 | Ultron được nói gì ở chat riêng và chat nhóm? | Chưa làm |
| 5 | Làm sao biết người dùng đang nói về nhóm nào? | Chưa làm |
| 6 | Thông tin ở nhóm này có dùng được ở nhóm khác không? | Chưa làm |
| 7 | Người giữ máy chủ đọc được gì? | Chưa làm |
| 8 | Thông báo trên thiết bị có làm lộ chuyện riêng không? | Chưa làm |
| 9 | Câu hỏi cần cả nhóm quyết định | Chưa làm |

---

## Câu 1. Dùng, tiết lộ và lưu chung khác nhau thế nào?

### Đề xuất

Ultron nên chia quyền với thông tin riêng thành **ba mức tăng dần: dùng, tiết lộ và lưu chung**. Mức cao bao gồm mức thấp, nhưng mức thấp không kéo theo mức cao. Muốn lên mức cao hơn, Ultron phải hỏi chủ thông tin.

Khi được phép chia sẻ, Ultron chỉ đưa ra **bản rút gọn vừa đủ cho công việc**. Thông tin gốc vẫn ở trong chat riêng.

### Tình huống minh họa

A nhắn riêng cho Ultron: *"Sáng thứ Năm mình đi khám."* Sau đó B hỏi trong nhóm: *"Thứ Năm họp được không?"*

| Quyền | Ultron làm gì khi A cho phép | Ultron làm gì khi A không cho phép |
|---|---|---|
| **Dùng** | Tránh sáng thứ Năm khi xếp lịch | Không tính tới thông tin này. Nếu giờ được chọn bị trùng thì chỉ nhắc riêng A |
| **Tiết lộ** | Nói với nhóm: "A bận sáng thứ Năm" | Chỉ đề xuất giờ khác, không nhắc tới A |
| **Lưu chung** | Ghi "A bận sáng thứ Năm" vào bộ nhớ chung | Không ghi, chỉ giữ trong bộ nhớ riêng của A |

Trong mọi trường hợp, nhóm không được biết lý do "đi khám".

Lưu chung là quyền rộng nhất, vì ai có quyền đọc bộ nhớ chung cũng xem lại được về sau, kể cả thành viên mới. Vì vậy khi xin quyền này, Ultron phải nói rõ ai sẽ đọc được.

### Ba mức quyền

```text
                                 ┌─────────────────┐
                                 │ 3. Lưu chung    │  ghi lại, về sau vẫn đọc được
                 ┌───────────────┴─────────────────┤
                 │ 2. Tiết lộ                      │  nói cho nhóm lúc này
 ┌───────────────┴─────────────────────────────────┤
 │ 1. Dùng                                         │  tính tới, nhưng không nói
 └─────────────────────────────────────────────────┘
   0. Giữ riêng: chỉ nằm trong chat riêng (mặc định)
```

- **Lưu chung bao gồm tiết lộ.** Thông tin đã ghi vào bộ nhớ chung thì ai có quyền đọc cũng thấy, nên không thể vừa ghi vừa giữ kín với họ.
- **Tiết lộ bao gồm dùng.** Nhóm đã biết A bận thì Ultron cũng phải tính tới điều đó khi xếp lịch.
- **Chiều ngược lại không đúng.** Được dùng không có nghĩa là được nói ra. Được nói một lần không có nghĩa là được ghi lại.

### Cơ chế hoạt động

**Bước 1. Nhận thông tin.** A nhắn riêng: *"Sáng thứ Năm mình đi khám."* Thông tin mặc định ở mức 0 và chỉ phục vụ A.

**Bước 2. Tạo bản rút gọn.** Ultron đề xuất bản *"Bận sáng thứ Năm"* và cho A xem trước. Từ đây, mọi quyền chỉ áp dụng cho bản rút gọn này.

**Bước 3. A chọn một mức.** A chỉ trả lời một câu, không phải ba câu:

> Với thông tin "Bận sáng thứ Năm", mình được làm gì cho nhóm Đồ án?
>
> - Giữ riêng
> - Chỉ dùng để xếp lịch
> - Được nói với nhóm
> - Ghi vào bộ nhớ chung, mọi thành viên hiện tại và sau này đều đọc được

**Bước 4. So mức cần với mức đã cho.** Mỗi việc Ultron định làm đều cần một mức nhất định:

| Việc Ultron định làm | Mức cần |
|---|---|
| Đề xuất giờ họp tránh sáng thứ Năm | 1 |
| Nói với nhóm "A bận sáng thứ Năm" | 2 |
| Ghi "A bận sáng thứ Năm" vào bộ nhớ chung | 3 |

- Mức đã cho **bằng hoặc cao hơn** mức cần: Ultron thực hiện.
- Mức đã cho **thấp hơn** mức cần: Ultron không thực hiện và hỏi riêng A.

Ví dụ A chỉ cho mức 1, còn B hỏi trong nhóm: *"Sao không họp sáng thứ Năm?"* Trả lời lý do cần mức 2, nên Ultron chỉ đáp: *"Mình chỉ gợi ý giờ phù hợp, không giải thích theo lịch của từng người."* Ultron cần trả lời như vậy trong mọi trường hợp, kể cả khi không ai bận, để lời từ chối không trở thành dấu hiệu. Nếu nhóm vẫn muốn họp giờ đó, Ultron nhắn riêng hỏi A có muốn cho nhóm biết không.

**Bước 5. Thay đổi hoặc rút lại.** A có thể hạ mức bất cứ lúc nào:

| A rút | Còn lại | Ultron phải làm |
|---|---|---|
| Lưu chung | Mức 2 | Xóa khỏi bộ nhớ chung |
| Tiết lộ | Mức 1 | Không nói thêm nữa, xóa khỏi bộ nhớ chung nếu đã ghi |
| Dùng | Mức 0 | Ngừng dùng cho việc chung, xóa khỏi bộ nhớ chung nếu đã ghi |

Điều đã nói ra thì không thể làm người khác quên. Cách xử lý dữ liệu cũ sẽ trình bày ở câu 3.

**Ai thực hiện việc kiểm tra?** Hệ thống so mức quyền, không giao cho mô hình tự phán đoán. Ở mức 1, phần xếp lịch nhận trạng thái bận, còn phần soạn câu trả lời cho nhóm chỉ nhận danh sách giờ phù hợp. Nhờ vậy, phần trả lời không có thông tin về A để lỡ nói ra.

### Kết hợp với vai trò

Mức quyền riêng tư không thay thế vai trò. Mỗi yêu cầu phải qua hai lớp kiểm tra:

```text
B hỏi Ultron
     ↓
[1. Vai trò]     B có được xem loại thông tin này không?   ── Không → từ chối
     ↓ Có
[2. Riêng tư]    Chủ thông tin cho tới mức nào?            ── Chưa đủ → hỏi riêng chủ thông tin
     ↓ Đủ
Trả lời bằng bản rút gọn
```

| Lớp | Trả lời câu hỏi | Ai quyết định |
|---|---|---|
| Vai trò | Người này được làm gì, xem gì? | Nhóm |
| Riêng tư | Thông tin này được dùng tới mức nào? | Chủ thông tin |

Ví dụ A cho mức 2 với thông tin "Bận sáng thứ Năm":

| Ai hỏi | Hỏi gì | Kết quả |
|---|---|---|
| Thành viên | A rảnh lúc nào? | "A bận sáng thứ Năm" |
| Trưởng nhóm | Vì sao A bận? | Không nói lý do, vì lý do vẫn ở mức 0 |
| Khách mời không được xem lịch nhóm | A rảnh lúc nào? | Từ chối ở lớp vai trò |

**Trưởng nhóm xem được tới đâu?** Trưởng nhóm có thêm quyền quản lý, nhưng với thông tin riêng thì chỉ xem được mức 2 và 3 như mọi thành viên khác.

| Trưởng nhóm được | Trưởng nhóm không được |
|---|---|
| Thêm, xóa thành viên và đổi vai trò | Đọc chat riêng |
| Xem và xóa nội dung trong bộ nhớ chung | Xem thông tin ở mức 0 và 1 |
| Đặt giới hạn chung, ví dụ không ghi chuyện sức khỏe vào bộ nhớ chung | Tự nâng mức quyền của người khác |

Ultron cũng không báo cho trưởng nhóm rằng một thành viên đang giữ riêng thông tin, vì chỉ riêng việc đó đã là tiết lộ. Quyền của người giữ máy chủ được trình bày ở câu 7. Cách nhận diện người gửi và quyền gọi công cụ thuộc mục 05 của Phúc.

### Áp dụng cho các tính năng khác

Ba mức quyền không chỉ dùng cho xếp lịch:

| Tính năng | A nhắn riêng | Mức 1: dùng | Mức 2: tiết lộ | Mức 3: lưu chung |
|---|---|---|---|---|
| Xếp lịch | "Sáng thứ Năm mình đi khám" | Đề xuất giờ khác | "A bận sáng thứ Năm" | Ghi vào bộ nhớ chung |
| Theo dõi tiến độ | "Mình kẹt 3 ngày rồi, chưa dám báo" | Tính lại kế hoạch, nhắc riêng A nên báo sớm | "Phần API cần thêm 2 ngày" | Cập nhật hạn mới vào bảng tiến độ |
| Hỏi đáp và bàn giao | Gửi bản nháp tài liệu | So với tài liệu chung, báo riêng A chỗ mâu thuẫn | Tóm tắt, ghi rõ "bản nháp, chưa chốt" | Đưa vào kho tài liệu của nhóm |

Hai trường hợp sau khó hơn xếp lịch:

- **Trễ tiến độ ảnh hưởng tới người khác.** Nếu A không cho báo, nhóm cần quyết định Ultron giữ im lặng hay vẫn cảnh báo có rủi ro trễ.
- **Tài liệu có nhiều phiên bản và có thể chứa thông tin của người khác.** Khi xin phép, Ultron phải nói rõ sẽ chia sẻ phần nào, phiên bản nào. Trả lời dựa trên tài liệu cũng là tiết lộ, dù không gửi tệp.

### Vì sao cần tách ba mức?

Đề xuất dựa trên lý thuyết **Contextual Integrity** (Nissenbaum, 2004). Theo lý thuyết này, riêng tư nghĩa là thông tin được chuyển đi phù hợp với ngữ cảnh của nó. Mỗi lần thông tin di chuyển được xét qua năm yếu tố:

| Yếu tố | A nhắn riêng cho Ultron | Ultron nói lại với nhóm |
|---|---|---|
| Thông tin của ai | A | A |
| Người gửi | A | Ultron |
| Người nhận | Ultron | Cả nhóm |
| Loại thông tin | Lý do sức khỏe | Chỉ trạng thái bận |
| Điều kiện chuyển | Nói riêng để nhờ xếp lịch | Cần A đồng ý |

Khi A nhắn riêng, chỉ Ultron nhận được thông tin. Nếu Ultron nói lại với nhóm, người nhận là cả nhóm. A đồng ý cho lần đầu không có nghĩa là đồng ý cho lần sau, nên mỗi lần cần được xét riêng:

- **Dùng:** chưa có thêm người nhận, nhưng thông tin được dùng cho mục đích mới là việc chung của nhóm.
- **Tiết lộ:** những người trong nhóm lúc đó biết được thông tin.
- **Lưu chung:** cả những người đọc bộ nhớ chung về sau cũng biết được, kể cả thành viên mới.

Lý thuyết không trực tiếp yêu cầu phải có ba mức quyền. Đây là cách vận dụng cho Ultron.

### Các phương án đã cân nhắc

| Phương án | Ưu điểm | Nhược điểm |
|---|---|---|
| a. Một quyền cho tất cả | Đơn giản, ít phải hỏi | Người dùng dễ chia sẻ nhiều hơn mình nghĩ |
| b. Tách dùng và tiết lộ | Dùng được thông tin mà không cần nói ra | Đã cho nói thì cũng bị lưu lại |
| **c. Ba mức tăng dần (đề xuất)** | Kiểm soát rõ nhất, cho nói một lần mà không lưu. Người dùng chỉ chọn một mức | Vẫn phải hỏi lại khi cần lên mức cao hơn |

Chọn phương án **c** vì bộ nhớ chung là nơi dễ lộ thông tin nhất, theo kết quả đã trình bày ở mục 06 của Issue #3. Khi nào cần hỏi và hỏi bao nhiêu lần sẽ trình bày ở câu 2.

### Cơ sở tham khảo

**1. Google Calendar: ví dụ về dùng mà không tiết lộ.** Ở mức chia sẻ "free/busy", người khác biết khi nào chủ lịch bận nhưng không thấy tên hay chi tiết sự kiện [1]. Việc xếp giờ vẫn làm được mà không cần biết lý do. Khác biệt là Calendar có sẵn ô giờ và tiêu đề để tách, còn Ultron phải tự rút phần "bận" từ một câu nói tự do.

**2. Operationalizing Contextual Integrity: cách quyết định khi tiết lộ.** Nghiên cứu cho trợ lý AI điền biểu mẫu thay người dùng. Trước khi đưa thông tin ra, một bước kiểm tra riêng lập phiếu gồm người gửi, người nhận, loại thông tin, thông tin của ai, ngữ cảnh và mục đích [2]. Kết quả ở Bảng 1:

| Cách làm | Gemini Ultra: mức lộ / mức hữu ích | Gemini Pro: mức lộ / mức hữu ích |
|---|---|---|
| Mô hình tự kiềm chế | 0,21 / 0,79 | 0,46 / 0,71 |
| Bước kiểm tra riêng, có lập phiếu | 0,01 / 0,86 | 0,04 / 0,72 |

Kết quả ủng hộ việc tách bước kiểm tra khỏi bước trả lời. Với Gemini Pro, một số cách khác lộ ít hơn nhưng cũng kém hữu ích hơn.

**3. Collaborative Memory: cách kiểm soát khi lưu chung.** Nghiên cứu tách bộ nhớ riêng và bộ nhớ chung. Lúc ghi, hệ thống có thể ẩn danh, che hoặc chặn nội dung. Lúc đọc, hệ thống lọc theo quyền. Mỗi mục lưu kèm thời điểm tạo, người đóng góp, agent và tài nguyên đã dùng [3].

### Nguyên tắc rút ra cho Ultron

1. Trước khi tiết lộ, xác định: thông tin của ai, gửi cho ai, để làm gì, và có cần thiết cho mục đích đó không.
2. Chỉ đưa bản rút gọn ra khỏi chat riêng. Chủ thông tin được xem trước bản này.
3. Lọc quyền trước khi dữ liệu tới mô hình, không chỉ dựa vào lời dặn trong prompt.
4. Mỗi mục trong bộ nhớ chung phải ghi lại nguồn gốc và phạm vi được phép, để xử lý được khi chủ thông tin rút lại đồng ý (câu 3).
5. Kiểm tra vai trò trước, mức quyền riêng tư sau. Vai trò cao không mở được thông tin riêng.

### Giới hạn

- **Vẫn có thể bị suy ngược.** Nếu Ultron luôn tránh sáng thứ Năm, nhóm ít người có thể đoán ra ai bận. Ba mức quyền này giúp giảm nguy cơ tiết lộ trực tiếp, không bảo đảm giữ kín tuyệt đối.
- **Rút gọn có thể sai.** AI có thể hiểu nhầm hoặc giữ lại chi tiết nhạy cảm, nên cần bước xem trước.
- **Bằng chứng chưa sát hoàn toàn.** Nghiên cứu [2] chỉ xét một người dùng và một bên nhận, không xét nhóm chat. Nghiên cứu [3] dùng người dùng mô phỏng, và phần đã đọc không đề cập việc xin phép chủ thông tin trước khi ghi vào bộ nhớ chung.
- **Chưa xét các ngoại lệ.** Các ngoại lệ như an toàn của trẻ em hoặc điều tra trong doanh nghiệp cần quy trình riêng, chưa thuộc phạm vi MVP.

### Cần kiểm tra trên Hermes

- Bộ nhớ dài hạn có tách theo từng người không?
- Có thể chặn hoặc sửa nội dung trước khi ghi vào bộ nhớ chung không?
- Có thể gắn nguồn gốc, mức quyền và phạm vi cho từng mục bộ nhớ không?
- Có thể tách phần xếp lịch khỏi phần soạn câu trả lời, để phần trả lời không nhận dữ liệu riêng không?

### Tài liệu tham khảo

- [1] Google. [Share your calendar](https://support.google.com/calendar/answer/37082?hl=en). Google Calendar Help.
- [2] Ghalebikesabi và cộng sự (2024). [Operationalizing Contextual Integrity in Privacy-Conscious Assistants](https://export.arxiv.org/pdf/2408.02373). Mục 3 và Bảng 1.
- [3] Rezazadeh và cộng sự (2025). [Collaborative Memory: Multi-User Memory Sharing in LLM Agents with Dynamic Access Control](https://arxiv.org/html/2505.18279v1). Mục 3.2–3.4.
- [4] Mireshghallah và cộng sự (2024). [Can LLMs Keep a Secret?](https://arxiv.org/html/2310.17884v2). Mục 1–2, dùng cho định nghĩa Contextual Integrity của Nissenbaum (2004).

---

## Câu 2. Khi nào phải xin phép?

### Đề xuất

Ultron xin phép **khi có điều gì đó mới**, không hỏi mọi lần và cũng không hỏi một lần rồi dùng mãi. Người được hỏi luôn là **chủ thông tin**, không phải người đang đặt câu hỏi.

- Chuyện cá nhân: cho phép theo **tên người hoặc nhóm cụ thể**.
- Chuyện công việc: có thể cho phép theo **vai trò**, nhưng phải cho thấy ai đang giữ vai trò đó.
- AI chỉ **đề xuất** đâu là chuyện cá nhân, đâu là công việc. Chủ thông tin xác nhận.

Phần này giả định mỗi workspace có một Ultron dùng chung cho mọi thành viên. Giả định này cần nhóm xác nhận.

### Khi nào hỏi, khi nào không?

| Tình huống | Hỏi lại? | Ví dụ |
|---|---|---|
| Cần mức quyền cao hơn | Có | Đang được dùng để xếp lịch, nay muốn nói với nhóm |
| Có người nhận mới | Có | Đã cho Vỹ biết, nay Phúc hỏi |
| Có mục đích mới | Có | Cho dùng để xếp lịch, nay dùng để đánh giá tiến độ |
| Chuyện nhạy cảm: sức khỏe, tài chính, gia đình | Có, từng lần | Lý do nghỉ, khó khăn tiền bạc |
| Cùng mức, cùng người nhận, cùng mục đích, không nhạy cảm | Không | Tiếp tục tránh giờ bận khi xếp lịch |

Im lặng không phải là đồng ý. Nếu chủ thông tin không trả lời, Ultron không chia sẻ.

### Nội dung câu xin phép

Câu xin phép phải cho thấy **sẽ nói gì, với ai và để làm gì**:

> Mình định nói với **Vỹ**: *"Phần API cần thêm 2 ngày"*, để Vỹ dời việc theo. Được không?
>
> - Chỉ lần này
> - Luôn cho phép với loại này
> - Sửa lại câu
> - Không

Với chuyện nhạy cảm, Ultron không đưa ra lựa chọn "Luôn cho phép". Chủ thông tin có thể xem và tắt những quyền đã cho bất cứ lúc nào.

### Cho phép theo tên hay theo vai trò?

Giả sử A cho trưởng nhóm biết mình có chuyện gia đình. Tuần sau nhóm đổi trưởng nhóm. Nếu cho phép theo vai trò, người mới tự động được biết dù A chưa đồng ý. Nếu cho phép theo tên, Ultron phải hỏi lại A.

| Loại thông tin | Cho phép theo | Lý do |
|---|---|---|
| Cá nhân: sức khỏe, gia đình, lý do bận | Tên người hoặc nhóm cụ thể | A chia sẻ vì tin người đó, không phải vì chức danh |
| Công việc: tiến độ, tài liệu, hạn chót | Vai trò | Người nhận cần biết để làm nhiệm vụ, dù đó là ai |

Khi cho phép theo vai trò, câu hỏi phải ghi rõ, ví dụ: *"trưởng nhóm (hiện là Vượng). Nếu đổi trưởng nhóm, người mới cũng sẽ được biết."*

Thành viên mới vào nhóm chỉ xem được nội dung đã có trong bộ nhớ chung. Ultron không tự dùng sự đồng ý cũ để kể chuyện cá nhân cho người mới.

### AI phân biệt chuyện cá nhân và công việc thế nào?

AI có thể xử lý những câu rõ ràng, nhưng không đủ tin cậy để tự quyết định. Có câu chứa cả hai loại, ví dụ *"Mình trễ API vì mẹ nhập viện"*. Ultron cần tách thành hai phần:

- **Công việc:** "API trễ 2 ngày", có thể xin phép báo cho người liên quan.
- **Cá nhân:** lý do gia đình, giữ riêng.

Hai kiểu nhầm có hậu quả khác nhau. Nhầm công việc thành cá nhân chỉ khiến Ultron hỏi thừa. Nhầm cá nhân thành công việc có thể làm lộ chuyện riêng. Vì vậy:

1. Không chắc thì coi là cá nhân.
2. Sức khỏe, tài chính, gia đình và nhận xét về người khác luôn được xử lý như chuyện cá nhân.
3. Chủ thông tin thấy và sửa được cách phân loại ngay lúc xin phép.
4. Nhãn không tự mở quyền. Thông tin từ chat riêng vẫn ở mức 0 cho tới khi chủ thông tin đồng ý.

### Áp dụng: báo trễ tiến độ

Phần này trả lời câu hỏi của Phú: A cần xác nhận đến mức nào trước khi Ultron báo cho B?

1. A nhắn riêng: *"Mình trễ API vì mẹ nhập viện."*
2. Ultron nhận ra việc của B phụ thuộc vào API, rồi soạn câu: *"Phần API cần thêm 2 ngày."*
3. A duyệt **đúng câu sẽ gửi** và **người nhận**, không chỉ đồng ý chung chung.
4. Nếu A đồng ý, Ultron gửi cho B và không nhắc tới lý do.
5. Nếu A từ chối hoặc chưa trả lời, Ultron không gửi và nhắc riêng A về ảnh hưởng tới B. Khi B hỏi, Ultron đáp: *"Bạn hỏi trực tiếp A nhé, hoặc mình nhắn A giúp."*

Nếu A vẫn không cho báo mà việc trễ ảnh hưởng nghiêm trọng tới B thì nhóm cần quyết định cách xử lý (câu 9).

### Các phương án đã cân nhắc

| Phương án | Ưu điểm | Nhược điểm |
|---|---|---|
| a. Hỏi mọi lần | Kiểm soát chặt nhất | Gây phiền, người dùng dễ bấm cho qua |
| b. Hỏi một lần rồi nhớ | Ít phiền | Lần sau có thể đã khác người nhận hoặc mục đích |
| **c. Hỏi khi có điều mới (đề xuất)** | Hỏi đúng lúc cần, giảm số lần hỏi | Hệ thống phải lưu và so được mức quyền, người nhận, mục đích |

### Cơ sở tham khảo

**1. Nghiên cứu về quyền trên Android** với 131 người dùng [5]. Mỗi người có trung bình một yêu cầu truy cập dữ liệu nhạy cảm khoảng 6 giây một lần, nên hỏi mọi lần là không khả thi. Cách hỏi ở lần đầu rồi nhớ có độ chính xác trung vị 84,61% so với ý muốn của người dùng, tức là vẫn sai khoảng 15%. Nhóm tác giả đề xuất chỉ hỏi khi hệ thống không chắc chắn.

**2. Luật Bảo vệ dữ liệu cá nhân 2025, Điều 9** [6]. Sự đồng ý phải tự nguyện, thể hiện riêng cho từng mục đích, có hiệu lực tới khi chủ thể thay đổi. Im lặng hoặc không phản hồi không được coi là đồng ý. Báo cáo dùng các nguyên tắc này để tham khảo khi thiết kế, chưa đánh giá Ultron có thuộc phạm vi áp dụng của luật hay không.

**3. Copilot trong nhóm chat Teams** [7]. Khi câu trả lời dùng nguồn mà không phải ai trong nhóm cũng xem được, người đặt câu hỏi thấy bản xem trước rồi chọn duyệt hoặc từ chối. Trang hướng dẫn không nhắc tới việc hỏi chủ nguồn thông tin. Ultron kế thừa bước xem trước, nhưng người duyệt là chủ thông tin.

### Giới hạn

- **Khả năng phân loại chưa được kiểm chứng.** Chưa có số liệu về việc AI tách chuyện cá nhân và công việc trong tin nhắn tiếng Việt. Có thể thử với khoảng 50 tin nhắn giả lập do nhóm tự gán nhãn, rồi đếm riêng số lần nhầm cá nhân thành công việc.
- **Bằng chứng về Android chỉ tương tự.** Nghiên cứu [5] thu thập dữ liệu năm 2016 về quyền của ứng dụng, không phải về trợ lý AI dùng chung.
- **Cho phép theo tên hay vai trò là lập luận thiết kế.** Chưa tìm được nghiên cứu so sánh trực tiếp hai cách.
- **Chưa biết hỏi bao nhiêu là vừa.** Cần đo khi thử với người dùng.

### Cần kiểm tra trên Hermes

- Có thể tạm dừng, nhắn riêng để xin phép, rồi làm tiếp sau khi có câu trả lời không?
- Có thể lưu quyền đã cho theo người nhận, mục đích và thời hạn không?
- Hệ thống có biết ai đang giữ vai trò nào trong nhóm không?

### Tài liệu tham khảo

- [5] Wijesekera và cộng sự (2017). [The Feasibility of Dynamically Granted Permissions: Aligning Mobile Privacy with User Preferences](https://arxiv.org/pdf/1703.02090). Mục III-C, VI-C, VII-B và Bảng III.
- [6] Quốc hội (2025). [Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bao-ve-du-lieu-ca-nhan-2025-so-91-2025-QH15-625628.aspx). Điều 9.
- [7] Microsoft. [How to use Microsoft Copilot in Teams group chats](https://support.microsoft.com/en-us/office/copilot-in-teams-chats-2c613de4-cd26-4ae3-9e4b-6905d745d991).

---

## Câu 3. Rút lại đồng ý thì dữ liệu cũ xử lý ra sao?

### Đề xuất

Khi chủ thông tin rút lại đồng ý, Ultron **ngừng dùng ngay, xóa bản đã chia sẻ và làm lại các bản tóm tắt có chứa thông tin đó**. Điều đã nói ra thì không thu hồi được, và Ultron phải nói rõ điều này với chủ thông tin.

Gỡ tin nhắn không đồng nghĩa với xóa khỏi bộ nhớ. Ultron cần có lệnh xóa riêng và cho người dùng xem mình đang nhớ gì.

### Tình huống minh họa

A đã cho ghi "A bận sáng thứ Năm" vào bộ nhớ chung. Ultron dùng thông tin này để viết bản tóm tắt tuần và chốt giờ họp. Hôm sau A rút lại đồng ý.

| Dữ liệu | Ai đã thấy? | Còn được sử dụng sau thu hồi? | Điều chưa thể cam kết |
|---|---|---|---|
| Tin gốc của A: "mình đi khám" | A và Ultron | Chỉ dùng để giúp riêng A, trừ khi A chọn quên hẳn | Người có toàn quyền trên máy chủ có thể đã đọc |
| Trạng thái rút gọn "A bận" trong bộ nhớ chung | Cả nhóm | Không. Xóa và làm lại bản tóm tắt | Bản sao lưu có thể còn trong một thời gian |
| Tin đã gửi vào nhóm | Cả nhóm | Không nhắc lại nữa | Không làm người đã đọc quên được |
| Giờ họp đã chốt | Cả nhóm | Giữ nguyên | Có thể bị suy ngược lý do |

Nếu nội dung đã được gửi tới nhà cung cấp mô hình bên ngoài, việc xóa còn phụ thuộc vào chính sách của họ.

### Hai lựa chọn cho người dùng

| Lựa chọn | Ultron làm gì |
|---|---|
| **Ngừng chia sẻ** | Hạ mức quyền. Nhóm không còn thấy, nhưng Ultron vẫn nhớ để giúp riêng A |
| **Quên hẳn** | Xóa cả trong bộ nhớ riêng và bộ nhớ chung |

Người dùng có thể ra lệnh theo hai cách:

1. **Nhắn trong chat riêng**, ví dụ *"Quên chuyện mình bận sáng thứ Năm đi"*. Ultron hỏi lại A chọn ngừng chia sẻ hay quên hẳn. Cách này phù hợp cho MVP.
2. **Xem danh sách Ultron đang nhớ gì về mình**, rồi đổi mức hoặc xóa từng mục. Cách này cần cho web hoặc app, vì người dùng thường không nhớ mình đã kể những gì.

### Gỡ tin nhắn khác với xóa bộ nhớ

| | Gỡ tin nhắn | Yêu cầu Ultron quên |
|---|---|---|
| Xóa ở đâu? | Màn hình chat | Bộ nhớ của Ultron |
| Ultron còn nhớ không? | Có thể vẫn nhớ | Không |
| Người khác còn thấy tin trong chat không? | Không | Có, nếu tin chưa được gỡ |

Với Telegram, bot thông thường có thể không được báo khi người dùng gỡ tin [11]. Bot kết nối với tài khoản Telegram Business thì có nhận thông báo xóa [12]. Vì vậy Ultron cần nói rõ từ đầu rằng gỡ tin chưa đủ để xóa bộ nhớ.

### Các bước xử lý khi rút lại

1. **Chặn ngay.** Thông tin không còn được dùng cho việc chung, kể cả khi việc dọn dẹp chưa xong.
2. **Tìm.** Dựa vào nguồn gốc đã lưu để biết bản tóm tắt nào dùng thông tin của A.
3. **Dọn.** Xóa bản rút gọn trong bộ nhớ chung và viết lại các bản tóm tắt liên quan.
4. **Báo riêng A.** Nêu đã xóa gì, còn gì không thu hồi được, và hỏi A có muốn thử gỡ tin Ultron đã gửi vào nhóm không.

Ultron không thông báo với nhóm rằng A vừa rút lại thông tin, vì việc đó lại gây chú ý. Những việc đã chốt trước đó, như giờ họp, được giữ nguyên. Lần xếp lịch sau, Ultron không dùng thông tin này nữa.

Rút lại phải dễ như lúc đồng ý. A không cần nêu lý do.

### Bản tóm tắt đã tạo thì sao?

Phần này trả lời câu hỏi của Phúc: bản tóm tắt cũ phải được **viết lại**, không để nguyên. Muốn làm được, mỗi bản tóm tắt phải ghi lại những nguồn đã dùng ngay từ lúc tạo. Nếu không có thông tin này, hệ thống không biết phải sửa bản nào.

### Các phương án đã cân nhắc

| Phương án | Ưu điểm | Nhược điểm |
|---|---|---|
| a. Chỉ ngừng dùng | Nhanh, dễ làm | Dữ liệu vẫn còn, có thể lộ về sau |
| b. Xóa bản gốc | Đơn giản | Thông tin vẫn nằm trong bản tóm tắt |
| **c. Xóa bản gốc và làm lại bản tóm tắt (đề xuất)** | Giảm phần còn sót | Phải lưu nguồn gốc, tốn thêm lượt gọi mô hình |

### Cơ sở tham khảo

**1. Nghiên cứu về phần thông tin còn sót sau khi xóa** [8]. Khi chỉ xóa bản gốc, khoảng 20% trường hợp vẫn khôi phục được thông tin từ bản tóm tắt. Các cách có xử lý cả bản tóm tắt đều đưa phần còn sót về 0 trong thử nghiệm này.

**2. Luật Bảo vệ dữ liệu cá nhân 2025** [9]. Theo Điều 10, yêu cầu rút lại không áp dụng cho việc xử lý đã diễn ra trước thời điểm yêu cầu. Theo Điều 14, nếu có lý do chính đáng nên không xóa được thì phải thông báo cho chủ thể dữ liệu.

**3. Hướng dẫn của Ủy ban châu Âu về GDPR** [10]. Rút lại đồng ý phải dễ như lúc đồng ý. Sau đó tổ chức phải xóa dữ liệu, trừ khi còn căn cứ pháp lý khác.

Hai nguồn pháp lý được dùng để tham khảo khi thiết kế, chưa phải đánh giá tuân thủ.

### Giới hạn

- **Không thu hồi được điều người khác đã biết.** Kể cả khi gỡ được tin, người đã đọc vẫn nhớ.
- **Bằng chứng từ dữ liệu giả lập.** Nghiên cứu [8] dùng thông tin giả được cài vào hội thoại. Phần đo việc xóa chỉ thử trên hai mô hình.
- **Viết lại bản tóm tắt có thể làm sai hoặc mất ý khác.** Cần kiểm tra lại sau khi viết.
- **Thông tin về Telegram cần thử lại bằng bot thật.** Nguồn [11] là trang góp ý, có thể đã cũ.

### Cần kiểm tra trên Hermes

- Xóa một mục bộ nhớ thì thông tin còn sót ở lịch sử chat, bản tóm tắt hoặc chỉ mục tìm kiếm không?
- Bản tóm tắt có lưu nguồn đã dùng không? Nếu không, có thể thêm vào không?
- Phiên chat đang mở có tiếp tục dùng thông tin vừa bị xóa không?

### Tài liệu tham khảo

- [8] Chen và cộng sự (2026). [Deployment-Time Memorization in Foundation-Model Agents](https://arxiv.org/html/2606.10062). Mục 2.4, 3.3 và Bảng 2.
- [9] Quốc hội (2025). [Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bao-ve-du-lieu-ca-nhan-2025-so-91-2025-QH15-625628.aspx). Điều 10 và Điều 14.
- [10] European Commission. [What if somebody withdraws their consent?](https://commission.europa.eu/law/law-topic/data-protection/rules-business-and-organisations/legal-grounds-processing-data/grounds-processing/what-if-somebody-withdraws-their-consent_en)
- [11] Telegram Bugs and Suggestions. [Allow bots to see message deletion events](https://bugs.telegram.org/?tag_ids=25).
- [12] Telegram Bot News. [Bot API 7.2](https://t.me/s/BotNews/98).
