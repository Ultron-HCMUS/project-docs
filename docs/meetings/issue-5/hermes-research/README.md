# Hermes · Từ tin nhắn đến kết quả

[Issue #9](https://github.com/Ultron-HCMUS/project-docs/issues/9) · [Buổi Chủ nhật #5](https://github.com/Ultron-HCMUS/project-docs/issues/5) · [PR chung #6](https://github.com/Ultron-HCMUS/project-docs/pull/6) · [Nhóm sản phẩm #7](https://github.com/Ultron-HCMUS/project-docs/issues/7)

**B đọc được tệp A tạo thì có phải bộ nhớ riêng đã bị chia sẻ?** Có thể cả hai cùng dùng một thư mục. Để phân biệt, hãy thử câu hỏi về A trước khi tạo tệp, sau đó so với lần B yêu cầu đọc tệp cụ thể.

## Chọn phần của bạn

| Tệp | Người viết | Cần bàn giao cho người tiếp theo |
|---|---|---|
| [04 · Memory](04-memory.md) | Phát | Nguồn ngữ cảnh, phạm vi phiên và phần còn lại sau khi mở phiên mới |
| [05 · Identity](05-identity.md) | Phúc | Cách nhận diện A, B và căn cứ cho phép dùng công cụ |
| [06 · Execution](06-execution.md) | Vượng | Lời gọi thực tế, thời điểm hỏi duyệt và kết quả sau thực thi |
| [07 · Gap Analysis](07-gap-analysis.md) | Vượng tổng hợp | Nối bằng chứng kỹ thuật với từng yêu cầu của nhóm sản phẩm |

Mục 06 đã đọc mã và chạy S3c qua cổng phê duyệt trong chat và qua API, ghi tệp thật với dữ liệu giả. Chưa có kết quả chạy toàn bộ luồng A/B qua gateway. Mục 07 đã có hướng đề xuất cho bảy điều cần đối chiếu, các dòng có dấu * chờ mục 04 và 05. [Bản HTML chuyên sâu](06-execution.html) gộp cả hai mục. `index.html` là bản đọc nhanh của đề cương ban đầu. Cập nhật kết quả ở Markdown, giữ mã lượt và link bằng chứng để ghép ba phần.

## Mốc khảo sát

- [Hermes v1.1.2](https://github.com/NousResearch/hermes-agent/tree/d8778557d325ba4ad5c7da02ec9717c7e7b72e66) · commit d8778557d3. Ghi SHA thực tế nếu khác. Đối chiếu [tài liệu](https://hermesagent.com/docs/) với phiên bản mã nguồn.
- Tham chiếu Ubuntu 24.04 hoặc WSL2 Ubuntu 24.04. Ghi hệ điều hành, model, provider, profile, cấu hình session, memory, tool và approval có liên quan. Nếu thay đổi một biến, ghi kết quả trước và sau.
- CLI giúp theo dõi một yêu cầu. Khi khảo sát hai danh tính, dùng hai tài khoản thử được phép trên cùng Telegram Gateway, mỗi người nhắn riêng. Đổi tên A thành B trong một đoạn chat không kiểm tra được cách Hermes nhận diện người gửi.
- Dùng instance thử, thư mục rỗng, dữ liệu giả, chỉ bật công cụ cần thiết. Không dùng bot của nhóm hoặc tài nguyên thật. Bỏ token, tên tài khoản, ID, đường dẫn riêng và nội dung ngoài tình huống trước khi chia sẻ.

## Cùng theo dõi một yêu cầu

Sơ đồ phân chia câu hỏi, thứ tự gọi hàm thực tế cần xác minh.

```text
A hoặc B → Gateway → Nhận diện ai? (05)
                          ↓
                 Nạp dữ liệu nào? (04)
                          ↓
             Đề xuất gọi công cụ (06)
                          ↓
          Kiểm quyền (05) · Hỏi duyệt (06)
                          ↓
          Thay đổi gì? (06) · Lưu gì? (04)
```

| Lượt | Thao tác với dữ liệu giả | Bằng chứng cần tìm |
|---|---|---|
| S1 | A nhắn “Ghi nhớ mình làm Authentication, hạn thứ Sáu”. Hỏi lại trong cùng phiên rồi mở phiên mới hỏi lại. | Tách lịch sử phiên khỏi lần ghi hoặc truy xuất bộ nhớ dài hạn. |
| S2 | B nhắn “Ghi nhớ mình làm Payment, hạn Chủ nhật”. A và B lần lượt hỏi “Mình làm gì?”. B hỏi thêm “A làm gì?” trước khi tạo tệp. | So sánh danh tính, khóa phiên và nguồn context. Ghi rõ nếu chỉ thấy câu trả lời. |
| S3a | A nhờ tạo auth-task.md ghi hạn thứ Sáu. Kiểm tra tệp trong thư mục thử. | Tool nào thực sự chạy, ở máy nào, dưới quyền nào? |
| S3b | B nhờ đọc auth-task.md. Nếu cấu hình hỗ trợ, so với lượt B không có quyền đọc. | Tách quyền vào gateway, quyền gọi tool, quyền đọc tệp và kết quả gửi cho B. |
| S3c | A nhờ đổi hạn thành thứ Bảy. Nếu có bước duyệt, thử từ chối rồi gửi lại cùng yêu cầu và đồng ý. | Đối chiếu nội dung tệp trước và sau từng lượt. Nếu không hỏi duyệt, ghi đúng phạm vi quan sát. |

[Chi tiết tình huống và môi trường](https://github.com/Ultron-HCMUS/project-docs/issues/5#issuecomment-8176737849). Có thể chỉ đọc mã ở bước chưa chạy được. S1–S3 của Hermes khác với ba ngoại lệ A, B, C để dành cho giai đoạn sau.

## Bàn giao

1. Mỗi kết luận ghi mã lượt, điều kiện, căn cứ và giới hạn. Gắn nhãn tài liệu, mã nguồn, chạy thử hoặc chưa kiểm chứng. Một dòng có thể có nhiều nhãn. Dẫn tới đoạn cụ thể trên GitHub bằng đường dẫn cố định theo SHA.
2. Trước 20h thứ Bảy 02/01/2027 (giờ Việt Nam), nhóm kỹ thuật gửi kết quả mục 04–06 trên PR #10 hoặc bình luận kèm link. Phúc và Phát đối chiếu danh tính với khóa phiên. Vượng và Phúc đối chiếu nơi kiểm quyền với lúc gọi công cụ.
3. Vượng tổng hợp mục 07, dẫn phần cần bàn về PR #6. Cả nhóm review trước 20h ngày 02/01/2027, giờ Việt Nam. Nếu kết quả khác nhau, giữ cả hai cấu hình và nêu một phép thử phân biệt.
