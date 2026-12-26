# Tìm hiểu · Multi-tenant, multi-user và phân quyền

Phúc phụ trách · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Trang mở đầu](../README.md)

**Trạng thái:** đã có đề xuất ban đầu, chờ góp ý trên PR.

## Câu hỏi nhóm đang vướng

1. Đồ án cần hỗ trợ multi-user, multi-tenant hay cả hai?
2. Lựa chọn đó ảnh hưởng thế nào tới độ phức tạp và phạm vi của MVP?

**Mình đề xuất hỗ trợ nhiều người dùng trong một nhóm duy nhất (multi-user, single-tenant) cho MVP**, với giả định người dùng đầu tiên là một nhóm dự án.

- **Multi-user** nghĩa là nhiều người cùng dùng Ultron. Ví dụ, sáu thành viên có thể có hội thoại, ngữ cảnh và bộ nhớ riêng. Cả nhóm cùng tra cứu những kết luận đã được chia sẻ trong một không gian làm việc chung.
- **Multi-tenant** nghĩa là nhiều đơn vị độc lập cùng dùng dịch vụ. Ví dụ, nếu mỗi nhóm đồ án là một tenant thì mỗi nhóm quản lý danh sách thành viên và bộ nhớ chung của mình. Ultron phải cách ly dữ liệu giữa các nhóm, đồng thời vẫn kiểm tra quyền của từng người trong nhóm.

## Mình đã đọc hoặc thử gì?

- [Microsoft – Tenancy Models](https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/considerations/tenancy-models#decide-which-model-to-use) nêu các yếu tố cần cân nhắc như quy mô, chi phí và khả năng vận hành. [AWS – Tenant Isolation](https://d1.awsstatic.com/whitepapers/saas-tenant-isolation-strategies.pdf#page=7) giải thích vì sao đăng nhập và phân quyền theo vai trò vẫn chưa đủ để cách ly dữ liệu giữa các tenant.
- [OpenFGA – RAG Authorization](https://openfga.dev/docs/modeling/agents/rag-authorization#post-filtering) minh họa cách kiểm tra quyền đọc từng tài liệu tìm được và loại tài liệu ngoài quyền trước khi đưa vào mô hình ngôn ngữ.
- [Shared Selective Persistent Memory](https://arxiv.org/pdf/2607.09493#page=1) nghiên cứu cách chọn thông tin hữu ích để giữ lại qua nhiều phiên. [Collaborative Memory](https://arxiv.org/html/2505.18279v1#S1) đề xuất tách bộ nhớ riêng và chung, lưu nguồn của thông tin để kiểm tra lại khi quyền thay đổi.
- [PiSAs, mục 5.3](https://arxiv.org/pdf/2607.05318#page=9) ghi nhận trợ lý dễ tiết lộ chi tiết riêng tư đi kèm thông tin hữu ích. Ví dụ giả định, một thành viên cho phép dùng trạng thái bận để xếp lịch. Ultron có thể đề xuất giờ khác mà vẫn giữ kín lý do người đó bận.

## Mình rút ra điều gì?

**Đánh đổi.** Ngay trong một nhóm, chúng ta đã có thể kiểm tra liệu Ultron có tổng hợp được thông tin từ nhiều người mà vẫn giữ kín phần riêng tư hay không. MVP sẽ chưa phục vụ nhiều tổ chức độc lập trên cùng dịch vụ. Nếu cần hỗ trợ nhiều tenant ngay, nhóm phải quản lý thành viên từng đơn vị và kiểm thử cách ly cả tài liệu, lịch sử trò chuyện lẫn bộ nhớ AI.

**Các bước mình đề xuất**

1. **Trong MVP**, cho người dùng chọn lưu riêng hoặc chia sẻ với nhóm. Ultron có thể gợi ý nội dung cần nhớ để người dùng xác nhận. Với lịch và công việc, nhóm có thể bắt đầu bằng truy vấn cơ sở dữ liệu theo quyền của người hỏi.
2. **Nếu cần hỏi đáp trên nhiều tài liệu**, thử RAG, tức là tìm phần liên quan để mô hình dựa vào đó trả lời. [AWS](https://aws.amazon.com/what-is/retrieval-augmented-generation/) giải thích cách này không đòi hỏi huấn luyện lại mô hình. [OpenAI File Search](https://developers.openai.com/api/docs/guides/tools-file-search) hỗ trợ tìm kiếm trên tệp đã tải lên. Nhóm vẫn phải xác định ai được đọc gì và kiểm tra quyền trước khi mô hình nhận nội dung.

**Phần chưa kiểm chứng.** Mình mới đọc tài liệu, chưa chạy thử. Sau khi chốt tình huống, mình đề xuất dùng hai tài khoản và một tài liệu giả để hỏi cùng một câu trước và sau khi thu hồi quyền đọc của một tài khoản. Cần kiểm tra cả câu trả lời từ bản tóm tắt cũ, rồi so sánh chi phí, thời gian tích hợp và kiến thức cần bổ sung trước khi chọn công cụ.

**Mình muốn cả nhóm bàn** xem có tình huống nào bắt buộc phải phục vụ hai tổ chức độc lập ngay trong MVP không. Trong cùng một nhóm, khi nào Ultron cần xin phép trước khi dùng thông tin riêng cho việc chung? Nếu chủ tài liệu rút quyền chia sẻ, phần tóm tắt đã lưu nên được xử lý thế nào?
