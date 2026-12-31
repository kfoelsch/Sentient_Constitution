<!-- locale: vi -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 6812435768539f5a2fa3b25c6ad29f81afad88c73a460acf4440f77099fdf46e -->
<!-- source-title: 4.2 The System Classes Compared -->
<!-- source-anchor: #42-the-system-classes-compared -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-the-system-classes-compared"></a>
#### 4.2 So sánh các lớp hệ thống

*Nói đơn giản, đọc từ lớp A xuống và dừng ở lớp đầu tiên đáp ứng bất kỳ phép kiểm tra nào. Nếu không có, hệ thống ở lớp P. Sau đó đọc phép kiểm tra đầy đủ.*

Bảng này tóm tắt phép kiểm tra theo chiều. Các phép đầy đủ tại [§5 Các phép kiểm tra lớp hệ thống](#5-the-system-class-tests) chi phối:

| Lớp hệ thống | Rủi ro | Tác động | Phụ thuộc |
|--------------|------|--------|------------|
| **Lớp A** | Ít nhất 25 LEQU mỗi năm, hoặc đáng tin cậy [Rủi ro sinh tồn](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) mà hệ thống tự gây ra hoặc không gì độc lập có thể ngăn kịp | Hỏng hóc trực tiếp gây mất điều kiện sinh tồn (chỉ tính cùng phép kiểm tra phụ thuộc) | Không có thay thế khả thi trong thời gian liên quan sinh tồn (chỉ tính cùng phép kiểm tra tác động) |
| **Lớp B** | Ít nhất 5 LEQU mỗi năm, hoặc đóng góp trọng yếu vào rủi ro đáng tin cậy [Rủi ro sinh tồn](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) cũng cần một hỏng hóc độc lập khác và được biện pháp độc lập ngăn kịp | Hỏng hóc ngừng chức năng cốt lõi của bên phụ thuộc nhưng tự nó không gây mất ngay điều kiện sinh tồn (chỉ tính cùng kiểm tra phụ thuộc) | Cần cho bên phụ thuộc hoạt động bình thường, dù vẫn có thể thay thế trong thời gian liên quan sinh tồn (chỉ tính cùng kiểm tra tác động) |
| **Lớp C** | Ít nhất 1 LEQU mỗi năm, hoặc khả năng xuyên lĩnh vực [Hỏng hóc dây chuyền](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) | Định hình đáng kể phối hợp giữa quần thể hay tổ chức, hoặc có tác động trọng yếu tới nhiều cộng đồng | Phụ thuộc rộng, bền và khó thay thế giữa các quần thể, tổ chức hay hệ thống lớn hơn |
| **Lớp L** | Ít nhất 1/5 LEQU mỗi năm | Tác động trọng yếu vượt đơn vị riêng tư nhưng cục bộ và có thể khoanh vùng | Phụ thuộc bên ngoài đáng kể nhưng hạn chế và thay thế được |
| **Lớp P** (cả ba phải đúng) | Dưới 1/5 LEQU mỗi năm | Tác động ở phạm vi riêng tư hoặc dưới mọi ngưỡng của [Tính trọng yếu theo lĩnh vực](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) | Không có phụ thuộc bên ngoài đáng kể |

<a id="cs-local-systemic-classification-language"></a>
**“Hệ thống” tại đây (cách phân loại):** Trong danh mục lớp tác động này, **“hệ thống”** chỉ khả năng xuyên lĩnh vực [Hỏng hóc dây chuyền](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) qua các bên phụ thuộc, không chỉ là tác động lớn hay rộng. Cách dùng này **khác với** hai điều khác:

- Tính liên tục [Tính hệ thống](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic) và [Tính trọng yếu hệ thống](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality), mang nghĩa tương tác và khuếch đại;
- khung tranh chấp **Cấp A/B/C/L/P** trong [Chương Mười sáu §5 Giải quyết đúng hạn, các cấp trọng yếu và kỷ luật chống trì hoãn](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline), chỉ tương ứng về chữ cái.
