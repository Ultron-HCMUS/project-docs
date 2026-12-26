# Tìm hiểu · Ứng dụng của trợ lý dùng chung

Phú phụ trách · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Trang mở đầu](../README.md)

**Trạng thái:** đã có đề xuất ban đầu, chờ góp ý trên PR.

## Câu hỏi nhóm đang vướng

**Mục tiêu:** Xác định miền ứng dụng và nhóm người dùng mục tiêu, nơi trợ lý đa người dùng tạo ra giá trị mà trợ lý cá nhân không đáp ứng được.

**Câu hỏi nghiên cứu**

1. Miền ứng dụng nào phù hợp nhất với đồ án: nhóm dự án, phòng ban trong doanh nghiệp hay gia đình?
2. Nghiệp vụ nào cần tổng hợp ngữ cảnh từ nhiều thành viên và không thể giải quyết bằng các trợ lý cá nhân riêng lẻ?

**Kết quả cần đạt:** Đề xuất một miền ứng dụng kèm lý do và 2–3 use case tiêu biểu.

## Mình đã đọc hoặc thử gì?

Ưu tiên hai tài liệu đầu ở cuối trang. Dẫn tới đoạn liên quan và ghi rõ điều nguồn đó xác nhận.

- **[Exploring Collaborative GenAI Agents in Synchronous Group Settings](https://arxiv.org/html/2504.14779v1)** (Johnson et al., 2025): Nghiên cứu với 25 chuyên gia trong 6 nhóm chỉ ra các công cụ GenAI hiện nay chủ yếu thiết kế cho tương tác 1-1 (cá nhân), chưa đáp ứng tốt bối cảnh làm việc nhóm. Khi trợ lý cộng tác hỗ trợ đồng thời **kênh tương tác chung** và **kênh riêng tư cá nhân**, nhóm giảm ma sát xã hội khi ra quyết định, lấp khoảng trống giao tiếp và hạn chế tư duy nhóm (groupthink).
- **[Information Sharing and Team Performance: A Meta-Analysis](https://atlas.northwestern.edu/papers/information.pdf)** (Mesmer-Magnus & DeChurch, 2009): Phân tích tổng hợp 72 nghiên cứu (4.795 nhóm, 17.279 người) xác nhận chia sẻ thông tin có tương quan thuận mạnh với hiệu suất nhóm (r = 0.42), sự gắn kết và tích hợp tri thức. Đặc biệt, sự **bất đối xứng phân bổ thông tin** và **phụ thuộc lẫn nhau về thông tin** thường cản trở nhóm khai thác thông tin riêng lẻ của từng người, trong khi cấu trúc trao đổi rõ ràng giúp cải thiện đáng kể.

## Mình rút ra điều gì?

- **Điều quan trọng nhất mình học được là:** Giá trị cốt lõi của trợ lý đa thành viên không nằm ở việc thay thế hoàn toàn trợ lý cá nhân trong tác vụ riêng lẻ, mà ở khả năng **tổng hợp ngữ cảnh bất đối xứng giữa nhiều người** qua cả kênh chung lẫn kênh riêng tư, đồng thời kiểm soát thông tin nào được chia sẻ ra nhóm.
- **Với Ultron, điều này có nghĩa là:**
  - **Miền ứng dụng phù hợp nhất cho MVP là Nhóm dự án nhỏ/vừa (Project Team)** (ví dụ nhóm phát triển phần mềm hoặc nhóm đồ án 4–10 người). So với *phòng ban doanh nghiệp* (phân tầng và quy định bảo mật quá nặng cho MVP) hay *gia đình* (ranh giới riêng tư cảm tính, gắn nhiều với phần cứng/IoT ngoài đời), nhóm dự án có ranh giới rõ giữa việc chung và dữ liệu riêng, có tần suất phối hợp cao và dễ dựng kịch bản thử nghiệm/demo thực tế.
  - **3 use case tiêu biểu** mà trợ lý cá nhân riêng lẻ không tự giải quyết được:
    1. *Điều phối lịch họp & phân công theo ngữ cảnh riêng:* Tổng hợp lịch bận và tải công việc riêng từ các thành viên để đề xuất giờ họp chung hoặc người phù hợp nhận việc, nhưng **không tiết lộ chi tiết lý do cá nhân**.
    2. *Theo dõi tiến độ & phát hiện xung đột/phụ thuộc chéo:* Tổng hợp cập nhật từ nhiều người để cảnh báo sớm khi hai thành viên làm chồng chéo hoặc một đầu việc chậm làm nghẽn phần việc khác.
    3. *Hỏi-đáp bộ nhớ chung & bàn giao ngữ cảnh:* Trả lời *"nhóm đã chốt gì, vì sao chọn phương án đó, ai đang giữ phần nào"* dựa trên lịch sử quyết định chung (chỉ trích xuất phần được phép chia sẻ).
- **Phần mình chưa chắc hoặc chưa kiểm tra được là:** Ranh giới cụ thể giữa thông tin cá nhân và thông tin chung trong 3 use case trên (phần này cần đối chiếu thêm với chủ đề **Bộ nhớ** của Phát và **Riêng tư** của Quân), cũng như mức độ tự chủ của Ultron khi gợi ý phân công (liên quan chủ đề **Mức hỗ trợ** của Vỹ).
- **Mình muốn cả nhóm bàn:**
  1. Có đồng ý chọn **Nhóm dự án (Project Team)** làm miền ứng dụng trọng tâm cho MVP không?
  2. Trong 3 use case đề xuất ở trên, nhóm muốn giữ cả 3 hay chọn **1 use case nào làm trọng tâm để demo**?

## Tài liệu gợi ý

Hai tài liệu đầu là nên đọc trước. Có thể thay bằng nguồn khác phù hợp hơn.

- [Exploring Collaborative GenAI Agents in Synchronous Group Settings](https://arxiv.org/html/2504.14779v1)
- [Information Sharing and Team Performance: A Meta-Analysis](https://atlas.northwestern.edu/papers/information.pdf)
- [Twenty-Five Years of Hidden Profiles in Group Decision Making](https://journals.sagepub.com/doi/10.1177/1088868311417243)
- [Collaborative Document Editing with Multiple Users and AI Agents](https://arxiv.org/html/2509.11826v2)
- [How Anthropic employees use Claude Tag](https://claude.com/blog/how-anthropic-employees-use-claude-tag) (nguồn của hãng)
