<!-- locale: vi -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 7fd47c7ab5be843b2abac64e9f74980656296a16ad22135da6b491b2d083076a -->
<!-- source-title: 6. Classification as Steward -->
<!-- source-anchor: #6-classification-as-steward -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-classification-as-steward"></a>
### 6. Phân loại là bên quản thủ

<details>
<summary><strong><span style="color: #2563eb;">Dấu vết</span></strong></summary>

- Liên kết thượng nguồn:
  - **Soạn thảo và vai trò:**
    - [CJS-23.105 §8](corpus_joint_structure/cjs_23.105_drafting_contracts.md#cjs-23105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*Hợp đồng định nghĩa hai lớp (khái quát ràng buộc và chi tiết của bên sở hữu)*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*Lời dẫn định nghĩa vai trò*);
    - [Bên quản thủ Hệ thống Trọng yếu](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [Vai trò quản thủ](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **Các hạng:**
    - [Tiểu lõi 8-A §6 Các loại phụ thuộc](subcore_08.010_system_classification.md#6-dependency-types-dep-ap);
    - [Tiểu lõi 8-A §4 Xác định Hạng Hệ thống](subcore_08.010_system_classification.md#4-finding-the-system-class).
- Liên kết hạ nguồn: [§7 Các cấp độ trọng yếu của quản thủ](#7-stewardship-criticality-levels); [CS-19.305 §13 Quan hệ với các hạng hệ thống](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).
- Đọc cùng:
  - [Tiểu lõi 8-A §3.3 Khung thời gian sinh tồn](subcore_08.010_system_classification.md#33-survival-timeframes), [Tiểu lõi 8-G §9.1 Thất bại và khả năng phục hồi](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), và [Tính liên tục](subcore_08.070_duties_by_system_class.md#92-continuity);
  - **CJS-3.130 §16** (*tính liêm chính và công bố phụ thuộc*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*Các cấp quản thủ hệ thống trọng yếu*).

</details>

<br>

*Nói đơn giản: địa vị quản thủ theo hạng của hệ thống mà bạn thực sự vận hành, khôi phục hoặc kiểm soát quyền tiếp cận. Hạng A hoặc B, hay một sự phụ thuộc Dep-A hoặc Dep-B của chúng, khiến bạn trở thành Bên quản thủ Hệ thống Trọng yếu. Hạng C chỉ tính khi bạn trở thành điểm nghẽn. Bốn phép kiểm tra dưới đây chứng minh quan hệ đó và không tạo một hệ phân loại thứ hai.*

Vai trò [Bên quản thủ Hệ thống Trọng yếu](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward) xác định ai được tính là bên quản thủ. Phần này bổ sung các phép kiểm tra cấp hệ thống làm rõ vai trò đó. [§7 Các cấp độ trọng yếu của quản thủ](#7-stewardship-criticality-levels) xác định mức độ đòi hỏi của nghĩa vụ.

Các phép kiểm tra dùng [Hồ sơ Phân loại Hệ thống](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) của hệ thống bị ảnh hưởng, **hạng tác động** của nó ([Tiểu lõi 8-A §4 Xác định Hạng Hệ thống](subcore_08.010_system_classification.md#4-finding-the-system-class)) và **các loại phụ thuộc** ([Tiểu lõi 8-A §6 Các loại phụ thuộc](subcore_08.010_system_classification.md#6-dependency-types-dep-ap)). Chúng không tạo thang hạng hệ thống riêng. Quy tắc về sở hữu và chuỗi nằm trong [CS-19.305 §13 Quan hệ với các hạng hệ thống](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).

Một tổ chức là **Bên quản thủ Hệ thống Trọng yếu** nếu bất kỳ điều nào sau đây đúng:

- **Nó quản thủ hệ thống Hạng A hoặc B:** quản thủ hệ thống nghĩa là vận hành, quản trị, khôi phục hoặc nắm thẩm quyền trọng yếu đối với nó.
- **Nó quản thủ một sự phụ thuộc Dep-A hoặc Dep-B của hệ thống Hạng A hoặc B:** bao gồm thành phần tập trung, lớp hạ tầng hoặc tuyến khôi phục mà thiếu chúng các hệ thống đó không thể vận hành, khôi phục hoặc được quản trị. Xem [Tiểu lõi 8-A Dep-A](subcore_08.010_system_classification.md#dep-a-absolute-dependency) và [Tiểu lõi 8-A Dep-B](subcore_08.010_system_classification.md#dep-b-operational-dependency).
- **Nó quản thủ hệ thống hoặc sự phụ thuộc Hạng C và đáp ứng ít nhất một chỉ báo quan hệ:** đây là trường hợp «Hạng C có điều kiện».
  - **Điểm nghẽn:** tổ chức thường là điểm nghẽn đối với các bên phụ thuộc Hạng A hoặc B, hoặc đối với sự phối hợp Hạng C mà các thực thể hữu cảm không thể thay thế trong thời gian cần thiết.
  - **Tổn hại tương đương:** cũng áp dụng khi sự thất bại hoặc rút lui của tổ chức gây hại cho các bên phụ thuộc ngang với thất bại Hạng B, khiến họ không thể duy trì chức năng cốt lõi ngay cả ở chế độ suy giảm.

Các quy tắc khác phát sinh:

- Bên vận hành Hạng C không đáp ứng chỉ báo quan hệ vẫn chịu các nghĩa vụ thông thường của hạng hệ thống trong [Tiểu lõi 8-G Duties Nghĩa vụ theo hạng hệ thống](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class), không có lớp nghĩa vụ bổ sung của **CS-19.305** (*Quản thủ Hệ thống Trọng yếu*).
- Nếu lớp Hạng C trở nên không thể thiếu đối với chức năng Hạng A hoặc B, hãy phân loại lại hệ thống theo [Tiểu lõi 8-A §5.2 Hạng B](subcore_08.010_system_classification.md#52-class-b-critical-high-dependency-systemically-significant-systems) và áp dụng giả định Hạng A hoặc B.
- Hạng L và P tự chúng không khiến tổ chức thành bên quản thủ.

**Chỉ báo quan hệ.** Bất kỳ một chỉ báo nào cũng đủ cho thấy quan hệ Hạng A/B hoặc Hạng C có điều kiện. Không chỉ báo nào thay thế kết quả xác định hạng hệ thống:

- Nó có quyền kiểm soát độc quyền hoặc tập trung cao đối với vận hành, bảo trì hoặc thành phần trọng yếu.
- Nó nắm chuyên môn, quyền tiếp cận hoặc thẩm quyền mà không ai khác có thể cung cấp cho tính liên tục hay khôi phục.
- Nó là điểm nghẽn trong các tuyến can thiệp, vô hiệu hóa hoặc khôi phục không thể đi vòng trong thời gian yêu cầu.
- Thất bại của nó tạo rủi ro cấp hệ thống tương đương với thất bại một phần của hạng hệ thống bị ảnh hưởng.

**Không phải mọi nhà cung cấp.** Nhà cung cấp [Tiểu lõi 8-A Dep-L](subcore_08.010_system_classification.md#dep-l-limited-dependency) hoặc [Tiểu lõi 8-A Dep-P](subcore_08.010_system_classification.md#dep-p-no-meaningful-external-dependency), hay bên đóng góp hữu hạn và có thể thay thế khác, không trở thành bên quản thủ chỉ vì có mặt trong chuỗi phụ thuộc A/B.
