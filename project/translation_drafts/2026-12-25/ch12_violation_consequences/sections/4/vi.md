<!-- locale: vi -->
<!-- source-file-sha256: b5166b1289bd69d91101d500cb22be6ee31cdc7f3e65b222304233414d40f4a1 -->
<!-- canonical-section-sha256: e2334b840932aaa43af226a0f3f4faf8268ffd67d138c8bb678a2e6f8200e52e -->
<!-- source-title: 4. Lock Design and Enforcement -->
<!-- source-anchor: #4-lock-design-and-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-lock-design-and-enforcement"></a>
### 4. Thiết kế và thực thi hạn chế

*Nói đơn giản, khi cần hạn chế theo [§3.2 Phòng ngừa — Khóa trạng thái chung](#32-prevention--general-standing-locks), mục này giải thích cách thiết kế và thực thi, gồm cách xác định, hiệu chỉnh, giữ cho dễ thấy và có thể xem xét, hạn chế đặc biệt nào là bắt buộc và quy tắc vi phạm đặc biệt nào thay đổi phạm vi hoặc quy trình. Mục này không mở lại việc đo lường của Chương Mười (Đánh giá địa vị) và không cho phép đóng góp bù trừ hạn chế.*

Thiết kế hạn chế theo thứ tự sau

- **Xác định hạn chế**
  - Nêu rõ nó gắn với điều gì ([§4.1 Định nghĩa và gắn kèm](#41-definition-and-attachment)).
  - Không để phạm vi rộng hơn mức rủi ro đòi hỏi ([§4.2 Tính tương xứng và hiệu chỉnh](#42-proportionality-and-calibration)).
  - Công khai các điều khoản và duy trì lối xem xét ([§4.3 Khả năng hiển thị hồ sơ và chuyển cấp](#43-record-visibility-and-escalation)).
- **Áp dụng quy tắc đặc biệt**
  - Áp dụng quy tắc vi phạm đặc biệt định hình việc gắn đó ([§4.4 Quy tắc vi phạm đặc biệt](#44-special-violation-rules)).
  - Áp dụng hạn chế đặc biệt bắt buộc với cùng các trường gắn kèm ([§4.5 Hạn chế đặc biệt](#45-special-locks)).
- **Giữ biện pháp tạm thời riêng**
  - Biện pháp tạm thời không phải hạn chế và phải tách khỏi tất cả các việc này ([§4.6 Biện pháp tạm thời và hạn chế](#46-interim-holds-and-locks)).

**Đóng góp không bù trừ hạn chế**

- **Giúp đỡ trước đây**
  - Giúp đỡ trước đây không xóa tổn hại đã xác minh, bỏ qua khắc phục hay mở lối có kiểm soát đang bị hạn chế.
  - Quy tắc không bù trừ đó nằm tại [Tiểu lõi 10-B §4.4 Hồ sơ vị thế liên kết và cầu nối không bù trừ](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge) và áp dụng ở đây.
  - Giúp đỡ sau vi phạm có thể được tính là hoàn trả theo [§3.1.2 Khắc phục](#312-remedy) và chỉ ở đó.
- **Nơi xử lý đóng góp**
  - [§3 Vi phạm, sửa chữa và phòng ngừa](#3-violation-correction-and-prevention) đã nêu rằng đóng góp không quyết định hạn chế.
  - Vai trò có thể có của đóng góp được trình bày tại [§3 Hệ quả đóng góp](core_11.000_contribution_consequences.md#3-contribution-consequences) và [§4 Phục hồi và đánh giá lại](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment).
