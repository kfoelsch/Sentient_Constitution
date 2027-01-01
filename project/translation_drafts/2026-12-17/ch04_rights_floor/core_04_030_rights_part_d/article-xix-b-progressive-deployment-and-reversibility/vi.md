<!-- locale: vi -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 35960ab8baf977553ff6fb60be30e637056030028680c102325f5cf394efaf9f -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

<details>
<summary><strong>Trace</strong></summary>
- Upstream: Principles: Chapter Two [§4 Safety](core_02.000_values_principles.md#4-safety-harm-constraint), [§12.1 Core Tradeoff Principles](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), and [Subcore 8-B §4 Whole-System Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) through [Subcore 8-B §6 Rights-Floor and Domain Evaluations](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>
<details><summary><strong>Definitions (O · M · A · C)</strong></summary>
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Proportionality](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)
</details>

#### Điều XIX-B: Triển khai theo giai đoạn và khả năng đảo ngược

*Nói đơn giản: hệ thống quan trọng phải phát hành thay đổi theo từng giai đoạn, ghi lại từng bước và giữ cách hoàn tác. Hệ thống nhỏ, cục bộ có thể thay đổi thường xuyên nếu người tham gia được báo trước, thay đổi xấu được đảo ngược nhanh và thành quả của họ không bị lấy đi bất ngờ. Nếu không thể hoàn tác hoàn toàn, phải có kế hoạch hạn chế thiệt hại hoặc bù đắp.*

Đối với hệ thống **Loại A, B và C**, thay đổi làm tăng tác động hoặc mức phụ thuộc phải tiến hành theo các giai đoạn có ghi nhận. Mỗi bước phải có lý do, được ghi lại, tuân theo **[CS-4.345 — Vòng đời hệ thống](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)** và, khi khả thi, có cách quay lui và khoanh vùng thay đổi.

- **Thay đổi thường xuyên (Loại L):** Có thể phát hành thường xuyên, kể cả hàng ngày, nếu người tham gia được báo về thay đổi ảnh hưởng đáng kể không muộn hơn lúc có hiệu lực; thay đổi xấu có thể nhanh chóng sửa hoặc hoàn tác; không tước tiến độ, tư cách, vật phẩm có giá trị hay danh tiếng đã đạt được nếu không báo trước và cho phép tranh chấp; thay đổi vượt phạm vi hoặc tạo phụ thuộc khó rời bỏ phải kích hoạt đánh giá lại loại theo **CS-8.305** và **Phân lõi 8-A**. Trong khi chờ đánh giá, áp dụng quy tắc của loại cao hơn.
- **Cách hoàn tác (mọi loại):** Hệ thống phải có cách hoàn tác, khoanh vùng và khôi phục hoặc bồi thường tương xứng với thiệt hại. Với Loại L, giữ phiên bản trước hoặc bản sao lưu có thể khôi phục thường là đủ.
- **Khi phát hành có thể khiến việc sửa chữa bất khả thi (mọi loại):** Nếu có thể gây [Thiệt hại không thể đảo ngược](definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm) hoặc vĩnh viễn ngăn khôi phục Sàn Quyền, chỉ được tiến hành sau khi có biện pháp thận trọng tăng cường trước phát hành: chứng minh sự cần thiết, giải thích vì sao không có phương án đảo ngược phù hợp, nêu biện pháp kiểm soát rủi ro và công bố lý do bằng văn bản cho các bên bị ảnh hưởng, theo [Chương Hai §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) và [Khả năng đảo ngược](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) ở Chương Ba.
