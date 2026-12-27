<!-- locale: vi -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 Phạm vi khôi phục và hạn chế do tái diễn kéo dài

Khôi phục không phải là tự động tha thứ, xóa hồ sơ hay bù trừ đóng góp. Hoàn thành một phần chỉ có thể biện minh cho khóa hẹp hơn khi phần bảo vệ còn lại đủ. Khắc phục xong không chấm dứt nhu cầu phòng ngừa. Nếu xác minh cùng tổn hại hoặc mô thức tái diễn sau khi đã khắc phục xong, hoặc nguy cơ tái diễn đã xác minh vẫn còn, có thể đặt hoặc duy trì khóa chung theo [§3.2 Phòng ngừa — Khóa trạng thái chung](core_12.000_violation_consequences.md#32-prevention--general-standing-locks) (khóa do nguy cơ tái diễn kéo dài). Đây không phải loại khóa riêng và vẫn phải đáp ứng [§4 Thiết kế và thực thi khóa](core_12.000_violation_consequences.md#4-lock-design-and-enforcement). Các quy tắc khôi phục đặc biệt cho khóa Dịch vụ Diễn đàn, Tham gia của Bên liên quan, Thẩm quyền Thể chế và Niềm tin Phản hiến pháp được ưu tiên hơn quy tắc chung này. Khóa Cải tổ do Giải thể tuân theo quy tắc vĩnh viễn tại [§4.2 Hạn chế vĩnh viễn](#42-permanent-locks).
