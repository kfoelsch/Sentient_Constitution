<!-- locale: vi -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: b527f769d2dd92470028e69b4febce9dbc6a6e5e63adc6953a281ae7e81157e9 -->
<!-- source-title: 9. Act Records and Attributable Handoffs -->
<!-- source-anchor: #9-act-records-and-attributable-handoffs -->
<!-- translation-status: AI-assisted, unreviewed -->

### 9. Hồ sơ Hành vi và bàn giao có thể quy trách nhiệm

<a id="9-act-records-and-attributable-handoffs"></a>

<details>
<summary><strong><span style="color: #2563eb;">Dấu vết</span></strong></summary>

- Căn cứ trước:
  - [§3](#3-four-seat-constitutional-requirement) – [§8](#8-emergency-and-urgent-action);
  - [Hồ sơ Hành vi Ràng buộc Trọng yếu](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record);
  - [Hành động Có thể Quy trách nhiệm](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s12-attributable-action);
  - [Tính Toàn vẹn của Quy trách nhiệm](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
  - [Tính toàn vẹn của Hồ sơ](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s118-record-integrity).
- Áp dụng sau: [hành động có thể quy trách nhiệm và kiểm tra được CS-19.305 §10](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action); [S6-A §6 — quy tắc ghế chung](subcore_06.010_constitutional_lanes.md#ci-46-shared-seat-rules); §9; [`materially_binding_act_record.schema.json`](implementation/schemas/materially_binding_act_record.schema.json) (*mẫu cơ bản máy có thể kiểm tra, hỗ trợ quy trình, không phải định nghĩa thứ hai*).
- Đọc cùng: [§5 Định tuyến Sai Vị trí](#5-wrong-seat-routing); [S3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard).
</details>

*Nói đơn giản: mọi hành vi có hiệu lực ràng buộc trọng yếu đều có Hồ sơ Hành vi cho biết điều gì đã xảy ra, ai nắm từng vị trí, điều gì đã được quyết định và khiếu nại sẽ được gửi đến đâu.*

Mọi hành vi có hiệu lực ràng buộc trọng yếu phải có [Hồ sơ Hành vi Ràng buộc Trọng yếu](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) có thể nhận diện (**Hồ sơ Hành vi**). Hồ sơ Hành vi có thể nằm trong một hồ sơ chính thức cụ thể của quy trình đang áp dụng hoặc trong một tập hợp hồ sơ chính thức có liên kết, có thể quy trách nhiệm và bảo toàn tính toàn vẹn. Không cần tài liệu trùng lặp riêng nếu hồ sơ chính thức hiện có hoặc tập hợp liên kết xác định rõ mọi yếu tố bắt buộc, bảo toàn liên kết và lịch sử phiên bản, đồng thời vẫn truy cập được qua lộ trình hồ sơ chính thức được cho phép.

Hồ sơ Hành vi phải xác định ít nhất:

- mã nhận diện hồ sơ ổn định, phiên bản hiện tại và dấu thời gian trọng yếu về việc tạo lập và thay đổi;
- hành vi, phạm vi trọng yếu, trạng thái và thẩm quyền chi phối;
- vị trí khởi xướng, người nắm giữ và thẩm quyền;
- vị trí xác minh hoặc cho phép, người nắm giữ, tiêu chuẩn chi phối, kết luận, điều kiện hoặc lý do trọng yếu và thời điểm kết luận;
- vị trí ghi hồ sơ, người nắm giữ, thẩm quyền lưu giữ và phiên bản đã ghi;
- vị trí khiếu nại hoặc lộ trình khiếu nại được công bố, cùng trạng thái khiếu nại hoặc sửa chữa hiện tại;
- mọi sự ủy quyền, hồi tỵ, thay thế, gộp vị trí được phép hoặc sai lệch khẩn cấp; và
- chứng cứ trọng yếu cùng liên kết hồ sơ, bàn giao, từ chối, điều kiện, phản đối chưa giải quyết, thời hạn, phiên bản đã thay thế và sửa chữa cần thiết để tái dựng hành vi.

Một quy trình có thể yêu cầu nhiều hơn mức tối thiểu này, chẳng hạn các trường bổ sung hoặc nghiêm ngặt hơn phù hợp với loại công việc của mình. Quy trình không được bỏ sót hay mâu thuẫn với bất kỳ mục nào ở trên, cũng không được lưu hồ sơ theo cách khiến hành vi không thể tái dựng.

Các quy tắc hợp pháp về quyền riêng tư, tính bảo mật và an ninh quyết định ai được xem tài liệu được bảo vệ và cách chia sẻ tài liệu đó. Chúng không bao giờ biện minh cho việc xóa dấu vết chính thức hoặc làm dấu vết ấy không thể sử dụng khi người đánh giá được ủy quyền cần nó để kiểm tra, phản đối, sửa chữa hành vi hoặc yêu cầu biện pháp khắc phục.

Nhật ký cho biết ai đã làm gì, nhưng tự chúng không chứng minh rằng hành động là hợp lệ. Nhật ký, chữ ký, dấu vết mô hình, danh sách kiểm tra hoặc xác nhận do hữu thể có cảm giác hay hệ thống thực hiện hành động tạo ra chỉ có vai trò giới hạn:

- Các tài liệu này có thể cung cấp chứng cứ hoặc được liên kết với Hồ sơ Hành vi.
- Các tài liệu này không thể thay thế một quyết định và rà soát độc lập hoặc chính Hồ sơ Hành vi chính thức.
