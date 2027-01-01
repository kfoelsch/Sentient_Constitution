<!-- locale: vi -->
<!-- source-file-sha256: 4a8b781052139268744320ec52e14c581b1bd7b5beac53d49d53df1ebf83d2c9 -->
<!-- canonical-section-sha256: 2c9668b1b0b91a53ea557eb4dcea39ca0160a2fc8aba59178b764c9d71e1b108 -->
<!-- source-title: 4. Retention Classes and Physical Backup -->
<!-- source-anchor: #4-retention-classes-and-physical-backup -->
<!-- translation-status: AI-assisted, unreviewed -->

### 4. Lớp Lưu giữ và Sao lưu Vật lý


*Nói đơn giản, mỗi mục được gắn nhãn thường lệ hoặc không thường lệ khi tạo. Khi đóng vụ, mỗi mục không thường lệ có bản sao vật lý ngoại tuyến tách hệ thống diễn đàn, và mục trọng yếu nhất được giữ ở nhiều vùng.*

Hệ thống gắn lớp lưu giữ cho mỗi mục Hồ sơ Vụ việc Diễn đàn khi tạo, theo trường **lớp lưu giữ** của **CF-15.465 mục 4** (*Trường Bắt buộc*). Quy tắc định lớp theo [Chương Hai §15.5 Tự động hóa](core_02.040_stewardship_capacity_principles.md#155-automation), không do viên chức chọn. Lớp có thể nâng và không bao giờ hạ, mọi thay đổi được ghi.

**Thường lệ.** Mục chỉ thường lệ nếu mất nó không đổi quyền, khắc phục hay khả năng tranh tụng, kiểm toán của ai, và diễn đàn có thể dựng lại đầy đủ từ mục được bảo toàn khác. Ví dụ là xác nhận, thông báo lịch và nhắc nhở, cảnh báo trạng thái và nhật ký định tuyến trùng.

**Không thường lệ.** Mọi mục khác là không thường lệ, nghi ngờ được giải theo hướng này. Bất kể cấp, các mục sau không thường lệ:

- quyết định, lệnh hoặc hồ sơ có lý do kết thúc hay định hình nội dung vụ;
- vụ mở hay sửa [Hồ sơ quỹ đạo](definitions/subcore_03.accountability_standing.md#defa312-standing-record), hoặc xác nhận, sửa hay thu hồi Hồ sơ Chứng nhận Hệ thống hoặc Thể chế;
- mục ràng buộc hoặc có tiền lệ ngoài các bên, như câu hỏi cần phán quyết, phán quyết hiến định, quyết định nhất quán hoặc khắc phục cho cả lớp hay cơ cấu;
- lệnh khẩn, tạm thời, giữ hoặc hạn chế, và mọi vụ chạm đến tự do, an toàn hay mất mát không thể đảo ngược, kể cả Rủi ro Hiện sinh và Năng lực Phục hồi Sinh thái;
- vụ chứng cứ hạn chế và mục về thực thể có cảm giác được bảo vệ;
- vụ liêm chính: chi phối, lỗi rút lui, định tuyến dự phòng, chi phối cấp nhóm, kích hoạt liên tục và lỗi năng lực;
- hồ sơ phán xét tình trạng có cảm giác;
- hồ sơ trên giấy hoặc ngoại tuyến trong hoạt động suy giảm theo **CF-15.465 mục 7** (*Công bố, Lưu giữ và Đối chiếu*); và
- mục ghi quyết định hoặc đóng trước khi tranh tụng, kháng cáo hay rà soát thứ cấp còn chờ; chỉ đóng để sao lưu vật lý khi quyết định cuối không còn rà soát.

**Sao lưu vật lý.** Là bản sao bền ngoại tuyến, tách hệ thống diễn đàn, trên giấy hoặc phương tiện ngoại tuyến ghi một lần, ngoài tầm chi phối, gián đoạn hay mã tống tiền.
- **Khi nào:** khi đóng, tức quyết định cuối không còn rà soát, hệ thống sao lưu vật lý từng mục không thường lệ. Không cần yêu cầu riêng. Nếu mở lại, mục mới được sao lưu khi đóng lần sau.
- **Bản sao sớm:** nếu hệ thống số bị suy giảm hoặc liên tục kích hoạt theo **CF-15.450** (*Tính liên tục diễn đàn*) trước khi đóng, mục không thường lệ hiện có được sao lưu ngay.
- **Liên kết số:** mỗi bản sao vật lý có giá trị băm nối với mục số và việc phục hồi được thử trong diễn tập theo **CF-15.450 mục 10** (*Diễn tập và Kiểm thử*).
- **Nơi giữ:** phần công khai đến [Thư viện Hiến định](definitions/subcore_03.accountability_forums_and_routing.md#defa22-constitutional-library), phần hạn chế đến [Lưu trữ Hiến định](definitions/subcore_03.accountability_forums_and_routing.md#defa21-constitutional-archive), theo [§5 Thư viện Hiến pháp và Kho lưu trữ Hiến pháp](#5-constitutional-library-and-constitutional-archive).
- **Khi chuyển:** lớp lưu giữ đi cùng Hồ sơ Vụ việc Diễn đàn theo **CF-15.415 mục 12** (*Thủ tục Chuyển giao*), và vụ chỉ đóng một lần tại diễn đàn chủ trì cuối.

**Hồ sơ Thiết yếu.** Các hồ sơ sau là [Hồ sơ thiết yếu](definitions/subcore_03.accountability_forums_and_routing.md#defa24-essential-record) vì không có chúng không thể tái dựng trật tự hiến định:

- phán quyết hiến định và học thuyết chung, kể cả phán quyết nhất quán đặt học thuyết và câu hỏi do diễn đàn **Hiến định** quyết định;
- quyết định diễn đàn xác nhận, sửa hay thu hồi Hồ sơ Chứng nhận Hệ thống hoặc Thể chế;
- hồ sơ phán xét tình trạng có cảm giác và phán quyết về Rủi ro Hiện sinh;
- hồ sơ chi phối, kích hoạt liên tục, khôi phục và đối chiếu;
- sổ và chỉ mục Thư viện và Kho lưu trữ Hiến định, gồm giá trị băm nối mỗi bản sao vật lý với mục số;
- mỗi [Hồ sơ xung đột hiến pháp](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i3-constitutional-collision-record), gồm yếu tố và liên kết bắt buộc, giữ giới hạn truy cập áp dụng;
- hồ sơ thông qua trong chuỗi và hồ sơ quản thủ do [Chương Hai mươi ba §3.2 Chuỗi lưu giữ](core_22.000_incorporation.md#32-custody-chain) yêu cầu;
- mỗi [Hồ sơ quỹ đạo](definitions/subcore_03.accountability_standing.md#defa312-standing-record) ở vị trí 5 trở lên trên Trục Đóng góp hoặc Vi phạm, sao lưu vật lý theo [Tiểu lõi 10-B §8.5 Sao lưu vật lý và bản sao được chứng nhận](subcore_10.020_standing_assessment.md#85-physical-backup-and-certified-copies); và
- mỗi hồ sơ ảnh hưởng lớn do Văn phòng Công bố Công khai giữ theo [Tiểu lõi 7-I §7.2 Hồ sơ người có ảnh hưởng lớn](subcore_07.090_public_disclosure_office.md#72-the-major-influencer-record); và
- mỗi Hồ sơ Hành vi cho quyền đặc biệt do [Điều XXVI-D](core_04.040_rights_part_e.md#article-xxvi-d-act-records-for-exceptional-powers) yêu cầu (*Hồ sơ Hành vi cho Quyền Đặc biệt*), giữ giới hạn bí mật và truy cập áp dụng.

Bản sao vật lý của Hồ sơ Thiết yếu được giữ ở ít nhất ba nơi riêng thuộc các vùng khác nhau, với quản thủ khác nhau, để không thảm họa, tịch thu, lệnh pháp lý hay chi phối nào chạm mọi bản. Khi có nhiều bên thông qua, khuyến khích trao đổi bản niêm phong và mỗi lần giữ giới hạn truy cập của bản gốc.
