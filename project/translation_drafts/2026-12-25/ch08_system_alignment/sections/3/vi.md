<!-- locale: vi -->
<!-- source-file-sha256: 219761e9eb86bd6e2fc867cff1ff771e3ab96fae22217383aff1b28ce62b6edc -->
<!-- canonical-section-sha256: aa86da9bf62a8f3d47683d0ebaa5b4a9983b9feaa93ed3b751b1796ebf3b701c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Trình tự chứng nhận

```mermaid
flowchart TB
  subgraph Sys["Hệ thống và người vận hành"]
    direction TB
    S1["1. Phân loại hệ thống<br/>và nộp bằng chứng"]
    S2["2. Đánh giá rủi ro và<br/>lập kế hoạch bảo vệ"]
    S3["3. Hoàn tất thông báo và<br/>điều kiện trước vận hành"]
    S4["4. Vận hành, giám sát<br/>và ứng phó sự cố"]
  end
  subgraph Con["Diễn đàn Hiến pháp và Giám sát"]
    direction TB
    C1["A. Xác minh hạng và<br/>đánh giá rủi ro độc lập"]
    C2["B. Đánh giá lĩnh vực và<br/>xác minh công bố rủi ro"]
    C3["C. Xem xét độc lập của diễn đàn<br/>và phản đối của các bên"]
    C4["D. Ban hành quyết định và<br/>điều kiện chứng nhận"]
    C5["E. Xác minh điều kiện trước và<br/>công bố Hồ sơ Chứng nhận"]
    C6["F. Nghe khiếu nại,<br/>tái chứng nhận hoặc mở lại"]
    C4 ~~~ C5
    C5 ~~~ C6
  end
  ST[["Chương Mười: Hồ sơ Địa vị<br/>(chỉ đầu vào đã xác minh)"]]

  S1 --> S2 --> C1 --> C2 --> C3 --> C4
  C4 -->|Được chứng nhận| S3 --> C5 --> S4 --> C6
  C4 -.->|Không được chứng nhận:<br/>hoãn vận hành và sửa chữa| S2
  C6 -.->|Tái chứng nhận hoặc mở lại| S2
  C5 -.->|Chỉ đầu vào đã xác minh| ST
```

Quyết định có thể là chứng nhận đầy đủ, tạm thời hoặc không chứng nhận theo các chuẩn áp dụng. Các điều kiện chứng nhận cần có trước khi vận hành phải được hoàn thành và xác minh độc lập. Thủ tục diễn đàn, kết quả và quy tắc đưa vào vận hành nằm tại [Tiểu lõi 8-D](subcore_08.040_system_alignment_certification_forum_process_outcomes.md).
