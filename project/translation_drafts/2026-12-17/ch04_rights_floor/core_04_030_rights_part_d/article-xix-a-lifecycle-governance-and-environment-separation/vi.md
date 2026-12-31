<!-- locale: vi -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Điều XIX-A: Quản trị vòng đời hệ thống và tách biệt môi trường
<details>
<summary><strong><span style="color: #2563eb;">Truy nguyên</span></strong></summary>
- Nguyên tắc cấp trên: Chương Hai, [§4 An toàn](core_02.000_values_principles.md#4-safety-harm-constraint), [§4 Đánh giá chứng nhận toàn hệ thống của Phân bộ 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) thông qua [§6 Đánh giá sàn quyền và lĩnh vực của Phân bộ 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), và [§20 Áp dụng tích hợp của Chương Hai](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>
<details>
<summary><strong><span style="color: #2563eb;">Định nghĩa (O · M · A · C)</span></strong></summary>
- [Quản trị theo cấp phân loại](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [Rủi ro](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Trách nhiệm giải trình](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)
</details>
<br>
*Hiểu đơn giản: hệ thống càng quan trọng thì các phiên bản đang được xây dựng, thử nghiệm và dùng thực tế càng phải được tách biệt nghiêm ngặt. Với hệ thống quan trọng nhất, cần một chuỗi môi trường tách biệt hoàn chỉnh. Với hệ thống nhỏ, cục bộ, cần đủ cách ly để một thay đổi lỗi không phá hỏng những gì người tham gia có trong hệ thống. Dù thế nào, không được dùng thứ gì chạy ngoài phiên bản trực tiếp để lách biện pháp bảo vệ của phiên bản đó.*
Điều này đặt ra mức sàn về tính toàn vẹn môi trường:
- **Hệ thống Class A, Class B và Class C — tách biệt hoàn toàn:** Các hệ thống được phân loại theo **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*Cơ chế phân loại hệ thống*) và [Phân bộ 8-A — Phân loại hệ thống](subcore_08.010_system_classification.md#subcore-8-a-system-classification)** phải vận hành trong môi trường riêng, chẳng hạn phát triển, thử nghiệm, chạy thử, sử dụng trực tiếp (“production”) và thí điểm khi phù hợp. Phải có quy tắc bằng văn bản về việc chuyển thay đổi giữa các môi trường; cách ly thực chất; và kiểm soát để thứ chạy ngoài môi trường trực tiếp không thể vượt qua biện pháp bảo vệ của môi trường đó.
- **Hệ thống Class L — tách biệt tương xứng:** Không cần chuỗi môi trường tách biệt hoàn chỉnh. Người vận hành có thể xây dựng, thử nghiệm và thay đổi ngay tại chỗ, kể cả thường xuyên sửa quy tắc, nội dung, cài đặt và mã. Tuy nhiên, họ phải kiểm tra mỗi thay đổi đủ để phát hiện tổn hại có thể dự liệu hợp lý đối với người tham gia trước hoặc khi đưa vào sử dụng; bảo vệ dữ liệu, danh tính và tài sản của người tham gia khỏi thay đổi lỗi hoặc thử nghiệm, chẳng hạn bằng bản sao lưu có thể khôi phục; và không dùng phiên bản thử nghiệm để lách biện pháp bảo vệ áp dụng cho hệ thống trực tiếp.
- **Hệ thống Class P:** Hệ thống Class P hợp lệ tuân theo **Article XXIII** (*Đổi mới, thử nghiệm và tự do sáng tạo*) trong thời gian vẫn được khoanh vùng.
