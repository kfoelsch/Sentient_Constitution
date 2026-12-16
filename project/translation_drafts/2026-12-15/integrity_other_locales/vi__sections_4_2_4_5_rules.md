<!-- Unreviewed current-source §4.2–4.5 operative rules. SHA-256 a4b820260669457dbaafa24f265bded64b18f6fc23c0edc44cad60be2131974f.
Historical opening excerpts remain separate. Plain-language introductions, headings,
Trace, and precise source list layout require assembly and fluent review. -->

#### 4.2 Ràng buộc tính toàn vẹn phạm vi xuyên thành phần

*Cả bốn phần phải được đáp ứng trên cùng hệ thống, trong cùng điều kiện và cùng thời điểm. Đạt từng phần trên các phạm vi khác nhau là chưa đủ.*

Ràng buộc này áp dụng Nguyên tắc Chống Phân đoạn cho các thành phần định nghĩa. 3-A §4.1 yêu cầu cả bốn thành phần cùng được đáp ứng trên cùng hệ thống, điều kiện và khung thời gian.

Sự lệch giữa các thành phần vừa là né tránh vừa là không tuân thủ, gồm

- Áp dụng thành phần bản thể cho phạm vi rộng hơn hoặc khác với tuân thủ.
- đo phạm vi, điều kiện hoặc thời gian khác với thành phần được hỗ trợ.
- đánh giá trong điều kiện lý tưởng hạn chế nhưng tuyên bố tuân thủ khi vận hành đầy đủ.
- chứng minh các thành phần ở thời điểm, trường hợp hoặc trạng thái khác nhau.

[Anti-Segmentation Principle](../../../../core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle) · [3-A §4.1](../../../../subcore_03.010_definition_structure.md#41-core-integrity-conditions)

#### 4.3 Ràng buộc tính toàn vẹn tương tác xuyên hệ thống

*Hệ thống được đánh giá cùng các hệ thống mà nó phụ thuộc và tác động. Chuyển thiệt hại sang hệ thống khác không làm thiệt hại biến mất.*

Đánh giá hệ thống trong hệ thống chức năng rộng hơn, gồm phụ thuộc trước, tác động sau và đường tương tác có ý nghĩa đáng kể. Phải áp dụng định nghĩa qua các hệ thống tương tác khi tương tác ảnh hưởng đáng kể đến kết quả do định nghĩa điều chỉnh.

- Hành vi với hệ thống khác tạo kết quả vi phạm định nghĩa áp dụng.
- chuyển tác động sang hệ thống, cộng đồng hoặc môi trường khác để giữ tuân thủ cục bộ.
- dùng ranh giới loại tác động tương tác quan trọng.

#### 4.4 Ràng buộc tính toàn vẹn thời gian và liên tục

*Việc tuân thủ phải kéo dài. Đạt một lần hoặc ở một giai đoạn trong vòng đời hệ thống là chưa đủ.*

Mọi thành phần phải được đáp ứng liên tục trong điều kiện chức năng đầy đủ suốt vòng đời, gồm cập nhật, đổi phiên bản, huấn luyện lại, tái cấu hình và đổi bối cảnh triển khai.

Hệ thống không tuân thủ khi

- Chỉ thể hiện tuân thủ tại một thời điểm hoặc quan sát hạn chế.
- thay đổi làm suy giảm hay vô hiệu thành phần trước đó.
- phân mảnh tuân thủ qua các giai đoạn khiến không giai đoạn nào đáp ứng đủ trong điều kiện đầy đủ.

#### 4.5 Ràng buộc tính toàn vẹn bất định và không khai thác

*Không chắc chắn không bao giờ là lý do bào chữa. Khi không thể chứng minh tuân thủ một cách chắc chắn, hệ thống phải phòng ngừa tương xứng với thiệt hại có thể xảy ra.*

Khi bất định, giữ toàn bộ phạm vi ngữ nghĩa, đo lường, đánh giá và tuân thủ trong điều kiện tương xứng với tổn hại, phụ thuộc và rủi ro tiềm tàng. Không dùng bất định để làm yếu, trì hoãn hoặc né áp dụng.

Hệ thống không tuân thủ nếu

- Viện bất định để trì hoãn hay tránh đánh giá.
- áp dụng bất đối xứng có lợi cho tuyên bố tuân thủ.
- khuếch đại mơ hồ để giảm nghiêm ngặt hoặc kết quả.
- đòi chắc chắn không thể đạt để nhận diện không tuân thủ.

Nếu bất định ngăn chứng minh chắc chắn sự tuân thủ của thành phần quan trọng, phải đáp ứng gánh nặng phòng ngừa tương xứng với tổn hại tiềm tàng. Thất bại là không tuân thủ và không đáp ứng nghĩa vụ chứng minh 3-C §7.

[3-C §7](../../../../subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard)
