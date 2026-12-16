<!-- Unreviewed §8 chart. Source subcore_10.040_standing_measurement.md; SHA-256 45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8. Source topology and styles retained. -->

```mermaid
flowchart TB
    subgraph PRE["तीनों पूरे होने के बाद ही तालिका 2 उपयोग करें"]
        direction LR
        P1["प्रश्न 1: जो हुआ उसकी पुष्टि"]
        P2["§3–§5, §6.2 प्रश्न 2: सत्यापित लाभ या हानि मापें"]
        P3["§7 संवैधानिक स्रोत: आवश्यक स्रोत पहचानें"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["आयाम: गहराई, संवेदनशील प्राणियों का दायरा, असुरक्षा, अवधि,<br/>टिकाऊपन या अपरिवर्तनीयता, पहुँच और संवैधानिक महत्ता"]
    K["आयामों से सत्यापित परिणामों का पूरा मूल्यांकन। शारीरिक<br/>चोट, मानसिक आघात, दबाव, स्वतंत्रता से वंचन या खतरा, संचयी<br/>हानि और अन्य मान्य लाभ या हानि"]
    E["अनुपातिकता से समेकित LEQU प्रभाव का अनुमान। आयाम अनुमान<br/>बनाते हैं, स्वतंत्र स्लॉट बोनस नहीं"]
    A["तालिका 2 से समेकित अनुमान के आधार पर एक स्लॉट दें। हर<br/>महत्वपूर्ण आयाम का प्रभाव और छोड़े गए आयाम निर्णायक क्यों<br/>नहीं थे समझाएँ"]
    M["हर निर्धारण पता लगाने, लेखापरीक्षण और चुनौती योग्य हो तथा<br/>अधिकार न्यूनतम आधार पूरा करे। योगदान बाहरी बोझ न डाले और<br/>संविधान के अनुरूप हो"]
    D["आचरण का स्वरूप अलग पता लगाने योग्य विवरण में दर्ज करें। यह<br/>श्रेय, समीक्षा की तीव्रता, सुरक्षा, उपाय या अध्याय तेरह के<br/>नामांकन को नियंत्रित कर सकता है"]
    G["केवल कर्तव्य, लापरवाही, इरादा, छिपाव, पुनरावृत्ति,<br/>गंभीरता, दबाव, हिंसा, स्वतंत्रता का खतरा, सुधारयोग्यता या<br/>पसंदीदा परिणाम से स्लॉट न बदलें। मात्रा से स्वरूप न<br/>निकालें या सत्यापित मात्रा की जगह स्वरूप न रखें"]
    Q{"क्या सत्यापित परिणाम समेकित LEQU प्रभाव बदलते हैं?"}
    Y(["स्लॉट उतना ही बदले जितना अनुमान बदलता है"])
    N(["आचरण का स्वरूप स्लॉट नहीं बदलता"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|हाँ| Y
    Q -->|नहीं| N
    style PRE fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style P1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P3 fill:#1e293b,stroke:#64748b,color:#ffffff
    style Dm fill:#1e293b,stroke:#64748b,color:#ffffff
    style K fill:#1e293b,stroke:#64748b,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style A fill:#1e293b,stroke:#db2777,color:#ffffff
    style M fill:#1e293b,stroke:#ea580c,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style G fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Y fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#64748b,color:#ffffff
```
