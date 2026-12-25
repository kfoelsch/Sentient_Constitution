<!-- locale: vi -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 14abcb15ce8da25128f620065bdebe3966e29b77d1ecb052c353cff0e67e7ac7 -->
<!-- source-title: 4. Question 1 — What Happened? -->
<!-- source-anchor: #4-question-1--what-happened -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-question-1--what-happened"></a>


### 4. Câu hỏi 1 — Điều gì xảy ra?

<details>
<summary><strong><span style="color: #2563eb;">Dấu vết</span></strong></summary>

- Liên kết thượng nguồn: [§3](#3-the-three-questions) (*khung ba câu hỏi*); [Tiểu lõi 3-A đến 3-C](subcore_03.010_definition_structure.md) (*hồ sơ, xác minh và truy nguyên định nghĩa đến kết quả*).
- Thành phần Bộ Tứ: **tham gia**; **giám sát** (khả năng tranh luận và đường khiếu nại). Mục tiêu chính: **Phát triển** và **Liên tục** (hồ sơ truy nguyên giữ riêng kết luận đóng góp và vi phạm để đo sau).
- Liên kết hạ nguồn:
  - [§4.2](#42-silence-is-the-default) đến [§4.7](#47-forum-boundary) (*the Câu hỏi 1 rules*);
  - [§5](#5-question-1-event-type-guide--what-kind-of-help-or-harm-occurred) đến [§8](#8-handling-a-standing-record) (*loại sự kiện, yêu cầu hồ sơ, lưu giữ và xử lý*);
  - [Tiểu lõi 10-D §3](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) đến [Tiểu lõi 10-D §8 đo Câu hỏi 2](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes); và
  - [Tiểu lõi 10-F Tích hợp Địa vị](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*Câu hỏi 3*).

</details>

<br>

*Nói đơn giản, Câu hỏi 1 lập tường thuật có giới hạn, có thể khiếu nại về điều xảy ra. Nó xác định chủ thể, sự kiện hay mẫu, thời kỳ, sự kiện đã xác minh và trạng thái hồ sơ trước khi xét mức hay hệ quả. Trợ giúp và vi phạm đã xác minh dùng Hồ sơ riêng để không bên nào xóa bên kia. Đây không là điểm nổi tiếng hay nhãn mơ hồ.*

**Hồ sơ Địa vị** là hồ sơ có giới hạn dùng cho chủ thể, phạm vi chức năng, thời kỳ hồ sơ, trạng thái xem xét và bối cảnh quyết định cụ thể. Trước khi đo phải xác lập:

- **Chủ thể và thời gian:**
  - Hồ sơ liên quan ai hay điều gì;
  - liên quan sự kiện có giới hạn hay mẫu xác định;
  - khi nào và ở đâu hành vi và tác động liên quan xảy ra;
- **Sự kiện và trạng thái:**
  - sự kiện nào đã xác minh và còn tranh chấp;
  - bằng chứng, quy thuộc và đường khiếu nại nào hỗ trợ kết luận; và
  - trạng thái hiện tại về xem xét, sửa và thay Hồ sơ.

Sơ đồ theo sự kiện để xem có kích hoạt Hồ sơ và Hồ sơ chứa gì; các tiểu mục nêu từng quy tắc. Nhánh «không» rẽ phải khỏi đường chính.

```mermaid
flowchart TB
    SP1["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SP2["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    E(["Sự kiện<br/><br/>Sự kiện có giới hạn hay mẫu xác định<br/>của hành vi lặp lại"])
    D{"§4.3, §4.5, §6<br/>Căn cứ đã xác minh?"}
    O["§7 Mở hồ sơ<br/><br/>Thẩm quyền được nêu tên phê duyệt.<br/>Người lưu giữ riêng ghi mục.<br/>§4.2 Báo cho chủ thể"]
    C["§4 Điều mỗi hồ sơ nêu<br/><br/>Chủ thể, phạm vi và thời kỳ<br/>Một sự kiện hay mẫu xác định<br/>Sự kiện đã xác minh và tranh chấp<br/>Bằng chứng, quy thuộc và đường khiếu nại<br/>Trạng thái xem xét, sửa và thay"]
    subgraph K["§4.1 Hai loại hồ sơ, không gộp thành điểm ròng"]
        Con["§4.1 Hồ sơ đóng góp<br/><br/>Trợ giúp đã xác minh<br/>Tiểu lõi 10-D §4.2 Đo trên Trục Đóng góp"]
        Vio["§4.1 Hồ sơ vi phạm<br/><br/>Tổn hại đã xác minh, gồm thất bại trách nhiệm giải trình<br/>Tiểu lõi 10-D §4.2 Đo trên Trục Vi phạm"]
        Con ~~~ Vio
    end
    L["§4.4 Hồ sơ liên kết<br/><br/>Một chủ thể có thể có nhiều hồ sơ theo thời gian.<br/>Chúng dẫn chiếu nhưng không bù nhau"]
    X[["Tiểu lõi 10-F — Câu hỏi 3<br/><br/>Ngoài tệp này<br/><br/>Hệ quả rút từ hồ sơ<br/>và không viết lại hồ sơ"]]
    N["§4.3 Không kích hoạt<br/><br/>Cáo buộc, sự nổi tiếng<br/>hay bất đồng được bảo vệ"]
    S(["§4.2 Im lặng là mặc định<br/><br/>Không hồ sơ. Đây là trạng thái thường<br/>và không nói gì về ai"])
    E --> D
    D ~~~ SP1
    SP1 ~~~ SP2
    D -->|Có| O
    D -->|Không| N
    N --> S
    O --> C
    C --> K
    K --> L
    L -.->|"§4.1 — mọi hệ quả<br/>phải truy về hồ sơ"| X
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#ea580c,color:#ffffff
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#ea580c,color:#ffffff
    style O fill:#1e293b,stroke:#ea580c,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style Con fill:#1e293b,stroke:#db2777,color:#ffffff
    style Vio fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style L fill:#1e293b,stroke:#db2777,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style SP1 fill:none,stroke:none,color:#111111
    style SP2 fill:none,stroke:none,color:#111111
```

