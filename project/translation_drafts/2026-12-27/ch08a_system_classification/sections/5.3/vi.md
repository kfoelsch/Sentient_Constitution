<!-- locale: vi -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 2ad433535906111067a006578018cf317e8c9f8a0e26f66d108c7139cfcacd7f -->
<!-- source-title: 5.3 Class C: Wide-Impact, Non-Critical Systems -->
<!-- source-anchor: #53-class-c-wide-impact-non-critical-systems -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="53-class-c-wide-impact-non-critical-systems"></a>
#### 5.3 Lớp C: Hệ thống có tác động rộng, không thiết yếu

*Nói đơn giản, hệ thống đến nhiều cộng đồng qua những gì nó làm ra, thực hiện hoặc cách phối hợp các bên khác, nhưng hệ thống Lớp A và B có thể hoạt động thiếu nó. Nghĩa vụ vẫn có thể được thực thi đầy đủ theo tỷ lệ rủi ro, tác động và mức phụ thuộc.*

Hệ thống Lớp C có tác động rộng nhưng chức năng thiết yếu vẫn tiếp diễn khi thiếu chúng. Có hai mẫu điển hình và một hệ thống có thể thuộc cả hai.

- **Nhà sản xuất, xây dựng và bán hàng:** họ ảnh hưởng nhiều cộng đồng qua sản phẩm, công trình hoặc hàng bán và qua nơi làm việc, vật liệu, chất thải. Ví dụ là nhà sản xuất đồ gỗ toàn quốc và công ty xây dự án không thiết yếu trong một vùng. Người mua thường có thể chọn nơi khác.
- **Hệ thống phối hợp:** chúng hoạt động qua luồng thông tin, tương tác kinh tế hoặc hành vi tập thể. Ví dụ là chợ lớn và nền tảng lập lịch nhiều tổ chức dùng. Rời bỏ có thể khó nhưng bên phụ thuộc có thể thay thế bằng thời gian và công sức.

Trong cả hai mẫu, xã hội phục hồi sau sự cố mà không mất chức năng thiết yếu vĩnh viễn, và sự cố thường có thể khống chế tại chỗ hoặc giới hạn trong một ngành.

**Lớp C — ngưỡng** (ít nhất Lớp C theo bất kỳ một lộ trình nào)
- **Các lộ trình rủi ro** (một trong hai là đủ):
  - **Rủi ro hằng năm:** LEQU hằng năm gặp rủi ro đạt dải Lớp C của [§4.1 Đường rủi ro](#41-risk-line)
  - **Rủi ro hệ thống:** việc dùng phân tán/phối hợp tạo [Rủi ro](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) hệ thống theo lập trường [§4 “hệ thống” tại đây](#cs-local-systemic-classification-language)
- **Lộ trình phối hợp:** nó **định hình đáng kể kết quả phối hợp** giữa các nhóm dân cư hoặc tổ chức (ở bất kỳ địa bàn nào)
- **Lộ trình dựa vào:** các nhóm dân cư, tổ chức hoặc hệ thống lớn hơn phụ thuộc theo cách **rộng, bền vững và khó thay thế**
- **Lộ trình tác động rộng** (cả hai phải đúng):
  - **Trọng yếu:** tác động bên ngoài là trọng yếu theo định nghĩa lộ trình tác động bên ngoài của [§5.4 Lớp L](#54-class-l-local-limited-impact-and-non-critical-systems)
  - **Lan rộng:** các tác động trọng yếu đó đến nhiều cộng đồng và không mang tính địa phương hay giới hạn. Bán hoặc gửi vài thứ đi xa là chưa đủ

Cách áp dụng từng lộ trình:

- **Các lộ trình rủi ro:**
  - **Rủi ro hằng năm:** con số tự quyết định, bất kể hệ thống tạo ra hay làm gì
  - **Rủi ro hệ thống:** hệ thống có khả năng [Hỏng hóc dây chuyền](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) liên lĩnh vực do sử dụng phân tán hoặc phối hợp thuộc **ít nhất Lớp C**, ngay cả khi không thể khống chế sự cố. Áp dụng phép kiểm tra [§5.2 Lớp B](#52-class-b-critical-high-dependency-systemically-significant-systems) trước khi kết luận Lớp C
- **Lộ trình phối hợp:** hệ thống tổ chức, trung gian hoặc định hình cách bên khác phối hợp, trao đổi hay nhìn thông tin vượt bối cảnh **giới hạn, có thể thay thế**. Bất kỳ điều nào sau đây đều tính:
  - ảnh hưởng đến quyết định, khả năng hiển thị hoặc mẫu tương tác **trên quy mô lớn**
  - tạo chuẩn mực phối hợp, kỳ vọng hoặc phụ thuộc chung **vượt** bối cảnh địa phương giới hạn
  - hoạt động như **lớp trung gian liên tục** cho tương tác hoặc trao đổi đa bên
- **Lộ trình dựa vào:** đánh giá cách người tham gia và tổ chức dựa vào hệ thống và mức khó thay thế. Nó không cần là điều kiện vận hành của họ. Nếu thiếu nó họ không thể giữ chức năng cốt lõi, áp dụng phép kiểm tra [§5.2 Lớp B](#52-class-b-critical-high-dependency-systemically-significant-systems)
- **Lộ trình tác động rộng:** xét tác động đến đâu, không phải Bên Vận hành đặt ở đâu:
  - **Điều cần xem xét:** sản phẩm, tòa nhà hoặc dịch vụ đang dùng và địa điểm làm việc, vật liệu, chất thải đằng sau chúng
  - **Điều được tính là lan rộng:** tác động trọng yếu ở nhiều cộng đồng, từ một địa điểm lớn hay nhiều địa điểm nhỏ cùng kiểm soát
  - **Điều không ảnh hưởng:** hệ thống không cần phối hợp ai và người mua có thể tự do chọn nơi khác

**Không thuộc Lớp C khi:**

- hệ thống là điều kiện vận hành cho chức năng Lớp A/B → **B** (hoặc **A**)
- kết quả rủi ro dưới Lớp C và tác động giới hạn/địa phương, không định hình phối hợp đáng kể hay tạo phụ thuộc rộng, bền và khó thay thế, như xưởng đồ gỗ khu phố hoặc nhà xây dựng địa phương → **L** hoặc thấp hơn
