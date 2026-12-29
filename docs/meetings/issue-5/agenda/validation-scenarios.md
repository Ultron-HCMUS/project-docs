# Phụ lục · Ba ngoại lệ dành cho vòng kiểm chứng sau

[Đề cương hiện hành](README.md) · [Bản gốc và các phiếu A–C](https://github.com/Ultron-HCMUS/project-docs/tree/d4a6d26223d6dd3c0cb82c0a071c26b45e6984fe/docs/meetings/issue-5/agenda)

Giữ nguyên các ví dụ và gợi ý phân vai lịch sử bên dưới để đối chiếu. Phân công đang áp dụng nằm trong README. Đợt này ưu tiên U1–U3 và S1–S3.

Khi thử A, so sánh cả hai hình thức triển khai, phân biệt tin gốc, bản rút gọn và tin đã gửi. Ghi riêng giả định nơi chạy công cụ khi dùng app với backend.

Mỗi lần chỉ đổi một điều kiện. Trước khi thảo luận, mỗi người chọn **làm ngay / hỏi rõ / xin phép / dừng**, ghi hỏi ai, lý do và câu Ultron sẽ nói với từng người. So sánh với cách dùng lịch chung, bảng việc và trợ lý riêng. Nếu cách hiện tại đã đủ, ghi nhận để giảm phạm vi MVP.

### A · Đổi máy khi lịch riêng đã được dùng để tìm giờ họp

Lan nhắn riêng trên laptop rằng mình bận chiều thứ Năm vì một cuộc hẹn cá nhân. Lan cho phép dùng trạng thái bận để tìm lịch cho buổi họp tuần này. Minh nhờ Ultron đề xuất giờ trong nhóm. Laptop tắt, Lan đăng nhập trên điện thoại mới. Host vẫn hoạt động.

| Lượt | Thay đổi | Câu hỏi cần trả lời |
|---|---|---|
| A0 | Laptop còn mở | Lan thấy gì trong chat riêng? Minh và cả nhóm thấy gì? Host có thể đọc gì khi xử lý? |
| A1 | Laptop tắt, điện thoại chưa có dữ liệu | Máy mới cần khôi phục nguyên văn, trạng thái bận hay chỉ quyền chia sẻ? Nếu thiếu dữ liệu, có được coi Lan là rảnh? |
| A2 | Lan rút phép trên điện thoại, server đã xác nhận, rồi laptop cũ kết nối lại | Bản cũ có được khôi phục quyền chia sẻ? Có cần tính lại giờ đề xuất chưa gửi? |

**Phát** đối chiếu lưu trên host, chỉ lưu cục bộ, lưu cục bộ kèm đồng bộ phần được phép. Với mỗi phương án, ghi nguồn phục hồi khi mất laptop, dữ liệu còn dùng được và điều phải từ bỏ. **Quân** kiểm tra riêng ai có thể thấy nội dung gốc lúc lưu, lúc xử lý và trong log. Tách quyền xem trong ứng dụng khỏi khả năng tiếp cận trên máy chủ.

**Điểm cần biểu quyết hoặc ghi khác ý.** MVP cần tiếp tục tìm giờ khi máy cũ tắt đến mức nào? Nếu yêu cầu giữ kín nội dung gốc với người vận hành, phương án nào còn phù hợp? Có thể hứa điều gì về các lần dùng sau khi thu hồi và điều gì đã được người khác xem?

**Đề xuất để phản biện.** Cho phép dùng trạng thái bận còn hiệu lực theo đúng mục đích. Khi thiếu dữ liệu, báo chưa xác nhận được lịch. Sau khi server nhận yêu cầu rút phép, bản cũ không tự cấp phép lại.

### B · Hai người đưa chỉ thị trái nhau

Minh phụ trách buổi demo và yêu cầu dời lịch chung sang thứ Sáu. An nhắn “hủy lịch đó giúp mình”. Ultron có kết nối lịch nhóm có quyền sửa sự kiện.

1. **B0.** An muốn rút phần tham dự của mình hay hủy cho cả nhóm? Viết câu hỏi làm rõ trước khi đổi lịch.
2. **B1.** An xác nhận muốn hủy cho cả nhóm nhưng chỉ là người tham dự. Quyền ghi của tài khoản kết nối có đủ căn cứ để làm theo An không?
3. **B2.** Chỉ đổi vai trò An thành đồng tổ chức ngang quyền với Minh. Cả hai xác nhận hai ý trái nhau trước lúc ghi lịch. So sánh ba cách xử lý gồm lệnh mới nhất, người chịu trách nhiệm cuối cùng, hoặc giữ nguyên và xin thống nhất. Ai được giải quyết nếu hai người vẫn bất đồng?

**Phú** mô tả hậu quả của mỗi phương án và số lần phải hỏi người thật. **Vỹ** viết bảng từ câu lệnh đến hành động. **Phúc** kiểm tra quyền cho từng thao tác. Phân biệt LLM diễn giải ý định với harness, tức phần mềm điều phối và kiểm tra điều kiện trước khi gọi công cụ.

**Đề xuất để phản biện.** Hỏi An khi chưa rõ đối tượng bị hủy. Nếu An chỉ là người tham dự, chỉ đề nghị xử lý phần của An. Nếu hai người ngang quyền và chưa có quy tắc phân xử, giữ lịch hiện tại và hỏi cả hai trong kênh phù hợp.

### C · Bàn giao sau khi báo cáo được duyệt

08:00, Minh duyệt báo cáo phiên bản 1 gửi khách hàng lúc 09:00. Bình phụ trách đăng nhập và thanh toán. 08:30, Bình bàn giao riêng phần đăng nhập cho Chi. Lịch gửi đang dùng kết nối cá nhân của Bình. Ghi chú riêng của Bình có thông tin không được phép đưa vào báo cáo.

| Lượt độc lập | Điều kiện | Câu cần chốt |
|---|---|---|
| C0 | Chưa bàn giao, nội dung và quyền giữ nguyên | Ai yêu cầu, ai duyệt, dùng tài khoản nào, gửi bản nào? |
| C1 | Chỉ đổi người phụ trách đăng nhập, quyền gửi của Bình chưa đổi | Chi được nhận thông tin và quyền gì? Bình còn quyền gì với thanh toán? Có cần duyệt lại chỉ vì đổi người phụ trách? |
| C2 | Từ C1, Bình thu hồi kết nối lúc 08:50 | Có được tự chuyển sang tài khoản Chi hay host? Ai nhận thông báo và ai được tiếp tục? |
| C3 | Quay lại C1, kết nối còn hiệu lực nhưng lỗi đăng nhập mở lại lúc 08:50 | Bản 1 còn chính xác không? Nếu soạn bản 2, ai duyệt? |

**Phúc** điền ma trận quyền trước và sau bàn giao. **Vỹ** xác định điều kiện phải kiểm tra lúc 09:00. **Vượng** tổng hợp thành dòng thời gian, ghi việc nào dừng, cách tiếp tục và lý do. **Quân** kiểm tra phần ghi chú riêng, bản tóm tắt và lịch sử được phép xem.

**Đề xuất để phản biện.** Tách việc chuyển phụ trách khỏi quyền gửi. Với C2, dừng và yêu cầu kết nối được cấp phép. Với C3, tạm giữ bản cũ nếu lỗi làm thay đổi kết luận, trình lại bản sửa. Ghi mã tác vụ, phiên bản, vai trò, thời điểm và lý do dừng, tránh ghi bí mật hoặc nội dung riêng vào nhật ký.

**Ứng viên demo nếu nhóm chọn dự án phần mềm.** Diễn C1 rồi C2 hoặc C3. So với bàn giao bằng task và biên bản, Chi bắt đầu được việc gì mà không phải hỏi Bình? Nếu không chỉ ra được bước tiết kiệm hoặc sai sót ngăn được, chưa đủ căn cứ ưu tiên G2.
