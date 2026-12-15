<!-- Unreviewed §8 chart. Source subcore_10.040_standing_measurement.md; SHA-256 45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8. Source topology and styles retained. -->

```mermaid
flowchart TB
    subgraph PRE["Chỉ dùng Bảng 2 sau khi hoàn thành cả ba"]
        direction LR
        P1["Câu hỏi 1: xác nhận điều đã xảy ra"]
        P2["§3–§5, §6.2 Câu hỏi 2: đo lợi ích hoặc tổn thất đã xác<br/>minh"]
        P3["§7 Nguồn hiến định: xác định nguồn cần thiết"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["Các chiều: chiều sâu, phạm vi sinh thể có cảm nhận, tính<br/>dễ tổn thương, thời gian, độ bền hoặc tính không thể đảo<br/>ngược, tầm lan và tính thiết yếu hiến định"]
    K["Đánh giá đầy đủ hậu quả đã xác minh qua các chiều. Thương<br/>tích thể chất, sang chấn tâm lý, cưỡng ép, tước đoạt hoặc<br/>nguy hiểm tự do, tổn hại tích lũy và lợi ích hoặc tổn thất<br/>khác được công nhận"]
    E["Áp dụng tính tương xứng để ước tính tác động LEQU tích<br/>hợp. Các chiều định hình ước tính, không phải điểm cộng<br/>riêng"]
    A["Gán một mức từ ước tính tích hợp theo Bảng 2. Giải thích<br/>ảnh hưởng của từng chiều quan trọng và vì sao chiều bỏ qua<br/>không quyết định"]
    M["Mọi phân bổ phải truy vết, kiểm toán, khiếu nại được và<br/>đáp ứng Sàn Quyền. Đóng góp còn phải tránh chuyển gánh<br/>nặng ra ngoài và phù hợp hiến pháp"]
    D["Ghi tính chất hành vi thành mô tả riêng có thể truy vết.<br/>Chúng có thể chi phối quy trách nhiệm, cường độ rà soát,<br/>bảo vệ, khắc phục hoặc chỉ định Chương 13"]
    G["Không đổi mức chỉ vì nghĩa vụ, sơ suất, ý định, che giấu,<br/>lặp lại, tăng nặng, cưỡng ép, bạo lực, nguy hiểm tự do,<br/>khả năng sửa hay hậu quả ưa chọn. Không suy tính chất từ<br/>độ lớn hoặc thay độ lớn đã xác minh bằng tính chất"]
    Q{"Hậu quả đã xác minh có đổi tác động LEQU tích hợp không?"}
    Y(["Mức chỉ đổi trong phạm vi ước tính đổi"])
    N(["Tính chất hành vi không đổi mức"])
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
