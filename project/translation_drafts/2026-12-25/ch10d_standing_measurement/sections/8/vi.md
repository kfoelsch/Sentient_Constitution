<!-- locale: vi -->
<!-- source-file-sha256: b490b6dd860c73c0e127655e13b1c8c8f4dbb6d538b1011ab719b62659459dac -->
<!-- canonical-section-sha256: 9ca49a8038abfb0ecb9ea4ba02bf90e5fb097d599954be66c90e88278cbecbbc -->
<!-- source-title: 8. Unified Proportional LEQU Scale — Contribution and Violation Axes -->
<!-- source-anchor: #8-unified-proportional-lequ-scale--contribution-and-violation-axes -->
<!-- translation-status: AI-assisted, unreviewed -->

### 8. Thang LEQU tỷ lệ thống nhất — Trục Đóng góp và Trục Vi phạm

<details>
<summary><strong><span style="color: #2563eb;">Hướng dẫn đọc (không có hiệu lực) — cấp số nhân năm</span></strong></summary>

> Thang dùng cấp số nhân năm neo tại `s` = 7 = một LEQU. Với mỗi trục, độ lớn tối thiểu của vị trí `s` là `5^(s−7)` LEQU cho vị trí 2 đến 9. Vị trí 1 bắt đầu từ không. Triển khai được thông qua có thể công bố ngưỡng số và ví dụ hiệu chuẩn. Vị trí 1 gồm cơ sở hiến định đã xác minh trên Trục Đóng góp và mất mát đã xác minh dưới ngưỡng dương đầu tiên trên Trục Vi phạm. Không có đóng góp hay vi phạm tự nó không phải hồ sơ `s` = 1.
>
> **Mốc dễ đọc.** Dùng đời người 80 năm làm ví dụ hiệu chuẩn, đọc cột giữa lên trên như lợi ích tương đương một đời, thời gian dùng được hoặc nguồn lực và năng lực phù hợp quyền được thêm. Đọc xuống như mất mát, tước đoạt, lãng phí hay mất cơ hội tương đương. Riêng lượng tài nguyên không được tính. Kết quả hiến định được tạo hay ngăn ngừa mới quyết định.

</details>

<details>
<summary><strong><span style="color: #2563eb;">Dấu vết</span></strong></summary>

