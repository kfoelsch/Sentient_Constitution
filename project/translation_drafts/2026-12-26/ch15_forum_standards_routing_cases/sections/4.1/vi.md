<!-- locale: vi -->
<!-- source-file-sha256: 3ca93385c98973ad0937b9f3687c546ba3b1fc7f99528dd5be9e2054ba65b239 -->
<!-- canonical-section-sha256: 3d9323847c78b6c8bcccffded4d11b5b4930408983dd7d2f0c859621f415249a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 Trình tự Tranh chấp

<a id="dispute-sequencing"></a>
Trong hệ thống, thể chế hay lĩnh vực quyết định đã được cho phép, tranh chấp thông thường qua hai bước:

- Trước hết dùng đường [Sự tham gia của các bên liên quan vào hệ thống](definitions/subcore_03.participation_collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight) đã công bố để phản đối và bảo đảm thủ tục công bằng.
- Chương này chuyển vụ việc đến diễn đàn phù hợp lợi ích chính theo **mục 4** khi đường đó:
  - để kết quả vẫn bị phản đối;
  - không tồn tại;
  - bị thao túng; hoặc
  - không thể cấp khắc phục cần thiết một cách hợp pháp.

Ba quy tắc ngăn trình tự này trở thành cách trì hoãn:

- Diễn đàn **Liêm chính**, **Lĩnh vực Diễn đàn Kỹ thuật**, **Môi trường** và **Hiến định** mặc định chủ trì khi lĩnh vực mình là lợi ích chính. Đây là thứ tự thông thường của trình tự.
- Quy trình nội bộ chưa xong, nhãn “đã sử dụng hết” hay tuyên bố chưa xem xét nội bộ không được trì hoãn bên chủ trì, lấn át quyết định nội dung hoặc dùng hết thời hạn **Điều XXX-C** (*Giải quyết Kịp thời và Sàn Chống Trì hoãn*).
- Tiếp cận trực tiếp vẫn mở khi chờ đợi đe dọa trọng yếu quyền, chứng cứ, độc lập hoặc cách thực tế khôi phục điều đã mất.

```mermaid
flowchart TB
  dispute[Tranh chấp thông thường trong hệ thống đã được cho phép]
  challengePath[["Lộ trình khiếu nại sự tham gia của các bên liên quan đã công bố<br/><br/>Ngoài chương này"]]
  stillOpen["Vẫn bị tranh chấp, thiếu, bị thâu tóm hoặc không thể cấp biện pháp khắc phục"]
  route[Chương Mười lăm định tuyến theo lợi ích chính]
  lead["Nhóm chủ trì: Có cảm giác, Kỹ thuật, Thể chế, Môi trường, Liêm chính hoặc Hiến định"]
  direct["Tiếp cận trực tiếp nếu trì hoãn đe dọa quyền, chứng cứ, tính độc lập hoặc việc khôi phục"]
  dispute -.-> challengePath
  challengePath -.-> stillOpen
  stillOpen --> route
  route --> lead
  dispute --> direct
  direct --> route
  style dispute fill:#1e293b,stroke:#64748b,color:#ffffff
  style challengePath fill:#1e293b,stroke:#0f766e,color:#ffffff
  style stillOpen fill:#1e293b,stroke:#ea580c,color:#ffffff
  style route fill:#1e293b,stroke:#ea580c,color:#ffffff
  style lead fill:#1e293b,stroke:#ea580c,color:#ffffff
  style direct fill:#1e293b,stroke:#ea580c,color:#ffffff
```
