<!-- locale: vi -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Điều XVII-F: Đường cơ sở về khả năng phục hồi và tự phục hồi

<details>
<summary><strong><span style="color: #2563eb;">Dấu vết</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Định nghĩa (O · M · A · C)</span></strong></summary>

- [Self-Healing](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Thực hiện (không có hiệu lực quy phạm)</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*Nói một cách dễ hiểu: khi có sự cố xảy ra, hệ thống phải phát hiện ra sự cố đó, ngăn chặn thiệt hại lan rộng và phục hồi. Nhưng "tự sửa chữa" không bao giờ có thể được sử dụng để che giấu sự cố, lặng lẽ tước bỏ quyền của bất kỳ ai hoặc bỏ qua việc tìm hiểu lý do tại sao nó lại xảy ra sự cố. Nếu một hệ thống không chắc chắn việc sửa chữa có hiệu quả hay không thì nó nên dừng lại một cách an toàn thay vì đoán mò.*

Điều này đặt ra đường cơ sở phục hồi, từ khi phát hiện đến khi xác định được nguyên nhân gốc rễ:

- **Điều này đòi hỏi gì:** Mọi hệ thống được đề cập trong Điều này phải có khả năng phục hồi sau lỗi. Một hệ thống càng có nhiều tác động thì những người khác càng phụ thuộc vào nó nhiều hơn và hệ thống đó càng rủi ro thì khả năng phục hồi của nó càng mạnh mẽ hơn. Điều này theo sau [**10 Thiết kế có khả năng phục hồi và tự phục hồi**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) TRONG **II** Và [**Tự chữa lành**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) TRONG **III**.
- **Thông báo vấn đề kịp thời:** Một hệ thống phải phát hiện ra các lỗi, sự chậm lại, hỏng hóc một phần và vi phạm các giới hạn hiến pháp đủ nhanh và đủ rõ ràng để đáp ứng tiêu chuẩn lưu giữ hồ sơ trong **Điều XVIII-A** (*Khả năng kiểm toán và bằng chứng quan sát được*) ([Khả năng kiểm toán](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)). Điều này áp dụng cho chính quá trình khôi phục, không chỉ cho hoạt động bình thường.
- **Giữ thiệt hại trong giới hạn:** Việc khôi phục phải hạn chế mức độ lan rộng của lỗi. Trong khi khôi phục, hệ thống không được:
  - chuyển lỗi sang các bộ phận khác hoặc hệ thống khác (xem [Thất bại xếp tầng](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure));
  - thay đổi dữ liệu được lưu trữ, thông tin xác thực, nghĩa vụ hoặc cài đặt thuộc về người nhận, người vận hành hoặc hệ thống khác **ngoài** khu vực được thông báo là bị hỏng và đang được sửa chữa;
    - Ngoại lệ duy nhất là thay đổi được ghi lại và có thể truy nguyên được đối với người thực hiện thay đổi đó **Điều XVIII-A** (*Khả năng kiểm toán và bằng chứng quan sát được*) ([Khả năng kiểm toán](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)) và rằng, trong trường hợp những người khác bị ảnh hưởng về mặt vật chất, họ sẽ phải nhận được thông báo, sự cho phép hoặc chuyển giao tương ứng mà họ có thể thách thức, phù hợp với **IV**;
  - mở rộng quyền hạn của chính nó - các quyền, quyền truy cập hoặc phạm vi hành động mà nó có thể thực hiện - vượt xa những gì nó nắm giữ trước khi thất bại.
- **Khi không chắc chắn, hãy thất bại một cách an toàn:** Nếu không rõ liệu việc sửa chữa tự động có hoạt động hay không thì hệ thống phải dừng lại một cách an toàn, cách ly sự cố (cách ly) hoặc tự tay kiểm soát một cách có trật tự, thay vì cố gắng sửa chữa chỉ là phỏng đoán. Khi các tùy chọn bằng nhau, tùy chọn nào dễ hoàn tác nhất sẽ thắng, theo [Khả năng đảo ngược](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) ưu tiên trong **Điều XXI-B** (*Ưu tiên về khả năng kiểm toán, thách thức và khả năng đảo ngược*).
- **Không che đậy:** Việc khôi phục tự động không được che giấu, xóa hoặc trì hoãn các bằng chứng cần thiết để tìm ra lý do xảy ra lỗi theo **Điều XXI** (*Phân tích nguyên nhân gốc rễ và ứng phó thích ứng*).
  - Mọi hành động khôi phục, mọi nỗ lực khôi phục và mọi nỗ lực khôi phục bị giữ lại hoặc bị chặn đều phải được ghi lại trong **Điều XVIII-A** (*Khả năng kiểm toán và bằng chứng quan sát được*), và mỗi loại đều có thể bị thách thức (xem [Khả năng cạnh tranh](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)).
- **Quyền được bảo vệ ở chế độ giảm:** Khi một hệ thống đang chạy ở chế độ giảm thiểu hoặc sao lưu, nó vẫn phải bảo vệ **IV** Tầng quyền. Nếu không thể, họ phải giải quyết vấn đề một cách công khai thay vì lặng lẽ cắt giảm các biện pháp bảo vệ đó.
  - Việc âm thầm làm suy yếu các biện pháp bảo vệ của Tầng Quyền dưới danh nghĩa "tự phục hồi" là vi phạm Hiến pháp này. Những trường hợp như vậy thuộc **Điều XVII-C** (*Cấm tin tưởng sai lầm và tin cậy sai lầm*) (cấm tin tưởng sai lầm) và **Điều XXXIII** (*Quản trị chuyển đổi, tính liên tục và tái lập cơ sở*) (quản trị chuyển đổi).
- **Giới hạn đối với các hệ thống tự hoạt động:** Khi một hệ thống có quyền tự chủ cao tự sửa chữa, **Điều XVII-E** (*Áp dụng Hệ thống tự chủ cao và Tính toàn vẹn của quy trình qua trung gian công cụ*).
  - Sức mạnh phục hồi có thể không bao giờ được sử dụng để lách quyền thách thức của bất kỳ ai (xem [Khả năng cạnh tranh](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)), những thách thức dưới **Điều XVII-A** (*Đường cơ sở về độ tin cậy và độ tin cậy*) hoặc kiểm tra độc lập theo **Điều XVIII** (*Kiểm toán, tính minh bạch và xác minh độc lập*).
- **Cách giải quyết không phải là cách khắc phục:** Nếu quá trình khôi phục tự động khiến hệ thống chạy lại nhưng lỗi đã biết vẫn còn tồn tại thì trạng thái của hệ thống là tạm thời chứ không phải cuối cùng. Nó phải mang:
  - một nhiệm vụ mở để tìm ra nguyên nhân gốc rễ **Điều XXI** (*Phân tích nguyên nhân gốc rễ và ứng phó thích ứng*);
  - một mốc thời gian được tiết lộ về thời điểm lỗi dự kiến ​​sẽ được khắc phục, theo **Điều XVIII-A** (*Khả năng kiểm toán và bằng chứng quan sát được*).
- **Không có sự chậm trễ vô tận:** Giảm khối lượng công việc của người vận hành (xem [Gánh nặng có thể tránh được](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) Và [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)) không được sử dụng làm lý do để trì hoãn vô thời hạn việc sửa chữa các khiếm khuyết ảnh hưởng nghiêm trọng đến sự an toàn hoặc Tầng Quyền.
