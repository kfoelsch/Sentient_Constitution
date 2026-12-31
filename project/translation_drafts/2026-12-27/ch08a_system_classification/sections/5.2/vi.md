<!-- locale: vi -->
<!-- source-file-sha256: 793dfaff056a615cfa29887cc99f091b61a61d9cceb31a209616769c519a5359 -->
<!-- canonical-section-sha256: 6a4328fcc3cf4480f6006d74a796281ddd7c9678a7fb0d3cd8a72152541692af -->
<!-- source-title: 5.2 Class B: Critical, High-Dependency, Systemically Significant Systems -->
<!-- source-anchor: #52-class-b-critical-high-dependency-systemically-significant-systems -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="52-class-b-critical-high-dependency-systemically-significant-systems"></a>
#### 5.2 Lớp B: Hệ thống thiết yếu, có mức phụ thuộc cao và có ý nghĩa hệ thống

*Nói đơn giản, bên phụ thuộc không thể duy trì chức năng cốt lõi khi thiếu hệ thống này, nhưng sự sống còn không mất ngay khi nó hỏng và vẫn có thể thay thế trong thời gian liên quan đến sự sống còn. Nghĩa vụ vẫn nghiêm ngặt và được xác thực liên tục. Hệ thống góp phần gây nguy cơ sinh tồn cũng thuộc đây nếu thảm họa cần thêm một hỏng hóc riêng biệt và biện pháp bảo vệ độc lập có thể ngăn kịp.*

Hệ thống Lớp B thường là hạ tầng, lớp điều khiển hoặc định tuyến hay cổng truy cập mà các bên khác phụ thuộc trên toàn xã hội, quốc gia hoặc nhiều lĩnh vực. Chúng có thể kiểm soát việc tiếp cận hạ tầng thiết yếu hoặc dịch vụ thiết yếu, nhưng không độc lập quyết định liệu tài nguyên sống còn có sẵn hay không. Sự cố có thể lan truyền mà vẫn được khống chế hoặc phục hồi trong thời gian liên quan đến sự sống còn, dù các sự cố không được giảm nhẹ hoặc kết hợp có thể leo thang đến tác động sống còn. Hệ thống cũng có thể thuộc Lớp B chỉ vì rủi ro của nó, dù không ai phụ thuộc vào nó.

**Lớp B — ngưỡng** (ít nhất Lớp B theo bất kỳ một lộ trình nào)
- **Lộ trình rủi ro:** LEQU hằng năm gặp rủi ro đạt dải Lớp B của [§4.1 Đường rủi ro](#41-risk-line)
- **Lộ trình rủi ro sinh tồn:** hệ thống đóng góp đáng kể vào [Rủi ro sinh tồn](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) **đáng tin cậy**, dù kết quả ít có khả năng đến đâu (về áp lực môi trường, xem [§4.1 Đường rủi ro](#41-risk-line)). Hệ thống chỉ ở Lớp B và ngoài Lớp A khi mọi điều sau đúng với mọi đường nhân quả như vậy.
  - **Cần thêm một hỏng hóc:** kết quả còn cần ít nhất một hỏng hóc độc lập với hệ thống và không phát sinh từ chính hỏng hóc của hệ thống
  - **Biện pháp bảo vệ độc lập có thể ngăn chặn:** đã chứng minh biện pháp bảo vệ ngoài quyền kiểm soát của Bên Vận hành có thể ngăn kết quả trước khi thiệt hại không thể đảo ngược. Nếu mất biện pháp đó hoặc không còn chứng minh được hiệu quả, hệ thống thuộc Lớp A
  - **Đánh giá cùng nhau:** cả hai điểm vẫn đúng khi đánh giá chung các hệ thống cùng kiểm soát hoặc có thể hỏng do cùng nguyên nhân
  - **Bên Vận hành chứng minh:** Bên Vận hành chịu trách nhiệm chứng minh tất cả và khi có nghi ngờ hệ thống thuộc Lớp A
- **Lộ trình phụ thuộc** (tất cả phải đúng):
  - Cần về mặt vận hành cho chức năng **bình thường** của bên phụ thuộc
  - Hỏng hóc tự nó **không** gây mất **ngay lập tức** các điều kiện sống còn
  - Có thể giảm nhẹ, đi vòng, phục hồi hoặc thay thế trong thời gian liên quan đến sống còn khi có tình huống bất trắc, dù gây gián đoạn, suy giảm hoặc chi phí đáng kể
  - Bên phụ thuộc **không thể** duy trì **chức năng cốt lõi** (dù suy giảm) nếu thiếu nó

Mẫu hình điển hình của hệ thống Lớp B:

- **Vai trò của nó:**
  - tạo điều kiện, làm trung gian hoặc hỗ trợ hệ thống sống còn hay cấp hạ tầng khác mà không thành đường tối quan trọng về thời gian có thể tự gây mất ngay sự sống có tri giác khi hỏng
  - **cần về vận hành** trong điều kiện bình thường để vận hành, phối hợp hoặc tiếp cận hệ thống thiết yếu hiệu quả
- **Hỏng hóc của nó:**
  - hỏng hóc **lan truyền gián tiếp** qua chuỗi phụ thuộc
  - bên phụ thuộc **không thể** duy trì chức năng cốt lõi ngay cả ở chế độ suy giảm hay kém hiệu quả; gồm cả suy giảm vận hành trên toàn hệ thống của các bên phụ thuộc gây gián đoạn phối hợp, chức năng hoặc độ tin cậy qua nhiều hệ thống hay lĩnh vực

**Không thuộc Lớp B khi:**

- kết quả rủi ro dưới Lớp B, bên phụ thuộc có thể tiếp tục ở cấu hình suy giảm/thay thế và hệ thống không đóng góp đáng kể vào rủi ro đáng tin cậy [Rủi ro sinh tồn](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) → **C**
- đường sống còn không thể thay thế, hoặc [Rủi ro sinh tồn](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) đáng tin cậy đáp ứng lộ trình rủi ro sinh tồn của [§5.1 Lớp A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems) → **A**
