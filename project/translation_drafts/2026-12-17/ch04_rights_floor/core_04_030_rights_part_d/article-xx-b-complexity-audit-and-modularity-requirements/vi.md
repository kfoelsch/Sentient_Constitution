<!-- locale: vi -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: de5c8d6c06d1adf34dd77dc965d87dbcea1750654c94f3b8dbeea098534860fb -->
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
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Dependency](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [System Boundary Integrity](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-c)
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

  Khi CS-4.315 và phần triển khai được tích hợp có mâu thuẫn, yêu cầu áp dụng có [Hiệu lực Bảo vệ Cao nhất](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i8-fullest-protective-effect) sẽ được ưu tiên.
