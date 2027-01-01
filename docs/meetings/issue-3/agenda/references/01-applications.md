# Tìm hiểu · Ứng dụng của trợ lý dùng chung

Phú phụ trách · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Trang mở đầu](../README.md)

**Trạng thái:** đã cập nhật theo góp ý của Vỹ, Vượng và Phúc, chờ mọi người xem lại trên PR.

## Câu hỏi nhóm đang vướng

**Mục tiêu:** Xác định miền ứng dụng và nhóm người dùng mục tiêu, nơi trợ lý đa người dùng tạo ra giá trị mà trợ lý cá nhân không đáp ứng được.

**Câu hỏi nghiên cứu**

1. Miền ứng dụng nào phù hợp nhất với đồ án: nhóm dự án, phòng ban trong doanh nghiệp hay gia đình?
2. Nghiệp vụ nào cần tổng hợp ngữ cảnh từ nhiều thành viên và không thể giải quyết bằng các trợ lý cá nhân riêng lẻ?

**Kết quả cần đạt:** Đề xuất một miền ứng dụng kèm lý do và 2–3 use case tiêu biểu.

## Mình đã đọc hoặc thử gì?

Ưu tiên hai tài liệu đầu ở cuối trang. Dẫn tới đoạn liên quan và ghi rõ điều nguồn đó xác nhận.

