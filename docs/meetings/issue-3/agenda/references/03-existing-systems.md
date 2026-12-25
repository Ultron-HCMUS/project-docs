# Tìm hiểu · Hệ thống có sẵn và bảo mật

Vượng phụ trách · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Trang mở đầu](../README.md)

**Trạng thái:** khung ban đầu, chưa có kết quả.

## Câu hỏi nhóm đang vướng

**Mục tiêu:** Khảo sát các hệ thống liên quan để xác định khoảng trống mà Ultron có thể giải quyết, đồng thời nhận diện các rủi ro bảo mật.

**Câu hỏi nghiên cứu**

1. Hermes Agent, OpenClaw, ClickUp Super Agents và Claude Tag hỗ trợ đa người dùng ở mức nào, theo kiến trúc nào?
2. Các hệ thống này còn hạn chế gì về cô lập bộ nhớ, phân quyền và phối hợp nhóm?
3. Những mối đe dọa chính là gì, chẳng hạn prompt injection, đầu độc bộ nhớ (memory poisoning) và lạm dụng quyền của công cụ?
4. Nên chọn chiến lược phát triển nào: fork một dự án mã nguồn mở, tích hợp các thành phần có sẵn hay tự xây dựng phần lõi?

**Kết quả cần đạt:** Bảng so sánh các hệ thống, danh sách khoảng trống, các mối đe dọa chính và khuyến nghị về chiến lược phát triển.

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

- ⭐ OpenClaw: [Multi-user mode](https://docs.openclaw.ai/concepts/multi-user.md), [Trust model](https://docs.openclaw.ai/gateway/security/trust-model.md)
- ⭐ Hermes Agent: [báo lỗi lẫn bộ nhớ giữa người dùng](https://redirect.github.com/NousResearch/hermes-agent/issues/52900), [đề xuất tách người dùng](https://redirect.github.com/NousResearch/hermes-agent/issues/21574)
- [ClickUp Super Agent Memory](https://help.clickup.com/hc/en-us/articles/37038846655383-What-is-Memory), [Claude Tag Memory](https://claude.com/docs/claude-tag/users/memory.md), [Lobu](https://github.com/lobu-ai/lobu), [homeclaw](https://github.com/Jayphen/homeclaw)
- [Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/html/2506.08837v3)
- [Memory Injection Attacks on LLM Agents](https://arxiv.org/html/2503.03704v5)
