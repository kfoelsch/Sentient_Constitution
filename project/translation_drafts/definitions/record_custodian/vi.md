# Def.A-S3.6 · Đơn vị lưu giữ hồ sơ

Bản dịch có hỗ trợ AI, chưa được rà soát. Nguồn tiếng Anh: `definitions/governance_architecture.md`, SHA-256 `78f73d7ee05bc71cacdc70b544bc29c433ddf04c353ee06225b3dff6ac5d7ad1`. Khi có khác biệt, bản tiếng Anh có hiệu lực.

<details>
<summary><strong>Dấu vết</strong></summary>

- Các quy định liên quan:
  - [Phân lõi 10-B §7 Lưu giữ hồ sơ và thẩm quyền mở hồ sơ](../subcore_10.020_standing_assessment.md#7-record-custody-and-opening-authority) (S10-B §7);
  - [Chương Năm §6 Sơ đồ vai trò theo Hiến chương và lưu giữ Hồ sơ thường trực](../core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
  - **CI-6.205 §6** (*Nội dung, rà soát và mẫu thành lập Hiến chương hệ thống và tổ chức*); và
  - [Phân lõi 10-B §9.4 Đơn vị lưu giữ hồ sơ dự phòng](../subcore_10.020_standing_assessment.md#94-backup-record-custodian).
- Thành phần cụm: [Kiến trúc quản trị, phân quyền và tập trung quyền lực](governance_architecture.md#governance-architecture-decentralization-and-concentration).
- Đọc cùng:
  - [Vị trí lưu giữ hồ sơ](governance_architecture.md#defa-s37-record-seat),
  - [Thẩm quyền mở hồ sơ](governance_architecture.md#defa-s38-record-opening-authority),
  - [Hồ sơ thường trực](standing.md#defa312-standing-record),
  - [Vị trí giải quyết tranh chấp](governance_architecture.md#defa-s31-contest-seat),
  - [Ranh giới kiểm soát trọng yếu](governance_architecture.md#defa-s48-material-control-line),
  - [Sơ đồ vai trò theo Hiến chương](systems_institutions_charters.md#defc-s92-charter-role-map), và
  - [Bảo toàn chứng cứ](transparency_and_audit.md#defo13-evidence-preservation).
- Tầng: áp dụng trong cả **Tầng Khế ước Hiến pháp (CCL)** lẫn **Sự tham gia của bên liên quan trong hệ thống (SSP)** theo [Lời mở đầu §3.2](../core_00.000_preamble.md#32-governance-layers).
</details>

*Nói đơn giản: Đơn vị lưu giữ hồ sơ là cơ quan ghi nhận, giữ và sửa Hồ sơ thường trực sau khi một thẩm quyền đã cho phép. Đơn vị này giữ lại những gì đã được xác minh; bản thân nó không xác minh và không xét xử khiếu nại. Đơn vị này không thể là đối tượng của hồ sơ chính thức, người khiếu cầu, người phản đối, hoặc người kiểm soát hay bị những người đó kiểm soát.*

- **Đây là gì**
  - **Trong phạm vi:**
    - **Bao gồm:** Cơ quan nắm [Vị trí lưu giữ hồ sơ](governance_architecture.md#defa-s37-record-seat) cho một [Hồ sơ thường trực](standing.md#defa312-standing-record): ghi nhận từng phiên bản được cho phép, giữ hồ sơ, kiểm soát việc quản lý phiên bản, công bố đường dẫn khiếu nại và chịu trách nhiệm về tính liên tục của hồ sơ chính thức. Cơ quan này có thể được bố trí qua [Sơ đồ vai trò theo Hiến chương](systems_institutions_charters.md#defc-s92-charter-role-map), làm đơn vị thay thế cho một hồ sơ chính thức, hoặc là Đơn vị lưu giữ hồ sơ dự phòng ([Phân lõi 10-B §9.4](../subcore_10.020_standing_assessment.md#94-backup-record-custodian)).
    - **Quy tắc:** Chỉ định cơ quan chịu trách nhiệm về Vị trí lưu giữ hồ sơ của Hồ sơ thường trực.
    - **Không phải căn cứ miễn trừ:** Chỉ giữ bản sao hoặc làm cơ quan đăng ký không tự tạo thành Vị trí lưu giữ hồ sơ.
  - **Ngoài phạm vi:** [Thẩm quyền mở hồ sơ](governance_architecture.md#defa-s38-record-opening-authority) có nhiệm vụ xác minh và cho phép; Vị trí giải quyết tranh chấp; cơ quan đăng ký tiếp nhận và cấp biên nhận; việc lưu trữ tình cờ hoặc giữ bản sao mà không có thẩm quyền đối với hồ sơ chính thức.
<a id="record-custodian-a"></a>
- **Cách đo lường và đánh giá**
  - **Phép đo chính:** Dùng kết hợp [nhóm phép đo trách nhiệm giải trình](apex_accountability_leg.md#measuring-accountability) và [nhóm phép đo giám sát](apex_oversight_leg.md#measuring-oversight-preamble-measurement-family) để kiểm tra từng Hồ sơ thường trực có do một cơ quan được nêu tên, độc lập với đối tượng hồ sơ, người khiếu cầu và người phản đối, lưu giữ hay không, cùng với toàn bộ dấu vết kiểm toán.

    **Đánh giá chính:** Xác định ai giữ từng hồ sơ chính thức và từng phiên bản. Kiểm tra đơn vị lưu giữ có được nêu tên trước khi hành động không; có nằm ngoài [Ranh giới kiểm soát trọng yếu](governance_architecture.md#defa-s48-material-control-line) của đối tượng, người khiếu cầu và người phản đối không; có đồng thời là thẩm quyền đối với cùng hồ sơ chính thức không; và có giữ lịch sử phiên bản cùng đường dẫn khiếu nại đã công bố không.
  - **Phép đo phụ:** [Bảo toàn chứng cứ](transparency_and_audit.md#defo13-evidence-preservation), [Tính toàn vẹn quy trách nhiệm](accountability_and_redress.md#defa-s13-attribution-integrity), [Khả năng kiểm toán](transparency_and_audit.md#defo11-auditability), và [Khả năng khiếu nại](accountability_and_redress.md#defa-s16-contestability) — các phép đo đồng hành về tính toàn vẹn, khả năng tái dựng và chỉnh sửa.

    **Đánh giá phụ:** Kiểm tra khiếu nại có được ghi nhận ngay khi nhận không; việc lưu giữ có được chuyển giao cùng toàn bộ dấu vết khi phát sinh xung đột lợi ích hoặc khoảng trống không; và đơn vị lưu giữ có không áp đặt hiệu lực cũng như không che giấu đường dẫn nào không.
<a id="record-custodian-c"></a>
- **Những điều phải được bảo đảm**
  - **Thất bại chính:** Có bất kỳ điều kiện nào sau đây:
    - Đơn vị lưu giữ là đối tượng hồ sơ, người khiếu cầu, người phản đối, hoặc nằm trong Ranh giới kiểm soát trọng yếu của họ.
    - Đơn vị này cũng xác minh hoặc xét xử tranh chấp của cùng hồ sơ chính thức.
    - Đơn vị này ghi nhận phiên bản mà không có thẩm quyền nào cho phép.
  - **Thất bại phụ:** Việc lưu giữ bị gián đoạn; khiếu nại không được ghi nhận ngay khi nhận; dấu vết kiểm toán bị mất khi chuyển giao; đơn vị lưu giữ đặt điều kiện ghi nhận là đối tượng hồ sơ phải hợp tác; hoặc Bên có Hiến chương lựa chọn, bổ nhiệm hay cấp tiền cho đơn vị lưu giữ dự phòng thông qua kênh do mình kiểm soát.