- **[Exploring Collaborative GenAI Agents in Synchronous Group Settings](https://arxiv.org/html/2504.14779v1)** (Johnson et al., 2025): Nghiên cứu với 25 chuyên gia trong 6 nhóm chỉ ra các công cụ GenAI hiện nay chủ yếu thiết kế cho tương tác 1-1 (cá nhân), chưa đáp ứng tốt bối cảnh làm việc nhóm. Trong khảo sát, người tham gia kỳ vọng agent phản biện ý kiến số đông; khi trợ lý cộng tác hỗ trợ đồng thời **kênh tương tác chung** và **kênh riêng tư cá nhân**, giải pháp này có thể giúp giảm ma sát xã hội khi ra quyết định, lấp khoảng trống giao tiếp và hạn chế tư duy nhóm (groupthink).
- **[Information Sharing and Team Performance: A Meta-Analysis](https://atlas.northwestern.edu/papers/information.pdf#page=6)** (Mesmer-Magnus & DeChurch, 2009): Phân tích tổng hợp trên toàn bài gồm 72 nghiên cứu (4.795 nhóm, 17.279 người); riêng ở Bảng 2 về hiệu suất nhóm (43 nghiên cứu, 2.701 nhóm), chia sẻ thông tin có tương quan thuận r = 0,37 và hệ số đã hiệu chỉnh ρ = 0,42. Sự **bất đối xứng phân bổ thông tin** và **phụ thuộc lẫn nhau về thông tin** thường cản trở nhóm khai thác thông tin riêng lẻ của từng người, trong khi cấu trúc trao đổi rõ ràng giúp cải thiện đáng kể.

## Mình rút ra điều gì?

- **Điều quan trọng nhất mình học được là:** Giá trị cốt lõi của trợ lý đa thành viên không nằm ở việc chứng minh các trợ lý cá nhân hoàn toàn không thể phối hợp với nhau, mà ở lợi thế khi **tổng hợp ngữ cảnh bất đối xứng qua một đầu mối dùng chung** (kết hợp cả kênh chung và kênh riêng tư). So với mô hình nhiều trợ lý cá nhân tự giao tiếp với nhau, dùng chung một hệ thống như Ultron mang lại 4 lợi ích rõ rệt:
  1. **Duy trì bộ nhớ và kiến thức nhóm khi nhân sự thay đổi:** Khi thành viên nghỉ hoặc chuyển giao việc, ngữ cảnh chung không bị thất lạc theo trợ lý riêng của từng cá nhân.
  2. **Tính nhất quán của thông tin và quyết định chung:** Mọi thành viên tham chiếu cùng một nguồn sự thật đã thống nhất, tránh sai lệch giữa các trợ lý riêng lẻ.
  3. **Quản lý quyền hạn và quy định chung tập trung:** Quy tắc chia sẻ thông tin và ranh giới riêng tư được áp dụng đồng bộ tại một nơi thay vì cấu hình rời rạc.
  4. **Chi phí vận hành, hiệu quả phối hợp và trải nghiệm:** Giảm vòng lặp hỏi-đáp qua lại giữa nhiều trợ lý độc lập, phản hồi trực tiếp từ ngữ cảnh đã tổng hợp.
- **Với Ultron, điều này có nghĩa là:**
  - **Định hướng sản phẩm và phạm vi thử nghiệm MVP:** Về dài hạn, Ultron vẫn là **trợ lý AI đa năng dùng chung** cho nhiều bối cảnh (gia đình, nhóm dự án, phòng ban doanh nghiệp), không đóng khung thành công cụ quản lý dự án tích hợp AI. Tuy nhiên, **Nhóm dự án nhỏ/vừa (Project Team)** (4–10 người) là môi trường phù hợp nhất để **thử nghiệm và demo cho MVP** vì có ranh giới rõ giữa việc chung và dữ liệu riêng, tần suất phối hợp cao và dễ kiểm chứng thực tế.
  - **3 use case tiêu biểu** thể hiện rõ lợi thế của trợ lý dùng chung so với nhiều trợ lý cá nhân riêng lẻ:
    1. *Điều phối lịch họp & phân công theo ngữ cảnh riêng:* Tổng hợp lịch bận và tải công việc riêng từ các thành viên để đề xuất giờ họp chung hoặc người phù hợp nhận việc, nhưng **không tiết lộ chi tiết lý do cá nhân**.
    2. *Theo dõi tiến độ & phát hiện xung đột/phụ thuộc chéo:* Tổng hợp cập nhật từ nhiều người để cảnh báo sớm khi hai thành viên làm chồng chéo hoặc một đầu việc chậm làm nghẽn phần việc khác.
    3. *Hỏi-đáp bộ nhớ chung & bàn giao ngữ cảnh:* Trả lời *"nhóm đã chốt gì, vì sao chọn phương án đó, ai đang giữ phần nào"* dựa trên lịch sử quyết định chung (chỉ trích xuất phần được phép chia sẻ), đặc biệt hữu ích khi bàn giao công việc giữa các thành viên.
- **Phần mình chưa chắc hoặc chưa kiểm tra được là:** Ranh giới cụ thể giữa thông tin cá nhân và thông tin chung trong 3 use case trên (cần đối chiếu thêm với chủ đề **Bộ nhớ** của Phát và **Riêng tư** của Quân), cũng như mức độ tự chủ của Ultron khi gợi ý phân công (liên quan chủ đề **Mức hỗ trợ** của Vỹ).
- **Mình muốn cả nhóm bàn:**
  1. Có đồng ý định hướng Ultron là trợ lý AI đa năng dùng chung, còn **Nhóm dự án (Project Team)** là phạm vi thử nghiệm và demo cho MVP không?
  2. Trong 3 use case đề xuất ở trên, nhóm có muốn chọn **use case 3 (Hỏi-đáp bộ nhớ chung & bàn giao ngữ cảnh)** kết hợp với hướng **G2 – Bàn giao công việc** ở mục 03 làm tình huống demo xuyên suốt không?

## Tài liệu gợi ý

Hai tài liệu đầu là nên đọc trước. Có thể thay bằng nguồn khác phù hợp hơn.

- [Exploring Collaborative GenAI Agents in Synchronous Group Settings](https://arxiv.org/html/2504.14779v1)
- [Information Sharing and Team Performance: A Meta-Analysis](https://atlas.northwestern.edu/papers/information.pdf)
- [Twenty-Five Years of Hidden Profiles in Group Decision Making](https://journals.sagepub.com/doi/10.1177/1088868311417243)
- [Collaborative Document Editing with Multiple Users and AI Agents](https://arxiv.org/html/2509.11826v2)
- [How Anthropic employees use Claude Tag](https://claude.com/blog/how-anthropic-employees-use-claude-tag) (nguồn của hãng)
