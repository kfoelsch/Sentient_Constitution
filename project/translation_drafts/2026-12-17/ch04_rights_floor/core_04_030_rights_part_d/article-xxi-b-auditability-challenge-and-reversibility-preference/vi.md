<!-- locale: vi -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 1a8311fb930d003beaa7b3c85e868f1a4bd4abd8679b251eb7890e96fe8c03ee -->
<!-- source-title: Article XXI-B: Auditability, Challenge, and Reversibility Preference -->
<!-- source-anchor: #article-xxi-b-auditability-challenge-and-reversibility-preference -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Điều XXI-B: Khả năng kiểm toán, quyền chất vấn và ưu tiên khả năng đảo ngược
<details>
<summary><strong><span style="color: #2563eb;">Truy nguyên</span></strong></summary>

- Nguyên tắc thượng nguồn: Chương Hai
  - [§4 An toàn](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 Các nguyên tắc cốt lõi về đánh đổi](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), và
  - [Tiểu bộ 8-B §4 Đánh giá chứng nhận toàn hệ thống](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) thông qua
  - [Tiểu bộ 8-B §6 Đánh giá sàn quyền và lĩnh vực](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Định nghĩa (O · M · A · C)</span></strong></summary>

- [Khả năng đảo ngược](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Rủi ro](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Khả năng kiểm toán](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)

</details>

<br>

*Nói đơn giản: khi chưa chắc chắn, hãy chọn cách khắc phục có thể hoàn tác. Không được viện dẫn sự không chắc chắn để trì hoãn biện pháp bảo vệ hoặc giả vờ rằng các biện pháp lâu dài là chắc chắn đúng.*

Điều này quy định ưu tiên khả năng đảo ngược và biện pháp ngăn việc trì hoãn và khẳng định quá mức:

- **Ưu tiên khả năng đảo ngược:** Khi nguyên nhân chưa chắc chắn hoặc bằng chứng còn thiếu, phải ưu tiên:
  - các biện pháp khắc phục có thể hoàn tác và không vĩnh viễn loại bỏ những lựa chọn tốt hơn về sau;
  - tăng cường giám sát, ghi nhật ký và khả năng quan sát những gì đang diễn ra trong khi nguyên nhân vẫn chưa rõ;
  - các biện pháp tạm thời, giới hạn, có điểm kết thúc rõ ràng — trước khi thực hiện thay đổi lâu dài.
- **Ngăn trì hoãn và khẳng định quá mức:** Không được dùng sự không chắc chắn để biện minh cho:
  - việc trì hoãn có thể tránh được đối với hành động bảo vệ tương xứng;
  - việc thể hiện mức độ tin chắc quá cao về các biện pháp lâu dài.

<a id="article-xix-sandboxed-innovation-experimentation-and-creative-freedom"></a>
