<!-- locale: vi -->
<!-- source-file-sha256: a166ae6e7dc53ff1dc159432f5a65da9ffcf1532b9b29862f5c47e1f49f6811f -->
<!-- canonical-section-sha256: 04d338aee393204ba1d843c74aab944e4821bc6879f6d7dd653411596bc2eec0 -->
<!-- source-title: 4.2 Weakening Defeats a Definition -->
<!-- source-anchor: #42-weakening-defeats-a-definition -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 Việc làm suy yếu vô hiệu hóa định nghĩa

Mục này là quy tắc về cách xây dựng và đọc định nghĩa. Việc hệ thống có không đáp ứng định nghĩa trong thực tế hay không và những kiểu lẩn tránh nào được tính do [Subcore 3-B §3 Tính toàn vẹn định nghĩa và ràng buộc chống lẩn tránh](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) và [§4 Không tuân thủ từ hành vi hệ thống quan sát được](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) quy định.

Định nghĩa chưa được đáp ứng nếu cách xây dựng, đọc hoặc áp dụng cho phép một phần được đáp ứng trong khi
- làm suy yếu, né tránh hoặc xung đột với phần khác;
- tạo kết quả không đáp ứng đầy đủ ý nghĩa, đánh giá và yêu cầu thực tế của định nghĩa khi toàn hệ thống vận hành;
- chỉ cho phép đạt một phần, ở trường hợp được chọn hoặc trong một số điều kiện, dù kết quả đó không đứng vững trong điều kiện định nghĩa thực sự đòi hỏi.
