# Tìm hiểu · Bộ nhớ (trọng tâm đối chiếu OpenClaw)

Phát · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Trang mở đầu](../README.md)

**Trạng thái:** đã cập nhật sâu hơn theo cơ chế bộ nhớ thực tế của **OpenClaw**, chờ mọi người góp ý trên PR.

## Câu hỏi nhóm đang vướng

**Mục tiêu:** Nắm được các khái niệm về bộ nhớ của trợ lý AI và cách phân biệt bộ nhớ cá nhân với bộ nhớ chung.

**Câu hỏi nghiên cứu**

1. Trợ lý AI (Agent) có những loại bộ nhớ nào và mỗi loại phục vụ mục đích gì?
2. Tiêu chí nào phân biệt thông tin thuộc bộ nhớ cá nhân với thông tin thuộc bộ nhớ chung?

**Kết quả cần đạt:** Phần tổng hợp các loại bộ nhớ, đối chiếu cơ chế thực tế của **OpenClaw** và tiêu chí phân loại đề xuất cho Ultron.

## Mình đã đọc hoặc thử gì?

- **Đối chiếu thực tế — OpenClaw (trọng tâm):**
  - Tài liệu chính thống: [Session](https://docs.openclaw.ai/concepts/session) · [Memory](https://docs.openclaw.ai/concepts/memory) · [Memory architecture](https://docs.openclaw.ai/concepts/memory-architecture) · [Builtin memory engine](https://docs.openclaw.ai/concepts/memory-builtin) · [Agent workspace](https://docs.openclaw.ai/concepts/agent-workspace) · [System prompt](https://docs.openclaw.ai/concepts/system-prompt) · [Multi-user](https://docs.openclaw.ai/concepts/multi-user) · [Multi-agent](https://docs.openclaw.ai/concepts/multi-agent).
  - Triết lý **“Files are the source of truth”**: bộ nhớ cốt lõi nằm dạng Markdown trong `~/.openclaw/workspace/`, còn SQLite search index chỉ là lớp phái sinh (xóa đi vẫn build lại được bằng `openclaw memory index`).
  - Đối chiếu thư mục thật trên máy (`C:\Users\Admin\.openclaw\workspace\`): hiện là 1 thư mục phẳng dùng chung (`AGENTS.md`, `SOUL.md`, `IDENTITY.md`, `USER.md`, `BOOTSTRAP.md`), **chưa tách thư mục hay ACL theo từng `user_id`**.
- **Video tham khảo demo hệ thống multi-tenant:**
  - **[Multi Tenant Architecture: Từ lý thuyết tới thực tế (YouTube)](https://www.youtube.com/watch?v=d57oH6mcKa0)** *(liên quan mục 05)*: Minh họa các mô hình cách ly dữ liệu đa tenant (*shared schema*, *schema-per-tenant*, *database-per-tenant*) và lỗi thường gặp như rò rỉ dữ liệu chéo giữa các nhóm.

## Mình rút ra điều gì?

### 1. Các loại bộ nhớ và mục đích — đối chiếu OpenClaw (trả lời câu hỏi 1)

| Loại bộ nhớ                                                     | Mục đích với Ultron                                                              | Cách OpenClaw triển khai                                                                                                                                                                                                                                                                       |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Ngắn hạn (Working / Session)**                           | Giữ ngữ cảnh hội thoại đang diễn ra                                           | **Live transcript** lưu ở `~/.openclaw/agents/<agentId>/agent/openclaw-agent.sqlite` *(loại trừ `/btw`, `/side`; tự redact secret; bật **Incognito** thì chỉ nằm RAM tối đa 24h hoặc đến khi restart)*. Reset theo `none` / `daily` / `idle` / `/new`. |
| **Cốt lõi / Ngữ nghĩa (Curated / Semantic)**             | Lưu sự thật bền vững, sở thích, quyết định quan trọng                     | **`USER.md`** (quy tắc `Always / Never / Prefer`, trần cứng `4.000` ký tự) và **`MEMORY.md`** (sự kiện/quyết định dài hạn). Nạp đầu phiên hợp lệ (**`MEMORY.md` không nạp trong group chat** để bảo vệ riêng tư).                         |
| **Sự kiện (Episodic)**                                     | Tra cứu lịch sử *"ai chốt gì, lúc nào"*, phục vụ **bàn giao (G2)** | **`memory/YYYY-MM-DD.md`** + transcript cũ đã archive tại `~/.openclaw/agents/<agentId>/sessions/`. Không nhồi cứng vào System Prompt; tìm khi cần qua `memory_search` / `memory_get`.                                                                                   |
| **Tri thức ngoài / Chỉ dẫn (Instructions / Procedural)** | Giữ nhân cách, quy ước, hướng dẫn thao tác                                  | **Bootstrap files** trong `/workspace` (`AGENTS.md`, `SOUL.md`, `IDENTITY.md`, `TOOLS.md`, `HEARTBEAT.md`). Trần mặc định `20.000` ký tự/file, tổng `60.000` ký tự (tắt tự nạp được bằng `contextInjection: "never"` hoặc hook `agent:bootstrap`).    |
| **Tương lai (Prospective)**                                | Lời nhắc, ý định kích hoạt theo sự kiện                                     | **Standing Intents** (mặc định tối đa 3 lần, cách nhau ≥24h, hết hạn sau 90 ngày) và **cron job** theo lịch.                                                                                                                                                            |

**4 nơi dữ liệu của 1 cuộc trò chuyện đi qua trong OpenClaw:**

```text
Chat với agent
  ├── 1. Live transcript  → ~/.openclaw/agents/<agentId>/agent/openclaw-agent.sqlite
  ├── 2. Bộ nhớ chọn lọc  → ~/.openclaw/workspace/{USER.md, MEMORY.md, memory/YYYY-MM-DD.md}
  │                         (chỉ ghi khi chắt lọc, Pre-compaction Flush hoặc cron Dreaming)
  ├── 3. Search index     → ~/.openclaw/memory/{agentId}.sqlite (sqlite-vec + FTS5)
  └── 4. Archive cũ       → ~/.openclaw/agents/<agentId>/sessions/
```

**Những cơ chế đáng học từ OpenClaw cho Ultron:**

- **Hybrid Search & xếp hạng thông minh (`memory_search`):** kết hợp vector (`sqlite-vec`) + từ khóa (`FTS5`), xếp hạng theo **độ liên quan + độ tuổi (giảm 50% trọng số sau 30 ngày) + độ quan trọng (1–10)** và **project scoping** (tag theo `git origin`, nhớ tối đa 4 dự án gần nhất).
- **Truy xuất 2 tầng:** *Lane 1 — Triggers* (chèn ẩn tối đa 3 mục từ `MEMORY.md`/`USER.md`, **không** lấy từ daily notes hay transcript để tránh dữ liệu chưa kiểm chứng) và *Lane 2 — Active Memory* (chỉ tìm sâu khi Lane 1 chưa đủ).
- **Pre-compaction Memory Flush & Dreaming:** tự ghi ý quan trọng xuống đĩa trước khi nén context; tiến trình nền **Dreaming** chắt lọc từ kho ngắn hạn lên `MEMORY.md` và ghi log ra `DREAMS.md` để người dùng duyệt.
- **Provenance chống nhiễm bẩn bộ nhớ:** gắn nhãn `origin` (`owner` / `agent` / `untrusted` / `system`). Nếu trong lượt chạy agent đọc dữ liệu mạng/người lạ, các memory ghi sau đó trong cùng lượt bị đánh dấu **`untrusted`**; xóa theo session bằng `openclaw memory forget`.

### 2. OpenClaw xử lý multi-user & bộ nhớ thế nào?

Toàn bộ dữ liệu nằm trên **1 máy chạy process `openclaw gateway` duy nhất**. Khi có nhiều người dùng, OpenClaw **không** tự tạo ACL theo từng `user_id` trên từng dòng nhớ bên trong 1 agent, mà chia làm **2 mô hình tổ chức** (cộng thêm tách nhiều Gateway nếu là nhiều tenant không tin nhau):

```text
1. Multiplayer (1 Gateway, 1 Agent)
   User A / User B / Group ──► 1 Gateway ──► 1 Agent ("main") ──► 1 workspace/ (dùng chung)

2. Multi-Agent Routing (1 Gateway, nhiều Agent — vẫn 1 process)
   User A ──┐                            ┌── agent-an   ──► workspace-an/   + agentDir riêng
   User B ──┼──► 1 Gateway (bindings) ───┼── agent-binh ──► workspace-binh/ + agentDir riêng
   Group  ──┘                            └── agent-nhom ──► workspace-nhom/ + agentDir riêng
```

- **Tách session & chống rò rỉ trong chế độ 1 Agent (Multiplayer):**
  - **`session.dmScope`:** mặc định là `"main"` (gộp mọi DM vào 1 session). Khi dùng cho nhiều người phải đổi sang `per-peer`, `per-channel-peer` *(khuyên dùng)* hoặc `per-account-channel-peer`. Group chat mặc định tách theo từng group.
  - **`MEMORY.md` chỉ nạp ở DM riêng**, **không tự nạp trong group chat / channel chung** (giảm nguy cơ lộ bí mật cá nhân, nhưng cũng làm bot trong group không có trí nhớ dài hạn chung). Lưu ý `USER.md` vẫn là file chung của workspace nếu chỉ chạy 1 agent → dễ lẫn ngữ cảnh giữa các thành viên.
  - **`memory.search.rememberAcrossConversations`:** nên **tắt** khi bật DM isolation để agent không kéo ngữ cảnh chat riêng của A sang trả lời B *(group chat vốn bị chặn cứng khỏi tìm kiếm xuyên hội thoại)*.
  - **`gateway.roles`:** phân vai trò thao tác (`owner`, `creator`, `participants`, `collaborator`...), nhưng tài liệu OpenClaw nêu rõ **1 Gateway = 1 ranh giới tin cậy (*trust boundary*)** — các vai trò này thiên về cộng tác hơn là tường lửa bảo mật cứng.
- **Tách cứng bộ nhớ trong 1 process bằng Multi-Agent Routing:**
  - Khai báo nhiều agent trong `agents.list`, mỗi agent bắt buộc có **`workspace/` riêng** (prompt & bộ nhớ Markdown) và **`agentDir/` riêng** (SQLite session & auth). Dùng **`bindings`** để định tuyến tin nhắn theo kênh/tài khoản/người gửi.
  - **Đánh đổi:** cô lập hoàn toàn bộ nhớ của A và B, nhưng hai “bộ não” tách rời nhau nên **không tự có bộ nhớ chung (*Shared Memory*)** và không tự tổng hợp thông tin chéo giữa A với B.

### 3. Tiêu chí phân biệt bộ nhớ cá nhân và bộ nhớ chung (trả lời câu hỏi 2)

**Nguyên tắc mặc định:** thông tin phát sinh ở đâu thì thuộc phạm vi đó; **chat riêng mặc định là Bộ nhớ cá nhân (*Personal Memory*)**. Một mục chỉ nên đi vào **Bộ nhớ chung (*Shared Memory*)** khi đáp ứng các tiêu chí sau:

| Tiêu chí                                | Bộ nhớ cá nhân (*Personal*)                                    | Bộ nhớ chung (*Shared*)                                                       |
| ----------------------------------------- | -------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| **Nơi phát sinh**                 | Chat 1-1 riêng với Ultron, tài khoản/kết nối cá nhân         | Kênh nhóm, tài liệu chung, biên bản họp đã chia sẻ                      |
| **Phạm vi ảnh hưởng**           | Chỉ liên quan công việc/sở thích/sinh hoạt riêng 1 người   | Quyết định, tiến độ, quy ước hoặc đầu việc nhiều người dùng chung |
| **Mức độ nhạy cảm**            | Sức khỏe, tài chính cá nhân, đời tư, bản nháp chưa chốt | Thông tin công việc đã lọc bỏ chi tiết riêng tư                         |
| **Sự đồng thuận (*consent*)** | Chưa được chủ thông tin cho phép chia sẻ                     | Đã được chủ thông tin xem trước và đồng ý                            |
| **Nhu cầu khi đổi người (G2)** | Không chuyển cho người tiếp quản                               | Cần giữ lại để người mới tiếp tục việc mà không hỏi lại            |

**Xử lý vùng xám (dữ liệu cá nhân nhưng cần cho việc chung):** ví dụ *"Sáng thứ 5 An đi khám"*:

1. **Lưu bản rút gọn đã xin phép:** *"An bận sáng thứ 5"* vào bộ nhớ chung (theo hướng mục 06 của Quân).
2. **Giữ riêng và truy vấn khi cần:** chỉ trả về kết quả cuối *"Nhóm cùng rảnh lúc 19h"* mà không sao chép giờ bận vào bộ nhớ chung (theo góp ý của Vỹ ở mục 01B và 06).

### 4. Ý nghĩa với Ultron, giới hạn của OpenClaw và câu muốn bàn

- **Khoảng trống lớn nhất của OpenClaw khi dùng cho Ultron:** OpenClaw thiết kế rất kỹ cho **1 người / 1 workspace** (không nạp `MEMORY.md` vào group chat, có *DM isolation*, *provenance* `untrusted`, *Incognito*). Tuy nhiên, **file Markdown và SQLite index vẫn gắn ở cấp `workspace/agent`**, chưa có phân quyền chi tiết (ACL) theo từng `user_id` trên từng mảnh nhớ. Nếu nhiều thành viên dùng chung 1 Ultron, nhóm vẫn phải thiết kế thêm lớp **tách `Personal` vs `Shared` + lọc quyền trước khi nạp vào LLM**.
- **Phần mình chưa chắc hoặc chưa kiểm tra được:**
  - Chưa chạy thử thực nghiệm trên OpenClaw `2026.12.22` với 2 session/tài khoản giả để xác nhận xem khi bật `rememberAcrossConversations` hoặc trong group chat, dữ liệu từ `USER.md`/`MEMORY.md`/`memory_search` có bị lọt chéo không.
  - Chi tiết thiết kế (để sau khi chốt use case): mô hình dữ liệu, xử lý thông tin mâu thuẫn, vòng đời/hết hạn và cơ chế thu hồi *derived memories*.
- **Mình muốn cả nhóm bàn:**
  1. Với thông tin cá nhân phục vụ việc chung (như lịch bận), MVP ưu tiên **lưu bản rút gọn có đồng ý** hay **giữ riêng và truy vấn khi cần**?
  2. Khi một người **rút đồng thuận hoặc bị thu hồi quyền**, các **bản tóm tắt/index trong bộ nhớ chung** đã tạo từ dữ liệu gốc (như kiểu `MEMORY.md` / `sqlite-vec`) sẽ xóa/ẩn theo hay giữ nếu đã ẩn danh? *(liên quan mục 05 của Phúc và G2/G3 của Vượng).*
  3. Nơi lưu `Personal Memory` trong MVP: tách thư mục/bảng theo user trên **máy chủ chung** hay đặt trên **thiết bị cá nhân**? *(liên quan mục 01B của Vỹ).*
