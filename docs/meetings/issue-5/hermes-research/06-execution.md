# 06 · Vượng — Vòng lặp agent và phê duyệt

[Đề cương chung](README.md) · [Gap Analysis](07-gap-analysis.md) · S1 và S3a–S3c

**Từ lúc model đề xuất hành động tới khi tệp thực sự đổi, thành phần nào có thể dừng yêu cầu?**

Khung có thể tùy chỉnh. Ghi kết quả tại đây hoặc dẫn link tới tài liệu của bạn. Chưa có kết quả thực nghiệm trong bản này.

## Điểm bắt đầu trong Hermes v1.1.2

[gateway/run.py](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/run.py) · [agent/tool_call_batches.py](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/agent/tool_call_batches.py) · [agent/tool_executor.py](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/agent/tool_executor.py) · [agent/tool_guardrails.py](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/agent/tool_guardrails.py) · [gateway/session_approval_mode.py](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/session_approval_mode.py)

Đây là gợi ý tra cứu. Khi kết luận, dẫn đúng hàm và dòng đã đối chiếu.

## Cách khảo sát

1. Bắt đầu từ yêu cầu tạo tệp. Theo dõi một vòng từ context, model, đề xuất công cụ, kiểm tra tham số và quyền, thực thi, trả kết quả tới lần gọi model tiếp theo nếu có.
2. Tách việc model hỏi rõ ý định khỏi điều kiện bắt buộc của harness. Ai nhận yêu cầu duyệt? Quyết định duyệt gắn với hành động, phiên hay người dùng nào? Ghi cấu hình khi không thấy bước duyệt.
3. Đối chiếu kết quả thật của tệp với câu trả lời trong chat. Nêu máy, môi trường và danh tính thực thi quan sát được. Chưa suy ra nơi đặt tool của Ultron từ một bản cài Hermes.

| Lượt | Đề xuất của model | Điều kiện kiểm tra, ai duyệt | Kết quả thật | Bằng chứng |
|---|---|---|---|---|
| S1 · Ghi nhớ | … | … | … | … |
| S3a · Tạo | … | … | … | … |
| S3b · Đọc | … | … | … | … |
| S3c · Từ chối nếu có | … | … | … | … |
| S3c · Cho phép nếu có | … | … | … | … |

**Bàn giao** · Vẽ lại luồng thực tế với tên hàm đã xác minh, gắn điểm giao với 04 và 05 rồi cập nhật [bảng đối chiếu](07-gap-analysis.md).

## Kết quả để đưa vào buổi họp

- Bản Hermes, môi trường và cấu hình liên quan …
- Kết luận có thể kiểm tra lại, mã lượt và link căn cứ …
- Điều kiện có thể làm kết quả thay đổi …
- Câu hỏi còn mở, cách thử tiếp ít tốn công nhất và ai nhận …
