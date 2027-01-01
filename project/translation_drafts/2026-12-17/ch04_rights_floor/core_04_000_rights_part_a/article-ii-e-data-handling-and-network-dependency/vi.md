<!-- locale: vi -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Điều II-E: Xử lý dữ liệu và phụ thuộc mạng

<details>
<summary><strong><span style="color: #2563eb;">Dấu vết</span></strong></summary>

- Thượng nguồn: Nguyên tắc: Chương Hai
  - [§4 An toàn](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 Các nguyên tắc đánh đổi cốt lõi](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles),
  - [Tiểu lõi 8-B §4 Đánh giá chứng nhận toàn hệ thống](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) thông qua
  - [Tiểu lõi 8-B §6 Đánh giá sàn quyền và lĩnh vực](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- Đọc cùng: [Điều XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*Quyền di chuyển dữ liệu*).
- Đọc cùng: **[Tiểu lõi 4-A — Các loại dữ liệu](subcore_04.010_data_types.md#subcore-4-a-data-types)**, đặc biệt [Tiểu lõi 4-B §7.2 Thu thập thiết yếu cho tính liên tục và khả năng xuất](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); Hồ sơ Loại Dữ liệu Hệ thống được lưu giữ theo [CS-4.305 §8 Quản trị Hồ sơ Loại Dữ liệu Hệ thống](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- Đọc cùng: **CJS-3.130 §17** (*Điều khoản về khả năng tương tác, di chuyển và toàn vẹn khi rời đi*) · **CJS-3.130 §18** (*Điều khoản lưu giữ dữ liệu và toàn vẹn vòng đời*).
- Đọc cùng: [Điều IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*Quyền dữ liệu trải nghiệm và phái sinh*) — Quyền sở hữu dữ liệu và phần của các chủ thể cảm nhận khác trong cùng dữ liệu.
- Đọc cùng: **Điều XVIII** (*Kiểm toán, minh bạch và xác minh độc lập*) · [Bảo toàn bằng chứng](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — Hồ sơ mà việc xóa không được vô hiệu hóa.
- Đọc cùng: **Điều XXXIII-A** (*Thông qua theo giai đoạn và tính liên tục của sàn quyền*) ([Bảo toàn thay vì xóa đối với các chủ thể có thể có cảm nhận](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Định nghĩa (O · M · A · C)</span></strong></summary>

- [Sự phụ thuộc](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Tính trọng yếu](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Tính cần thiết](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [Quyền riêng tư (thông tin)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [Đồng ý](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*Mọi sản phẩm thu thập dữ liệu về bạn phải cho biết thu thập gì, vì sao và cách xóa. Khi bạn yêu cầu, phải xóa, trừ khi cần giữ hồ sơ để bảo vệ người khác hoặc bảo đảm trách nhiệm giải trình. Nếu sản phẩm cần máy chủ của bên vận hành, phải nói trước và không được giữ dữ liệu của bạn trong thế mắc kẹt.*

Điều này đặt ra các mức tối thiểu về xử lý dữ liệu sản phẩm, thông báo thu thập, xóa và phụ thuộc mạng.

- **Xử lý dữ liệu:** Bên vận hành phải phân loại và xử lý dữ liệu theo Điều này như [Tiểu lõi 4-A — Các loại dữ liệu](subcore_04.010_data_types.md#subcore-4-a-data-types) yêu cầu, bao gồm:
  - các quy tắc thông báo và xóa trong [Tiểu lõi 4-B §7.3 thông báo thu thập và xóa](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion); và
  - các quy tắc xuất dữ liệu thiết yếu cho tính liên tục trong [Tiểu lõi 4-B §7.2 thu thập thiết yếu cho tính liên tục và khả năng xuất](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability).

- **Thông báo thu thập dữ liệu:** Nhà sản xuất và đơn vị vận hành mọi sản phẩm, thiết bị hoặc dịch vụ thu thập, suy luận hoặc truyền dữ liệu về các hữu thể có tri giác phải thông báo trước khi bắt đầu thu thập, bằng hình thức dễ tìm và dễ hiểu: dữ liệu nào được thu thập/suy luận; mục đích của từng loại; ai nhận; lưu giữ bao lâu; cách xem và yêu cầu xóa. Mức độ chi tiết tùy theo tính trọng yếu và độ nhạy cảm của dữ liệu, nhưng không sản phẩm thu thập dữ liệu nào được miễn. Không được dùng dữ liệu cho mục đích chưa công bố. Mục đích mới cần thông báo mới trước đó và, nếu cần sự đồng thuận, cần đồng thuận mới.

- **Quyền xóa:** Thực thể có tri giác có thể yêu cầu xóa dữ liệu về mình, bao gồm dữ liệu được suy ra hoặc phát sinh từ dữ liệu đó. Khi nhận yêu cầu, đơn vị vận hành phải:
  - xóa dữ liệu trong thời hạn đã công bố:
    - **Giới hạn tối đa:** không quá **14 ngày**, giới hạn ngoài của Bậc B trong [Chương Mười sáu §5 Giải quyết kịp thời, các bậc trọng yếu và kỷ luật chống trì hoãn](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Phân loại mức khẩn cấp và thang thời gian*), bất kể lớp của bên vận hành hay hệ thống. Thời hạn này là mức trần, không phải mục tiêu;
    - **Nhanh hơn khi thiệt hại tiếp diễn:** nếu chính sự tồn tại tiếp tục của dữ liệu gây hại trong vụ việc Bậc A hoặc B, mục tiêu tiếp nhận của bậc tương ứng được áp dụng;
    - **Tạm giữ:** nếu lệnh lưu giữ hợp pháp bao trùm dữ liệu hoặc dữ liệu liên quan đến vụ việc còn mở, đồng hồ xóa tạm dừng và tiếp tục từ chỗ đã dừng khi lệnh kết thúc hoặc vụ việc khép lại. Bên vận hành phải báo cho người yêu cầu về việc tạm dừng và lý do trong mục tiêu tiếp nhận của bậc tương ứng.
- chuyển tiếp yêu cầu đến tất cả những người đã được chia sẻ dữ liệu; và
- xác nhận dữ liệu nào đã được xóa.

Việc xóa phải thực chất: che giấu, đánh dấu hoặc đình chỉ dữ liệu nhưng vẫn để dữ liệu có thể sử dụng không phải là xóa. Nếu về mặt kỹ thuật không thể xóa hoàn toàn, dữ liệu phải được khử định danh vĩnh viễn, không thể đảo ngược.

Đơn vị vận hành chỉ được giữ dữ liệu khi **Tính cần thiết** đòi hỏi vì một trong các lý do sau:
- bảo toàn chứng cứ, kiểm toán hoặc lưu giữ hợp pháp theo **Điều XVIII** (*Kiểm toán, Minh bạch và Xác minh Độc lập*) và [Bảo toàn Chứng cứ](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation);
- quyền riêng của một thực thể có tri giác khác đối với chính dữ liệu đó theo **Điều IX-B** (*Quyền đối với Dữ liệu Trải nghiệm và Phái sinh*);
- hồ sơ chính thức mà Hiến pháp này yêu cầu lưu giữ, như [Hồ sơ Hành động](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record), [Hồ sơ Thường trực](definitions/subcore_03.accountability_standing.md#defa312-standing-record), và hồ sơ cần thiết cho [Tính toàn vẹn của việc quy thuộc](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
- nghĩa vụ bảo toàn theo **Điều XXXIII-A** (*Tiếp nhận theo giai đoạn và Tính liên tục của Sàn Quyền*) khi có chỉ dấu đáng tin cậy về tri giác được ghi nhận; hoặc
- chức năng sản phẩm mà thực thể có tri giác vẫn muốn, chỉ được giữ dữ liệu khi có **Sự đồng ý** liên tục của họ. Yêu cầu xóa rút lại sự đồng ý đó đối với dữ liệu thuộc phạm vi yêu cầu.

Dữ liệu được giữ phải giới hạn ở mức lý do đó cần và không được dùng cho mục đích khác. Phải cho thực thể có tri giác biết dữ liệu nào được giữ, vì sao và trong bao lâu; họ có thể phản đối quyết định theo **Điều XVII-A** (*Nền tảng về Độ tin cậy và Tín nhiệm*).

- **Phụ thuộc mạng:** Với sản phẩm có công dụng cốt lõi hợp pháp phụ thuộc vào dịch vụ mạng do đơn vị vận hành kiểm soát, trước bất kỳ cam kết ràng buộc đáng kể nào phải công bố tương xứng với tính trọng yếu và mức phụ thuộc: điều gì cần quyền truy cập liên tục của đơn vị vận hành; điều gì suy giảm hoặc ngừng khi dịch vụ chấm dứt; dữ liệu ở đâu; có khả năng chuyển đổi dữ liệu nào; và có biện pháp liên tục nào. Không được thu thập/lưu giữ dữ liệu của các chủ thể cảm nhận trọng yếu cho tính liên tục ở dạng không thể xuất, di chuyển hoặc chuyển giao qua các đường đã công bố. Ngoại lệ khi Sự cần thiết đòi hỏi bảo mật, an ninh hoặc không tiết lộ hợp pháp; khi đó phải công bố giới hạn, phạm vi và mọi đường xuất thay thế hợp pháp trước cam kết.
