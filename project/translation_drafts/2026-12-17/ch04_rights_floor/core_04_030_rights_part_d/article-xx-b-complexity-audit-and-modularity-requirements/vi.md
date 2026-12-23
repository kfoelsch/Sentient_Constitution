<!-- locale: vi -->
<!-- source-file-sha256: dfa46f4b26fe27ebe63d0d38e6cc56560a0ed7f7d8c49cdafa02d1c212c4f11b -->
<!-- canonical-section-sha256: 4b29e77e34425fca46ed92267bcb8353c9c9c98b783213dd74b8d6f864a342cb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Điều XX-B: Kiểm toán độ phức tạp và yêu cầu mô-đun hóa
<details>
<summary><strong><span style="color: #2563eb;">TRACE</span></strong></summary>

- Upstream: Principles: Chapter Two
  - [§4 Safety](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Subcore 8-B §4 Whole-System Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) through
  - [Subcore 8-B §6 Rights-Floor and Domain Evaluations](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), and
  - [Chapter Two §17.5 Modular Architecture and Dependency Discipline](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) (2.050 §17.5), and
  - [Chapter Two §20 Integrated Application](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details><summary><strong>Definitions (O · M · A · C)</strong></summary>
- [Auditability](definitions/transparency_and_audit.md#defo11-auditability) · [O](definitions/transparency_and_audit.md#defo11-auditability) · [M](definitions/transparency_and_audit.md#auditability-a) · [A](definitions/transparency_and_audit.md#auditability-a) · [C](definitions/transparency_and_audit.md#auditability-c)
- [Dependency](definitions/efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/efficiency_capacity_dependency.md#dependency-a) · [A](definitions/efficiency_capacity_dependency.md#dependency-a) · [C](definitions/efficiency_capacity_dependency.md#dependency-c)
- [System Boundary Integrity](definitions/systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/systems_institutions_charters.md#system-boundary-integrity-c)
</details>

<strong><span style="color: #2563eb;">Implementation:</span></strong> [Comprehensibility and Complexity Stewardship](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship).

Nói đơn giản: không được dùng độ phức tạp — về kỹ thuật, tổ chức, hợp đồng hoặc thủ tục — làm rào cản đối với kiểm toán, phản biện hay sửa chữa.

Điều này đặt ra các mức sàn về kiểm toán độ phức tạp, mô-đun hóa, chống phân tầng và sự phù hợp của giao thức.

- **Kiểm toán độ phức tạp và mô-đun hóa:** Các hệ thống trọng yếu phải hỗ trợ đánh giá độc lập về:
  - độ phức tạp;
  - mức độ gắn kết của các phụ thuộc;
  - phương thức thất bại;
  - các ranh giới nơi trách nhiệm hoặc khả năng quan sát được chuyển giao.
- **Kiến trúc mô-đun:** Các hệ thống trọng yếu **phải** được cấu trúc sao cho có thể nhận diện và kiểm tra độc lập các thành phần, trách nhiệm của từng thành phần và quan hệ phụ thuộc giữa chúng. Phụ thuộc phải được khai báo tại giao diện, không rộng hơn mức chức năng đòi hỏi và được lập bản đồ theo cùng ranh giới được kiểm toán. Trách nhiệm và khả năng quan sát phải được duy trì qua mọi ranh giới nội bộ. Cấu trúc mô-đun che giấu trách nhiệm hoặc làm thất bại kiểm toán toàn hệ thống là phân tầng bị cấm theo điều khoản tiếp theo và không đáp ứng yêu cầu này.
- **Chống phân tầng:** Không được sử dụng độ phức tạp thông qua phân tầng kỹ thuật, tổ chức, hợp đồng hoặc thủ tục để cản trở kiểm toán, phản biện hay sửa chữa. Đây là mức sàn quyền cơ bản cho kỷ luật ở tầng nguyên tắc tại [Chương Hai §5.2.4 (Kỷ luật chống dùng độ phức tạp để đánh bại)](core_02.000_values_principles.md#524-complexity-as-defeat-discipline).
- **Phù hợp giao thức:** Đánh giá phải nhất quán với:
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Quản trị khả năng hiểu và độ phức tạp*) — *Quản trị khả năng hiểu và độ phức tạp***;
  - các yêu cầu đã được thông qua về trình bày và triển khai kiến trúc.

  Khi CS-4.315 và phần triển khai được tích hợp có mâu thuẫn, yêu cầu áp dụng có [Hiệu lực Bảo vệ Cao nhất](definitions/interpretation_and_compliance.md#defi-i8-fullest-protective-effect) sẽ được ưu tiên.
