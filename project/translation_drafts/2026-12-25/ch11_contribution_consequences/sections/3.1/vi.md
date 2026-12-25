<!-- locale: vi -->
<!-- source-file-sha256: 76fe8753b0aa738671ad0de4990ddcf6eb1823f5705db844407c5944aa1311b1 -->
<!-- canonical-section-sha256: dd85817788861eb1f666777017558ac41ce39251bea20234adbc17f13992bc18 -->
<!-- source-title: 3.1 Recency and Currentness -->
<!-- source-anchor: #31-recency-and-currentness -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="31-recency-and-currentness"></a>
#### 3.1 Tính gần đây và tính hiện thời

*Nói đơn giản, đóng góp cũ đã xác minh còn nói lên bao nhiêu về năng lực và độ tin cậy hiện tại? Hệ thống tự động trả lời cho mức sẵn sàng ở Câu hỏi 3. Không ai phải cân nhắc lại đóng góp thông thường bằng tay. Xem xét thủ công chỉ bắt đầu khi đóng góp bị tranh chấp. Tính gần đây không viết lại phép đo Chương Mười, và thời gian tự nó không giải quyết vi phạm chưa được xử lý.*

Tính gần đây chỉ là **đầu vào xác nhận và sẵn sàng của Câu hỏi 3**. Nó không thay đổi trường, phép đo hay mô tả nào ([Tiểu lõi 10-F §3.3 Sự kiện và phép đo giữ nguyên](subcore_10.060_standing_integration.md#33-facts-and-measurements-stay-fixed)), cũng không thay đổi Hồ sơ Trạng thái đóng góp của Chương Mười hoặc sự công nhận trong quá khứ.

Với quyết định hiện tại nhạy với lòng tin, vai trò, thẩm quyền, giám sát hoặc công nhận, hệ thống trạng thái phải **tự động** tính trọng số hiện thời cho từng đóng góp đã xác minh áp dụng. Không cần phê duyệt thủ công bổ sung cho đóng góp không bị tranh chấp khi đầu vào đã xác minh và công thức công bố (hoặc quy tắc công bố nghiêm ngặt hơn cho vai trò) cho kết quả xác định. Quy trình phải diễn ra liền mạch trừ khi đóng góp hoặc đầu vào dùng để tính trọng số bị tranh chấp, không chắc chắn hoặc cần xem xét theo [Tiểu lõi 10-F §4 Tích hợp tự động, xem xét và liên tục](subcore_10.060_standing_integration.md#4-automatic-integration-review-and-continuity).

Công thức, bảng minh họa và nội dung hồ sơ tích hợp nằm trong [Subcore 11-A — §3 Currentness Calculation](subcore_11.010_recency_competency_clearance.md#3-currentness-calculation). Các bảo đảm gồm

- **Tỷ lệ mặc định:** trừ khi có quy tắc công bố nghiêm ngặt hơn cho vai trò, trọng số hiện tại giảm một nửa mỗi mười năm, tính theo ngày trọn vẹn.
- **Từng đóng góp riêng biệt:** trọng số áp dụng riêng cho từng đóng góp. Sau 50 năm đóng góp vẫn trong hồ sơ lịch sử nhưng không cung cấp trọng số xác nhận hiện thời, và đóng góp liên tục có thể được chứng minh bằng Hồ sơ Trạng thái hiện tại.
- **Không áp dụng tính gần đây cho vi phạm chưa giải quyết:** thời gian tự nó không bao giờ sửa chữa, khắc phục, thay thế hay giải quyết vi phạm.
- **Tranh chấp giữ lại phép tính:** đóng góp bị tranh chấp giữ phép tính tự động, được bảo tồn và có thể kiểm tra trong khi xem xét tranh chấp, và hồ sơ đóng góp lịch sử không bị xóa.
- **Hiển thị trong hồ sơ tích hợp:** với mỗi đóng góp, hồ sơ nêu căn cứ và kết quả trọng số cùng mọi quy tắc nghiêm ngặt hơn đã dùng.
