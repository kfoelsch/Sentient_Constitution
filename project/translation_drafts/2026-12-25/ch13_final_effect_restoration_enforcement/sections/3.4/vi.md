<!-- locale: vi -->
<!-- source-file-sha256: 4a3e6f7c8aaa6fca7f25228f78a1c47eae1da4619e7437e114749a367da0d0ef -->
<!-- canonical-section-sha256: 6bc7e11c3defbe3d684c1984de28407fc6ba2cc5d6efe768a21c9a7facbe20e9 -->
<!-- source-title: 3.4 Gatekeeper Checks Across Adopters and Levels of Trust -->
<!-- source-anchor: #34-gatekeeper-checks-across-adopters-and-levels-of-trust -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="34-gatekeeper-checks-across-adopters-and-levels-of-trust"></a>
#### 3.4 Kiểm tra giữa các bên thông qua và mức tin cậy

*Nói đơn giản, bên kiểm soát ở một bên thông qua có thể hỏi người giữ hồ sơ của bên khác cùng câu hỏi hẹp như ở nhà và nhận câu trả lời theo mức bên kia tin người hỏi. Mức tin cậy thay đổi ai được hỏi và loại câu trả lời, không bao giờ thay đổi lượng hồ sơ được tiết lộ. Mỗi bên tự quyết mức tin cậy và bên kia không thể khiếu nại quyết định ấy. Mỗi bên giữ hồ sơ và khóa riêng, vẫn có thể hợp nhất sau.*

Quy tắc đầy đủ nằm ở [Tiểu lõi 13-A — §3 Kiểm tra giữa các bên thông qua](subcore_13.010_cross_adopter_checks_remedy_durability.md#3-gatekeeper-checks-across-adopters). Các bảo đảm là:

**Câu hỏi và các mức tin cậy:**

- **Cùng câu hỏi hẹp:** bên kiểm soát ở một bên thông qua hỏi người giữ hồ sơ của bên khác, qua đầu mối văn phòng trong Hiến chương Thông qua hoặc Hồ sơ Chuyển tiếp, cùng phép kiểm tra hẹp như ở nhà.
- **Bốn mức tin cậy, mặc định công khai:** mỗi bên quyết định [Mức Tin cậy](definitions/subcore_03.continuity_inter_adopter_relations.md#defc-s114-level-of-trust) dành cho từng bên khác (công khai, thông báo, truy vấn hoặc chung), mặc định là công khai. Tin cậy một chiều trừ khi cả hai đồng ý khác.
- <a id="34-lock-floor"></a>**Mức sàn hạn chế:** bất kể mức tin cậy, mỗi bên trả lời kiểm tra hạn chế từ bên kiểm soát của bất kỳ bên nào có Hiến chương Thông qua hoặc Hồ sơ Chuyển tiếp đã công bố, chỉ nêu hạn chế có áp dụng cho lộ trình ấy không. Hạn chế đã xác minh theo chủ thể mà không mang hồ sơ gốc.
- **Điều không mức nào làm:** không mở rộng câu trả lời, công khai dữ liệu riêng, cho phép buộc chủ thể trình hồ sơ, hay chấm dứt quyền trực tiếp tiết lộ hồ sơ của chính họ.

**Cách xác định mức tin cậy:**

- **Ai quyết định và thế nào:** Diễn đàn Thể chế của bên thông qua quyết định tách khỏi vị trí giữ hồ sơ, dựa trên tư vấn kỹ thuật công bố. Việc đi khác tư vấn chịu [Giám sát Tăng cường](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i6-heightened-scrutiny) và quyết định được đăng trong Hiến chương Thông qua.
- **Hạ có thông báo:** mức được hạ với lý do công bố và thông báo cho bên kia, ngay nếu khẩn hoặc sau **thời hạn báo hạ** mười bốn ngày lịch. Việc hạ không chấm dứt hạn chế đang có hiệu lực.
- **Quyết định và kiểm tra của mình:** bên kia không được khiếu nại mức tin cậy, nhưng chủ thể thuộc thẩm quyền bên quyết định có thể khiếu nại tại diễn đàn của bên ấy.

**Khóa và việc né tránh:**

- **Khóa riêng, không ép hợp nhất:** dưới mức chung, mỗi bên giữ dữ liệu và khóa của mình. Mức chung là chuyển giao có chủ ý, chỉ sau khi báo cho chủ thể và có lối thoát đảo ngược được.
- **Không quan hệ không có nghĩa thoát:** hạn chế, khắc phục, bảo đảm hay nghĩa vụ xem xét đã xác minh vẫn ràng buộc qua ranh giới theo [§5.3 Tính liên tục xuyên thẩm quyền](#53-cross-jurisdiction-continuity) dù không có đường tra cứu.
