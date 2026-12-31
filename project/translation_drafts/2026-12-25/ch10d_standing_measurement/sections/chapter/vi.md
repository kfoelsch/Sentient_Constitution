<!-- locale: vi -->
<!-- source-file-sha256: b490b6dd860c73c0e127655e13b1c8c8f4dbb6d538b1011ab719b62659459dac -->
<!-- canonical-section-sha256: 44b88cb8e1411c14d85601936cceb532e075f890a9640f1e4abeb0141b760f5e -->
<!-- source-title: SUBCORE 10-D: STANDING MEASUREMENT — QUESTION 2, HOW GOOD OR BAD WAS IT? -->
<!-- source-anchor: #subcore-10-d-standing-measurement--question-2-how-good-or-bad-was-it -->
<!-- translation-status: AI-assisted, unreviewed -->

# TIỂU LÕI 10-D: ĐO ĐỊA VỊ — CÂU HỎI 2, TỐT HAY XẤU ĐẾN MỨC NÀO?
<details>
<summary><strong><span style="color: #2563eb;">Vị trí trong bộ văn bản (không mang tính tác nghiệp): cấu trúc tệp và quy tắc đọc</span></strong></summary>

> Tệp này là **một phần của Hiến pháp Chủ thể có Cảm thụ** và **chỉ có tính ràng buộc khi đọc cùng** lõi còn lại như một văn bản. Tệp chứa **Tiểu lõi 10-D**, **Câu hỏi 2** (*tốt hay xấu đến mức nào?*): nền LEQU và giới hạn, chiều đầu vào đo, danh mục mô tả tuyến, ngữ pháp vị trí và thang chung, đầu vào hiến định để gán trục, thang LEQU tương xứng thống nhất, phép đo đóng góp chuẩn, minh họa và chuyển sang Câu hỏi 3 (**§3–§11**). Khung ba câu hỏi và **Câu hỏi 1** (*điều gì xảy ra?*), sự kiện đã xác minh, loại sự kiện, yêu cầu, lưu giữ và xử lý hồ sơ, nằm tại [Tiểu lõi 10-B](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened). Câu hỏi 3 tiếp tục tại [Tiểu lõi 10-F](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows), với xem xét giới hạn ở định danh sai phạm chống hiến pháp trong [Chương Mười Bốn](core_14.000_misconduct_designation.md#chapter-fourteen-anti-constitutional-misconduct-designation) cho kết luận đủ điều kiện ở vị trí 7–9 Trục Vi phạm. [README.md](README.md) giữ thứ tự đọc, phân chia ràng buộc/hỗ trợ và siêu dữ liệu ấn bản.

</details>

<details>
<summary><strong><span style="color: #2563eb;">Dấu vết</span></strong></summary>

- **Nguồn trước và các mục con:**
  - Liên kết thượng nguồn:
    - [Tiểu lõi 10-B §3](subcore_10.020_standing_assessment.md#3-the-three-questions) (*khung ba câu hỏi*);
    - [Tiểu lõi 10-B §4](subcore_10.020_standing_assessment.md#4-question-1--what-happened) đến [Tiểu lõi 10-B §8 Câu hỏi 1 — sự kiện đã xác minh, Hồ sơ, lưu giữ và xử lý](subcore_10.020_standing_assessment.md#8-handling-a-standing-record);
    - [Chương Một §8 Chuỗi Quy trình Thực tiễn Chính](core_01.000_constitutional_map.md#8-key-practical-process-pipelines) (*chuỗi Chương Tám đến Mười Sáu*).
- Các tiểu mục trong tệp này:
    - **Quy tắc đo:**
      - [§3](#3-question-2--how-good-or-bad-was-it) (*Câu hỏi 2 — nền LEQU, cầu nối địa vị, giới hạn và phạm vi*);
      - [§4](#4-magnitude-and-severity-input-dimensions) (*chiều đầu vào đo cho cả hai trục*);
      - [§5](#5-route-descriptor-catalogs-and-measurement-roles) (*danh mục mô tả tuyến*);
      - [§6](#6-slot-grammar-and-shared-scaling) (*ngữ pháp vị trí và thang chung*);
    - **Đầu vào, thang và phép đo:**
      - [§7](#7-constitutional-inputs-to-axis-assignment) (*chuyển nguồn hiến định*);
      - [§8](#8-unified-proportional-lequ-scale--contribution-and-violation-axes) (*thang LEQU tương xứng thống nhất cho hai trục*);
      - [§9](#9-standard-contribution-measures) (*phép đo đóng góp chuẩn do bên tiếp nhận công bố*);
    - **Ví dụ và chuyển tiếp:**
      - [§10](#10-measurement-illustrations) (*ví dụ đo đã giải*);
      - [§11](#11-hand-off-to-question-3--cross-question-measurement-hooks) (*chuyển sang Câu hỏi 3*).
- **Liên kết sau và đọc:**
  - Các mục con trong tệp:
    - [Tiểu lõi 10-F](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*tác động và tích hợp Câu hỏi 3*);
    - [Chương Mười Bốn](core_14.000_misconduct_designation.md#chapter-fourteen-anti-constitutional-misconduct-designation) (*chỉ định danh — không mở lại phép đo Câu hỏi 2*).
  - Đọc cùng: [*Trạng thái Địa vị, Đóng góp và Vi phạm*](definitions/subcore_03.accountability_standing.md#defa3-standing-state-contribution-and-violation) (S3-J) (*dẫn đến định nghĩa chuẩn*).
  - Ví dụ đã giải (không thêm quy tắc), trong [CJS-14.105 Tình huống áp dụng](corpus_joint_structure/cjs_14.105_application_vignettes.md#cjs-14105-application-vignettes) (xem [§10 Minh họa Phép đo](#10-measurement-illustrations)):
    - [CJS-14.105 §8 Phục hồi Ven sông Hợp tác (Đo Đóng góp)](corpus_joint_structure/cjs_14.105_application_vignettes.md#cjs-14105-8-riparian-cooperative-restoration-contribution-measurement) đo đóng góp đã xác minh, và
    - [CJS-14.105 §9 Sao nhãng của Người Quản lý Lưu vực và Kết quả Kiểm tra Bị giấu (Đo Vi phạm)](corpus_joint_structure/cjs_14.105_application_vignettes.md#cjs-14105-9-watershed-steward-negligence-with-concealed-test-results-violation-measurement) đo vi phạm đã xác minh.

</details>

<br>

Tiểu lõi 10-D là nơi được giao **Câu hỏi 2**, đo sự kiện [Tiểu lõi 10-B](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened) đã xác minh.
