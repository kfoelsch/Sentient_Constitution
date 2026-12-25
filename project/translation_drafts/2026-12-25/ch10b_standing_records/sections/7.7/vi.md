<!-- locale: vi -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 4bc16aac5810869ea96b5121958120257b41f790a476d7e9f06ae9b4c271f7a1 -->
<!-- source-title: 7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed -->
<!-- source-anchor: #77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed"></a>

#### 7.7 Khi Điều lệ Hệ thống hay Tổ chức không nêu Ghế

Nơi đến của Hồ sơ thiếu đường nêu tên tùy ba câu hỏi theo thứ tự. Mục này xét Điều lệ bỏ ghế chưa nêu, [§7.8 Phương án khi Không Điều lệ Hệ thống hay Tổ chức nào áp dụng](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record) xét khi không Điều lệ áp dụng.

<details>
<summary><strong><span style="color: #2563eb;">Hướng dẫn đọc (không tác nghiệp): đọc sơ đồ</span></strong></summary>

> Nói đơn giản, cơ quan Điều lệ nêu xử lý Hồ sơ. Nếu Điều lệ bỏ ghế chưa nêu, nó vô hiệu đến khi sửa và Hồ sơ đến Thẩm quyền và Người Lưu giữ Dự phòng hoặc diễn đàn. Không Điều lệ áp dụng thì bố trí ghế công bố quyết định; thiếu nữa thì xác minh độc lập hay với việc nhỏ không chính thức, cơ quan dựa vào hồ sơ.
>
> Mọi đường đến cùng ô: một cơ quan xác minh, cơ quan khác ghi và lưu; [§8 Xử lý Hồ sơ Địa vị](#8-handling-a-standing-record) điều chỉnh việc sau đó. Mũi tên liền là đường chính, chấm là chuyển giao kèm mục. Ô hai vạch thuộc chương khác, ô cuối rút tác động mà không viết lại Hồ sơ. Sơ đồ không thêm nghĩa vụ, ghế hay trường.

</details>

<br>

```mermaid
flowchart TB
    S(["§7.2, §7.3 Hồ sơ cần<br/>thẩm quyền mở<br/>và người lưu"])
    Q1{"§7.7, §7.8<br/>Điều lệ Hệ thống hay<br/>Tổ chức áp dụng cho Hồ sơ?"}
    Q2{"§7.7<br/>Mọi ghế bắt buộc đã<br/>nêu tên và có người giữ?"}
    Q3{"§7.8<br/>Có bố trí ghế<br/>đã công bố?"}
    G["§7.7 Ghế chưa nêu hay trống<br/><br/>Điều lệ vô hiệu đến khi sửa.<br/>Thẩm quyền Dự phòng xác minh,<br/>Người Lưu Dự phòng lưu hay diễn đàn<br/>theo §4.7 nhận, Hồ sơ nguyên vẹn<br/>với một người lưu"]
    N["§7.2, §7.3 Người được nêu hành động<br/><br/>Bản đồ Vai trò nêu tên.<br/>Loại trừ §7.4 đến §7.6 vẫn áp dụng"]
    L["§7.8 Bố trí công bố quyết định<br/><br/>Xác minh hay Cho phép: xác minh<br/>Ghế Hồ sơ: lưu<br/>Ghế Khởi xướng không làm hai việc"]
    I["§7.8 Cũng không bố trí công bố<br/><br/>Xác minh độc lập theo §7.4<br/>hay cơ quan dựa vào theo §7.9<br/>cho hồ sơ nhỏ không chính thức"]
    X[["Chương Năm §6.7<br/><br/>Ngoài tệp này<br/><br/>Nhật ký thiếu sót, thời hạn đáp ứng<br/>và trả lại lưu giữ"]]
    E["§8 Hồ sơ được ghi và lưu<br/><br/>Một cơ quan xác minh, cơ quan khác ghi và lưu.<br/>Mỗi mục nêu người và thẩm quyền.<br/>§8 điều chỉnh việc sau:<br/>ghi, khiếu nại và sửa"]
    T[["Tiểu lõi 10-F — Câu hỏi 3<br/><br/>Ngoài tệp này<br/><br/>Tác động địa vị rút từ Hồ sơ<br/>và không viết lại Hồ sơ"]]
    S --> Q1
    Q1 -->|"Có"| Q2
    Q1 -->|"Không"| Q3
    Q2 -->|"Không"| G
    Q2 -->|"Có"| N
    Q3 -->|"Có"| L
    Q3 -->|"Không"| I
    G -.->|"§7.7 quy trình thiếu sót"| X
    G --> E
    N --> E
    L --> E
    I --> E
    E -.->|"§8 Mọi tác động phải<br/>truy về mục quy thuộc"| T
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style Q1 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q2 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q3 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style G fill:#1e293b,stroke:#db2777,color:#ffffff
    style N fill:#1e293b,stroke:#2563eb,color:#ffffff
    style L fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style T fill:#1e293b,stroke:#9333ea,color:#ffffff
```

Quy tắc đầy đủ cho Hồ sơ theo Điều lệ ở [Tiểu lõi 10-A §5 Ghế chưa nêu trong Điều lệ Hệ thống hay Tổ chức](subcore_10.010_standing_record_event_types_fields_custody.md#5-unnamed-seats-in-a-system-charter-or-institutional-charter). Bảo đảm gồm:

- **Vô hiệu đến khi sửa:** Điều lệ bỏ ghế bắt buộc hay đường độc lập là vô hiệu, không được đổi như vậy; [Chương Năm §6.7 Khoảng trống Bản đồ Hồ sơ nhà vận hành](core_05.000_charters.md#67-gaps-in-the-map-for-operator-standing-records) điều chỉnh khoảng trống.
- **Không tự lấp ghế:** Khi thiếu người thay hợp lệ, không ai làm chức năng. Hồ sơ đến Thẩm quyền và Người Lưu Dự phòng hay diễn đàn theo [§4.7 Ranh giới Diễn đàn](#47-forum-boundary), nguyên vẹn với một người lưu.
- **Đang trong tuyến thì chuyển ra:** Khi báo đến diễn đàn, người đăng ký hay Thẩm quyền Dự phòng, Hồ sơ do cơ quan trong Tuyến Kiểm soát Trọng yếu lưu chuyển đến Người Lưu Dự phòng cùng toàn dấu.
- **Tiếp cận không là thẩm quyền:** Người quản hộ được yêu cầu giữ ghế chưa giao phải từ chối, ghi yêu cầu và thiếu sót, chuyển Hồ sơ và giữ nghĩa vụ dừng, ghi, bảo toàn, báo, chuyển cấp.

