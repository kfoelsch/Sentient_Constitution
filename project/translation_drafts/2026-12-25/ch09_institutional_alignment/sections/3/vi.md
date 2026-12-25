<!-- locale: vi -->
<!-- source-file-sha256: a1e5d1a05fabfae5fdc56269311fa717c3824172ff372c2aafcfb59f567d37bf -->
<!-- canonical-section-sha256: 5bc642826b7f37e2f75b90d093de0661300729add970d05fc1e643fe15b9a70c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Trình tự chứng nhận

```mermaid
flowchart TB
  subgraph Inst["Thể chế (có thể hình thành và hoạt động mà không có chứng nhận)"]
    direction TB
    I1["1. Phân loại thể chế<br/>và liệt kê các hệ thống"]
    I2["2. Đánh giá rủi ro và<br/>lập kế hoạch bảo vệ"]
    I3["3. Hoạt động trong giới hạn được chứng nhận<br/>và báo cáo thay đổi trọng yếu"]
  end
  subgraph Con["Các diễn đàn hiến định và giám sát"]
    direction TB
    C1["A. Xác minh phân loại và<br/>đánh giá rủi ro độc lập"]
    C2["B. Đánh giá các yêu cầu và<br/>xác minh việc công bố rủi ro"]
    C3["C. Xem xét độc lập tại diễn đàn<br/>và phản đối của các bên liên quan"]
    C4["D. Ghi nhận kết quả và công bố<br/>Hồ sơ Chứng nhận Thể chế"]
    C5["E. Xem xét thẩm quyền mới<br/>hoặc thay đổi trọng yếu"]
    C6["F. Mở lại chứng nhận của hệ thống<br/>bị ảnh hưởng khi cần"]
    C4 ~~~ C5
  end

  I1 --> I2 --> C1 --> C2 --> C3 --> C4
  C4 -->|Phạm vi được chứng nhận| I3 --> C5 --> C6
  C4 -.->|Không được chứng nhận:<br/>sửa và nộp lại| I2
  C6 -.->|Mở lại việc xem xét| I2
```

Trạng thái của thể chế, phạm vi của mọi thẩm quyền được chứng nhận và sự tương tác với chứng nhận hệ thống tuân theo các quy tắc cụ thể về kết quả. Chương này không đặt chứng nhận thể chế làm điều kiện tiên quyết cho việc hình thành hoặc tiếp tục hoạt động.
