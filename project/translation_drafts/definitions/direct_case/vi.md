# Def.A2.3 Vụ việc Trực tiếp

Nguồn tiếng Anh: `definitions/forums_and_routing.md`, SHA-256 `ac7eb1f244b3ed4f0e32007ba501bac1f1aa0670738d7cf174359a2737b0d41b`. Bản dịch nháp chưa được rà soát.

<details>
<summary><strong>Dấu vết</strong></summary>

- Chủ thể phụ trách: [Chương Mười lăm §5.1 Tiếp nhận](../core_15.000_forum.md#51-intakes) (15.000 §5.1); đọc cùng [Chương Mười lăm §4.3 Diễn đàn mặc định](../core_15.000_forum.md#43-default-venue) (15.000 §4.3) (định tuyến theo lợi ích chính bị đặt cược).
- Đọc cùng:
  - [Vụ việc Rà soát](forums_and_routing.md#defa215-review-case),
  - [Hồ sơ Vụ việc của Diễn đàn](forums_and_routing.md#defa25-forum-case-record),
  - [Định tuyến theo các Lợi ích Chính bị đặt cược](forums_and_routing.md#defa214-primary-stakes-routing),
  - [Thẩm quyền tài phán](forums_and_routing.md#defa212-jurisdiction),
  - [Ghế Khởi xướng](governance_architecture.md#defa-s32-initiating-seat).

</details>

<br>

*Nói đơn giản: Vụ việc Trực tiếp là tranh chấp được nộp lên diễn đàn mà không bắt đầu từ Hồ sơ Chứng nhận, Hồ sơ Tư cách đứng, hay Hồ sơ Chuyển tiếp Tiếp nhận. Diễn đàn định tuyến vụ việc theo điều chủ yếu bị đặt cược.*

- **Nội dung**
  - **Trong phạm vi:** Tranh chấp do một chủ thể có tri giác, tổ chức, cộng đồng hoặc đại diện được công bố nộp lên diễn đàn, trong đó yêu cầu không phản đối Hồ sơ Chứng nhận Hệ thống hoặc Tổ chức, Hồ sơ Tư cách đứng, hay Hồ sơ Chuyển tiếp Tiếp nhận. Diễn đàn định tuyến tranh chấp theo lợi ích chính bị đặt cược, theo bảng diễn đàn mặc định, và lưu Hồ sơ Vụ việc của Diễn đàn.
  - **Quy tắc:** Phân loại tranh chấp được nộp trực tiếp theo các điều kiện nêu tại đây.
  - **Không phải căn cứ biện hộ:** Việc phản đối hồ sơ hoặc kết luận thuộc phạm vi điều chỉnh phải tuân theo quy trình Vụ việc Rà soát.
  - **Ngoài phạm vi:** [Vụ việc Rà soát](forums_and_routing.md#defa215-review-case); việc phản đối chính Hồ sơ Chứng nhận, Hồ sơ Tư cách đứng hoặc Hồ sơ Chuyển tiếp Tiếp nhận trước khi nộp lên bất kỳ diễn đàn nào, vốn phải được ghi nhận trước tiên trong hồ sơ đó; và bất kỳ Hồ sơ Tư cách đứng hoặc kết quả chứng nhận nào mà Vụ việc Trực tiếp có thể tạo ra sau này.
<a id="direct-case-a"></a>
- **Cách đo lường và đánh giá**
  - **Thước đo chính:** [Nhóm đo lường Trách nhiệm giải trình](apex_accountability_leg.md#measuring-accountability) và [nhóm đo lường Tính kịp thời](apex_timeliness_leg.md#measuring-timeliness) — liệu cơ cấu khen thưởng, quyền lực thị trường và khả năng buộc phải trả lời có khiến nghĩa vụ được thực hiện hay không? Tranh chấp, sửa chữa và khắc phục có được giải quyết kịp lúc để biện pháp khắc phục còn hữu ích hay không?

    **Đánh giá chính:** Kiểm tra xem Hồ sơ Vụ việc của Diễn đàn có nêu loại tiếp nhận tại thời điểm nộp hay không, và diễn đàn chủ trì có được chọn theo lợi ích chính bị đặt cược thay vì tên gọi vụ việc hoặc kết quả mà người nộp mong muốn hay không. Kiểm tra thêm rằng yêu cầu về thực chất phản đối Hồ sơ Chứng nhận, Hồ sơ Tư cách đứng hoặc Hồ sơ Chuyển tiếp Tiếp nhận từ một quy trình khác không bị nộp dưới dạng Vụ việc Trực tiếp nhằm né tránh con đường phản đối áp dụng cho hồ sơ đó.
<a id="direct-case-c"></a>
- **Điều phải được bảo đảm**
  - **Vi phạm chính:** Gọi một vụ việc là Vụ việc Trực tiếp để né tránh quy tắc rà soát, việc bố trí ghế hoặc con đường phản đối của Hồ sơ Chứng nhận, Hồ sơ Tư cách đứng hoặc Hồ sơ Chuyển tiếp Tiếp nhận mà vụ việc đó thực sự phản đối là không tuân thủ.
  - **Vi phạm thứ cấp:** Coi Vụ việc Trực tiếp, việc nộp vụ việc hoặc nhãn tiếp nhận của vụ việc là Hồ sơ Tư cách đứng hoặc hiệu lực phát sinh từ tư cách đứng.
