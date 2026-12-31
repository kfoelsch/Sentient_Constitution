<!-- locale: vi -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 5c5bdf482880c3642b97f0cb7c99fb45a906f093f4f52214fec573c182b82634 -->
<!-- source-title: 3. Four-Seat Constitutional Requirement -->
<!-- source-anchor: #3-four-seat-constitutional-requirement -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Yêu cầu Hiến pháp về bốn ghế

<details>
<summary><strong><span style="color: #2563eb;">Dấu vết</span></strong></summary>

- Thượng nguồn: [§1](#1-purpose-role-and-scope); [2.050 §17.3](core_02.050_governance_incentive_application.md#173-separation-of-duties); [2.040 §16.1](core_02.040_stewardship_capacity_principles.md#161-shared-stewardship-standard).
- Hạ nguồn: từ [§4](#4-independence-conflict-and-control-lines) đến [§10](#10-relationship-to-later-processes); [S6-A §6](subcore_06.010_constitutional_lanes.md#6-seat-catalog--process-role-archetypes-and-operational-boundaries) (*Danh mục vị trí — kiểu vai trò quy trình và ranh giới vận hành*).
- Đọc cùng: [§7](#7-proportional-scaling-and-merged-hosting) về lộ trình duy nhất cho phép bố trí chung.

</details>

<br>

*Nói đơn giản: mỗi hành vi có hiệu lực ràng buộc trọng yếu có bốn công việc — yêu cầu hoặc hành động, kiểm tra, lưu hồ sơ chính thức và xem xét khiếu nại. Các công việc vẫn tách biệt ngay cả khi tổ chức nhỏ được phép giao một cặp vị trí được cho phép cho cùng một chức vụ.*

<details>
<summary><strong><span style="color: #2563eb;">Hướng dẫn người đọc (không có hiệu lực vận hành): sơ đồ bốn vị trí</span></strong></summary>

> **Sơ đồ cho người đọc (không có hiệu lực vận hành).** Sơ đồ này thể hiện bốn vị trí và một vòng đời hồ sơ điển hình. Sơ đồ không bổ sung vị trí triển khai thứ năm, không yêu cầu mọi hành động phải chờ rà soát hoàn tất, và không thay đổi các quy tắc vận hành trong mục này và §§3–6.

</details>

<br>

```mermaid
flowchart TB
    subgraph Scope["Phạm vi và tính trọng yếu"]
        direction LR
        A["Quyết định quan trọng<br/><br/>hoặc hồ sơ chính thức"]
        H["Cùng quy tắc phân tách<br/><br/>cho quản trị viên sentient và AI"]
        M["Nguy cơ tổn hại, phụ thuộc,<br/><br/>hoặc phạm vi lớn hơn đòi hỏi phân tách chặt hơn"]
        A --> M
        H --> M
    end
    X["Vị trí khởi xướng không thể xác minh hành vi của chính mình;<br/><br/>người xác minh cũng không thể lưu hồ sơ<br/>hoặc xem xét khiếu nại"]
    Map["Sơ đồ vai trò của Hiến chương<br/><br/>phân vị trí cho hành vi này"]
    subgraph Seats["Bốn vị trí cốt lõi"]
        direction TB
        I["Vị trí khởi xướng<br/><br/>Yêu cầu, đề xuất, vận hành,<br/>đưa ra yêu sách hoặc bắt đầu hành vi"]
        V["Vị trí xác minh hoặc cho phép<br/><br/>Kiểm tra chứng cứ và thẩm quyền;<br/>cho phép, đặt điều kiện hoặc từ chối"]
        E["Vị trí ghi hồ sơ<br/><br/>Ghi, lập phiên bản, bảo quản<br/>và công bố hồ sơ chính thức"]
        C["Vị trí khiếu nại<br/><br/>Nhận và xem xét khiếu nại;<br/>sửa chữa, giới hạn hoặc định tuyến"]
        I -.->|vòng đời hồ sơ điển hình| V
        V -.->|cho phép| E
        E -.-> C
        Z["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    end
    Act["Thực hiện hoặc áp dụng<br/><br/>quyết định đã được cho phép"]
    M --> X
    X --> Map
    Map --> I
    Map --> V
    Map --> E
    Map --> C
    E -.->|phạm vi đã ghi hồ sơ| Act
    C -.->|kết quả đã xác nhận hoặc sửa chữa| Act
    style A fill:#1e293b,stroke:#64748b,color:#ffffff
    style H fill:#1e293b,stroke:#0f766e,color:#ffffff
    style M fill:#1e293b,stroke:#64748b,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Map fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style E fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Act fill:#1e293b,stroke:#9333ea,color:#ffffff
    style Z fill:none,stroke:none
```

Các mũi tên chấm bên trong ô vị trí thể hiện vòng đời hồ sơ điển hình. Mũi tên đến phần triển khai là liên kết truy nguyên, không phải trình tự bắt buộc phải chờ rà soát.

Mọi hành vi có hiệu lực ràng buộc trọng yếu đều có bốn vị trí khác nhau về chức năng. Chương Ba cung cấp ý nghĩa chuẩn tắc của các vị trí; mục này quy định cách phân công và các quy tắc không tương thích xuyên quy trình:

1. **[Vị trí Khởi xướng](definitions/subcore_03.accountability_governance_architecture.md#defa-s32-initiating-seat)** — yêu cầu, đề xuất, vận hành, đưa ra yêu sách hoặc bằng cách khác bắt đầu hành vi.
2. **[Vị trí Xác minh hoặc Cho phép](definitions/subcore_03.accountability_governance_architecture.md#defa-s39-verify-or-authorize-seat)** — đối chiếu chứng cứ và thẩm quyền với tiêu chuẩn áp dụng, rồi xác minh, cho phép, từ chối hoặc đặt điều kiện cho hành vi.
3. **[Vị trí Ghi Hồ sơ](definitions/subcore_03.accountability_governance_architecture.md#defa-s37-record-seat)** — ghi, lập phiên bản, lưu giữ, bảo quản và công bố [Hồ sơ Hành vi](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) về điều mà Vị trí Xác minh hoặc Cho phép đã xác định.
4. **[Vị trí Khiếu nại](definitions/subcore_03.accountability_governance_architecture.md#defa-s31-contest-seat)** — nhận và xem xét khiếu nại, ra lệnh sửa chữa hoặc giới hạn khi được cho phép, và định tuyến vấn đề nằm ngoài thẩm quyền của mình.

Các vị trí này áp dụng như nhau cho quản trị viên con người và AI. Nếu một hệ thống thực hiện hành vi, phê duyệt hành vi đó, rồi dùng nhật ký của chính nó làm bằng chứng, hệ thống đang cùng lúc nắm các vị trí khởi xướng, xác minh và ghi hồ sơ. Tự động hóa quy trình không làm cho việc kiểm tra trở nên độc lập.

Các kết hợp sau bị cấm đối với cùng một hành vi:

- vị trí khởi xướng không được xác minh hoặc cho phép hành vi của chính mình;
- vị trí xác minh hoặc cho phép không được nắm vị trí ghi hồ sơ;
- vị trí xác minh hoặc cho phép không được nắm vị trí khiếu nại; và
- Người vận hành hệ thống không được xác minh hoặc cho phép hành vi liên quan đến hệ thống đó, và cơ quan quản trị tổ chức không được xác minh hoặc cho phép hành vi liên quan đến tổ chức đó.

Các chương sau hoặc văn bản triển khai được dẫn nhập có thể cấm thêm các cách ghép vị trí đối với một quy trình cụ thể. Các văn bản đó không được cho phép cách ghép vị trí bị cấm ở đây.

Chuẩn nền chức năng bốn vị trí áp dụng ở mọi loại lớp. Câu hỏi được điều chỉnh theo lớp là liệu có thể gộp các vị trí hoặc để một người nắm nhiều vị trí hay không: với tổ chức hoặc hệ thống hoạt động trong phạm vi Lớp C, luôn khuyến nghị phân tách đầy đủ bốn vị trí; với phạm vi Lớp B, hầu như luôn phải yêu cầu; còn với phạm vi Lớp A thì luôn bắt buộc. Khi phạm vi pha trộn hoặc việc phân loại chưa chắc chắn, áp dụng phương án nghiêm ngặt nhất có thể áp dụng cho đến khi hồ sơ chứng minh được phương án thấp hơn.
