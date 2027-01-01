<!-- locale: vi -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 95cd0cf785e74fbfefe99ddcef9fe66a284980ed9810d707c23c44f03c43ee84 -->
<!-- source-title: 8.1 Process Map -->
<!-- source-anchor: #81-process-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 8.1 Bản đồ Quy trình

```mermaid
flowchart TB
    D["Chương 6<br/><br/>Độc lập chức năng<br/>và phân tách nhiệm vụ"]
    H["Chương 5<br/><br/>Hiến chương Hệ thống<br/>và Hiến chương Tổ chức"]
    S["Chương 8<br/><br/>Chứng nhận phù hợp của hệ thống"]
    I["Chương 9<br/><br/>Chứng nhận phù hợp của tổ chức"]
    subgraph Q["Chương 10 · Hồ sơ Địa vị và đo lường"]
        direction LR
        E["Bằng chứng về hành vi hoặc kết quả<br/><br/>Được xác minh theo các Tiểu chương 3-A đến 3-C"]
        C["Hồ sơ đóng góp<br/><br/>và đo lường"]
        V["Hồ sơ vi phạm<br/><br/>và đo lường"]
    end
    subgraph N["Chương 10 đến Chương 13 · hiệu ứng địa vị"]
        direction LR
        U["Ghi nhận, phần thưởng,<br/><br/>chấp thuận năng lực"]
        R["Khóa địa vị,<br/><br/>sửa chữa và khắc phục"]
    end
    M["Chương 14<br/><br/>Rà soát hành vi sai trái chống hiến pháp"]
    L["Chương 12<br/><br/>Khóa Tín nhiệm do Chống Hiến pháp"]
    F["Diễn đàn theo Chương 15 và Chương 16<br/><br/>Giám sát, khiếu nại và rà soát kịp thời"]
    X["Chương 18 và Chương 19<br/><br/>Thực thi: thi hành lệnh ràng buộc,<br/>thực thi đặc biệt trong giới hạn"]
    D -.->|tách thẩm quyền trong bản đồ vị trí được công bố| H
    H -->|công bố phạm vi và vị trí của tổ chức| I
    H -->|công bố phạm vi và vị trí để chứng nhận| S
    D -.->|tách thẩm quyền ở mọi giai đoạn| I
    D -.->|tách thẩm quyền ở mọi giai đoạn| E
    D -.->|tách thẩm quyền ở mọi giai đoạn| F
    C --> U
    V --> R
    M -->|chỉ xác định cuối cùng| L
    V -->|kết luận đủ điều kiện<br/>và cáo buộc| M
    S -->|bằng chứng chứng nhận trọng yếu| E
    I -->|bằng chứng chứng nhận trọng yếu| E
    E -->|đóng góp đã xác minh| C
    E -->|vi phạm đã xác minh| V
    F -.->|giám sát mọi giai đoạn| E
    F -.->|giám sát chứng nhận tổ chức| I
    R -->|hiệu ứng cuối cùng được thi hành| X
    L -->|khóa được thi hành| X
    F -->|lệnh và kết quả| X
    F -.->|rà soát việc thực thi| X
    style H fill:#1e293b,stroke:#2563eb,color:#ffffff
    style D fill:#1e293b,stroke:#2563eb,color:#ffffff
    style S fill:#1e293b,stroke:#16a34a,color:#ffffff
    style I fill:#1e293b,stroke:#16a34a,color:#ffffff
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style V fill:#1e293b,stroke:#db2777,color:#ffffff
    style U fill:#1e293b,stroke:#9333ea,color:#ffffff
    style R fill:#1e293b,stroke:#9333ea,color:#ffffff
    style M fill:#1e293b,stroke:#db2777,color:#ffffff
    style L fill:#1e293b,stroke:#9333ea,color:#ffffff
    style F fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
```

Chuỗi quy trình vẫn là một tiến trình hiến pháp thống nhất vì mỗi giai đoạn chuyển tiếp một kết quả xác định, có thể rà soát. Nó vẫn bị giới hạn bởi hiến pháp vì:

- [**Bộ Tứ Hiến pháp**](core_00.000_preamble.md#constitutional-tetrad) đòi hỏi mọi giai đoạn phải giữ được sự tham gia, chịu giám sát, có trách nhiệm giải trình và kịp thời;
- [**Hai Mục tiêu Hiến pháp**](core_00.000_preamble.md#two-constitutional-aims) đòi hỏi tiến trình phải cùng lúc phục vụ **Hưng thịnh** và **Liên tục**; và
- các Sàn Quyền cấm mọi giai đoạn thu hẹp, đi vòng qua hoặc làm rỗng các bảo vệ không thể thương lượng.

Cùng nhau, các quy tắc này biến nghĩa vụ hiến pháp thành những hồ sơ và quyết định mà các thực thể có tri giác có thể kiểm tra, khiếu nại, sửa chữa và dựa vào trong thực tiễn, không chỉ trên giấy.
