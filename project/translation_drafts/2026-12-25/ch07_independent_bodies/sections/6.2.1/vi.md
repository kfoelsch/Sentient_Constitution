<!-- locale: vi -->
<!-- source-file-sha256: 9afd6b9242c04da1b47bbc495a89a8182bc279127cc66e6f36f213d09c10ed8d -->
<!-- canonical-section-sha256: 45db8e98ffc8ece2b18a49cea35592f1121ef638a3700c46ab4f20aae77b8279 -->
<!-- source-title: 6.2.1 Feeds, Requests, and Response Times -->
<!-- source-anchor: #621-feeds-requests-and-response-times -->
<!-- translation-status: AI-assisted, unreviewed -->

##### 6.2.1 Luồng Dữ liệu, Yêu cầu và Thời hạn Trả lời

Thông tin đến cơ quan tự động ở mọi nơi có thể, chỉ qua yêu cầu khi nhu cầu là ngoại lệ:

- **Cách thông tin đến:**
  - **Tự động khi có thể:** thông tin cơ quan cần thường xuyên tự động chuyển đến khi bên giữ tạo hay cập nhật, qua luồng thường trực đã công bố với mỗi bên giữ, không cần yêu cầu. Thiết lập và duy trì luồng là nhiệm vụ của bên giữ, và bên nói rằng không thể lập luồng phải công bố lý do;
  - **Yêu cầu cho trường hợp ngoại lệ:** cơ quan chỉ yêu cầu đối với việc một lần, thông tin không luồng nào bao phủ hoặc nhu cầu các luồng chưa dự liệu. Khi cùng yêu cầu lặp lại, bên giữ bổ sung vào một luồng; và
  - **Trong thời hạn công bố:** luồng chuyển thông tin khi được tạo hoặc cập nhật, và bên giữ cung cấp nội dung yêu cầu trong thời hạn trả lời thông tin (mặc định ba mươi ngày), hoặc thời hạn ngắn hơn do văn bản xác định chức năng đặt cho nhiệm vụ có hạn chót;
- **Những gì có thể nhận:**
  - **Nguồn và loại:** dữ liệu, hồ sơ, mô hình, phân tích và giải thích mà nhiệm vụ công bố cần, từ chính quyền, mọi cơ quan công và mọi cơ quan hay bên mà nó phục vụ, tài trợ, kiểm tra, đo lường hoặc quyết định về. Văn bản xác định chức năng có thể mở rộng nhưng không thu hẹp danh sách;
  - **Chỉ những gì nhiệm vụ cần:** mỗi luồng và yêu cầu nêu nhiệm vụ phục vụ và chỉ bao gồm những gì nhiệm vụ cần; và
  - **Dữ liệu được bảo vệ:** thông tin nhận được vẫn thuộc quy tắc loại dữ liệu của Tiểu lõi 4-A (*Các Loại Dữ liệu*) và [§6.1 Xử lý Thông tin và Quyền riêng tư](#61-information-handling-and-privacy). Việc thông tin thuộc loại được bảo vệ là lý do để xử lý cẩn thận, không phải lý do giữ lại khỏi cơ quan, trừ ngoại lệ hợp pháp đã công bố.
