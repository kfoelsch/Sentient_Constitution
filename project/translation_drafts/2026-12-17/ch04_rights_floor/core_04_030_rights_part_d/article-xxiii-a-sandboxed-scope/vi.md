<!-- locale: vi -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: e8ceb463e0f6bf9558917ae2e88aa73453faffa2f48b8c1e697b12203385afcd -->
<!-- source-title: Article XXIII-A: Sandboxed Scope -->
<!-- source-anchor: #article-xxiii-a-sandboxed-scope -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Điều XXIII-A: Phạm vi áp dụng môi trường thử nghiệm có kiểm soát
<details>
<summary><strong><span style="color: #2563eb;">Truy nguyên</span></strong></summary>

- Nguyên tắc cấp trên: Chương Hai
  - [§4 An toàn](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Chương Hai §7 Tự do](core_02.000_values_principles.md#7-freedom-bounded-agency) (2.000 §7), và
  - [Tiểu bộ 8-B §4 Đánh giá chứng nhận toàn hệ thống](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) thông qua
  - [Tiểu bộ 8-B §6 Đánh giá quyền tối thiểu và lĩnh vực](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Định nghĩa (O · M · A · C)</span></strong></summary>

- [Quản trị theo mức phân loại](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [Rủi ro](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Tác động trọng yếu](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact-c)

</details>

<strong><span style="color: #2563eb;">Triển khai:</span></strong> [Vòng đời hệ thống](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle).

*Nói đơn giản: hoạt động thử nghiệm và sáng tạo có thể áp dụng quy tắc nhẹ hơn — nhưng chỉ khi không có tác động bên ngoài thực tế hoặc tác động đó được chứng minh là đã khống chế. Chỉ gọi là “môi trường thử nghiệm” thì chưa đủ.*

Điều này quy định quyền đổi mới, thử nghiệm và khi nào áp dụng cách xử lý như môi trường thử nghiệm:

- **Quyền đổi mới và thử nghiệm:** Các chủ thể có tri giác có quyền đổi mới, thử nghiệm và biểu đạt thông qua hệ thống hoạt động theo yêu cầu cấu trúc giảm nhẹ khi không có tác động bên ngoài trọng yếu hoặc tác động được chứng minh là đã khống chế.
- **Điều kiện đủ để áp dụng môi trường thử nghiệm:** Cách xử lý theo môi trường thử nghiệm — bao gồm phân loại **Class P** hợp lệ theo **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*Cơ chế phân loại hệ thống*) và [Tiểu bộ 8-A — Phân loại hệ thống](subcore_08.010_system_classification.md#subcore-8-a-system-classification)** khi áp dụng — phụ thuộc vào:
  - mức độ khống chế thực tế;
  - khả năng đảo ngược;
  - mức tích hợp hạn chế với các hệ thống dùng chung.

  Không được viện dẫn chỉ dựa trên nhãn gọi.
- **Không được nới lỏng ràng buộc:** Cách xử lý thử nghiệm giảm yêu cầu về cấu trúc và quy trình. Cách xử lý này không bao giờ làm giảm một Ràng buộc Hiến pháp: An toàn, Sự thật và Quyền tối thiểu vẫn ràng buộc đầy đủ hệ thống thử nghiệm.
