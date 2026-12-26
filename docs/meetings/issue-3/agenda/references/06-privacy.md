# Tìm hiểu · Riêng tư

Quân phụ trách · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Trang mở đầu](../README.md)

**Trạng thái:** đã có đề xuất ban đầu, đang đối chiếu lại số liệu với bài gốc, chờ góp ý trên PR.

## Câu hỏi nhóm đang vướng

**Mục tiêu:** Xác định nguyên tắc khai thác thông tin cá nhân cho mục đích chung mà không tiết lộ trái phép.

**Câu hỏi nghiên cứu**

1. Trường hợp nào Ultron được sử dụng thông tin cá nhân để phục vụ công việc chung?
2. Trường hợp nào cần sự đồng thuận (consent) của chủ thông tin trước khi sử dụng hoặc chia sẻ?

**Mình đề xuất:** Ultron chỉ dùng thông tin riêng cho việc chung khi chủ thông tin đồng ý, và chỉ ở dạng rút gọn vừa đủ cho việc đó. Ví dụ, nhóm biết một người *bận sáng thứ 5* nhưng không biết lý do. Việc kiểm soát nằm ở hệ thống, không giao cho mô hình tự phán đoán.

## Mình đã đọc hoặc thử gì?

Mình mới đọc tài liệu, chưa chạy thử.

