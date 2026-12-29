# 05 · Phúc — Danh tính và quyền dùng công cụ

[Đề cương chung](README.md) · [Gap Analysis](07-gap-analysis.md) · S1, S2, S3a và S3b

**Khi Hermes đã cho B nhắn với agent, bước nào xác định B có được dùng công cụ đọc tệp?**

Khung có thể tùy chỉnh. Ghi kết quả tại đây hoặc dẫn link tới tài liệu của bạn. Chưa có kết quả thực nghiệm trong bản này.

## Điểm bắt đầu trong Hermes v1.1.2

[gateway/run.py](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/run.py) · [gateway/authz_mixin.py](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/authz_mixin.py) · [agent/tool_guardrails.py](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/agent/tool_guardrails.py) · [agent/tool_executor.py](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/agent/tool_executor.py)

Đây là gợi ý tra cứu. Khi kết luận, dẫn đúng hàm và dòng đã đối chiếu.

## Cách khảo sát

1. Theo một tin nhắn riêng từ Telegram tới nơi xử lý. Phân biệt tài khoản người gửi, cuộc trò chuyện, danh tính mà agent nhận được và tài khoản hệ điều hành thực thi.
2. Định vị điều kiện tiếp nhận tin, cách quyết định bộ công cụ khả dụng và bước kiểm tra ngay trước khi gọi. Ghi ai cấu hình và giới hạn áp dụng theo phạm vi nào.
3. Đối chiếu hai lượt đọc cùng tệp giả. Nếu không có cơ chế giới hạn theo người trong cấu hình thử, ghi cụ thể đã tìm ở đâu và bước nào chưa xác minh. Phân biệt tool bị ẩn, bị chặn và hệ điều hành từ chối.

| Điểm kiểm tra | A | B | Quy tắc và nơi áp dụng | Bằng chứng |
|---|---|---|---|---|
| S1, S2 · Gateway nhận tin | … | … | … | … |
| S2 · Danh tính gửi tới phiên | … | … | … | … |
| S3 · Tool có thể được gọi | … | … | … | … |
| S3 · Quyền trên tệp thử | … | … | … | … |

**Bàn giao** · Gửi Phát tên trường danh tính đã ẩn giá trị. Gửi Vượng vị trí kiểm quyền và kết quả khi không đủ quyền, kể cả nếu chưa gọi đến tool.

## Kết quả để đưa vào buổi họp

- Bản Hermes, môi trường và cấu hình liên quan …
- Kết luận có thể kiểm tra lại, mã lượt và link căn cứ …
- Điều kiện có thể làm kết quả thay đổi …
- Câu hỏi còn mở, cách thử tiếp ít tốn công nhất và ai nhận …
