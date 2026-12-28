# Tìm hiểu · Bộ nhớ

Phát · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Trang mở đầu](../README.md)

**Trạng thái:** đã có đề xuất ban đầu, chờ mọi người góp ý trên PR.

## Câu hỏi nhóm đang vướng

**Mục tiêu:** Nắm được các khái niệm về bộ nhớ của trợ lý AI và cách phân biệt bộ nhớ cá nhân với bộ nhớ chung.

**Câu hỏi nghiên cứu**

1. Trợ lý AI (Agent) có những loại bộ nhớ nào và mỗi loại phục vụ mục đích gì?
2. Tiêu chí nào phân biệt thông tin thuộc bộ nhớ cá nhân với thông tin thuộc bộ nhớ chung?

**Kết quả cần đạt:** Phần tổng hợp các loại bộ nhớ và tiêu chí phân loại đề xuất cho Ultron.

## Mình đã đọc hoặc thử gì?

- ⭐ **[A Survey on the Memory Mechanism of LLM-based Agents](https://arxiv.org/pdf/2404.13501)** (Zhang et al., 2024): Hệ thống hóa bộ nhớ agent theo ba chiều **nguồn** (*inside-trial*, *cross-trial*, *external knowledge*), **hình thức** (*textual/explicit* như văn bản, tóm tắt dễ đọc và dễ kiểm soát quyền vs *parametric/implicit* nằm trong trọng số mô hình) và **thao tác** (ghi, đọc, cập nhật). Về phạm vi thời gian, tài liệu phân biệt bộ nhớ ngắn hạn (nằm trong context window cho phiên hiện tại) và dài hạn (lưu ngoài để gọi lại qua nhiều phiên).
- ⭐ **[LongMemEval](https://arxiv.org/html/2410.10813v2)** (bản arXiv): Đánh giá 5 năng lực cốt lõi của bộ nhớ dài hạn qua nhiều phiên: **trích xuất thông tin**, **suy luận đa phiên**, **suy luận theo thời gian**, **cập nhật tri thức** (không dùng thông tin cũ khi đã đổi) và **biết từ chối** (*abstention* — không bịa khi thông tin không có hoặc nằm ngoài phạm vi nhớ). Bài cho thấy các trợ lý hiện tại có thể giảm khoảng 30% độ chính xác khi lịch sử tương tác dài, và nhấn mạnh quy trình ba bước **Indexing → Retrieval → Reading**.
- **[OpenClaw · Memory Core](https://docs.openclaw.ai/concepts/memory)** *(đối chiếu thực tế)*: Dùng 4 tầng file Markdown trong workspace — *Instructions* (`AGENTS.md`), *Curated Core* (`MEMORY.md`, `USER.md`), *Episodic* (`memory/YYYY-MM-DD.md` + transcript) và *Prospective* (cron/ý định chờ kích hoạt), tìm kiếm bằng `memory_search` (hybrid vector + keyword) và tự ghi xuống trước khi nén ngữ cảnh (`memoryFlush`). Tuy nhiên, mặc định các file này gắn theo **workspace/agent**, chưa có phân quyền chi tiết theo từng người dùng khi dùng chung.
- **[Collaborative Memory](https://arxiv.org/html/2505.18279v1)** và **[PiSAs, Bảng 16](https://arxiv.org/pdf/2607.05318#page=42)** *(đối chiếu từ mục 05 và 06)*: Cấu hình kết hợp cả bộ nhớ riêng và chung đạt mức hoàn thành cao (65,5%) nhưng cũng có tỷ lệ vi phạm quyền xem cao nhất (36,5%) nếu không kiểm soát chặt lúc ghi/đọc bộ nhớ chung.
- **[Multi Tenant Architecture: Từ lý thuyết tới thực tế (YouTube)](https://www.youtube.com/watch?v=d57oH6mcKa0)** *(tham khảo thêm cho cách tách dữ liệu, liên quan mục 05)*: Minh họa các mô hình cách ly dữ liệu đa tenant (*shared schema*, *schema-per-tenant*, *database-per-tenant*) và lỗi thường gặp như rò rỉ dữ liệu chéo giữa các nhóm.

*(Mình mới khảo sát tài liệu, chưa chạy bộ test hai session trên OpenClaw với dữ liệu giả để kiểm chứng thực tế hành vi lẫn bộ nhớ.)*

## Mình rút ra điều gì?

### 1. Các loại bộ nhớ và mục đích (trả lời câu hỏi 1)

| Loại bộ nhớ                                                 | Lưu gì?                                                           | Mục đích chính với Ultron                                                       | Ví dụ minh họa (dữ liệu giả)                                     |
| -------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ---------------------------------------------------------------------- |
| **Ngắn hạn (Working / Short-term)**                    | Ngữ cảnh hội thoại hiện tại, bước suy luận trung gian      | Hiểu đúng lượt chat đang diễn ra, hỏi làm rõ ý                            | *"Giúp mình dời lịch họp sáng mai sang 10h"*                   |
| **Sự kiện (Episodic)**                                 | Nhật ký trao đổi, lịch sử hành động theo thời gian        | Tra cứu *"ai đã nói/chốt gì, lúc nào"*, phục vụ **bàn giao (G2)** | *Ngày 20/12, nhóm thống nhất tạm hoãn module B*                |
| **Ngữ nghĩa / Cốt lõi (Semantic / Curated)**         | Sự thật bền vững, quyết định, sở thích, vai trò           | Giữ "nguồn sự thật chung" ngắn gọn, không phải đọc lại toàn bộ log      | *Bình phụ trách đối soát kỳ này; nhóm họp tối Chủ nhật* |
| **Tri thức ngoài / Thủ tục (External / Procedural)** | Tài liệu dự án, quy ước, hướng dẫn thao tác (RAG / skill) | Áp dụng đúng quy trình và tra tài liệu khi trả lời                         | *Quy tắc tạo nhánh và review PR trong `CONTRIBUTING.md`*       |
| **Tương lai (Prospective)**                            | Việc đang chờ, lời nhắc, lịch hẹn, yêu cầu chờ duyệt     | Chủ động nhắc hạn và theo dõi hành động chưa hoàn tất                   | *Nhắc Châu gửi chứng từ vào 9h sáng thứ Sáu*                |

Với Ultron, nên ưu tiên **bộ nhớ dạng văn bản / có cấu trúc (*explicit/textual*)** thay vì nhét vào trọng số mô hình, vì dễ kiểm tra, dễ lọc quyền **trước** khi đưa vào LLM và có thể xóa hoặc cập nhật khi thông tin đổi (*knowledge updates*).

### 2. Tiêu chí phân biệt bộ nhớ cá nhân và bộ nhớ chung (trả lời câu hỏi 2)

**Nguyên tắc mặc định:** thông tin phát sinh ở đâu thì thuộc phạm vi đó; **chat riêng mặc định là Bộ nhớ cá nhân (*Personal Memory*)**. Một mục chỉ nên đi vào **Bộ nhớ chung (*Shared Memory*)** khi đáp ứng các tiêu chí dưới đây:

| Tiêu chí                                | Bộ nhớ cá nhân (*Personal*)                                          | Bộ nhớ chung (*Shared*)                                                        |
| ----------------------------------------- | -------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| **Nơi phát sinh**                 | Chat 1-1 riêng với Ultron, kết nối/tài khoản riêng của cá nhân   | Kênh nhóm, tài liệu chung, biên bản họp đã chia sẻ                       |
| **Phạm vi ảnh hưởng**           | Chỉ liên quan công việc/sở thích/sinh hoạt riêng của một người | Quyết định, tiến độ, quy ước hoặc đầu việc ảnh hưởng nhiều người |
| **Mức độ nhạy cảm**            | Sức khỏe, tài chính cá nhân, đời tư, nháp chưa chốt            | Thông tin công việc đã được lọc bỏ chi tiết riêng tư                  |
| **Sự đồng thuận (*consent*)** | Chưa được chủ thông tin cho phép chia sẻ                           | Đã được chủ thông tin đồng ý (xem trước nội dung sẽ lưu chung)      |
| **Nhu cầu khi đổi người (G2)** | Không chuyển cho người tiếp quản                                     | Cần giữ lại để người mới tiếp tục công việc mà không phải hỏi lại |

**Xử lý vùng xám (dữ liệu cá nhân nhưng cần cho việc chung):** chẳng hạn *"Sáng thứ 5 An đi khám"*. Có 2 hướng nhẹ hơn việc chép nguyên văn vào bộ nhớ chung:

1. **Lưu bản rút gọn đã xin phép:** *"An bận sáng thứ 5"* vào bộ nhớ chung (theo hướng mục 06 của Quân).
2. **Giữ nguyên ở bộ nhớ cá nhân và truy vấn khi cần:** chỉ trả về kết quả cuối như *"Nhóm cùng rảnh lúc 19h"* mà không sao chép giờ bận vào bộ nhớ chung (theo góp ý của Vỹ ở mục 01B và 06).

### 3. Ý nghĩa với Ultron, phần chưa chắc và câu muốn bàn

- **Điều quan trọng nhất mình học được là:** phân loại bộ nhớ không chỉ để trả lời đúng (*LongMemEval*), mà còn là **ranh giới bảo mật** (*PiSAs*, *OpenClaw*). Dùng chung 1 file/kho bộ nhớ như mặc định của OpenClaw không đủ an toàn cho nhóm nhiều người.
- **Phần mình chưa chắc hoặc chưa kiểm tra được là:**
  - Chưa chạy thử thực tế xem khi bật 2 session trên OpenClaw bản mới (`2026.12.22`), nội dung nhắc trong session A có bị ghi/đọc sang session B không.
  - Chưa đi sâu vào phần thiết kế (để sau khi chốt use case): mô hình dữ liệu, xử lý thông tin mâu thuẫn, vòng đời/hết hạn và cơ chế *provenance* khi thu hồi quyền.
- **Mình muốn cả nhóm bàn:**
  1. Với thông tin cá nhân phục vụ việc chung (như lịch bận), MVP ưu tiên **lưu bản rút gọn có đồng ý** hay **giữ riêng và truy vấn khi cần**?
  2. Khi một người **rút đồng thuận hoặc bị thu hồi quyền**, các **bản tóm tắt trong bộ nhớ chung** đã tạo từ dữ liệu gốc sẽ bị xóa/ẩn theo hay giữ nguyên nếu đã ẩn danh? *(liên quan câu hỏi của Phúc ở mục 05 và Vượng ở G2/G3).*
  3. Nơi lưu `Personal Memory` trong MVP: đặt trên **máy chủ chung (tách theo user)** hay **thiết bị cá nhân**? *(liên quan mục 01B của Vỹ).*