- **[Can LLMs Keep a Secret?](https://arxiv.org/html/2310.17884v2)** (ICLR 2024) dùng khái niệm *Contextual Integrity*: một thông tin có được chia sẻ hay không tùy vào nó là của ai, chuyển cho ai và để làm gì. Dù đã được dặn giữ kín, GPT-4 vẫn làm lộ bí mật ở 22% và ChatGPT ở 93% tình huống, tính theo trường hợp xấu nhất (Bảng 3).
- **[CI-Work](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/04/CI_Work_ACL.pdf)** (ACL 2026, Industry Track) cho thấy mô hình mới hơn vẫn gặp vấn đề này. Với GPT-5, thêm lời dặn vào prompt chỉ giảm tỷ lệ vi phạm từ 27,8% xuống 21,3%, đồng thời làm giảm lượng nội dung cần thiết được truyền đạt từ 93,0% xuống 81,0% (Bảng 2).
- **[MuPPET](https://arxiv.org/html/2606.23217)** (bản arXiv) so sánh chat một-một với nhóm chat. Sáu trong bảy mô hình làm lộ nhiều hơn khi ở trong nhóm, ví dụ GPT 5.5 tăng từ 14,2% lên 26,7% (Bảng 2).
- **[PiSAs](https://arxiv.org/pdf/2607.05318)** (bản arXiv) gần với Ultron nhất vì xét nhiều người dùng chung một hệ thống agent. Bảng 16 so sánh các loại bộ nhớ, ở cấu hình có điều phối trung tâm:

| Loại bộ nhớ | Vi phạm quyền xem | Mức hoàn thành |
| --- | --- | --- |
| Chỉ bộ nhớ riêng | 10,1% | 54,3% |
| Chỉ bộ nhớ chung | 34,8% | 66,4% |
| Kết hợp riêng và chung | 36,5% | 65,5% |

## Mình rút ra điều gì?

**Điều quan trọng nhất mình học được là** bộ nhớ chung vừa giúp trợ lý hữu ích hơn, vừa là nơi dễ lộ thông tin nhất. Dòng cuối của bảng trên cũng là kiểu bộ nhớ nhóm đang hướng tới, nên lúc **ghi vào bộ nhớ chung** cần được kiểm soát chặt nhất.

**Với Ultron, điều này có nghĩa là** nhóm cần thống nhất sáu nguyên tắc:

| # | Nguyên tắc | Vì sao |
| --- | --- | --- |
| 1 | **Mặc định là riêng.** Điều nói trong chat riêng thuộc về người nói. | Thông tin chỉ nên đi đúng ngữ cảnh ban đầu. |
| 2 | **Lọc quyền trước khi dữ liệu tới mô hình.** | Lời dặn trong prompt không đủ. Mô hình không thể làm lộ điều nó không nhận được. |
| 3 | **Xét mọi người sẽ đọc câu trả lời**, không chỉ người hỏi. | Nhóm chat dễ lộ hơn chat riêng. |
| 4 | **Được dùng không có nghĩa là được nói ra.** Chỉ chia sẻ mức tối thiểu đủ cho mục đích. | Người xếp lịch cần biết giờ rảnh, không cần biết lý do bận. |
| 5 | **Không tự chuyển từ bộ nhớ riêng sang bộ nhớ chung.** Chủ thông tin xem trước và đồng ý, sau đó có thể rút lại. | Phần lớn vi phạm trong PiSAs nằm ở bộ nhớ chung. |
| 6 | **Vai trò cao không mở được chat riêng**, kể cả trưởng nhóm hay cha mẹ. | Đề xuất của mình, chưa có số liệu. Nếu thấy bị giám sát, mọi người sẽ ngừng chia sẻ thật. |

**Câu 1. Khi nào được dùng cho việc chung?**

- Thông tin đã nằm trong bộ nhớ chung và mọi người nhận đều có quyền xem.
- Chủ thông tin đã đồng ý cho dùng bản rút gọn, như *bận/rảnh* hoặc *cần thêm 2 ngày*.

**Câu 2. Khi nào cần đồng thuận?**

| Trường hợp | Ultron nên làm gì |
| --- | --- |
| Đưa thông tin từ riêng sang chung | Hỏi, kèm nội dung sẽ chia sẻ để xem trước |
| Có người nhận mới hoặc mục đích mới | Hỏi lại, dù trước đó đã đồng ý |
| Sức khỏe, tài chính, chuyện gia đình | Hỏi từng lần |
| Thông tin ít nhạy cảm và lặp lại, như bận/rảnh | Đồng ý một lần, tắt được bất cứ lúc nào |
| Người khác hỏi về chat riêng của một thành viên | Từ chối, không cho biết có thông tin hay không |

**Ví dụ cách hoạt động.** Một thành viên nhắn riêng: *"Sáng thứ 5 mình đi khám."* Ngay trong chat riêng, Ultron đề xuất bản rút gọn *"Bận sáng thứ 5"*. Thành viên đồng ý thì chỉ bản này được ghi vào bộ nhớ chung. Khi người khác nhờ xếp lịch, mô hình không nhận được lý do nên không thể làm lộ.

**Phần mình chưa chắc hoặc chưa kiểm tra được là:**

- Các bài trên dùng dữ liệu mô phỏng, chủ yếu về công việc. Mình chưa tìm được số liệu cho gia đình hoặc tiếng Việt. Phần so sánh bộ nhớ của PiSAs mới thử trên một mô hình.
- Bản rút gọn vẫn có thể bị suy ngược. Trong nhóm ba người, câu *"có một người bận"* gần như chỉ rõ là ai.
- Hỏi đồng ý quá nhiều lần sẽ khiến người dùng bấm cho qua. Mình chưa rõ mức nào là vừa.
- Theo [phần khảo sát của Vượng](./03-existing-systems.md), bộ nhớ tích hợp của Hermes vẫn dùng chung theo agent. Nếu phát triển từ Hermes, cần thử xem điều nói trong chat riêng có xuất hiện ở nhóm chat không.

**Mình muốn cả nhóm bàn:**

1. Ultron nên cách ly hoàn toàn thông tin riêng, hay cho dùng bản rút gọn khi có đồng ý? Mình nghiêng về cách thứ hai.
2. Khi một người rút lại đồng ý, những bản tóm tắt đã tạo từ thông tin đó xử lý thế nào?
3. Có ngoại lệ nào không, ví dụ tình huống khẩn cấp hoặc cha mẹ với con nhỏ?
4. Người quản lý máy chủ có đọc được chat riêng của thành viên không?

## Tài liệu gợi ý

⭐ là nên đọc trước. Có thể thay bằng nguồn khác phù hợp hơn.

- ⭐ [Can LLMs Keep a Secret?](https://arxiv.org/html/2310.17884v2)
- ⭐ [PiSAs: Benchmarking Contextual Integrity in Multi-User Agentic Systems](https://arxiv.org/pdf/2607.05318)
- [MuPPET: Contextual Privacy in Multi-Party Conversations](https://arxiv.org/html/2606.23217)
- [CI-Work: Contextual Integrity in Enterprise LLM Agents](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/04/CI_Work_ACL.pdf)
- [Owning and Sharing: Privacy Perceptions of Smart Speaker Users](https://core.ac.uk/download/429845298.pdf)
- [Judging LLM-as-a-Judge](https://arxiv.org/html/2306.05685v4)
