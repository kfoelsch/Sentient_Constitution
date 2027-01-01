<!-- locale: vi -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: cd5004d6eeced6eb0529e0d9eab0dc032b31411090b71645e3626f161081f0e9 -->
<!-- source-title: 6. Dependency Types (Dep-A–P) -->
<!-- source-anchor: #6-dependency-types-dep-ap -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-dependency-types-dep-ap"></a>
### 6. Các loại phụ thuộc (Dep-A–P)

<details>
<summary><strong><span style="color: #2563eb;">Dẫn chiếu</span></strong></summary>

- Nguồn: [Tiểu mục 8-B Đánh giá chứng nhận sự phù hợp hệ thống](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Đọc cùng: [Hồ sơ phân loại hệ thống](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).

</details>

<br>

*Nói đơn giản, lớp hệ thống nêu mức hệ trọng. Loại phụ thuộc nêu mức bên khác dựa vào và mức khó thay thế. Ghi cả hai.*

Mỗi hệ thống có một hoặc nhiều loại phụ thuộc sau:

| Loại phụ thuộc | Cách bên khác dựa vào | Có thể thay thế không? |
|-----------------|-----------------------|----------------------|
| <a id="dep-a-absolute-dependency"></a>**Dep-A — Phụ thuộc tuyệt đối** | Mất nó làm mất điều kiện sinh tồn ngay hoặc gần như ngay | Không: không có dự phòng, dư thừa hay thay thế khả thi trong khung thời gian **liên quan sinh tồn** |
| <a id="dep-b-operational-dependency"></a>**Dep-B — Phụ thuộc vận hành** | Họ cần nó để hoạt động **bình thường** | Có, trong khung thời gian liên quan sinh tồn |
| <a id="dep-c-broad-dependency"></a>**Dep-C — Phụ thuộc rộng** | Nó định hình đáng kể sự phối hợp, tương tác hoặc kết quả giữa người tham gia hay hệ thống, hoặc các quần thể, tổ chức hay hệ thống lớn hơn phụ thuộc một cách **rộng và lâu dài** | Thay thế có thể khó, nhưng họ vẫn giữ được chức năng cốt lõi khi thiếu nó |
| <a id="dep-l-limited-dependency"></a>**Dep-L — Phụ thuộc hạn chế** | Họ chỉ dựa vào nó trong bối cảnh **giới hạn** | Có, với thời gian và công sức hợp lý và không có tác động hệ thống |
| <a id="dep-p-no-meaningful-external-dependency"></a>**Dep-P — Không có phụ thuộc bên ngoài đáng kể** | Không ai phụ thuộc ngoài đơn vị riêng tư hoặc người tham gia tự nguyện | Không cần thay thế |

Xác định và ghi loại phụ thuộc như sau:

- **Dùng mức phụ thuộc mạnh nhất:** xét điều kiện bình thường, suy giảm và đối kháng. Bao gồm phụ thuộc qua chuỗi, hệ thống cùng hoạt động hoặc cộng dồn qua nhiều hệ thống.
- **Ghi cạnh lớp hệ thống:** [Hồ sơ phân loại hệ thống](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) phải nêu cả hai. Chữ thường trùng nhưng kết quả này không thay kết quả kia. Chẳng hạn nhà sản xuất rất lớn có thể ở lớp A chỉ do rủi ro trong khi người mua chỉ phụ thuộc ở Dep-L.
- **Nơi sử dụng:** loại phụ thuộc giúp xác định ai là Người quản trị hệ thống thiết yếu ([Tiểu mục 9-A §6 Phân loại với tư cách người quản lý](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward)) và liệu một thành phần có thể chịu nghĩa vụ nhẹ hơn ([CS-8.305 §7 Quản trị, tiết lộ và khiếu nại phân loại](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge)).
