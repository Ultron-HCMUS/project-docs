# Tìm hiểu · Riêng tư

Quân phụ trách · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Trang mở đầu](../README.md)

**Trạng thái:** khung ban đầu, chưa có kết quả.

## Câu hỏi nhóm đang vướng

**Mục tiêu:** Xác định nguyên tắc và cơ chế cho phép Ultron khai thác thông tin cá nhân để phục vụ mục tiêu chung mà không tiết lộ trái phép.

**Câu hỏi nghiên cứu**

1. Cần tách biệt các quyền sử dụng, tiết lộ, lưu trữ và hành động trên thông tin cá nhân như thế nào?
2. Trường hợp nào cần sự đồng thuận (consent) của chủ thông tin, trường hợp nào có thể áp dụng chính sách đã thiết lập trước?
3. Thông tin có thể bị lộ gián tiếp qua suy luận (inference) từ phản hồi của hệ thống ra sao?
4. Cơ chế bảo vệ nào hiệu quả: lọc dữ liệu trước khi truy xuất, ràng buộc trong prompt hay kiểm tra đầu ra? Mức đánh đổi giữa riêng tư và tính hữu ích là gì?
5. Dùng chỉ số và bộ kiểm thử nào để đánh giá mức độ rò rỉ?

**Kết quả cần đạt:** Bộ nguyên tắc về sử dụng và chia sẻ thông tin cá nhân, kèm đề xuất phương pháp đánh giá mức độ rò rỉ.

## Mình đã đọc hoặc thử gì?

Chọn 2–4 nguồn, dẫn tới đoạn liên quan và ghi rõ điều nguồn đó xác nhận.

- […]

Nếu có thử, ghi ngắn cách thử để bạn khác có thể làm lại. Không thử thì bỏ bảng này.

| Tình huống | Dự đoán ban đầu | Kết quả thực tế | Xem lại ở đâu? |
| --- | --- | --- | --- |
| … | … | … | … |

## Mình rút ra điều gì?

- Điều quan trọng nhất mình học được là […].
- Với Ultron, điều này có nghĩa là […] vì […].
- Phần mình chưa chắc hoặc chưa kiểm tra được là […].
- Mình muốn cả nhóm bàn […].

## Tài liệu gợi ý

⭐ là nên đọc trước. Có thể thay bằng nguồn khác phù hợp hơn.

- ⭐ [Can LLMs Keep a Secret?](https://arxiv.org/html/2310.17884v2)
- ⭐ [PiSAs: Benchmarking Contextual Integrity in Multi-User Agentic Systems](https://arxiv.org/pdf/2607.05318)
- [MuPPET: Contextual Privacy in Multi-Party Conversations](https://arxiv.org/html/2606.23217)
- [CI-Work: Contextual Integrity in Enterprise LLM Agents](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/04/CI_Work_ACL.pdf)
- [Owning and Sharing: Privacy Perceptions of Smart Speaker Users](https://core.ac.uk/download/429845298.pdf)
- [Judging LLM-as-a-Judge](https://arxiv.org/html/2306.05685v4)
