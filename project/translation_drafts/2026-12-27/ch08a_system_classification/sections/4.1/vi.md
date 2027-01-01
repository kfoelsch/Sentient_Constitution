<!-- locale: vi -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: c06a0eb58dbc8ae29e55a6fcd4b5210a1a22997ca88666ca49311c25ef6912e1 -->
<!-- source-title: 4.1 Risk Line -->
<!-- source-anchor: #41-risk-line -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-risk-line"></a>
#### 4.1 Đường rủi ro

*Nói đơn giản, đây là phép kiểm tra đầu tiên. Hệ thống càng được dự kiến gây tổn hại lớn cho bên khác mỗi năm thì lớp hệ thống càng phải cao, bất kể các phép kiểm tra khác nói gì.*

<a id="risk-line"></a>
Lớp của một Hệ thống ít nhất phải bằng lớp mà **LEQU có rủi ro hằng năm** đạt tới dưới đây, đo theo [Tiểu mục 2-A §3 Đo rủi ro của một quy trình](subcore_02.010_process_monitoring_statistical_process_control.md#3-measuring-a-processs-risk) trên mọi quy trình của nó, dùng các dải của [thang thống nhất Tiểu mục 10-D §8](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes):

- **Ít nhất lớp A:** ô 9 (ít nhất 25 LEQU mỗi năm, hoặc 25 cuộc đời đủ 80 năm);
- **Ít nhất lớp B:** ô 8 trở lên (ít nhất 5 LEQU mỗi năm, hoặc năm cuộc đời đầy đủ);
- **Ít nhất lớp C:** ô 7 trở lên (ít nhất 1 LEQU mỗi năm, hoặc một cuộc đời đầy đủ);
- **Ít nhất lớp L:** ô 6 trở lên (ít nhất 1/5 LEQU mỗi năm, hoặc 16 năm của cuộc đời 80 năm).

**Áp lực môi trường:** nhiều nguồn riêng lẻ nhỏ có thể cùng làm suy yếu các hệ thống sống mà các thực thể có cảm nhận dựa vào. Khí nhà kính là một phần của tải trọng kết hợp đó ([Điều I-D](core_04.000_rights_part_a.md#article-i-d-existential-risk-and-ecological-recovery-capacity) (*Rủi ro sinh tồn và năng lực phục hồi sinh thái*)). Đối với áp lực môi trường và mọi nguy hiểm khác tích tụ từ nhiều nguồn:

- **Phần được tính:** Hệ thống tính [Phần áp lực môi trường](definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s44-environmental-stress-share), hoặc phần tương ứng của nguy hiểm khác, theo [Tiểu mục 2-A §3.3 Áp lực môi trường](subcore_02.010_process_monitoring_statistical_process_control.md#33-environmental-stress). Số đó được cộng với LEQU có rủi ro hằng năm khác của Hệ thống, và tổng xác định vị trí trong các dải trên.
- **Nguồn nhỏ và lớn:** Hệ thống có tổng dưới dải lớp L có thể ở lớp P nếu không có phép kiểm tra khác xếp nó cao hơn. Hệ thống đạt dải cao hơn ít nhất thuộc lớp đó, tối đa đến lớp A.
- **Khi áp dụng các lộ trình rủi ro sinh tồn:** chỉ thêm vào áp lực môi trường tự nó không phải đóng góp trọng yếu theo các lộ trình rủi ro sinh tồn của [§5 Các phép kiểm tra lớp hệ thống](#5-the-system-class-tests). Các lộ trình đó chỉ áp dụng khi lượng của chính Hệ thống có thể tự gây ra kết quả hoặc vượt điểm tới hạn.

Đường rủi ro đặt lớp thấp nhất mà Hệ thống có thể có. Các phép kiểm tra khác cho mỗi lớp có thể nâng và không bao giờ hạ lớp đó. Kết quả thấp ở đây không hạ lớp do phép kiểm tra khác đặt ra, và ở dưới đường này không miễn Hệ thống khỏi bất kỳ Ràng buộc Hiến định nào. Rủi ro mà **Tiểu mục 2-A §3** (*Đo rủi ro của một quy trình*) không tính, như rủi ro một thực thể chỉ chấp nhận cho chính mình, cũng không được tính ở đây.
