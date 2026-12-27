<!-- locale: vi -->
<!-- source-file-sha256: 4e4f44bb10867d2365be39eac00bac5f999bd6797cc44a0121fd038e829fd7f3 -->
<!-- canonical-section-sha256: a7d3b602291f580c68f450d8723b86fd5eeaff83d81933201d283b0e3f4e56ab -->
<!-- source-title: 5.3 Checking the Result -->
<!-- source-anchor: #53-checking-the-result -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="53-checking-the-result"></a>
#### 5.3 Kiểm tra Kết quả

Trước khi chứng nhận bất kỳ kết quả nào, văn phòng xác minh số đếm qua kiểm toán thủ công thống kê, dữ liệu kiểm phiếu mở và phần cứng bỏ phiếu được gia cố:

- **Kiểm toán sau mỗi lần bỏ phiếu:** trước chứng nhận kết quả, văn phòng so sánh mẫu ngẫu nhiên phiếu với số đếm bằng phương pháp giới hạn rủi ro đã công bố và mở rộng mẫu đến khi đạt độ tin cậy của phương pháp. Công bố mẫu, phương pháp và kết quả.
- **Dữ liệu đếm ai cũng kiểm chứng được:** văn phòng công bố dữ liệu phiếu và kiểm đếm làm nền cho số đếm, ở dạng cho phép mọi người làm lại mà không tiết lộ phiếu của bất kỳ thực thể nào, theo Chương Mười chín §6.2 *Hồ sơ, Điều kiện và Trung lập Phương pháp*, mục *Kết quả Có thể Xác minh*.
- **Máy:** mọi phần mềm hoặc thiết bị dùng ghi hay đếm phiếu phải đáp ứng các biện pháp bảo vệ phần cứng và xác minh nghiêm ngặt:
  - **Mở, bền và kiểm tra độc lập:** thiết kế và mã được công bố để kiểm tra, có dấu vết giấy hay dạng bền khác mà mọi thực thể có ý thức có thể xem, và người ngoài thử nghiệm trước mỗi lần dùng;
  - **Không nối mạng và xác minh trước, sau mỗi lần bỏ phiếu:** máy bỏ phiếu và kiểm đếm phải không nối mạng (cách ly vật lý, không có phần cứng không dây hay mạng ngoài) và chạy bản phần mềm đã xác minh, có hàm băm mật mã được xác minh trước khi mở và xác minh lại sau khi đóng; và
  - **Kiến trúc dài hạn chỉ dùng ROM:** bên thông qua phải chuyển sang phần cứng đánh dấu và đếm phiếu chỉ đọc (chỉ ROM), với ảnh ROM, mã nguồn và thiết kế phần cứng công khai, hoàn toàn kiểm toán được như **Loại O** (*Dữ liệu Công bố Nền tảng Giám sát Công khai Mở*) theo [Tiểu phần 4-A §7 Phân loại Dữ liệu](subcore_04.010_data_types.md#7-data-classifications), chỉ có đủ bộ nhớ khả biến (RAM) giữ một phiếu đến khi in, không có lưu trữ ghi được lâu dài.
