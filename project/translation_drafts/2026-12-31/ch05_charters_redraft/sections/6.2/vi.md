<!-- locale: vi -->
<!-- source-file-sha256: 933a76109b8a6e3f6b316017c2942cd00ff97da69ea7546470e20e4e5cac633f -->
<!-- canonical-section-sha256: 40c2465df1ff05d17d19e1efbeeacf821e25ec784ddf74c6ad9fb5fbd08ab2fc -->
<!-- source-title: 6.2 What Makes a Seat Placement Valid -->
<!-- source-anchor: #62-what-makes-a-seat-placement-valid -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Haiku, 2026-12-31; checked against the English by a separate Claude Sonnet pass -->

#### 6.2 Điều gì Làm cho Việc Bố trí Vị trí Hợp lệ

Chương 6 (*Độc lập Chức năng và Phân tách Nhiệm vụ*) đặt ra các phép thử, còn bản đồ chỉ ghi ai ngồi ở đâu:

- **Ranh giới Kiểm soát Trọng yếu:** chuỗi quyền lực thực tế xoay quanh một hành vi. Bên có hành vi đang được xét là bên khởi đầu hành vi, hoặc là bên có hành vi đang được xác minh, khiếu nại hoặc ghi chép. Bên đó kiểm soát một vị trí khi, đối với hành vi ấy, nó có thể chỉ đạo, bác bỏ, thưởng, phạt, bãi nhiệm người giữ vị trí, hoặc làm chậm công việc của người giữ vị trí. Các thực thể có tri giác, chức vụ và hệ thống có thể làm điều này sẽ tạo thành [Ranh giới Kiểm soát Trọng yếu](z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) của bên đó đối với hành vi.
- **Độc lập:** một vị trí kiểm tra một hành vi sẽ không độc lập nếu bên có hành vi đang được xét có thể kiểm soát nó ([Chương 6 §4 Độc lập, Xung đột Lợi ích và các Ranh giới Kiểm soát](core_06.000_functional_independence_separation_of_duties.md#4-independence-conflict-and-control-lines)). Vì vậy, bản đồ phải đặt vị trí ghi chép, vị trí khiếu nại và mọi vị trí xác minh hoặc cho phép nằm ngoài Ranh giới Kiểm soát Trọng yếu của bên đó. Bên này cũng không thể tự mình quyết định thay đổi người giữ các vị trí đó ([§6.5 Thay đổi Quy tắc về Vị trí và Người giữ Vị trí](#65-changing-seat-rules-and-seat-holders)).
- **Trống vị trí, người thay thế và ủy quyền** ([Chương 6 §6 Việc Bố trí được Công bố, Vị trí Trống và Thay thế](core_06.000_functional_independence_separation_of_duties.md#6-published-placement-vacancy-and-substitution)): ai bước vào khi người giữ vị trí vắng mặt hoặc có xung đột lợi ích.
- **Kiêm nhiệm vị trí:** là những trường hợp duy nhất mà một bên nhỏ được đặt hai vị trí trong cùng một chức vụ. Bản đồ liệt kê từng cách sắp xếp được phép và biện pháp bảo đảm độc lập đi kèm ([Chương 6 §7 Điều chỉnh Quy mô Tương xứng và Kiêm nhiệm Vị trí](core_06.000_functional_independence_separation_of_duties.md#7-proportional-scaling-and-merged-hosting)).
