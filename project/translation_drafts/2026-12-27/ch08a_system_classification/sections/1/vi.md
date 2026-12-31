<!-- locale: vi -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 42042cc2d4e08248b9be9fd27a84ab363c916d62fe155ee782a43b5db5302437 -->
<!-- source-title: 1. Purpose, Role, and Scope -->
<!-- source-anchor: #1-purpose-role-and-scope -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="1-purpose-role-and-scope"></a>
### 1. Mục đích, Vai trò và Phạm vi

<details>
<summary><strong><span style="color: #2563eb;">Dẫn chiếu</span></strong></summary>

- Nguồn: [Chương Tám Chứng nhận sự phù hợp hệ thống](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) (8.000); [Tiểu mục 8-B Đánh giá chứng nhận sự phù hợp hệ thống](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Đọc cùng:
  - [Rủi ro](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
  - [Tác động trọng yếu](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact);
  - [Sự phụ thuộc](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency); và
  - [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*Cơ chế phân loại hệ thống*).

</details>

<br>

*Nói đơn giản, tệp này xác định mức độ hệ trọng của hệ thống. Mỗi hệ thống có lớp tác động và loại phụ thuộc dựa trên tác động thực tế, và lớp đó đặt mức giám sát, nghĩa vụ và chăm lo trong toàn Hiến pháp.*

**Mục đích:** Tiểu mục 8-A đặt một chuẩn hiến định để phân loại hệ thống theo rủi ro, tác động và phụ thuộc thực tế, sao cho nghĩa vụ, giám sát và quản trị tương xứng với điều hệ trọng.

**Vai trò:** Vị trí:

- [Chương Tám Chứng nhận sự phù hợp hệ thống](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) và [Tiểu mục 8-B — Chứng nhận sự phù hợp hệ thống — Đánh giá](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) áp dụng phân loại hệ thống vào chứng nhận và xem xét.
- [Chương Ba Định nghĩa nền tảng](core_03.000_definitions_home.md#chapter-three-foundational-definitions) quy định định nghĩa chuẩn của *Rủi ro*, *Tác động trọng yếu*, và *Sự phụ thuộc*; Tiểu mục này quy định cách phân loại hệ thống theo các nghĩa đó.
- [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*Cơ chế phân loại hệ thống*) quy định thủ tục ghi nhận, tiết lộ, kiểm toán và khiếu nại phân loại. §9 (*Thủ tục khiếu nại phân loại nhẹ*) quy định cách xử lý khiếu nại về [Tính trọng yếu theo lĩnh vực](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) theo tuyến đó.
- [CS-19.305](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship) (*Quản stewardship hệ thống thiết yếu*) quy định nghĩa vụ người quản trị. [Tiểu mục 9-A §6 Phân loại với tư cách người quản lý](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) quyết định ai là người quản trị.

**Phạm vi Tiểu mục:** Tiểu mục này bao gồm:

- **Phân loại hệ thống:**
  - [§3 Cách phân loại hệ thống](#3-how-to-classify-a-system) đặt các bước, ranh giới, chiều cốt lõi (rủi ro, tác động, phụ thuộc và hiệu ứng tổng hợp), khung sinh tồn, tính thiết yếu vận hành và động lực thời gian, đối kháng;
  - [§4 Xác định lớp hệ thống](#4-finding-the-system-class) đặt thứ tự kiểm tra, quy tắc mức cao nhất phù hợp và đường rủi ro, so sánh năm lớp tác động theo rủi ro, tác động và phụ thuộc;
  - [§5 Các phép kiểm tra lớp hệ thống](#5-the-system-class-tests) nêu phép kiểm tra đầy đủ cho **Lớp A**, **Lớp B**, **Lớp C**, **Lớp L**, và **Lớp P**;
  - [§6 Các loại phụ thuộc (Dep-A–P)](#6-dependency-types-dep-ap) định nghĩa các nhóm dựa vào chuẩn hóa (**Dep-A** đến **Dep-P**);
- **Nghĩa vụ và phân loại lại:**
  - [§7 Nghĩa vụ từng lớp hệ thống](#7-duties-for-each-system-class) chỉ đến nghĩa vụ theo mức do [Tiểu mục 8-G Nghĩa vụ theo lớp hệ thống](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) quy định;
  - [§8 Phân loại lại](#8-reclassification) quy định khi nào đánh giá lại, độ sâu đánh giá, điều gì nâng lớp và cách người bên trong báo cáo vượt ngưỡng;
- **Khiếu nại và ví dụ:**
  - [§9 Thủ tục khiếu nại phân loại nhẹ](#9-light-classification-challenge-procedure) quy định cách khiếu nại phân loại mà không đóng cửa ai; và
  - [§10 Ví dụ áp dụng thông thường](#10-ordinary-application-examples) cho thấy cách áp dụng phép kiểm tra cho thị trường, nền tảng và trung gian khác.
