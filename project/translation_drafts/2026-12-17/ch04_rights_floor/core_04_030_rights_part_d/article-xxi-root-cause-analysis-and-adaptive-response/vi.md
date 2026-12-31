<!-- locale: vi -->
<!-- source-file-sha256: a21ef7070b1a46eb48e5e93895cafbffe813b077914593b6b1a5cb8d10877cb5 -->
<!-- canonical-section-sha256: 309c811a755c5ec4dc26a4ba3e04c40417e4612ef675a91a025ef14b3e7664c8 -->
<!-- source-title: Article XXI: Root Cause Analysis and Adaptive Response -->
<!-- source-anchor: #article-xxi-root-cause-analysis-and-adaptive-response -->
<!-- translation-status: AI-assisted, unreviewed -->

### Điều XXI: Phân tích nguyên nhân gốc và ứng phó thích ứng

<details>
<summary><strong><span style="color: #2563eb;">Truy vết</span></strong></summary>

- **Chứng cứ và phản đối:** **Điều XVIII** (*Kiểm toán, minh bạch và xác minh độc lập*) và **Điều XVII-A** (*Mức sàn về độ tin cậy và đáng tin*) — hồ sơ nguyên nhân gốc phải luôn có thể kiểm toán và phản đối mà không thu hẹp các mức sàn đó.
- **Vòng đời và phục hồi:** **Điều XIX** (*Vòng đời hệ thống, môi trường và tính đảo ngược được*) — quá trình phục hồi tự động không được ngăn cản chứng cứ cần cho phân tích nguyên nhân gốc, phù hợp với ưu tiên về tính đảo ngược của Điều này.
- **CS-4.325 / CS-4.345** — **corpus_systems.md**, **CS-8** (*Tính bền vững thích ứng và khả năng phục hồi hệ sinh thái*) và CS-4.345 (*Vòng đời hệ thống, môi trường và khả năng đảo ngược*) — triển khai ứng phó thích ứng mà không thay thế Sàn Quyền được nêu tại đây.
</details>

<details>
<summary><strong><span style="color: #2563eb;">Truy vết</span></strong></summary>

- [§4 An toàn](core_02.000_values_principles.md#4-safety-harm-constraint) · [§5 Sự thật](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) · [§12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) · [S8-B §4](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) · [S8-B §6](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations) · [Tứ trụ Hiến pháp](core_00.000_preamble.md#constitutional-tetrad) · [Hai mục tiêu hiến pháp](core_00.000_preamble.md#two-constitutional-aims) · [XVII-A](#article-xvii-a-reliability-and-trustworthiness-baseline) · [XVIII](#article-xviii-audit-transparency-and-independent-verification) · [XIX](#article-xix-system-lifecycle-environments-and-reversibility) · [Tính đảo ngược được](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [Rủi ro](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [Chiếm quyền hệ thống](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture)
</details>

<details>
<summary><strong><span style="color: #2563eb;">Định nghĩa · Đánh giá · Tuân thủ</span></strong></summary>

- [Tính trọng yếu](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Chiếm quyền hệ thống](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-c)
- [Chống chiếm quyền](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-c)
- [Khả năng kiểm toán](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Khả năng phản đối](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
</details>

<details>
<summary><strong><span style="color: #2563eb;">Định nghĩa · Đánh giá · Tuân thủ</span></strong></summary>

- [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
</details>

<br>

*Nói đơn giản: **Điều XXI** (*Phân tích nguyên nhân gốc và ứng phó thích ứng*) là mức sàn để tìm đúng vấn đề và sửa cho đúng. Khi có sự cố, suy giảm hoặc thất bại lặp lại, bạn có quyền được giải đáp nhiều hơn thông cáo báo chí hay giải pháp tạm bợ. Hệ thống phải xác định điều gì thực sự gây ra tổn hại — kể cả nguyên nhân xuất hiện muộn hoặc tích tụ theo thời gian — xử lý các nguyên nhân đó khi có thể và lưu hồ sơ để người khác kiểm tra, phản đối. Có thể ngăn chặn nhanh; không được đưa ra giải pháp lâu dài mà thiếu chẩn đoán trung thực.*

Khi phát hiện suy giảm, bất ổn hoặc rủi ro hệ thống, hữu thể có tri giác và hệ thống có quyền được **chẩn đoán nghiêm túc trong thực tế** — không phải phản ứng tượng trưng. Tính nghiêm túc đòi hỏi xác định và ghi nhận kịp thời nguyên nhân chính và góp phần (gồm nguyên nhân trực tiếp, gián tiếp, chậm trễ hoặc tích lũy khi có liên quan trọng yếu); đánh giá đa nguyên hoặc độc lập khi phù hợp với mức độ hệ trọng và rủi ro chiếm quyền; và nỗ lực sửa chữa nhắm vào nguyên nhân chứ không chỉ triệu chứng, kèm biện pháp ngăn chặn tạm thời và giám sát khi cần.

Điều này quy định **các mức sàn hiến pháp** về phân tích nguyên nhân gốc và ứng phó thích ứng theo [Hai mục tiêu hiến pháp](core_00.000_preamble.md#two-constitutional-aims):

- **Thịnh vượng:** hữu thể có tri giác bị ảnh hưởng bởi sự cố có thể biết điều gì đã sai, tham gia chẩn đoán tương xứng với tác động và nhận hành động sửa chữa nhắm đến nguyên nhân thật — không phải phản ứng tượng trưng, đùn đẩy trách nhiệm hoặc chỉ vá triệu chứng mà để nguyên vấn đề cốt lõi.
- **Liên tục:** hệ thống thích ứng với suy giảm và rủi ro theo cách ngăn tái diễn khi quy mô và mức phụ thuộc tăng — duy trì khả năng phục hồi, chứng cứ và tính đảo ngược trong khi thử nghiệm, hoàn thiện biện pháp sửa chữa.

Việc theo đuổi chính đáng vận hành qua [Tứ trụ Hiến pháp](core_00.000_preamble.md#constitutional-tetrad), theo tỷ lệ với [lợi ích trọng yếu](core_00.000_preamble.md#material-stake):

- **Sự tham gia:** báo cáo sự cố, cung cấp chứng cứ và phản đối chẩn đoán hời hợt, bị chiếm quyền hoặc chưa đầy đủ tương xứng với tác động và sự phụ thuộc.
- **Giám sát:** thông qua phân tích nguyên nhân được ghi nhận, đánh giá đa nguyên hoặc độc lập khi rủi ro chiếm quyền hay mức độ hệ trọng đòi hỏi, và lưu giữ dấu vết chứng cứ để quá trình phục hồi tự động không được xóa bỏ.
- **Trách nhiệm giải trình:** người ứng phó phải chịu trách nhiệm khi chỉ xử lý triệu chứng, ngăn cản việc tìm nguyên nhân gốc, tuyên bố quá mức về độ tin cậy hoặc không áp dụng sửa chữa tương xứng khi đã biết nguyên nhân.
- **Tính kịp thời:** bắt đầu chẩn đoán, ngăn chặn tạm thời, giám sát và sửa chữa trước khi trì hoãn làm tổn hại lan rộng, chứng cứ suy giảm hoặc sự cố lặp lại.

Việc chẩn đoán nghiêm túc phải có thể kiểm toán và phản đối. Phải phù hợp với [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience) (*Tính bền vững thích ứng và khả năng phục hồi hệ sinh thái*), cũng như môi trường thử nghiệm và xác minh theo [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle) (*Vòng đời hệ thống, môi trường và khả năng đảo ngược*) và **Điều XVIII-A** (*Khả năng kiểm toán và chứng cứ quan sát được*).
