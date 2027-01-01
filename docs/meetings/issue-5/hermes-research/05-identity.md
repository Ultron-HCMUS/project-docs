# 05 · Phúc — Danh tính và quyền dùng công cụ

[Đề cương chung](README.md) · [Gap Analysis](07-gap-analysis.md) · S1, S2, S3a và S3b · [Phản hồi của Vượng](https://github.com/Ultron-HCMUS/project-docs/pull/10#issuecomment-8195838507) · [Mục 06](06-execution.md)

Mốc khảo sát là [Hermes v1.1.2 tại commit d8778557d3](https://github.com/NousResearch/hermes-agent/tree/d8778557d325ba4ad5c7da02ec9717c7e7b72e66). Đã đọc mã và chạy kiểm tra ở mức hàm trên Windows, dùng dữ liệu giả trong thư mục tạm. Chưa chạy trọn lượt S3b qua Telegram.

**Câu hỏi khảo sát.** Khi B đã được phép nhắn với bot, điều gì quyết định B có công cụ đọc tệp và lời gọi có được chạy?

## Đọc mã

### Ai đang gửi yêu cầu?

Adapter Telegram lấy ID người gửi và ID cuộc trò chuyện ở hai trường riêng. Gateway dùng danh tính để xét quyền vào bot. Với chat riêng, khóa phiên ưu tiên chat ID. Vì vậy, A và B có thể dùng hai phiên riêng trong khi vẫn đi qua cùng một bot và runtime profile.

[Tạo sự kiện Telegram](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/plugins/platforms/telegram/adapter.py#L6423-L6464) · [Quyền vào bot](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/authz_mixin.py#L944-L1014) · [Tạo khóa phiên](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/session.py#L752-L798)

### A và B mặc định có cùng quyền dùng tool không?

**Có cùng danh sách tool ở lớp cấu hình đang xét nếu cả hai đi qua cùng nền tảng Telegram, cùng runtime profile và cùng cấu hình hiệu lực.** Gateway chọn toolset theo nền tảng từ cấu hình của lượt. Có điểm mở rộng cho adapter thay toolset theo nguồn. Trong adapter Telegram đã đọc, mình chưa thấy override riêng theo ID người gửi. Quy tắc `approvals.tools` so khớp **tên tool và đối số** trong cấu hình đang hiệu lực. Với cùng cấu hình và cùng đối số, kết quả của riêng quy tắc đó giống nhau.

Kết luận này áp dụng cho toolset và `approvals.tools`. Một lời gọi thực tế còn đi qua các bước kiểm tra phạm vi, plugin và guardrail. Nếu đã thực thi, quyền đọc tệp phụ thuộc vào backend và quyền của tài khoản mở tệp. Vì vậy, cùng toolset chỉ xác nhận hai bên đều có thể được cung cấp cùng công cụ.

[Chọn toolset và override](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/run_turn.py#L389-L412) · [Mặc định của adapter](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/platforms/base.py#L4532-L4535) · [So khớp chính sách](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/approval/tool_policy.py#L186-L213) · [Kiểm tra trước dispatch](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/agent/tool_executor.py#L679-L725)

### `profile_routes` theo `user_id` thay đổi gì?

Khi Gateway bật `multiplex_profiles`, quản trị viên có thể khai báo route theo ID người gửi và bot tiếp nhận. Các điều kiện trong một route phải cùng khớp. Gateway xác nhận runtime profile đích đang được phục vụ trước khi chọn nó. Lượt chạy diễn ra trong phạm vi profile đã chọn và lấy toolset từ cấu hình hiệu lực của lượt đó. **Nếu A và B được định tuyến vào hai profile có toolset hoặc chính sách khác nhau thì các tool hoặc quy tắc cho phép của họ có thể khác nhau.** Route là cơ chế chọn profile. Quyền vào bot vẫn được xét theo profile của bot tiếp nhận, còn quyền trên tệp phụ thuộc vào cấu hình thực thi.

[Khớp ID người gửi và bot](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/profile_routing.py#L63-L108) · [Điều kiện multiplex và profile đang phục vụ](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/run.py#L3765-L3815) · [Phạm vi chạy và cấu hình toolset](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/run_turn.py#L769-L795) · [Xét quyền theo bot tiếp nhận](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/run.py#L3434-L3444)

## Chạy thử cục bộ

| Kiểm tra | Kết quả |
| --- | --- |
| Hai DM giả lập dùng chung cấu hình Telegram | **PASS** · Khóa phiên khác nhau. Toolset giống nhau và có `read_file`. |
| Route theo ID giả của B | **PASS** · Hàm khớp route chọn `default` cho A và profile `b` cho B. Truyền riêng cấu hình của từng profile vào hàm chọn toolset. Profile A có `read_file`, profile B đã cấu hình toolset rỗng. |
| Quy tắc `approvals.tools` chặn `read_file` | **PASS** · Hàm đánh giá với cấu hình thử trả `deny` và hàm policy trả thông báo `BLOCKED`. Bài thử dừng ở lớp policy. Mã `tool_policy_block` là nhãn ở executor theo tài liệu đọc mã. |
| Đọc tệp mẫu | **PASS** · Gọi trực tiếp `read_file` trả đúng nội dung của tệp giả trong thư mục tạm. |

Lệnh chạy lại từ gốc repo `project-docs` trong PowerShell với bản Hermes cài trên Windows. Script [`kiem-tra-05.py`](kiem-tra-05.py) kiểm tra commit, tạo một Hermes home tạm và chỉ dùng danh tính giả:

```powershell
$ultronHermesRoot = Join-Path $env:LOCALAPPDATA 'hermes'
$ultronHermesCheckout = Join-Path $ultronHermesRoot 'hermes-agent'
$ultronRuntimeCfg = rg --files --hidden --no-ignore -g pyvenv.cfg (Join-Path $ultronHermesRoot 'installs') |
    Where-Object { $_ -match '\\environments\\.*\\venv\\pyvenv.cfg$' } |
    ForEach-Object { Get-Item -LiteralPath $_ } |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 1
if (-not $ultronRuntimeCfg) { throw 'Hermes managed runtime not found.' }
$ultronPython = Join-Path $ultronRuntimeCfg.DirectoryName 'Scripts\python.exe'
$env:PYTHONDONTWRITEBYTECODE = '1'
& $ultronPython -u '.\docs\meetings\issue-5\hermes-research\kiem-tra-05.py' --checkout $ultronHermesCheckout
```

## S3b · Phân loại lượt của B và bàn giao cho mục 06

| Trường hợp | Bằng chứng cần ghi ở lượt thật |
| --- | --- |
| **Tool không khả dụng** | Danh sách công cụ của lượt B thiếu `read_file`. Đối chiếu profile đích và cấu hình toolset. |
| **Lời gọi bị chặn trước khi chạy** | Có đề xuất gọi `read_file`, executor dừng trước dispatch. Ghi mã quan sát được, chẳng hạn `tool_scope_block`, `plugin_block` hoặc `tool_policy_block`. Nếu có bước chờ duyệt, ghi trạng thái và ai duyệt. |
| **Tool đã chạy** | Có dấu hiệu dispatch. Ghi backend thực thi, nội dung hoặc lỗi trả về, và phản hồi B thực sự nhận. Lỗi do backend trả về khi đọc cũng thuộc trường hợp này. |

**S3b qua Telegram hiện chưa phân loại được.** Chưa có lượt B nhắn bot để theo dấu từ xác thực, route, model đề xuất tool, executor và backend tới phản hồi Telegram. Ba trường hợp trên đã được minh họa ở những lớp riêng bằng mã hoặc kiểm tra cục bộ. Chúng chưa phải ba kết quả của một lượt Gateway chạy thật.

- **Phát, mục 04.** Đối chiếu `source.user_id`, `chat_id`, runtime profile và khóa phiên khi xác định nguồn ngữ cảnh. Dùng bí danh A và B trong báo cáo.
- **Vượng, mục 06–07.** Ghi ranh giới S3b bằng bằng chứng từ lượt chạy. Cho Gap Analysis, có thể dùng cấu hình theo profile để phân biệt nhóm công cụ. Quyền B trên đúng bản bàn giao hoặc tệp của A vẫn cần xác định riêng theo yêu cầu Ultron.
