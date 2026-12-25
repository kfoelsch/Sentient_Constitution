<!-- locale: vi -->
<!-- source-file-sha256: 9afd6b9242c04da1b47bbc495a89a8182bc279127cc66e6f36f213d09c10ed8d -->
<!-- canonical-section-sha256: 956091932ba81e6dd83089699f2b7e6f1da9dedcc5a4c74e5fb77276db16738f -->
<!-- source-title: 7.1 How the Bodies Connect -->
<!-- source-anchor: #71-how-the-bodies-connect -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 7.1 Các Cơ quan Liên hệ thế nào

Sơ đồ thể hiện các văn phòng trong sáu nhóm. Đường giữa hai nhóm nghĩa là các văn phòng trong đó phối hợp chặt theo tiểu lõi, và nhãn cho biết thứ chủ yếu trao đổi. Các liên kết nhẹ hơn, như từ Tài chính tới các văn phòng thông tin và kỹ thuật, không được vẽ. Liên kết riêng của mỗi văn phòng nằm ở *Phối hợp với:* trong [§7.3 Các Văn phòng](#73-the-offices). Sơ đồ hỗ trợ đọc. Các tiểu lõi và mục §7.2 (*Các Họ Diễn đàn*) và §7.3 (*Các Văn phòng*) có giá trị quyết định.

```mermaid
flowchart TB
    subgraph SV["Dịch vụ cho các chủ thể có cảm giác"]
        A["Văn phòng Bầu cử"]
        K["Văn phòng Sáng tạo và Phát minh Công"]
        V["Văn phòng Giáo dục Công"]
        O["Văn phòng Lãnh sự và Điều ước Công"]
        L["Văn phòng Khắc phục và Phục hồi Công"]
    end
    subgraph IS["Dịch vụ thông tin"]
        D["Văn phòng Thông tin Công"]
        I["Văn phòng Công khai Công"]
        F["Văn phòng An toàn Công"]
        X["Văn phòng Tình báo Công"]
    end
    subgraph GO["Quản trị và giám sát"]
        C["Văn phòng Quản hộ Công"]
        B["Văn phòng Chính sách Công"]
        G["Văn phòng Kiểm toán Công"]
        M["Văn phòng Hỗ trợ Dự phòng Công"]
        W["Văn phòng Rà soát Quyền lực Ngoại lệ"]
    end
    subgraph FI["Tài chính"]
        H["Văn phòng Thuế Công"]
        N["Văn phòng Bồi thường Công"]
        R["Văn phòng Hợp đồng Công"]
        U["Văn phòng Dự trữ Công"]
    end
    subgraph TE["Kỹ thuật"]
        E["Văn phòng Rủi ro Công"]
        J["Văn phòng Đánh giá Nghiên cứu Công"]
        T["Văn phòng Đánh giá Nguyên nhân Gốc Công"]
        S["Văn phòng Tiêu chuẩn Công"]
        Y["Văn phòng Y tế Công cộng"]
    end
    subgraph IE["Hạ tầng và sinh thái"]
        P["Văn phòng Hạ tầng Công"]
        Q["Văn phòng Sinh thái Công"]
    end
    GO ---|"ưu tiên và đánh giá"| SV
    GO ---|"chỉ số cho quyết định"| IS
    GO ---|"bằng chứng cho quyết định"| TE
    GO ---|"kế hoạch và ưu tiên"| IE
    FI ---|"lương, nhân sự và dự báo"| GO
    FI ---|"tài trợ và hợp đồng"| IE
    IS ---|"danh sách, sổ đăng ký và dữ liệu kết quả"| SV
    IS ---|"dữ liệu và bằng chứng"| TE
    SV ---|"bằng chứng và tiêu chuẩn"| TE
    IE ---|"tiêu chuẩn và bằng chứng"| TE
```

Ba văn phòng phục vụ mọi cơ quan nên sơ đồ không vẽ liên kết của chúng với từng cơ quan:

- **Kiểm toán:** Văn phòng Kiểm toán Công xác minh số liệu của mọi cơ quan theo §4 (*Tài trợ Được bảo vệ*) và §5 (*Năng lực Khẩn cấp và Tăng tải*).
- **Dự trữ:** Văn phòng Dự trữ Công giữ dự trữ của mọi cơ quan theo §4.2 (*Dự trữ*).
- **Hỗ trợ:** Văn phòng Hỗ trợ Công theo dõi nhân sự của mọi cơ quan và cho mượn nhân viên đã đào tạo theo §5.4 (*Bố trí Nhân sự khi Tăng tải*).

Văn phòng Thuế Công trả mức sàn tài trợ của mọi cơ quan, và Văn phòng Đánh giá Nguyên nhân Gốc có thể dẫn dắt phân tích thất bại của bất kỳ cơ quan nào.
