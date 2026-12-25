# Tìm hiểu · Multi-tenant, multi-user và phân quyền

Phúc phụ trách · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Trang mở đầu](../README.md)

**Trạng thái:** khung ban đầu, chưa có kết quả.

## Câu hỏi nhóm đang vướng

**Cần tìm hiểu:** Xác định ai được xem gì, được nhờ Ultron làm gì. *Multi-user* là nhiều người trong cùng một nhóm. *Multi-tenant* là nhiều nhóm dùng chung hệ thống nhưng dữ liệu tách biệt hoàn toàn.

**Ví dụ:** Trưởng nhóm hỏi tiến độ của cả nhóm thì được xem. Thành viên hỏi ghi chú riêng của bạn khác thì không.

**Trả lời các câu:**

- Đồ án chỉ cần phục vụ một nhóm, hay nhiều nhóm tách biệt?
- Mỗi vai trò được xem gì và được nhờ Ultron làm gì?
- Ultron nên kiểm tra quyền lúc nào: trước khi lấy dữ liệu, trước khi trả lời, hay cả hai?

**Kết quả cần có:** Bảng gồm vai trò, thông tin được xem, việc được làm.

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

- ⭐ [Tenancy models](https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/considerations/tenancy-models) (Microsoft)
- ⭐ [RAG Authorization](https://openfga.dev/docs/modeling/agents/rag-authorization) (OpenFGA)
- [SaaS Tenant Isolation Strategies](https://docs.aws.amazon.com/whitepapers/latest/saas-tenant-isolation-strategies/saas-tenant-isolation-strategies.html) (AWS)
- [Collaborative Memory: Multi-User Memory Sharing with Dynamic Access Control](https://arxiv.org/html/2505.18279v1)
- [Shared Selective Persistent Memory for Agentic LLM Systems](https://arxiv.org/pdf/2607.09493)
