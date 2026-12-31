<!-- locale: vi -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. Xác định lớp hệ thống

<details>
<summary><strong><span style="color: #2563eb;">Dẫn chiếu</span></strong></summary>

- **Định tuyến chủ đề:**
  - [§3](#3-how-to-classify-a-system) (*Cách phân loại hệ thống* — Chương Ba (*Định nghĩa nền tảng*) quy định ý nghĩa; Tiểu mục này áp dụng).
  - [§6](#6-dependency-types-dep-ap) (*Các loại phụ thuộc* — trục kép với danh mục này).
- **Hạ nguồn:**
  - **Quy tắc cho từng lớp hệ thống:** [§5 Các phép kiểm tra lớp hệ thống](#5-the-system-class-tests).
  - **Hệ quả của lớp hệ thống:** [§7 Nghĩa vụ từng lớp hệ thống](#7-duties-for-each-system-class); [§8 Phân loại lại](#8-reclassification).
- **Đọc cùng:**
  - **Định nghĩa:**
    - [Tác động trọng yếu](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [Tính trọng yếu](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [Quản trị theo phân loại](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **Thuật ngữ triển khai:**
      - [Rủi ro](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [Sự phụ thuộc](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [Hỏng hóc dây chuyền](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [Rủi ro sinh tồn](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [Tính hệ thống](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [Tính trọng yếu hệ thống](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [Hồ sơ phân loại hệ thống](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **Các mục liên quan:**
    - [Chương Mười sáu §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*các mức trọng yếu của cơ quan phân xử A/B/C/L/P, chỉ trùng chữ cái*).
    - [Tiểu mục 9-A §6 Phân loại với tư cách người quản lý](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSS theo lớp tác động và Dep-A / Dep-B; lớp C có điều kiện).

</details>

<br>

*Nói đơn giản, đây là bước 2 của phân loại hệ thống. Bắt đầu từ kết quả rủi ro, so sánh với từng lớp và chọn lớp cao nhất phù hợp.*

Mục này lấy rủi ro, tác động và phụ thuộc được đánh giá theo [§3 Cách phân loại hệ thống](#3-how-to-classify-a-system) và tìm **lớp tác động** của hệ thống, tức mức nghiêm trọng và tính cấu trúc của tác động, cùng nghĩa vụ chung theo mức mà nó mang. Làm theo thứ tự sau:

1. **Kiểm tra rủi ro trước:** LEQU có rủi ro hằng năm đặt lớp thấp nhất ([§4.1 Đường rủi ro](#41-risk-line)).
2. **Áp dụng các phép kiểm tra khác:** bắt đầu từ lớp A ([§5.1 Lớp A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) và xuống đến lớp P ([§5.5 Lớp P](#55-class-p-personal-private-use-isolated-and-experimental-systems)).
3. **Chọn mức cao nhất áp dụng được:** nếu nhiều lớp phù hợp, phân loại **cao nhất áp dụng được** chi phối. Dùng khi rủi ro đáng tin cậy chạm đến bất kỳ điều nào sau đây:
   - **thiết yếu cho sinh tồn** hệ thống
   - **nền tảng** hạ tầng
   - **quy mô lớn** phúc lợi của các thực thể
4. **Khi chưa chắc chắn:** quản trị ở lớp cao nhất hợp lý cho đến khi giải quyết ([CS-8.305 §1.2 Phân loại và rủi ro sinh tồn](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
