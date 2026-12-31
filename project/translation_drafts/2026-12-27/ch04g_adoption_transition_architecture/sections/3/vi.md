<!-- locale: vi -->
<!-- source-file-sha256: 973c9455109ccbe6530c066ba40b2f33546b8447a9d468422828af3fd30c0a7e -->
<!-- canonical-section-sha256: a38727b4d3a430737a251801e72cfb370ed01c71598150acb1dd50143a26e38e -->
<!-- source-title: 3. Overview: The Five Pushes and the Phase-Gate Loop -->
<!-- source-anchor: #3-overview-the-five-pushes-and-the-phase-gate-loop -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-overview-the-five-pushes-and-the-phase-gate-loop"></a>
### 3. Tổng quan: Năm Nỗ lực và Chu trình Cổng Giai đoạn

<details>
<summary><strong><span style="color: #2563eb;">Dẫn chiếu</span></strong></summary>

- Nguồn: [Điều XXXIII](core_04.060_rights_part_g.md#article-xxxiii-adoption-transition-governance-continuity-and-re-baselining) (*Quản trị Chuyển đổi Áp dụng, Tính Liên tục và Xác lập Lại Mốc*) và [Điều XXV-E](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation) (*Chủ thể có Cảm nhận được Công nhận và Tham gia Phi lãnh thổ*).
- Đọc cùng: [Cổng Chuyển đổi Áp dụng](definitions/subcore_03.continuity_adoption_and_transition.md#defo-i1-adoption-transition-gate).

</details>

<br>

*Nói đơn giản, mỗi Chuyển đổi Áp dụng bắt đầu từ ngày đầu với nghĩa vụ kiềm chế và đo mốc đầu, chạy song song năm nỗ lực phù hợp thực trạng của bên áp dụng, kiểm tra tiến độ qua cổng giai đoạn đã xác minh, dùng lối thoát hợp pháp nếu cổng đình trệ và kết thúc khi Hiến chương Áp dụng tiếp quản.*

Mũi tên chỉ sự phụ thuộc của mỗi nỗ lực. Chúng không có nghĩa nỗ lực này xong thì nỗ lực sau mới bắt đầu. Cả năm chạy song song. Vòng A đánh dấu nơi lối thoát quay về **Nỗ lực 1** (*Lập bản đồ Hiện trạng Cũ*).

```mermaid
flowchart TB
    A2((A))
    Start(["Ngày 1: văn kiện áp dụng có hiệu lực<br/><br/>Nghĩa vụ kiềm chế ràng buộc, mở Hồ sơ Chuyển đổi Áp dụng và đo mốc đầu."])

    P1["§4 Nỗ lực 1: Lập bản đồ Hiện trạng Cũ<br/><br/>Kiểm kê tổ chức, hệ thống, trung tâm quyền lực, khoảng thiếu và giao diện bên ngoài hiện có"]
    P2["§5 Nỗ lực 2: Đối chiếu và Bổ khuyết Năng lực cho Vai trò Hiến định<br/><br/>Đối chiếu văn bằng cũ với vai trò hiến định qua chấp thuận tạm thời, bổ khuyết và lộ trình ngoài hệ cũ"]
    P3["§6 Nỗ lực 3: Xây Tổ chức Công Hiến định<br/><br/>Lập cơ quan hỗ trợ Chương Bảy, diễn đàn, giám sát, kiểm toán và khắc phục"]
    P5["§8 Nỗ lực 5: Giữ Tổ chức và Hệ thống Mới Phù hợp từ Ngày Đầu<br/><br/>Giữ mọi tổ chức, hệ thống mới và mở rộng đáng kể phù hợp từ Ngày 1"]
    P4["§7 Nỗ lực 4: Chuyển Tổ chức và Hệ thống Cũ<br/><br/>Lập lại hiến chương và chuyển theo ưu tiên không gián đoạn một năm, khắc phục tài sản không sửa được"]

    Culture["§9 Năng lực, Nhân lực và Mức sẵn sàng Công dân<br/><br/>Đào tạo người quản lý, hiểu biết công và nề nếp khiếu kiện, báo cáo"]
    Gate{"§10 Cổng đã xác minh và kiểm tra sẵn sàng thực thi"}
    Offramp["Điều XXXIII-F: Lối thoát hoặc Xác lập Lại Mốc<br/><br/>Sửa xác minh, điều chỉnh ngày hoặc người phụ trách (không hạ chuẩn hay đổi số đo đầu)"]
    End(["Vận hành ổn định: công bố Hiến chương Áp dụng<br/><br/>Quyền tạm thời hết hiệu lực và Hồ sơ Chuyển đổi Áp dụng được lưu trữ"])
    A1((A))

    M["&nbsp;"]
    A2 ~~~~~ P4
    A2 --> P1
    Start --> P1
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start --> P2
    Start --> P5
    P1 --> P4
    P1 --> P3
    M ~~~ P3
    P2 --> P3
    P3 --> P4
    P3 --> Culture
    P3 --> P5
    P4 --> Gate
    P4 --> Culture
    P5 --> Culture
    P5 --> Gate
    Culture --> Gate
    Gate -- "Đình trệ hoặc thất bại" --> Offramp
    Gate -- "Đạt tiêu chí" --> End
    Offramp --> A1

    style Start fill:#1e293b,stroke:#2563eb,color:#ffffff
    style P1 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P2 fill:#1e293b,stroke:#0f766e,color:#ffffff
    style P3 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P4 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P5 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style Culture fill:#1e293b,stroke:#0f766e,color:#ffffff
    style Gate fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Offramp fill:#1e293b,stroke:#9333ea,color:#ffffff
    style End fill:#1e293b,stroke:#2563eb,color:#ffffff
    style A1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style A2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style M fill:none,stroke:none,color:#111111
```

**Điều chỉnh theo loại bên áp dụng:** Năm nỗ lực không có trình tự chung cho mọi bên. Trọng số tùy thực trạng ban đầu của bên áp dụng.

- **Bên áp dụng ưu tiên ảo và phi lãnh thổ** ([Điều XXV-E](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation) (*Chủ thể có Cảm nhận được Công nhận và Tham gia Phi lãnh thổ*)): thường có ít tổ chức công cũ cần chuyển, nên:
- **Nỗ lực 2** (*Đối chiếu và Bổ khuyết Năng lực cho Vai trò Hiến định*), **Nỗ lực 3** (*Xây Tổ chức Công Hiến định*) và **Nỗ lực 5** (*Giữ Tổ chức và Hệ thống Mới Phù hợp từ Ngày Đầu*) gánh phần chính, còn
- **Nỗ lực 1** (*Lập bản đồ Hiện trạng Cũ*) tập trung lập bản đồ giao diện và điểm xung đột với các khu vực tài phán bên ngoài chưa áp dụng.
- **Bên áp dụng theo lãnh thổ:** Các cơ quan xét xử, cơ quan hành chính, tiện ích và hạ tầng cũ phải chuyển mà không gián đoạn nhu cầu sinh tồn thiết yếu, nên:
- **Nỗ lực 1** (*Lập bản đồ Hiện trạng Cũ*) và **Nỗ lực 4** (*Chuyển Tổ chức và Hệ thống Cũ*) có khối lượng lớn, và
- **Nỗ lực 2** (*Đối chiếu và Bổ khuyết Năng lực cho Vai trò Hiến định*), **Nỗ lực 3** (*Xây Tổ chức Công Hiến định*) và **Nỗ lực 5** (*Giữ Tổ chức và Hệ thống Mới Phù hợp từ Ngày Đầu*) chạy song song.
- **Bên áp dụng liên bang và một phần:** các chế độ thành viên chia sẻ một số việc và tự làm phần còn lại:
- **phối hợp giữa các chế độ thành viên:** chuẩn năng lực chung của **Nỗ lực 2** (*Đối chiếu và Bổ khuyết Năng lực cho Vai trò Hiến định*) và tổ chức công chung của **Nỗ lực 3** (*Xây Tổ chức Công Hiến định*); và
- **mỗi thành viên thực hiện:** chuyển đổi của mình theo **Nỗ lực 1** (*Lập bản đồ Hiện trạng Cũ*) và **Nỗ lực 4** (*Chuyển Tổ chức và Hệ thống Cũ*).
