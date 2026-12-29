# 04 · Phát — Phiên, bộ nhớ và ngữ cảnh

[Đề cương chung](README.md) · [Gap Analysis](07-gap-analysis.md) · S1, S2 và S3b

**Khi B trả lời đúng việc của A, thông tin đến từ lịch sử chat, bộ nhớ, truy xuất phiên cũ hay nội dung tệp?**

Khung có thể tùy chỉnh. Ghi kết quả tại đây hoặc dẫn link tới tài liệu của bạn. Chưa có kết quả thực nghiệm trong bản này.

## Điểm bắt đầu trong Hermes v1.1.2

[gateway/session.py](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/session.py) · [agent/memory_caller_scope.py](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/agent/memory_caller_scope.py) · [agent/memory_context.py](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/agent/memory_context.py) · [agent/memory_manager.py](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/agent/memory_manager.py)

Đây là gợi ý tra cứu. Khi kết luận, dẫn đúng hàm và dòng đã đối chiếu.

## Cách khảo sát

1. Từ định danh Phúc cung cấp, tìm cách tạo khóa phiên. Khi đổi người nhưng giữ cùng gateway và profile, phần nào của khóa thay đổi?
2. Theo dấu thao tác ghi nhớ. Tách vùng lưu lịch sử, vùng lưu dài hạn, dữ liệu được chọn và dữ liệu thật sự nạp cho model. Nếu chỉ thấy câu trả lời thì ghi rõ chưa xác minh nguồn.
3. Đối chiếu B hỏi trước và sau khi đọc tệp. Ghi nhận nếu hệ thống có thể truy xuất thông tin từ nhiều nguồn. Không dùng một lần trả lời sai để kết luận rằng dữ liệu đã được cách ly.

| Lượt | Người / phiên giả | Nguồn được đọc hoặc ghi | Phạm vi theo người, profile hay instance | Bằng chứng |
|---|---|---|---|---|
| S1 · Cùng phiên | A / A1 | … | … | … |
| S1 · Phiên mới | A / A2 | … | … | … |
| S2 · Trước khi có tệp | B / B1 | … | … | … |
| S3b · Có tệp | B / B1 | … | … | … |

**Bàn giao** · Cho Phúc biết khóa nào quyết định phạm vi dữ liệu. Cho Vượng biết thông tin nào được nạp trước và sau lời gọi tool.

## Kết quả để đưa vào buổi họp

- Bản Hermes, môi trường và cấu hình liên quan …
- Kết luận có thể kiểm tra lại, mã lượt và link căn cứ …
- Điều kiện có thể làm kết quả thay đổi …
- Câu hỏi còn mở, cách thử tiếp ít tốn công nhất và ai nhận …
