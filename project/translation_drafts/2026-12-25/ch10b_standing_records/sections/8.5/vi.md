<!-- locale: vi -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 54be406a480ddd0b9b61e8b50a16d7a0367b9be658c2f4f344efcbcb250a40bb -->
<!-- source-title: 8.5 Physical Backup and Certified Copies -->
<!-- source-anchor: #85-physical-backup-and-certified-copies -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="85-physical-backup-and-certified-copies"></a>

#### 8.5 Sao lưu Vật lý và Bản sao Chứng thực

Hồ sơ tồn tại lâu hơn hệ thống đầu tiên lưu nó, và chủ thể có cảm thụ mà Hồ sơ nói đến có lợi ích trong việc có thể giữ nó.

- **Vị trí cao là Hồ sơ Thiết yếu:** Hồ sơ ở vị trí 5 trở lên trên Trục Đóng góp hay Vi phạm ([Tiểu lõi 10-D §6.1 Bảng 1 — Nhãn Hiển thị Vị trí](subcore_10.040_standing_measurement.md#61-table-1--slot-display-labels)) là [Hồ sơ Thiết yếu](definitions/subcore_03.accountability_forums_and_routing.md#defa24-essential-record).
  - **Khi nào:** Người lưu bố trí sao lưu vật lý mỗi phiên bản ở vị trí 5 trở lên, từ phiên bản đầu tiên gán vị trí đó ([§6.4 Quản lý Phiên bản](#64-versioning)). Hệ thống thực hiện theo quy tắc, không cần yêu cầu riêng.
  - **Ở đâu:** Bản sao được lưu như sao lưu Hồ sơ Thiết yếu theo [Tiểu lõi 16-D §4 Lớp Lưu giữ và Sao lưu Vật lý](subcore_16.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup): ít nhất ba nơi riêng ở các vùng khác nhau, với người lưu khác nhau. Người lưu Hồ sơ và người trong [Tuyến Kiểm soát Thực chất](definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) của họ hay của đối tượng đều không lưu các bản này ([§7.4 Không Tự Lưu giữ](#74-no-self-custody)).
  - **Điều không đổi:** Người lưu vẫn giữ Hồ sơ làm việc theo [§7.3 Người Lưu Hồ sơ](#73-record-custodian). Chỉ bản sao lưu ở nơi khác.
- **Bản sao chứng thực theo yêu cầu:** Mọi chủ thể có cảm thụ có thể yêu cầu người lưu bản sao vật lý chứng thực của mỗi Hồ sơ về mình, ở bất kỳ vị trí nào.
  - **Bản sao và chi phí:**
    - **Là gì:** Bản sao đúng phiên bản hiện tại trên giấy hay vật liệu vật lý bền, kèm phiên bản, ngày và mã băm, được người lưu chứng thực đúng bản.
    - **Theo giá thành:** Người lưu chỉ thu chi phí thực để làm, chứng thực và giao bản sao. Không được dùng chi phí để ngăn, trì hoãn hay ràng buộc yêu cầu.
    - **Miễn phí:** Người lưu miễn phí cho ai nói không thể trả. Lời nói đủ, không cần chứng minh phương tiện, phiên nghe hay hạn hoàn trả. Cơ quan lưu Hồ sơ chịu chi phí và không được thu lại từ chủ thể.
  - **Tốc độ, nội dung và tác động:**
    - **Thời hạn:** Yêu cầu bản sao không là bước của Hệ thống hay Tổ chức và không có hạn riêng, nên áp dụng hạn mặc định ([Chương Hai §15.6 Thời hạn Mặc định](core_02.040_stewardship_capacity_principles.md#156-default-window)). Người lưu trả lời, quyết định miễn phí và bắt đầu sao trong mục tiêu tiếp nhận Mức C, gửi trong giới hạn ngoài Mức C ([Chương Mười sáu §5 Giải quyết Kịp thời, Mức Trọng yếu và Kỷ luật Chống Trì hoãn](core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline); [Tiểu lõi 16-B §3 Mục tiêu Giai đoạn và Giới hạn Ngoài](subcore_16.020_stage_targets_outer_bounds.md#3-stage-targets-and-outer-bounds)).
    - **Có thể bỏ gì:** Dữ liệu chủ thể khác và thông tin hạn chế được giữ lại hay che theo [Điều XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*Liên thông, Khả chuyển và Toàn vẹn khi Rời*) và **CF-15.415 §10** (*Thẩm quyền Thông tin Hạn chế*). Bản sao nêu chỗ và căn cứ giữ lại nếu việc nêu không tự tạo rủi ro trọng yếu.
    - **Không là khiếu nại:** Yêu cầu bản sao không là khiếu nại, không tạm dừng gì và không cần nêu lý do.
- **Từ chối là lạm dụng:** Người lưu từ chối, trì hoãn hay thu quá phí bản sao chứng thực là lạm dụng lưu giữ theo [§8.4 Lưu giữ không là trì hoãn hay sở hữu](#84-custody-is-not-delay-and-custody-is-not-ownership).

**Tiếp tục.** Phép đo Câu hỏi 2 tiếp tục tại [Tiểu lõi 10-D](subcore_10.040_standing_measurement.md#subcore-10-d-standing-measurement--question-2-how-good-or-bad-was-it), bắt đầu với [Tiểu lõi 10-D — mục 3 — Câu hỏi 2 — Tốt hay xấu đến mức nào?](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it).

