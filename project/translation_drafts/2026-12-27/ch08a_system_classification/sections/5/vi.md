<!-- locale: vi -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. Các phép kiểm tra lớp hệ thống

<details>
<summary><strong><span style="color: #2563eb;">Dẫn chiếu</span></strong></summary>

- **Định tuyến chủ đề:**
  - [§3](#3-how-to-classify-a-system) (*Cách phân loại một hệ thống*).
  - [§6](#6-dependency-types-dep-ap) (*Loại phụ thuộc* — thường trùng lớp hệ thống).
  - [§3.3 Khung thời gian sinh tồn](#33-survival-timeframes), [Tiểu mục 8-G §9.1 Hỏng hóc và khả năng phục hồi](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), và [Tiểu mục 8-G §9.2 Tính liên tục](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Classification Governance, Disclosure, và Challenge*).
- **Đọc cùng:**
  - **Thuật ngữ triển khai:**
    - **Khả năng hiểu và tiết lộ:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Quản trị khả năng hiểu và độ phức tạp*); **Article XX** (*Quản trị khả năng hiểu và độ phức tạp*);
      - **CJS-3.120 §8** (*Tham gia: Thuật ngữ khả năng hiểu và tiếp cận nhận thức*)–
      - **CJS-3.120 §10** (*Tham gia: Thuật ngữ đầy đủ tiết lộ và khả năng quan sát*),
    - **Xác minh (Lớp C):** **CJS-3.110 §5** (*Giám sát: Thuật ngữ xác minh độc lập và tính toàn vẹn của tuyên bố*);
    - **Tính liên tục:**
      - **CJS-3.130 §16** (*Tính liên tục: Thuật ngữ toàn vẹn phụ thuộc và tiết lộ*),
      - **CJS-3.130 §19** (*Tính liên tục: Thuật ngữ suy giảm có kiểm soát và toàn vẹn dạng hỏng*),
      - **CJS-3.130 §21** (*Tính liên tục: Thuật ngữ vững chắc trước đối kháng và chống lạm dụng*).
  - [CS-19.305 §11 Quản trị rủi ro tích hợp (Lớp A/B)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*tính trung thực của hồ sơ phân loại trọng yếu*).
  - [Rủi ro sinh tồn](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk); [Hỏng hóc dây chuyền](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 “hệ thống” tại đây](#cs-local-systemic-classification-language).

</details>

<br>

*Nói đơn giản, đây là phép kiểm tra đầy đủ từ lớp A xuống P. Bảng mục trước là bản tóm tắt.*

Mục này chỉ quyết định lớp phù hợp. Các bảng sau nêu bước tiếp cho từng lớp từ A đến P:

- [§6 Các loại phụ thuộc (Dep-A–P)](#6-dependency-types-dep-ap): kết quả thứ hai cần ghi cùng lớp hệ thống
- [Tiểu mục 8-G Nghĩa vụ theo lớp hệ thống](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): nghĩa vụ Bên vận hành phải đáp ứng cho từng lớp và mức nghiêm ngặt
- [§8 Phân loại lại](#8-reclassification): khi nào phải kiểm tra lại và cách chuyển lên lớp cao hơn
