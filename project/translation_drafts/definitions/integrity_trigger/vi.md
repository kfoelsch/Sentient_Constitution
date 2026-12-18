# Def.A-S4.5 · Tín hiệu kích hoạt liêm chính

Bản dịch dự thảo chưa được rà soát. Nguồn tiếng Anh `definitions/governance_architecture.md`, SHA-256 `5e30b0f74eac8cb5347be77f6a8b2f8cfdf1e555592ff231dcc5668adac6c7e6`.

<details><summary><strong>Truy nguyên</strong></summary>

- Nguồn triển khai:
  - [Subcore 4-B §3 Các loại tín hiệu kích hoạt liêm chính](../subcore_04.080_integrity_triggers_enforcement.md#3-integrity-trigger-categories) (S4-B §3), các loại và mức sàn của từng loại;
  - [Subcore 4-B §4 Tín hiệu kích hoạt khởi động điều gì](../subcore_04.080_integrity_triggers_enforcement.md#4-what-a-trigger-sets-off) (S4-B §4);
  - [Subcore 4-B §5 Khi nào tín hiệu kích hoạt trở thành hành vi sai trái](../subcore_04.080_integrity_triggers_enforcement.md#5-when-a-trigger-becomes-misconduct) (S4-B §5);
  - **CI-6.210** (*liêm chính trong xung đột, chống thâu tóm và chống tham nhũng*); và
  - **CJS-3.110 §6** (*bảo đảm liêm chính và hoạt động tăng cường khả năng chống chịu*).
- Thành phần cụm: [Kiến trúc quản trị, phân quyền và tập trung](governance_architecture.md#governance-architecture-decentralization-and-concentration).
- Đọc cùng:
  - [Bên có lợi ích liên quan](governance_architecture.md#defa-s46-interested-party),
  - [Tính độc lập](governance_architecture.md#independence),
  - [Thâu tóm hệ thống](capture_and_resistance.md#defc-s102-system-capture), và
  - [Chống thâu tóm](capture_and_resistance.md#defc-s101-anti-capture).
- Tầng: áp dụng trong cả Tầng Hợp đồng Hiến pháp (CCL) và Sự tham gia của Hệ thống Bên liên quan (SSP) theo [Lời mở đầu §3.2](../core_00.000_preamble.md#32-governance-layers).

</details>

<br>

*Nói đơn giản: tín hiệu kích hoạt liêm chính là báo cáo hoặc dấu hiệu, nêu rõ căn cứ, cho thấy ai đó có thể đã tham nhũng, thâu tóm hoặc che giấu điều gì đó trong hoặc quanh một cơ quan ra quyết định. Nó khởi động việc xem xét độc lập. Đây không phải là kết luận và tự nó không chứng minh điều gì.*

- **Đây là gì**
  - **Trong phạm vi:** Báo cáo hoặc dấu hiệu, nêu rõ căn cứ, rằng một loại được nêu trong [Subcore 4-B §3 Các loại tín hiệu kích hoạt liêm chính](../subcore_04.080_integrity_triggers_enforcement.md#3-integrity-trigger-categories) đã xảy ra trong hoặc quanh một cơ quan thuộc phạm vi áp dụng; ví dụ tham nhũng, gian lận, tư lợi, thâu tóm hoạt động mua sắm hoặc bảo đảm, chặn báo cáo, che giấu xung đột lợi ích hoặc liên hệ gây ảnh hưởng, đề nghị hoặc nhận lợi ích, lái hướng tài trợ, hoặc dựng lên tiếng nói giả mạo. Bất kỳ ai cũng có thể nêu vấn đề.
    - **Bao gồm:** Báo cáo hoặc dấu hiệu có căn cứ được nêu rõ thuộc một loại tín hiệu kích hoạt của Subcore 4-B.
    - **Quy tắc:** Nhận diện báo cáo hoặc dấu hiệu có căn cứ được nêu rõ thuộc một loại tín hiệu kích hoạt của Subcore 4-B.
    - **Không phải căn cứ biện hộ:** Tín hiệu kích hoạt không phải là kết luận vi phạm đã được xác minh hay việc xác định hành vi sai trái.
  - **Ngoài phạm vi:** Tín hiệu kích hoạt không phải là kết luận vi phạm đã được xác minh, Hồ sơ Thường trực về vi phạm, hay việc xác định hành vi sai trái chống hiến pháp. Bất đồng với một quyết định, khiếu nại không nêu căn cứ, hoặc số lượng khiếu nại tự thân không phải là tín hiệu kích hoạt.
  - **Phụ thuộc vào:**
    - [Bên có lợi ích liên quan](governance_architecture.md#defa-s46-interested-party)
    - [Tính độc lập](governance_architecture.md#independence)
<a id="integrity-trigger-a"></a>
- **Cách đo lường và đánh giá**
  - **Thước đo chính:** [Nhóm thước đo trách nhiệm giải trình](apex_accountability_leg.md#measuring-accountability) và [Nhóm thước đo giám sát](apex_oversight_leg.md#measuring-oversight-preamble-measurement-family) — dùng kết hợp để kiểm tra liệu tín hiệu kích hoạt đã được nhận diện, ghi nhận và điều tra bởi một vị trí độc lập hay chưa.

    **Đánh giá chính:** Đánh giá liệu:
    1. báo cáo hoặc dấu hiệu đã được xếp đúng loại và căn cứ đã nêu được ghi nhận;
    2. một vị trí độc lập với những người bị đề cập, hoặc Diễn đàn Liêm chính, đã điều tra; và
    3. trước khi có kết luận vi phạm đã được xác minh, không áp đặt điều gì vượt quá việc rút khỏi vụ việc cụ thể.
<a id="integrity-trigger-c"></a>
- **Điều phải được bảo đảm**
  - **Thất bại chính:** Coi tín hiệu kích hoạt là kết luận hoặc áp dụng hậu quả chỉ dựa trên tín hiệu đó; hoặc để cơ quan hay thành viên bị đề cập là bên duy nhất quyết định về tín hiệu.
  - **Thất bại thứ cấp:** Bỏ qua, phân loại lại hoặc trì hoãn tín hiệu để bảo vệ cơ quan hay thành viên bị đề cập; hoặc khởi động tín hiệu mà không có căn cứ nêu rõ hay để trả đũa.

