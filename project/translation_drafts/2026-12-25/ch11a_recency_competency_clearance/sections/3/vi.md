<!-- locale: vi -->
<!-- source-file-sha256: 9ffb8721f5749e24001a2a2d6a1cfe664ff0c7f0f5e081d97b2040032968904e -->
<!-- canonical-section-sha256: 7263c7be0738b15f0c576235b210f619ab7e9819d3a97882884f61903cf7e1d8 -->
<!-- source-title: 3. Currentness Calculation -->
<!-- source-anchor: #3-currentness-calculation -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-currentness-calculation"></a>
### 3. Tính tính hiện thời

<details>
<summary><strong><span style="color: #2563eb;">Truy vết</span></strong></summary>

- Thượng nguồn: [Chương Mười một §3.1 Tính gần đây và tính hiện thời](core_11.000_contribution_consequences.md#31-recency-and-currentness).
- Đọc cùng: [Tiểu lõi 10-E §3 Nội dung Hồ sơ Trạng thái được dùng](subcore_10.050_integration_record_processing_order.md#3-contents-of-the-standing-records-used).

</details>

<br>

*Nói đơn giản, đóng góp cũ được tính ít hơn, trọng số giảm một nửa mỗi mười năm và ngừng tính cho xác nhận sau năm mươi năm. Hồ sơ tích hợp cho thấy cách tính từng trọng số.*

Trừ khi có quy tắc công bố cụ thể hơn cho vai trò, nghiêm ngặt hơn và hợp hiến, trọng số trạng thái hiện thời dùng chu kỳ bán rã 10 năm, tính theo ngày trọn vẹn:

`currentness weight = 2^(-days / 3652.5)`

Trọng số minh họa theo năm trọn vẹn (số ngày chính xác có thể hơi khác):

| Tuổi (năm) | Trọng số hiện thời |
|---:|---:|
| 0 | 1.000 |
| 5 | 0.707 |
| 10 | 0.500 |
| 15 | 0.354 |
| 20 | 0.250 |
| 25 | 0.177 |
| 30 | 0.125 |
| 35 | 0.088 |
| 40 | 0.063 |
| 45 | 0.044 |
| 50+ | không (chỉ lịch sử) |

Hệ thống áp dụng trọng số riêng cho từng đóng góp. Sau 50 năm, đóng góp vẫn trong hồ sơ lịch sử nhưng không cung cấp trọng số xác nhận hiện thời. Hồ sơ Trạng thái hiện tại có thể chứng minh đóng góp tiếp diễn hoặc được duy trì thay vì coi là một sự kiện cũ duy nhất. Không có quy tắc tính gần đây cho vi phạm chưa giải quyết: thời gian tự nó không sửa chữa, khắc phục, thay thế hay giải quyết vi phạm.

Khi đóng góp hoặc đầu vào hiện thời bị tranh chấp, hệ thống vẫn phải lập và giữ phép tính tự động, chuyển tranh chấp đến nơi xem xét có thẩm quyền và giữ kết quả có thể kiểm tra. Tranh chấp không xóa hồ sơ đóng góp lịch sử.

Hồ sơ tích hợp được tính tự động hiển thị cho mỗi đóng góp dùng làm đầu vào hiện thời

- **Nguồn và tuổi:**
  - hồ sơ đóng góp và phiên bản nào;
  - căn cứ tuổi hoặc trạng thái tiếp diễn được dùng;
  - trọng số hiện thời thu được;
- **Cách tạo ra:**
  - trọng số được tạo tự động hay sau khi xem xét tranh chấp;
  - đóng góp có chỉ mang tính lịch sử cho xác nhận hay không; và
  - quy tắc công bố nghiêm ngặt hơn cho vai trò có thay chu kỳ bán rã 10 năm mặc định cho đóng góp này hay không và nếu có thì là quy tắc, phiên bản nào.
