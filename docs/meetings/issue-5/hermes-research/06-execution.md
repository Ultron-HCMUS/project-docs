# 06 · Thực thi và phê duyệt

Vượng · v1.1 · 01/01/2027 · [Issue #9](https://github.com/Ultron-HCMUS/project-docs/issues/9) · [Đề cương](README.md) · [04 · Ngữ cảnh](04-memory.md) · [05 · Danh tính](05-identity.md) · [07 · Đối chiếu](07-gap-analysis.md) · [Bản HTML chuyên sâu](./06-execution.html)

## Câu hỏi nhóm đang vướng

A nhắn “Đổi hạn Authentication từ thứ Sáu sang thứ Bảy”. Từ lúc model đề xuất đến lúc tệp thay đổi, ai có thể dừng yêu cầu này? Nếu việc của B bị ảnh hưởng, A tự bấm đồng ý có đủ không?

## Mình đã đọc hoặc thử gì?

Đọc mã [Hermes v1.1.2](https://github.com/NousResearch/hermes-agent/tree/d8778557d325ba4ad5c7da02ec9717c7e7b72e66) và chạy S3c trên các hàm phê duyệt, ghi tệp thật của Hermes với dữ liệu giả. Chưa chạy model, Telegram hay hai tài khoản A/B. C là người có tên trong `approvers`.

| Tình huống | Kết quả | Tệp sau đó |
| --- | --- | --- |
| Cấu hình mặc định, B đồng ý thay A | Được chấp nhận. [Ai cũng trả lời được](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/approval_actor.py#L40-L98). | Saturday |
| `approvers: ["C"]`, A tự bấm | Vẫn được chấp nhận. | Saturday |
| Thêm `approvers_only: true` | A và B không duyệt được, C duyệt được. [B vẫn từ chối được](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/apps/docs/content/en/user-guide/security.md?plain=1#L500-L509). | Theo quyết định của C |
| Từ chối hoặc hết giờ | [Dừng trước khi gọi công cụ](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/approval/gate.py#L1498-L1524). Bấm muộn không có tác dụng. | Friday |
| Cùng thay đổi đi qua `terminal` | Quy tắc của `write_file` không áp dụng. | Chỉ kiểm tra cổng, chưa chạy lệnh |
| C đồng ý theo phiên, B gửi lời gọi y hệt | [Không hỏi lại](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/approval/gate.py#L564-L566) trong thread dùng chung. | Saturday |
| Chỉ C được duyệt, nhưng B trả lời qua API cho web/app | **Vẫn được chấp nhận.** [Hermes không xét từng người](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/apps/docs/content/en/user-guide/security.md?plain=1#L499) ở đường này. | Saturday |
| Tệp bị sửa trong lúc chờ duyệt, trên Windows | Hermes ghi đè, mất thay đổi ở giữa. | Saturday |

[12 lượt thử qua chat](./06-execution.html#s3c) · [5 lượt thử qua API](./06-execution.html#web-app) · Chạy lại bằng [probe_s3c.py](probe_s3c.py), [probe_web.py](probe_web.py) và [probe06.py](probe06.py).

## Mình rút ra điều gì?

**Hermes đủ để hỏi trước khi agent hành động, nhưng chưa đủ để biết ai trong nhóm cần đồng ý.** Harness kiểm tra lời gọi, LLM chỉ đề xuất.

- [Chọn người duyệt](./06-execution.html#ai-duyet) — Muốn người khác duyệt thay A thì cần `approvers_only: true`. A cũng không được là admin hay có tên trong danh sách.
- [Web và app](./06-execution.html#web-app) — `approvers` chỉ có tác dụng trong chat. Nếu Ultron có giao diện riêng, backend phải giữ khóa API và tự kiểm tra ai đang bấm. Đổi lại, backend chọn được người nhận thẻ.
- [Phê duyệt cũ](./06-execution.html#duyet-cu) — [Khóa phê duyệt](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/approval/tool_policy.py#L254-L287) chỉ gồm tên công cụ và đối số. Người phụ trách hoặc tệp đã đổi thì Hermes không tự hỏi lại. Đây là G3 của mình ở [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3).
- [Ranh giới bảo mật](./06-execution.html#ranh-gioi) — Hermes ghi rõ [cổng phê duyệt không phải ranh giới bảo mật](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/SECURITY.md?plain=1#L139-L146) và [mọi người đã được phép đều được tin như nhau](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/SECURITY.md?plain=1#L214-L225).

**Phần chưa kiểm chứng.** Mình chưa biết yêu cầu duyệt có tới C không khi A nhắn riêng với bot. [Mã nguồn](https://github.com/NousResearch/hermes-agent/blob/d8778557d325ba4ad5c7da02ec9717c7e7b72e66/gateway/run_turn_runner.py#L984-L993) cho thấy thẻ được gửi vào chat đang chạy. Phần API mới thử riêng, chưa chạy trong gateway đầy đủ. Lỗi ghi đè cần thử lại trên Linux và một máy Windows khác.

**Mình muốn cả nhóm bàn.** Trong [U2 của Phú](https://github.com/Ultron-HCMUS/project-docs/blob/docs/issue-5-agent-authority/docs/meetings/issue-5/agenda/references/03-core-workflows.md#u2--tiến-độ-và-phụ-thuộc), A giao trễ khiến B phải dời mốc. Mình đề xuất A tự báo hạn của A, còn mốc của B do B quyết. B im lặng thì mốc giữ nguyên, sau 24 giờ chuyển cho trưởng nhóm. [Xem từng bước và thẻ B nhận được](./06-execution.html#tinh-huong).

[Các câu hỏi cho buổi họp](./06-execution.html#thao-luan) · Tải tệp HTML và mở bằng trình duyệt để xem đầy đủ.
