<!-- locale: vi -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: b0303bc514438d093d31523daa2324867dea26a5edca11603a2fd640b6911e6d -->
<!-- source-title: 3. How the Files Fit Together -->
<!-- source-anchor: #3-how-the-files-fit-together -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

### 3. Các Tệp Khớp với nhau như thế nào

Các tệp của Hiến pháp khớp với nhau như sau:

- **Phần lõi (`core_*`):** Các tệp được đánh số chứa các chương của Hiến pháp, được viết để đọc cùng nhau như một văn bản thống nhất. Chúng nêu các bảo đảm và cấu trúc hiến pháp.
- **Tiểu chương (`subcore_*`):** Các tệp này đưa ra đầy đủ quy tắc và thủ tục đằng sau các chương. Mỗi tệp thuộc về một chương, có cùng hiệu lực như chương đó và ràng buộc mọi bên áp dụng mà không cần hợp nhập riêng. Tiểu chương không được thu hẹp chương của nó.
- **Phần triển khai (`corpus_*`):** Bốn tệp cung cấp chi tiết vận hành để thực hiện Hiến pháp. Chúng có hiệu lực ràng buộc trong phạm vi được hợp nhập hợp lệ và thực hiện Hiến pháp mà không thu hẹp Hiến pháp. [Mục 11](#11-adopted-implementation-corpus) xác định bốn tệp này.

[Kho Văn bản](z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#defi13-corpus) theo định nghĩa là tập hợp rộng hơn, có quản lý phiên bản, gồm các nguồn hiến pháp ràng buộc: nó bao gồm phần lõi, tiểu chương, văn bản triển khai được áp dụng và mọi lớp bọc tương thích hợp lệ trong thời gian chuyển tiếp. Bản nháp, ghi chú và hướng dẫn tra cứu không trở nên ràng buộc chỉ vì là một phần của dự án.
