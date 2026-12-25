# Tìm hiểu · Bộ nhớ

Phát phụ trách · [Issue #3](https://github.com/Ultron-HCMUS/project-docs/issues/3) · [Trang mở đầu](../README.md)

**Trạng thái:** khung ban đầu, chưa có kết quả.

## Câu hỏi nhóm đang vướng

**Mục tiêu:** Đề xuất kiến trúc bộ nhớ cho hệ thống đa người dùng, gồm bộ nhớ cá nhân, bộ nhớ chung và ngữ cảnh phiên làm việc.

**Câu hỏi nghiên cứu**

1. Cần những loại bộ nhớ nào, mỗi loại lưu thông tin gì và thuộc sở hữu của ai?
2. Vòng đời của một mục bộ nhớ gồm những bước nào: ghi nhận, truy xuất, cập nhật, hết hiệu lực và xóa?
3. Khi thông tin mâu thuẫn hoặc lỗi thời, hệ thống xác định phiên bản có hiệu lực dựa trên tiêu chí nào?
4. Điều kiện nào cho phép chuyển thông tin từ bộ nhớ cá nhân sang bộ nhớ chung, và làm sao truy vết nguồn gốc (provenance)?

**Kết quả cần đạt:** Mô hình dữ liệu của bộ nhớ, sơ đồ vòng đời và nguyên tắc chuyển thông tin giữa bộ nhớ cá nhân và bộ nhớ chung.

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

- ⭐ [A Survey on the Memory Mechanism of LLM-based Agents](https://arxiv.org/pdf/2404.13501)
- ⭐ [LongMemEval](https://arxiv.org/html/2410.10813v2)
- [Memory for Autonomous LLM Agents](https://arxiv.org/html/2603.07670)
- [AIM: A Privacy-Aware Interoperable Memory Framework](https://arxiv.org/pdf/2609.12320)
