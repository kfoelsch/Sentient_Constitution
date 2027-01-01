<!-- locale: vi -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 90b409206c7ecbd02e51d16c0b9e078f9cbf124fc92429573d98835f771618b5 -->
<!-- source-title: 7.1 Four-Seat Separation Map -->
<!-- source-anchor: #71-four-seat-separation-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 7.1 Bản đồ Phân tách Bốn Vị trí

Mỗi **Hành vi Ràng buộc Trọng yếu** phải tuân thủ các biện pháp bảo vệ sau đây trong cùng hành vi đó:

- Vị trí khởi xướng không được xác minh hay cho phép hành vi của chính mình.
- Vị trí xác minh hoặc cho phép không được lưu giữ hồ sơ chính thức của hành vi đó.
- Vị trí xác minh hoặc cho phép không được rà soát khiếu nại đối với hành vi đó.
- Vị trí xác minh hoặc cho phép và vị trí rà soát khiếu nại phải nằm ngoài [Ranh giới Kiểm soát Trọng yếu](z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) của vị trí khởi xướng.

<details>
<summary><strong><span style="color: #2563eb;">Hướng dẫn người đọc (không có hiệu lực ràng buộc): bản đồ phân tách bốn vị trí</span></strong></summary>

> Bản đồ này cho thấy bốn chức năng và đường đi điển hình của một hành vi cùng Hồ sơ Hành vi của nó. Nó không thêm vị trí thứ năm, không quy định một trình tự chung cho mọi trường hợp, cũng không thay đổi các quy tắc của Chương 6 về độc lập, kiêm nhiệm vị trí tương xứng, hành động khẩn cấp hoặc chuyển khiếu nại.

</details>

<br>

```mermaid
flowchart TB
    I["Vị trí khởi xướng<br/><br/>Yêu cầu, đề xuất, vận hành,<br/>nêu yêu sách hoặc bắt đầu hành vi"]
    V["Vị trí xác minh hoặc cho phép<br/><br/>Kiểm tra bằng chứng và thẩm quyền;<br/>xác minh, cho phép, từ chối hoặc đặt điều kiện"]
    R["Vị trí lưu giữ hồ sơ chính thức<br/><br/>Ghi, sửa đổi, bảo quản<br/>và công bố Hồ sơ Hành vi"]
    C["Vị trí rà soát khiếu nại<br/><br/>Tiếp nhận và rà soát khiếu nại;<br/>sửa chữa, giới hạn hoặc chuyển đi"]
    I -->|hành vi hoặc yêu cầu| V
    V -->|quyết định xác định| R
    R -->|hồ sơ chính thức làm căn cứ cho| C
    C -->|kết quả rà soát| R
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style R fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#9333ea,color:#ffffff
```