- Liên kết thượng nguồn: [§6 Quy tắc Vị trí và Điều chỉnh Quy mô Chung](#6-slot-grammar-and-shared-scaling).
- Đọc cùng: [§7 Đầu vào Hiến định cho Gán Trục](#7-constitutional-inputs-to-axis-assignment).

</details>

<br>

*Nói đơn giản, **Bảng 2** đặt đóng góp và vi phạm đã xác minh trên cùng thang tác động tương xứng. Vị trí cao hơn chỉ lợi ích hoặc mất mát hiến định tổng hợp lớn hơn. Hồ sơ và trục vẫn riêng biệt. Thang so độ lớn, không đánh giá giá trị đạo đức và không cho trợ giúp bù tổn hại.*

Sơ đồ theo dõi một lần phân vị trí từ đầu đến cuối. Sơ đồ thể hiện thứ tự thực hiện, khác thứ tự danh sách bên dưới nêu từng quy tắc.

```mermaid
flowchart TB
    subgraph PRE["Chỉ dùng Bảng 2 sau khi hoàn tất cả ba bước"]
        direction LR
        P1["Câu hỏi 1<br/><br/>Xác nhận sự việc"]
        P2["§3–§5, §6.2 Câu hỏi 2<br/><br/>Đo lợi ích hoặc mất mát đã xác minh"]
        P3["§7 Nguồn hiến định<br/><br/>Đã xác định nguồn cần thiết"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["Các chiều quy mô<br/><br/>Chiều sâu, phạm vi hữu thể,<br/>tính dễ tổn thương, thời lượng,<br/>độ bền hay không thể đảo ngược,<br/>tầm phủ và tầm quan trọng hiến định"]
    K["Hệ quả đã xác minh<br/><br/>Đánh giá đầy đủ qua các chiều quy mô<br/>Thương tích thể chất, sang chấn tâm lý, cưỡng ép, tước đoạt hay nguy cơ với tự do, tổn hại tích lũy và lợi ích hay mất mát khác được công nhận"]
    E["Áp dụng Tính tương xứng<br/><br/>Ước tính tác động LEQU tổng hợp<br/>Các chiều định hình ước tính, không là điểm cộng riêng"]
    A["Phân một vị trí<br/><br/>Theo ước tính tổng hợp và Bảng 2<br/>Giải thích ảnh hưởng của từng chiều đáng kể và vì sao chiều bỏ qua không quyết định"]
    M["Mọi phân vị trí phải đáp ứng<br/><br/>Khả năng truy vết, kiểm toán, tranh luận và Sàn Quyền áp dụng<br/>Đóng góp còn phải không đẩy hại ra ngoài và phù hợp hiến định"]
    D["Ghi tính chất hành vi<br/><br/>Như mô tả truy vết riêng<br/>Có thể quyết định quy trách nhiệm, mức rà soát, bảo đảm, khắc phục hay danh định Chương Mười Ba"]
    G["Không nâng hay hạ vị trí<br/><br/>Chỉ vì nghĩa vụ, sơ suất, ý định, che giấu, lặp lại, tăng nặng, cưỡng ép, bạo lực, nguy cơ tự do, khả năng sửa hay hệ quả ưa muốn<br/>Không suy tính chất từ độ lớn hoặc thay độ lớn đã xác minh bằng tính chất"]
    Q{"Hệ quả đã xác minh có đổi tác động LEQU tổng hợp không?"}
    Y(["Vị trí chỉ đổi đến mức ước tính mới dẫn tới"])
    N(["Tính chất hành vi không đổi vị trí"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|Có| Y
    Q -->|Không| N
    style PRE fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style P1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P3 fill:#1e293b,stroke:#64748b,color:#ffffff
    style Dm fill:#1e293b,stroke:#64748b,color:#ffffff
    style K fill:#1e293b,stroke:#64748b,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style A fill:#1e293b,stroke:#db2777,color:#ffffff
    style M fill:#1e293b,stroke:#ea580c,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style G fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Y fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#64748b,color:#ffffff
```

Áp dụng **Tính Tương xứng** để ước tính tác động LEQU tổng hợp dựa trên độ sâu, phạm vi hữu tri, tính dễ bị tổn thương, thời lượng, độ bền hoặc tính không thể đảo ngược, phạm vi và tính trọng yếu về hiến pháp. Các chiều này định hình ước tính LEQU; chúng không phải phần thưởng ô độc lập.

- **Thứ tự và vị trí:**
  - Dùng **Bảng 2** sau khi Câu hỏi 1 xác nhận sự việc, Câu hỏi 2 đo lợi ích hoặc mất mát đã xác minh, áp dụng **mục 3–5 và 6.2** và xác định nguồn hiến định theo **mục 7**.
  - Phân một ô dựa trên ước tính LEQU tổng hợp.
    - Giải thích mỗi chiều co giãn trọng yếu ảnh hưởng đến ước tính ra sao và vì sao các chiều bị bỏ qua không chi phối.
    - Mọi lần phân ô phải đáp ứng:
      - khả năng truy nguyên;
      - khả năng kiểm toán;
      - khả năng phản biện; và
      - Sàn Quyền áp dụng.
    - Đóng góp còn phải đáp ứng việc không ngoại hóa và thẳng hàng với Hiến pháp.
- **Tính chất và hệ quả:**
  - Ghi sự kiện về tính chất hành vi như mô tả truy vết riêng, không dùng làm thay đổi vị trí. Quy tắc ở [§4.2.2 Cách Ghi Phương thức Gây Tổn hại](#422-how-the-way-a-harm-was-caused-is-recorded).
  - Đánh giá đầy đủ hệ quả đã xác minh của hành động hoặc quá trình hành vi qua các chiều co giãn trọng yếu, bao gồm:
    - **Thể chất và tinh thần:**
      - thương tích thể chất;
      - sang chấn tâm lý;
    - **Cưỡng ép và tự do:**
      - tác động cưỡng ép;
      - tước đoạt hoặc nguy hiểm đối với tự do;
    - **Tích lũy và khác:**
      - tổn hại tích lũy; và
      - lợi ích hoặc tổn thất khác được Hiến pháp công nhận.
  - Không suy ra đặc điểm hành vi từ mức độ và không thay thế mức độ đã xác minh bằng đặc điểm hành vi.

**Bảng 2** liệt kê chín vị trí theo thứ tự. Mỗi hàng nêu số `s`, lượng lợi ích thêm hoặc mất mát áp đặt đạt vị trí đó (lấy đời người 80 năm làm ví dụ hiệu chuẩn) và tên trên mỗi trục. Ngưỡng giống nhau nhưng tên riêng biệt. Vị trí đóng góp và vi phạm là hồ sơ khác nhau, không bù trừ.

| `s` | Hiệu chỉnh theo tuổi thọ người 80 năm — lợi ích bổ sung / tổn thất áp đặt | Trục Đóng góp | Trục Vi phạm |
| ---: | --- | --- | --- |
| 1 | Ít hơn khoảng **9 ngày** | **Đóng góp nền tảng nhỏ** — đáp ứng mốc nền tảng hiến pháp đã xác minh cho phạm vi được đánh giá; mọi cải thiện đo được vẫn dưới `s` = 2. | **Tác động Hiến pháp nhỏ** — tổn thất hoặc suy giảm vận hành đã xác minh dưới `s` = 2, bao gồm khiếm khuyết hình thức không có tổn hại thực chất được chứng minh. |
| 2 | Khoảng **9–47 ngày** | **Đóng góp nền tảng thấp** — hoạt động đáng tin cậy, có giới hạn và vượt mức nền tảng tối thiểu trong cấp tác động này. | **Tác động Hiến pháp thấp** — tổn thất có giới hạn đã xác minh trong cấp tác động này. |
| 3 | Khoảng **47 ngày–8 tháng** | **Đóng góp tích cực đáng kể** — lợi ích có thể chứng minh vượt mức nền tảng trong cấp tác động này. | **Tác động Hiến pháp đáng kể** — tổn thất đáng kể đã xác minh trong cấp tác động này. |
| 4 | Khoảng **8 tháng–3,2 năm** | **Đóng góp tích cực quan trọng** — lợi ích đã xác minh sâu hơn, lâu dài, lặp lại, đáp ứng tính dễ bị tổn thương hoặc rộng hơn. | **Tác động Hiến pháp quan trọng** — tổn thất hiến pháp quan trọng đã xác minh. |
| 5 | Khoảng **3,2–16 năm** | **Đóng góp tích cực nghiêm trọng trong quản trị** — quản trị, phối hợp, duy trì, sửa chữa bền vững hoặc lợi ích duy trì tương đương. | **Tác động Hiến pháp nghiêm trọng** — tổn thất hiến pháp nghiêm trọng đã xác minh. |
| 6 | Khoảng **16–80 năm** | **Đóng góp tích cực lớn trong quản trị** — lợi ích lớn đã xác minh, tiến gần một LEQU. | **Tác động Hiến pháp lớn** — tổn thất lớn đã xác minh, tiến gần một LEQU. |
| 7 | Khoảng **1–5 đời** (**80–400 năm**) | **Người tiên phong được công nhận** — ít nhất một LEQU lợi ích đã xác minh và thẳng hàng với Hiến pháp. | **Tác động Hiến pháp nặng nề** — ít nhất một LEQU tổn thất hiến pháp đã xác minh. |
| 8 | Khoảng **5–25 đời** (**400–2.000 năm**) | **Người tiên phong xuất sắc** — lợi ích đã xác minh vượt đáng kể `s` = 7. | **Tác động Hiến pháp đặc biệt nghiêm trọng** — tổn thất đã xác minh vượt đáng kể `s` = 7. |
| 9 | Ít nhất **25 đời** (**2.000+ năm**) | **Người tiên phong tiêu biểu** — lợi ích đã xác minh vượt đáng kể `s` = 8. | **Tác động Hiến pháp thảm khốc** — tổn thất đã xác minh vượt đáng kể `s` = 8. |

<details>
<summary><strong><span style="color: #2563eb;">Ghi chú liên vận triển khai</span></strong></summary>

> Công cụ này chứa tài liệu liên vận cho triển khai. Nó hỗ trợ các loại có hiệu lực của tệp và không tạo hệ phân loại song song.

Các trường máy đọc được để hiển thị ô (`sub_tier`, `sub_tier_display` và các trường hiển thị liên quan) được định nghĩa tại [CH06_NINE_SLOT_STANDING_SCALE.md](implementation/CH06_NINE_SLOT_STANDING_SCALE.md) và [ch06_nine_slot_constants.json](implementation/ch06_nine_slot_constants.json). Sơ đồ bốn dải của triển khai vẫn là phương tiện hỗ trợ tương tác và không bổ sung cột dải chính vào **Bảng 2** có hiệu lực.

Phương pháp tham chiếu và ví dụ phân vị trí, gồm hữu thể có trọng số, điểm kiểm tra trạng thái đã lưu và không có tử vong cố định, nằm trong [LEQU_CALIBRATION_REFERENCE.md](implementation/LEQU_CALIBRATION_REFERENCE.md). Các phép tính không thay ngưỡng chung và quy tắc phân tương xứng ở **mục 8**, không phân hồ sơ đang hoạt động hay quyết định ai được tính.

Triển khai được thông qua có thể công bố ước tính LEQU và nhãn theo khóa. Các trợ giúp này không được thay ngưỡng chung và quy tắc phân tương xứng ở **mục 8** hay bảo đảm danh định Chương Mười Bốn, trừ qua thay đổi **tài liệu phù hợp**.

</details>
