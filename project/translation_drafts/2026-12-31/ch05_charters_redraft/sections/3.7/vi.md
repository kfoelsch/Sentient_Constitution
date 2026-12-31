<!-- locale: vi -->
<!-- source-file-sha256: 933a76109b8a6e3f6b316017c2942cd00ff97da69ea7546470e20e4e5cac633f -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Haiku, 2026-12-31; checked against the English by a separate Claude Sonnet pass -->

#### 3.7 Tổng quan Quy trình

Sơ đồ theo dõi một Bên vận hành từ câu hỏi liệu nó có trọng yếu đối với người khác hay không, qua việc công bố Hiến chương Hệ thống hoặc Hiến chương Tổ chức, đến việc giữ cho văn bản luôn chính xác. Nếu vấn đề không được khắc phục trong thời hạn giải quyết, quy trình lập hiến chương chuyển nó sang một đợt rà soát được quy định bên ngoài chương này. Các mục sau đó giải thích từng bước theo đúng thứ tự này.

<details>
<summary><strong><span style="color: #2563eb;">Hướng dẫn người đọc (không có hiệu lực ràng buộc): cách đọc sơ đồ</span></strong></summary>

> Nói đơn giản: không ai cấp Hiến chương Hệ thống hay Hiến chương Tổ chức, và không ai cần xin phép để thành lập. Một Bên có Hiến chương mà hoạt động có tính trọng yếu đối với người khác sẽ công bố những gì nó tuyên bố có thẩm quyền làm và ai giữ mỗi vị trí, và những người giữ các chức vụ then chốt của nó sẽ được kiểm tra. Người không đạt sẽ bị thay thế, hoặc nguyên nhân được khắc phục, và Bên có Hiến chương tiếp tục hoạt động. Nếu sự thất bại vẫn chưa được khắc phục khi thời hạn giải quyết kết thúc, một diễn đàn có thể rà soát Bên có Hiến chương, bắt đầu từ biện pháp nhẹ nhất bảo vệ người khác. Việc buộc Bên có Hiến chương thu nhỏ xuống dưới Hạng L, hoặc giải thể nó, chỉ diễn ra khi các biện pháp nhẹ hơn đã thất bại. Một Bên có Hiến chương đã giải thể không được quay lại khi khóa đối với nó vẫn còn hiệu lực.
>
> Mũi tên liền là đường chính. Mũi tên chấm là ngoại lệ và các bước chuyển giao, được ghi nhãn theo mục quy định chúng. Các hộp có vạch đôi hai bên thuộc về chương khác hoặc văn bản triển khai đã được đưa vào. Sơ đồ không thêm nghĩa vụ, vị trí hay trường thông tin nào, và không bước nào trên đó là sự cấp phép.

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 Việc bạn làm có thể tác động trọng yếu đến người khác không?<br/>(Hạng L trở lên)"}
    C["§5, §6 Công bố Hiến chương Hệ thống hoặc<br/>Hiến chương Tổ chức<br/><br/>Mục đích, giới hạn, ai dựa vào nó,<br/>ai thay đổi nó, ai giữ mỗi vị trí"]
    H["§7 Công bố văn bản về người giữ chức vụ<br/><br/>Ai giữ các chức vụ then chốt, ai kiểm soát<br/>họ, họ được thưởng thế nào"]
    K["§9 Giữ cho văn bản luôn đúng<br/><br/>Rà soát theo lịch<br/>Công khai khắc phục mọi sai lệch"]
    X[["Chương 8 — Chứng nhận phù hợp<br/><br/>Đối chiếu phạm vi với hoạt động thực tế<br/><br/>Nằm ngoài chương này"]]
    P["Hạng P: Hiến chương Hệ thống hoặc<br/>Hiến chương Tổ chức là tự nguyện<br/><br/>Công bố một văn bản không tạo ra nghĩa vụ<br/>theo chương này<br/><br/>§4 Bạn không cần ai cho phép để bắt đầu"]
    D{"§7 Kiểm tra thành lập có đạt không?"}
    F["§8 Một người giữ vị trí không đạt kiểm tra thành lập<br/><br/>Khắc phục nguyên nhân thất bại, không phải Bên có Hiến chương:<br/>thay người giữ vị trí, hoặc khắc phục nguyên nhân<br/>Thời hạn ngắn để trả lời,<br/>thời hạn dài hơn để giải quyết"]
    W{"§8 Thời hạn giải quyết còn mở không?"}
    R[["Tiểu chương 12-C — Rà soát cấu trúc<br/><br/>Chỉ diễn đàn mới quyết định<br/>Biện pháp nhẹ nhất bảo vệ người khác<br/><br/>Tiểu chương của Chương 12"]]
    E[["Tiểu chương 12-C — Thu nhỏ xuống dưới Hạng L, hoặc giải thể<br/><br/>Giải thể chỉ là bước cuối cùng<br/>§7.5 Bên có Hiến chương đã giải thể không được<br/>quay lại khi khóa còn hiệu lực<br/><br/>Tiểu chương của Chương 12"]]
    Q -->|"Có"| C
    Q -->|"Không"| P
    P -.->|"Trở nên trọng yếu, hoặc tuyên bố tuân thủ — §3"| C
    C --> H
    H --> D
    D -->|"Có"| K
    D -.->|"Không"| F
    F --> W
    W -.->|"Có: đã giải quyết, kiểm tra lại"| D
    W -.->|"Không: vẫn chưa giải quyết — §8.7"| R
    R -.->|"Các biện pháp nhẹ hơn thất bại"| E
    K -.->|"§9"| X
    style Q fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#2563eb,color:#ffffff
    style H fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#1e293b,stroke:#2563eb,color:#ffffff
    style X fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style F fill:#1e293b,stroke:#db2777,color:#ffffff
    style W fill:#1e293b,stroke:#db2777,color:#ffffff
    style R fill:#1e293b,stroke:#16a34a,color:#ffffff
    style E fill:#1e293b,stroke:#16a34a,color:#ffffff
```
