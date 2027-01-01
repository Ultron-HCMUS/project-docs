# Tìm hiểu · Bộ nhớ (CoALA & đối chiếu OpenClaw)

Phát · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Trang mở đầu](../README.md)

**Trạng thái:** bản nháp đầy đủ theo 4 phần (CoALA → Phân loại riêng/chung → Kiến trúc bộ nhớ OpenClaw → Multi-user / Multi-agent OpenClaw), chờ Phát duyệt trước khi commit.

## Câu hỏi nhóm đang vướng

1. **Trợ lý AI (Agent) có những loại bộ nhớ nào và mỗi loại phục vụ mục đích gì?**
2. **Tiêu chí nào phân biệt thông tin thuộc bộ nhớ cá nhân với thông tin thuộc bộ nhớ chung?**

## Nguồn đã đọc và đối chiếu

- **Nền tảng lý thuyết:** [CoALA — Cognitive Architectures for Language Agents](https://arxiv.org/pdf/2309.02427) (Sumers et al., 2023).
- **Tài liệu chính thống của OpenClaw:** [Session](https://docs.openclaw.ai/concepts/session) · [Memory](https://docs.openclaw.ai/concepts/memory) · [Memory architecture](https://docs.openclaw.ai/concepts/memory-architecture) · [Builtin memory engine](https://docs.openclaw.ai/concepts/memory-builtin) · [Agent workspace](https://docs.openclaw.ai/concepts/agent-workspace) · [System prompt](https://docs.openclaw.ai/concepts/system-prompt) · [Multi-user](https://docs.openclaw.ai/concepts/multi-user) · [Multi-agent](https://docs.openclaw.ai/concepts/multi-agent) · [Telegram](https://docs.openclaw.ai/channels/telegram).
- **Video tham khảo multi-tenant:** [Multi Tenant Architecture: Từ lý thuyết tới thực tế (YouTube)](https://www.youtube.com/watch?v=d57oH6mcKa0) *(liên quan mục 05)*.
- **Đối chiếu thực tế trên máy:** cấu trúc `C:\Users\Admin\.openclaw\workspace\` (`AGENTS.md`, `SOUL.md`, `IDENTITY.md`, `USER.md`, `BOOTSTRAP.md`) và cấu hình `openclaw.json` trên OpenClaw `2026.12.23` (đã ghép cặp thử 1 tài khoản Telegram).

---

## 1. Trợ lý AI có những loại bộ nhớ nào? *(dựa trên CoALA, arXiv:2309.02427)*

Vì LLM vốn **không tự lưu trạng thái (*stateless*)** giữa các lần gọi API, **CoALA** đề xuất tách bộ nhớ của language agent thành **4 mô-đun chính** (1 ngắn hạn + 3 dài hạn).

*Ví dụ xuyên suốt bảng dưới (dữ liệu giả):* **An nhờ Ultron hỗ trợ dời lịch họp và bàn giao việc đối soát cho Bình.**

| Loại bộ nhớ (CoALA)                         | Phạm vi                 | Lưu gì?                                                                                                    | Phục vụ mục đích gì?                                                                                                  | Ví dụ trong use case trên                                                                                                                                                                                                       |
| ---------------------------------------------- | ------------------------ | ------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1. Working Memory** *(ngắn hạn)*   | Trong 1 chu kỳ / phiên | Quan sát hiện tại, mục tiêu đang xử lý, đoạn hội thoại gần nhất và mảnh nhớ vừa truy xuất | Đóng vai trò "bảng nháp" (*scratchpad*) nạp trực tiếp vào LLM để suy luận cho lượt trả lời hiện tại.    | *Trong phiên đang mở, An bảo “dời họp sang tối mai” rồi hỏi lại “mấy giờ?” → nhớ ngay. **2 ngày sau mở phiên mới** → quên, trừ khi đã lưu xuống bộ nhớ dài hạn.*                          |
| **2. Episodic Memory** *(dài hạn)*   | Xuyên nhiều phiên     | Các sự kiện, trải nghiệm, chuỗi tương tác cụ thể có gắn thời gian (thành công/thất bại)    | Giúp agent nhìn lại quá khứ (*"lần trước đã thử/chốt gì?"*) để xử lý tình huống tương tự.           | *Tuần trước An đã bàn giao việc đối soát cho Bình. Tuần này mở phiên mới hỏi “hôm 20/12 ai nhận đối soát và lúc đó gặp lỗi gì?” → agent **tra lại đúng sự kiện cũ** để trả lời.* |
| **3. Semantic Memory** *(dài hạn)*   | Xuyên nhiều phiên     | Tri thức, sự thật, quy tắc, khái niệm tổng quát độc lập với từng sự kiện lẻ                  | Cung cấp nền tảng kiến thức và thông tin ổn định để suy luận (từ DB/vector store hoặc trọng số mô hình). | *Không gắn với 1 buổi họp cụ thể nào: “nhóm họp 19h Chủ nhật”, “An thích đọc tóm tắt gạch đầu dòng”. Phiên mới mở lên vẫn **nhớ sẵn các sự thật chung** này.*                          |
| **4. Procedural Memory** *(dài hạn)* | Xuyên nhiều phiên     | Kiến thức *"làm thế nào"* — prompt template, quy tắc hành xử, code/script, kỹ năng              | Quy định cách agent vận hành, chọn công cụ và thực thi các bước lặp lại.                                     | *Gặp bất kỳ yêu cầu bàn giao nào, agent đều **làm đúng các bước**: tóm tắt phần chung → lọc bỏ tin riêng → xin An duyệt rồi mới gửi cho Bình.*                                                 |

**Vòng tương tác trong CoALA (Action Space):**

- **Retrieval:** kéo thông tin liên quan từ *Episodic / Semantic / Procedural* lên *Working Memory*.
- **Reasoning:** LLM đọc *Working Memory* để suy nghĩ và lập kế hoạch.
- **Learning:** cập nhật ngược kết quả mới vào các bộ nhớ dài hạn.
- **Grounding:** gọi công cụ / tương tác với môi trường bên ngoài.

*(Lưu ý: Một số hệ thống thực tế như OpenClaw còn bổ sung thêm khái niệm **Prospective Memory** — ghi nhớ việc phải làm trong tương lai / kích hoạt theo sự kiện như cron job và Standing Intents.)*

---

## 2. Tiêu chí phân biệt Bộ nhớ cá nhân và Bộ nhớ chung

**Nguyên tắc mặc định:** thông tin phát sinh ở đâu thì thuộc phạm vi đó; **chat 1-1 riêng mặc định là Bộ nhớ cá nhân (*Personal Memory*)**. Một mục chỉ nên đưa vào **Bộ nhớ chung (*Shared Memory*)** khi đạt các tiêu chí sau:

| Tiêu chí                                | Bộ nhớ cá nhân (*Personal*)                                    | Bộ nhớ chung (*Shared*)                                                       |
| ----------------------------------------- | -------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| **Nơi phát sinh**                 | Chat 1-1 riêng với Ultron, tài khoản/kết nối cá nhân         | Kênh nhóm, tài liệu chung, biên bản họp đã chia sẻ                      |
| **Phạm vi ảnh hưởng**           | Chỉ liên quan công việc, sở thích, sinh hoạt của 1 người   | Quyết định, tiến độ, quy ước hoặc đầu việc nhiều người dùng chung |
| **Mức độ nhạy cảm**            | Sức khỏe, tài chính cá nhân, đời tư, bản nháp chưa chốt | Thông tin công việc đã lọc bỏ chi tiết riêng tư                         |
| **Sự đồng thuận (*consent*)** | Chưa được chủ thông tin cho phép chia sẻ                     | Đã được chủ thông tin xem trước nội dung và đồng ý                  |
| **Nhu cầu khi đổi người (G2)** | Không chuyển cho người tiếp quản                               | Cần giữ lại để người mới tiếp tục công việc mà không hỏi lại      |

**Xử lý vùng xám** (dữ liệu cá nhân nhưng cần cho việc chung, ví dụ *"Sáng thứ 5 An đi khám"*):

1. **Lưu bản rút gọn đã xin phép:** *"An bận sáng thứ 5"* vào bộ nhớ chung *(theo hướng mục 06 của Quân)*.
2. **Giữ riêng và truy vấn khi cần:** chỉ trả về kết quả cuối *"Nhóm cùng rảnh lúc 19h"* mà không chép giờ bận vào bộ nhớ chung *(theo góp ý của Vỹ ở mục 01B và 06)*.

---

## 3. Kiến trúc bộ nhớ của OpenClaw

Triết lý gốc của OpenClaw là **“Files are the source of truth”**: bộ nhớ cốt lõi nằm dạng file Markdown dễ đọc/sửa tay trong `~/.openclaw/workspace/`, còn SQLite search index chỉ là lớp phái sinh (xóa đi có thể tạo lại bằng `openclaw memory index`).

### 3.1 Ánh xạ CoALA sang các file và nơi lưu trữ của OpenClaw

| Khái niệm (CoALA)                                              | Thành phần trong OpenClaw                   | Đường dẫn / Cơ chế                                                                      | Ghi chú                                                                                                                                                                                                                                                          |
| ---------------------------------------------------------------- | --------------------------------------------- | --------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Working Memory**                                         | Live session transcript + context hiện tại  | `~/.openclaw/agents/<agentId>/agent/openclaw-agent.sqlite`                                  | Loại trừ `/btw`, `/side`; tự *redact* thông tin nhạy cảm (`login`, `pairing`, `/config set`). Bật **Incognito** thì chỉ nằm RAM, tự hủy sau **24h** hoặc khi restart. Reset theo `none` / `daily` / `idle` / `/new`. |
| **Procedural Memory**                                      | Bootstrap instructions & quy ước dùng tool | `AGENTS.md`, `SOUL.md`, `IDENTITY.md`, `TOOLS.md`, `BOOTSTRAP.md`, `HEARTBEAT.md` | `AGENTS.md` là file duy nhất sub-agent cũng nạp. `BOOTSTRAP.md` chạy 1 lần lúc khởi tạo rồi tự xóa. `TOOLS.md` chỉ là hướng dẫn, không cấp/chặn quyền tool.                                                                            |
| **Semantic Memory** *(Curated)*                          | `USER.md` và `MEMORY.md`                 | `~/.openclaw/workspace/USER.md`, `~/.openclaw/workspace/MEMORY.md`                        | `USER.md`: sở thích/quy tắc dạng `Always / Never / Prefer` (không ghi ngày tháng, đổi thì ghi đè). `MEMORY.md`: sự thật/quyết định bền vững, ngắn gọn.                                                                                 |
| **Episodic Memory**                                        | Daily notes & lịch sử phiên cũ            | `~/.openclaw/workspace/memory/YYYY-MM-DD.md` & `~/.openclaw/agents/<agentId>/sessions/`   | Nhật ký theo ngày và transcript đã archive. **Không nhồi cứng vào System Prompt**; truy xuất khi cần qua `memory_search` / `memory_get`.                                                                                                    |
| **Prospective Memory** *(bổ sung ngoài 4 loại CoALA)* | Standing Intents & Cron                       | Kích hoạt theo sự kiện / lịch                                                            | Standing Intents mặc định tối đa **3 lần**, cách nhau ≥**24h**, tự hết hạn sau **90 ngày**.                                                                                                                                         |

### 3.2 Bốn nơi dữ liệu của 1 cuộc trò chuyện đi qua

```text
Chat với agent (không bật Incognito)
  ├── 1. Live transcript  → ~/.openclaw/agents/<agentId>/agent/openclaw-agent.sqlite
  ├── 2. Markdown gốc     → ~/.openclaw/workspace/{USER.md, MEMORY.md, memory/YYYY-MM-DD.md}
  │                         (chỉ ghi khi agent chắt lọc, Pre-compaction Flush hoặc cron Dreaming)
  ├── 3. Search index     → ~/.openclaw/memory/{agentId}.sqlite (sqlite-vec + FTS5)
  └── 4. Archive cũ       → ~/.openclaw/agents/<agentId>/sessions/
```

### 3.3 Cách OpenClaw nạp vào System Prompt (Prompt Assembly & Bootstrap Budget)

- Khi mở session mới, OpenClaw đọc các **Bootstrap Files** ở thư mục gốc `/workspace` (bỏ qua file trống) và chèn vào mục *Workspace and Project Context* trong System Prompt để tận dụng **Prompt Caching** (ngày giờ/múi giờ/tác vụ nền biến động được gửi kèm từng lượt bên ngoài System Prompt).
- **Điều kiện nạp `MEMORY.md`:** chỉ nạp nếu nằm ở gốc workspace **và chỉ trong phiên DM chính / riêng tư** — **không nạp vào group chat / channel chung** để tránh lộ dữ liệu cá nhân.
- **Giới hạn dung lượng (Bootstrap Budget):**
  - Mặc định mỗi file (`bootstrapMaxChars`): tối đa **`20.000` ký tự** (vượt quá chỉ cắt gọn bản đưa vào prompt, file gốc trên đĩa giữ nguyên).
  - Ngoại lệ **`USER.md`**: trần cứng cố định **`4.000` ký tự**.
  - Tổng tất cả bootstrap files (`bootstrapTotalMaxChars`): tối đa **`60.000` ký tự**.
- **Tùy chỉnh / tắt tự nạp:** đổi `contextInjection` sang `"never"` (agent vẫn tự đọc bằng tool nếu cần) hoặc dùng hook `agent:bootstrap` để thêm/bớt file động.

### 3.4 Index, Ranking, Truy xuất 2 tầng & Bảo vệ bộ nhớ

- **Hybrid Search & Ranking (`memory_search`):**
  - Cắt nhỏ Markdown và index vào `~/.openclaw/memory/{agentId}.sqlite` kết hợp **Vector (`sqlite-vec`)** + **BM25 Keyword (`FTS5`)**.
  - Xếp hạng theo 3 yếu tố: **Relevance** (độ liên quan ngữ nghĩa + từ khóa), **Age / Time-decay** (trọng số giảm **50% sau mỗi 30 ngày**), và **Importance** (điểm **1–10** gắn trong comment Markdown).
  - **Project Scoping:** gắn tag dự án theo `git origin` / đường dẫn thư mục; ưu tiên ký ức thuộc repo đang làm (mỗi session nhớ tối đa **4 dự án gần nhất**).
- **Truy xuất 2 tầng:**
  - *Lane 1 — Triggers:* tự động chèn ẩn tối đa **3 mục/lượt** từ `MEMORY.md` / `USER.md` khi tin nhắn khớp từ khóa kích hoạt *(daily notes và transcript **không** đi qua trigger để tránh lọt dữ liệu chưa kiểm chứng)*.
  - *Lane 2 — Active Memory (Escalation):* nếu câu hỏi nhắc chuyện cũ mà Lane 1 chưa đủ, hệ thống tự chạy bước tìm sâu hơn trước khi trả lời.
- **Pre-compaction Memory Flush (4 bước):** khi token chạm ngưỡng → *Detection* → *Silent Flush* (ghi ý quan trọng xuống `MEMORY.md` hoặc `memory/YYYY-MM-DD.md`) → *Compaction* (nén lịch sử cũ) → *Retry* lượt trả lời.
- **Dreaming:** tiến trình nền chạy theo cron, quét kho ngắn hạn (`memory/.dreams/`), chấm điểm theo tần suất truy hồi và độ đa dạng truy vấn để đề xuất đưa lên `MEMORY.md`, ghi log ra `DREAMS.md` cho người dùng kiểm duyệt.
- **Provenance chống nhiễm bẩn bộ nhớ:** mỗi mục được gắn nhãn `origin` (`owner` / `agent` / `untrusted` / `system`). Nếu trong một lượt chạy agent đọc dữ liệu mạng/bên ngoài, các memory ghi ra sau đó trong cùng lượt bị đánh dấu **`untrusted`**; có thể xóa ký ức theo session bằng `openclaw memory forget`.

---

## 4. Chức năng Multi-user & Multi-agent của OpenClaw

Trên thực tế, **chỉ 1 máy host chạy process `openclaw gateway`**. Các thành viên khác **không cần cài OpenClaw** — chỉ tương tác qua Telegram/Discord/Slack/Web UI *(lưu ý: dù dữ liệu lưu trên máy host, nội dung vẫn **đi qua server nền tảng chat và LLM API bên ngoài** trừ khi chạy model local)*.

### 4.1 Hai luồng tổ chức trên cùng 1 process Gateway

```text
Luồng 1 · Multiplayer (1 Gateway, 1 Agent)
   User A / User B / Group ──► 1 Gateway ──► 1 Agent ("main") ──► 1 workspace/ + 1 agentDir/ (dùng chung)

Luồng 2 · Multi-Agent Routing (1 Gateway, nhiều Agent — vẫn 1 process)
   User A ──┐                            ┌── agent-an   ──► workspace-an/   + agentDir-an/
   User B ──┼──► 1 Gateway (bindings) ───┼── agent-binh ──► workspace-binh/ + agentDir-binh/
   Group  ──┘                            └── agent-nhom ──► workspace-nhom/ + agentDir-nhom/
```

| Khía cạnh                   | Luồng 1 · Multiplayer (1 Agent)                                           | Luồng 2 · Multi-Agent Routing (nhiều Agent)                                                                        |
| ----------------------------- | --------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| **Số process Gateway** | 1 process                                                                   | **Vẫn 1 process** (chỉ tách dữ liệu & định tuyến)                                                       |
| **Cấu hình chính**   | `session.dmScope`, `gateway.roles`, `channels.*`                      | `agents.list` (`id`, `workspace`, `agentDir`, `model`) + `bindings`                                       |
| **Lưu trữ bộ nhớ**  | 1 `workspace/` và 1 `openclaw-agent.sqlite` chung                      | **Tách riêng từng cặp `workspace/` và `agentDir/`** *(tuyệt đối không dùng chung `agentDir`)* |
| **Cô lập dữ liệu**  | Mức mềm: dựa vào tách session & chặn nạp `MEMORY.md` ở group chat | Mức cứng hơn giữa các agent (tách cả Markdown, SQLite, auth/model)                                             |
| **Hạn chế**           | Dễ lẫn `USER.md` / quyền tool nếu nhiều người dùng chung          | Bộ não rời nhau → **không tự có *Shared Memory*** để phối hợp chéo                                |

*(Nếu nhiều bên hoàn toàn không tin nhau — multi-tenant — tài liệu OpenClaw khuyến cáo tách hẳn **mỗi tenant 1 Gateway process/container riêng**.)*

### 4.2 Cách OpenClaw phân quyền & kiểm soát truy cập

1. **Tầng kênh vào (ví dụ Telegram):**
   - **`dmPolicy`:** mặc định `"pairing"` (người lạ nhắn DM phải được duyệt mã 8 ký tự qua `openclaw pairing list/approve --channel telegram`); ngoài ra có `allowlist`, `open`, `disabled`.
   - **`groupPolicy` / `groups`:** tách biệt với DM; hỗ trợ `requireMention: true` để bot chỉ đọc khi bị `@tag`/reply.
2. **Tầng phiên (`session.dmScope`):**
   - Mặc định `"main"` (gộp mọi DM vào 1 session — **nguy hiểm khi multi-user**).
   - Phải đổi sang `per-peer`, **`per-channel-peer`** *(khuyên dùng)* hoặc `per-account-channel-peer`. Group chat mặc định tách riêng theo từng group.
3. **Tầng bộ nhớ xuyên hội thoại:**
   - `MEMORY.md` chỉ tự nạp ở DM chính / riêng tư, không nạp trong group chat.
   - Nên tắt **`memory.search.rememberAcrossConversations`** khi bật DM isolation để tránh kéo ngữ cảnh chat riêng của A sang trả lời B *(group chat vốn bị chặn cứng khỏi tìm kiếm xuyên hội thoại)*.
4. **Tầng vai trò trong Gateway (`gateway.roles`):**
   - Phân biệt `Creator`, `Owner`, `Participants` trên mỗi session; khai báo `roles.default`, `assignments` và `definitions` với `sessions.others` (`none` / `invited` / `view` / `suggest` / `write`), `agents`, `scopes` (`operator.read`, `operator.write`, `operator.approvals`, `operator.admin`), và `sandbox` (`inherit` / `required`).
   - **Giới hạn quan trọng:** tài liệu OpenClaw nêu rõ **1 Gateway = 1 ranh giới tin cậy (*one trust domain*)**. `Owner` và các vai trò này chủ yếu phục vụ cộng tác, **không phải** ACL cứng ở cấp từng mảnh nhớ, và người host máy vẫn đọc được toàn bộ file trên ổ cứng.

---

## 5. Mô hình “mỗi dev 1 agent riêng + shared conversation” mà Ultron đang hướng đến?

Nếu mở rộng xa hơn kiểu 1 máy host dùng chung, một hướng khác là **mỗi thành viên/dev có 1 agent riêng chạy local** (nắm terminal, repo, Docker, file cá nhân), nhưng cả team **vẫn có một không gian *shared conversation* & *shared memory* chung**. Hiện trên thị trường chưa có chuẩn *all-in-one* mượt mà cho hướng này — mới có **3 hướng giải quyết từng mảnh**:

### 5.1 Ba hướng hiện có trên thị trường

#### 1. Hướng “Agent-in-the-Channel” (dùng Slack / Discord / Mattermost làm phòng chat chung)

- **Cách vận hành:** Mỗi dev tự host agent riêng (trên laptop cá nhân hoặc VPS riêng), gắn cho mỗi agent một bot account/token riêng, rồi mời tất cả người và bot vào chung một channel. Dùng `@mention` để gọi đúng agent cần hỏi và tránh spam.
- **Điểm mạnh:** Triển khai được ngay hôm nay bằng hạ tầng chat quen thuộc (kể cả với OpenClaw); mỗi dev vẫn giữ toàn quyền trên môi trường local của mình.
- **Hạn chế:** Bản thân phòng chat không tự tổng hợp thành bộ nhớ có cấu trúc cho từng agent. Nhóm vẫn phải **tự dựng lớp *shared memory*** bên ngoài (ví dụ dùng chung một Git repo chứa `ARCHITECTURE.md`, `DECISIONS.md`, `PROJECT_STATUS.md` có review qua PR, hoặc đồng bộ qua Notion / Linear).

#### 2. Hướng giao thức Agent-to-Agent (A2A) & MCP *(phi tập trung — protocol-driven)*

- **Cách vận hành:** Giữ nguyên mô hình mỗi dev tự chạy agent trên máy cá nhân, dùng 2 chuẩn mở (đều thuộc *Agentic AI Foundation* của *Linux Foundation*) tách rõ 2 chiều kết nối:
  - **MCP (Model Context Protocol — chiều dọc):** chuẩn hóa cách 1 agent kết nối với công cụ và dữ liệu local của riêng nó (terminal, local Git repo, DB, Jira API) theo mô hình Client–Server.
  - **A2A (Agent2Agent Protocol — chiều ngang):** chuẩn hóa cách các agent độc lập giao tiếp và giao việc Peer-to-Peer (trên HTTP, JSON-RPC 2.0, SSE hoặc gRPC) qua 3 thành phần cốt lõi:
    - **Agent Card (`/.well-known/agent.json`):** khai báo năng lực (*skills*), endpoint và cơ chế xác thực (OAuth 2.0, API key, mTLS).
    - **Task Lifecycle:** quản lý trạng thái công việc giữa hai agent (`submitted → in progress → waiting for input → completed / failed`).
    - **Artifacts:** kết quả đầu ra có cấu trúc (schema, code snippet, báo cáo, JSON) trả về cho agent gọi.
- **Điểm mạnh:** Rất mạnh ở môi trường local của từng dev và giữ kín nội bộ máy cá nhân (*opaque agent* — ví dụ agent Frontend gọi A2A hỏi API contract, agent Backend tự tra code local và chỉ trả đúng schema mà không lộ `.env`, code nháp hay `MEMORY.md` riêng).
- **Hạn chế — thiếu 3 tầng ứng dụng (*Application Layer*):** MCP và A2A chỉ là **tầng giao tiếp (*transport*)**, giống như có HTTP chưa tự sinh ra Slack hay Jira. Để làm việc nhóm thực thụ, team vẫn phải tự xây:
  1. **Phòng chat chung & Điều phối (*No Shared UI / Pub-Sub*):** A2A là giao tiếp 1-1 point-to-point, không có room broadcast hay UI cho con người cùng theo dõi, nhảy vào can thiệp; thiếu **Dispatcher** để định tuyến đúng agent trả lời.
  2. **Lưu trữ trạng thái chung (*No Shared Memory*):** ngữ cảnh A2A chỉ sống trong vòng đời 1 Task giữa A và B → hôm sau người thứ 3 (*C* / QA / dev mới) hỏi lại sẽ *“mù tịt”*. MCP không phải DB nên vẫn phải tự dựng kho chung (Redis / Postgres + Vector DB / Git) và tự xử lý *concurrency/locking* khi nhiều agent cùng ghi.
  3. **Quản trị & Bảo mật tập trung (*No Governance*):** A2A chỉ cung cấp **Authentication** cơ bản, thiếu **RBAC chi tiết** (ví dụ chặn agent của intern kích hoạt task deploy trên agent Tech Lead), thiếu **DLP** (ngăn nhét nhầm `.env`/token vào Artifact), thiếu **Audit log** tập trung và kiểm soát chi phí/rate-limit trên chuỗi gọi `Agent A → B → C`.

#### 3. Hướng Cloud Team Workspace *(tập trung hóa — multi-tenant SaaS)*

- **Cách vận hành:** Toàn bộ công ty/nhóm dùng chung một nền tảng SaaS trên cloud (ví dụ **Slack AI**, **Dust**, **Claude/ChatGPT Enterprise**, hoặc cloud agent như **Devin**) với 3 lớp sẵn có:
  - **Connectors & Shared Knowledge:** kết nối trực tiếp GitHub, Slack, Notion, Google Drive, Jira, Linear… để đồng bộ và đánh chỉ mục thành kho tri thức chung.
  - **Multiplayer Shared Conversation:** nhiều thành viên và nhiều agent chuyên biệt (như `@incident-bot`, `@code-reviewer`, `@docs-writer`) cùng trao đổi trong 1 thread và kế thừa ngay ngữ cảnh của nhau.
  - **Multi-tenant & Governance chuẩn Enterprise:** cô lập dữ liệu theo tenant/phòng ban (hỗ trợ cả dedicated single-tenant), **Permission-aware RAG** tích hợp SSO/SCIM (không kéo tài liệu ngoài quyền của người hỏi), kèm Audit log và kiểm soát ngân sách token tập trung.
- **Điểm mạnh:** Trải nghiệm phòng chat chung, kho tri thức chung và phân quyền doanh nghiệp rất hoàn chỉnh.
- **Hạn chế với team dev:** Mất tính **local-first** — agent trên cloud chỉ thấy dữ liệu đã đẩy lên GitHub/Slack/Cloud, không thể mở terminal trên máy cá nhân, chạy Docker cục bộ hay debug code đang viết dở chưa commit.

### 5.2 Ba rào cản lớn & hướng hội tụ (*Hybrid*)

- **3 rào cản khiến mô hình này vẫn khó:**
  - *(1)* **Ranh giới riêng tư (*Privacy Boundary*)** — ngăn agent cá nhân lôi `.env`/ghi chú riêng ra kênh chung;
  - *(2)* **Điều phối & bùng nổ token (*Dispatching*)** — tránh cả 5 agent cùng trả lời hoặc lặp vô hạn;
  - *(3)* **Đồng bộ *Shared Memory*** — xung đột khi ghi, phân quyền sửa quyết định chung và chống prompt injection chéo.
- **Xu hướng hội tụ (*Hybrid*):** giữ lớp **agent local** cho từng dev (*Personal Memory*, môi trường máy cá nhân) nối qua **MCP / A2A** lên một **lớp ứng dụng dùng chung** gồm **(1) phòng chat & *Dispatcher***, **(2) *Shared Memory* có kiểm soát**, và **(3) *Gateway* phân quyền / DLP / audit**. *(Lưu ý: đây là góc nhìn đề xuất để nhóm bàn thêm, chưa phải kiến trúc MVP đã chốt.)*

---

## 6. Đề xuất & Câu hỏi nhóm cần thảo luận

### 6.1 Đề xuất định hướng bộ nhớ & kiến trúc cho Ultron *(dựa trên mục 3–5)*

Vì Ultron hướng tới **nhiều nhóm người dùng khác nhau** (gia đình, nhóm dự án/dev, phòng ban doanh nghiệp), không thể yêu cầu mọi thành viên (như ông bà trong gia đình hay nhân sự không chuyên) tự cài agent local và tự cấu hình MCP/A2A hay Git. Dựa trên 3 hướng ở mục 5 và giới hạn của OpenClaw ở mục 4, mình đề xuất lộ trình **2 giai đoạn**:

1. **Giai đoạn MVP — Tập trung làm tốt lớp dùng chung trên 1 Ultron trung tâm (*multi-user, single-tenant*):**
   - **Lý do chọn:** Phục vụ được cả gia đình, nhóm dự án lẫn nhóm dev mà thành viên chỉ cần nhắn qua app chat / Web UI (không cần cài gì trên máy từng người), đồng thời giữ phạm vi đủ gọn để kiểm chứng bài toán cốt lõi.
   - **Giải quyết đúng khoảng trống của OpenClaw:** thay vì chọn cực *1 workspace chung phẳng* hoặc *N agent tách rời hoàn toàn*, Ultron cần tách **2 kho bộ nhớ rõ ràng trong cùng 1 hệ thống**:
     - **`Personal Memory` theo từng `user_id`** (chỉ chủ sở hữu xem được, mặc định không nạp vào group chat).
     - **`Shared Memory` của nhóm** (chỉ ghi khi từ kênh chung hoặc đã có đồng thuận xem trước của chủ thông tin).
   - **Kế thừa các cơ chế tốt của OpenClaw:** lưu bộ nhớ dạng văn bản/có cấu trúc (*explicit/textual*), lọc quyền **trước** khi nạp context vào LLM, gắn nhãn nguồn gốc (*provenance* `owner` / `untrusted`), và có cơ chế tóm tắt trước khi nén context (*Pre-compaction Flush*).

2. **Giai đoạn mở rộng — Tiến tới mô hình *Hybrid* (mục 5.2):**
   - Giữ Ultron trung tâm đóng vai trò **Application Layer dùng chung** (*Shared Conversation & Dispatcher* + *Shared Memory* có kiểm soát + *Gateway* phân quyền/DLP/audit).
   - Mở cổng **MCP / A2A** để những nhóm kỹ thuật (như nhóm dev hoặc doanh nghiệp cần xử lý dữ liệu tại chỗ) có thể kết nối thêm **agent local** trên máy cá nhân vào không gian chung mà vẫn giữ kín `.env`, code nháp và `Personal Memory` tại máy mình.

### 6.2 Câu hỏi nhóm cần thảo luận

1. **Hướng đi ưu tiên cho MVP:** Nhóm có đồng ý làm tốt **1 Ultron trung tâm** (tách `Personal` theo `user_id` + `Shared` cho nhóm) trước, rồi để cổng nối **agent local (MCP/A2A)** cho giai đoạn mở rộng không?
2. **Vùng xám giữa cá nhân và chung** *(ví dụ lịch bận)*: MVP ưu tiên **lưu bản rút gọn có đồng ý** vào `Shared Memory` *(mục 06 của Quân)* hay **giữ ở `Personal Memory` và truy vấn khi cần** *(mục 01B của Vỹ)*?
3. **Thu hồi quyền & rút đồng thuận:** Khi một thành viên rút đồng ý hoặc đổi người phụ trách (*G2/G3 của Vượng, mục 05 của Phúc*), các **bản tóm tắt và search index** đã tạo từ dữ liệu gốc sẽ bị xóa/ẩn theo hay giữ lại nếu đã ẩn danh?
4. **Nơi lưu `Personal Memory` trong MVP:** Tách theo `user_id` trên **máy chủ chung** (chấp nhận tin quản trị viên khi thử bằng dữ liệu giả) hay bắt buộc đặt trên **thiết bị cá nhân**? *(liên quan mục 01B của Vỹ).*
5. **Phần chưa kiểm chứng:** Mình mới kiểm tra cấu trúc file trên máy, đọc tài liệu và thử pairing 1 tài khoản Telegram trên OpenClaw `2026.12.23`; chưa chạy đủ kịch bản 2 tài khoản Telegram (A và B) trong DM + Group để đối chiếu thực tế xem có rò rỉ chéo từ `USER.md`/`MEMORY.md`/`memory_search` hay không.
