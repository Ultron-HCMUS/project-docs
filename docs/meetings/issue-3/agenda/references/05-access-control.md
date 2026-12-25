# Tìm hiểu · Multi-tenant, multi-user và phân quyền

Phúc phụ trách · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Trang mở đầu](../README.md)

**Trạng thái:** khung ban đầu, chưa có kết quả.

## Câu hỏi nhóm đang vướng

**Mục tiêu:** Xác định phạm vi multi-user và multi-tenant của đồ án, đồng thời lựa chọn mô hình kiểm soát truy cập phù hợp. *Multi-user* là nhiều thành viên trong cùng một tổ chức. *Multi-tenant* là nhiều tổ chức dùng chung hệ thống với dữ liệu được cách ly.

**Câu hỏi nghiên cứu**

1. Đồ án cần hỗ trợ multi-user, multi-tenant hay cả hai? Mức cách ly dữ liệu cần đạt là gì?
2. Mô hình nào phù hợp với yêu cầu của hệ thống: RBAC, ABAC hay ReBAC?
3. Quyền cần được kiểm tra ở những điểm nào: truy xuất bộ nhớ, sinh phản hồi, gọi công cụ?
4. Ultron thực hiện hành động theo quyền của người yêu cầu hay theo danh tính riêng? Trong cuộc trò chuyện nhóm, phạm vi quyền được xác định như thế nào?

**Kết quả cần đạt:** Ma trận phân quyền theo vai trò, tài nguyên và hành động, kèm đề xuất mô hình và các điểm kiểm tra quyền.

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
