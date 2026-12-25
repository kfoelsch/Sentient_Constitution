<!-- locale: vi -->
<!-- source-file-sha256: 12b5f535466e3c1c5e2ebf2af9154889d3d47c89cfde218fdb504301e8c1000c -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 3.7 Sơ lược về quy trình

Biểu đồ tuân theo một Bên điều hành từ câu hỏi liệu nó có quan trọng đối với các bên khác hay không, thông qua việc xuất bản Điều lệ hệ thống hoặc Điều lệ tổ chức của mình và giữ cho nó luôn chính xác. Nếu một vấn đề không được khắc phục trong cửa sổ giải quyết, quy trình thuê tàu sẽ gửi vấn đề đó đến một cuộc đánh giá nằm ngoài chương này. Các phần sau phần này giải thích từng bước theo cùng một thứ tự.

<details>
<summary><strong><span style="color: #2563eb;">Hướng dẫn người đọc (không hoạt động): cách đọc biểu đồ</span></strong></summary>

> Nói một cách dễ hiểu: không ai cấp Điều lệ hệ thống hoặc Điều lệ tổ chức và không ai cần được phép hình thành. Một Đảng đặc quyền có hoạt động quan trọng đối với người khác sẽ công bố những gì họ tuyên bố có thẩm quyền thực hiện và ai giữ từng ghế, đồng thời những người nắm giữ các chức vụ chủ chốt của đảng đó sẽ bị kiểm tra. Người nắm giữ bị lỗi sẽ được thay thế hoặc nguyên nhân được khắc phục và Đảng được điều lệ sẽ tiếp tục. Nếu lỗi vẫn chưa được khắc phục khi thời hạn giải quyết kết thúc, diễn đàn có thể xem xét Bên được cấp phép, bắt đầu từ bước nhẹ nhất để bảo vệ người khác. Việc khiến Đảng Hiến chương thu hẹp lại dưới Loại L hoặc giải thể nó chỉ xảy ra nếu các bước nhẹ nhàng hơn không thành công. Một Đảng điều lệ đã bị giải tán không được phép quay trở lại khi khóa của nó vẫn còn hiệu lực.
>
> Mũi tên rắn là con đường chính. Mũi tên chấm là các trường hợp ngoại lệ và chuyển giao, được gắn nhãn với phần tạo ra chúng. Các hộp có thanh đôi bên thuộc về một chương khác hoặc thuộc về văn bản triển khai được tích hợp. Biểu đồ không thêm nhiệm vụ, chỗ ngồi hoặc lĩnh vực và không có bước nào trên đó là sự cấp phép.

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 Những gì bạn làm có thể ảnh hưởng vật chất đến người khác không?<br/>(Hạng L trở lên)"}
    C["§5, §6 Xuất bản Điều lệ hệ thống hoặc<br/>Điều lệ tổ chức<br/><br/>Mục đích, giới hạn, ai dựa vào nó,<br/>ai thay, ai giữ từng ghế"]
    H["§7 Công bố tuyên bố của người giữ chức vụ<br/><br/>Ai nắm giữ các chức vụ chủ chốt, ai kiểm soát<br/>họ, họ được khen thưởng như thế nào"]
    K["§9 Giữ nó đúng sự thật<br/><br/>Xem xét theo lịch trình<br/>Khắc phục mọi sự không khớp khi mở"]
    X[["Chương Tám — Chứng nhận căn chỉnh<br/><br/>Đối chiếu phạm vi với vận hành thực<br/><br/>Ngoài chương này"]]
    P["Lớp P: Điều lệ hệ thống hoặc<br/>Điều lệ tổ chức là tự nguyện<br/><br/>Xuất bản một bài không tạo ra nghĩa vụ<br/>dưới chương này<br/><br/>§4 Bạn không cần sự cho phép của bất kỳ ai để bắt đầu"]
    D{"§7 Việc kiểm tra đội hình có đạt không?"}
    F["§8 Chủ sở hữu không kiểm tra đội hình<br/><br/>Khắc phục lỗi không vào được Chartered Party:<br/>thay thế giá đỡ hoặc khắc phục nguyên nhân<br/>Một cửa sổ ngắn để trả lời,<br/>một cái dài hơn để giải quyết nó"]
    W{"§8 Cửa sổ phân giải vẫn mở phải không?"}
    R[["Tiểu lõi 12-C — Xem xét cấu trúc<br/><br/>Chỉ diễn đàn quyết định<br/>Bước nhẹ nhất bảo vệ người khác<br/><br/>Tiểu lõi Chương Mười Hai"]]
    E[["Tiểu lõi 12-C — Thu hẹp dưới Lớp L hoặc giải thể<br/><br/>Giải thể là biện pháp cuối<br/>§8.5 Bên đã giải thể không trở lại khi khóa còn hiệu lực<br/><br/>Tiểu lõi Chương Mười Hai"]]
    Q -->|"Đúng"| C
    Q -->|"KHÔNG"| P
    P -.->|"Trở thành tài liệu hoặc yêu cầu tuân thủ — §3"| C
    C --> H
    H --> D
    D -->|"Đúng"| K
    D -.->|"KHÔNG"| F
    F --> W
    W -.->|"Có: đã giải quyết, hãy kiểm tra lại"| D
    W -.->|"Không: vẫn chưa được giải quyết - §8.7"| R
    R -.->|"Các bước ít hơn không thành công"| E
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
