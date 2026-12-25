<!-- locale: mr -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 14abcb15ce8da25128f620065bdebe3966e29b77d1ecb052c353cff0e67e7ac7 -->
<!-- source-title: 4. Question 1 — What Happened? -->
<!-- source-anchor: #4-question-1--what-happened -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-question-1--what-happened"></a>


### 4. प्रश्न १ — काय घडले?

<details>
<summary><strong><span style="color: #2563eb;">मागोवा</span></strong></summary>

- आधीचे संदर्भ: [§3](#3-the-three-questions) (*तीन प्रश्नांची चौकट*); [उपप्रकरणे 3-A ते 3-C](subcore_03.010_definition_structure.md) (*नोंद, सत्यापन व व्याख्यांचा निकालांपर्यंत मागोवा*).
- चतुष्टयाचे आधार **सहभाग** व **देखरेख** (आक्षेपक्षमता व आव्हान मार्ग). मुख्य उद्दिष्टे **समृद्धी** व **सातत्य** (पुढील मोजमापासाठी स्वतंत्र योगदान व उल्लंघन निष्कर्ष जपणाऱ्या मागोवा घेता येणाऱ्या नोंदी).
- पुढील संदर्भ:
  - [§4.2](#42-silence-is-the-default) ते [§4.7](#47-forum-boundary) (*प्रश्न १ चे नियम*);
  - [§5](#5-question-1-event-type-guide--what-kind-of-help-or-harm-occurred) ते [§8](#8-handling-a-standing-record) (*घटना प्रकार, नोंद आवश्यकता, ताबा व हाताळणी*);
  - [उपप्रकरण 10-D §3](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) ते [उपप्रकरण 10-D §8 प्रश्न २ मोजमाप](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes); आणि
  - [उपप्रकरण 10-F स्थान एकत्रीकरण](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*प्रश्न ३*).

</details>

<br>

*सोप्या भाषेत: प्रश्न १ काय घडले याचा मर्यादित व आव्हान देता येणारा वृत्तांत प्रस्थापित करतो. गुणवारी किंवा परिणामाआधी विषय, घटना किंवा नमुना, कालावधी, सत्यापित तथ्ये व नोंदीची स्थिती ओळखतो. सत्यापित मदत व उल्लंघनाच्या स्वतंत्र नोंदी असल्याने एक दुसरे पुसत नाही. या नोंदी लोकप्रियतेचे गुण किंवा अस्पष्ट लेबले नाहीत.*

**स्थान नोंद** म्हणजे या फाइलने विशिष्ट विषय, कार्यव्याप्ती, नोंद कालावधी, पुनरावलोकन स्थिती व निर्णय संदर्भासाठी वापरलेली मर्यादित नोंद. मोजमाप सुरू होण्यापूर्वी तिने पुढील बाबी निश्चित कराव्यात:

- **विषय व वेळ:**
  - स्थान नोंद कोणाविषयी किंवा कशाविषयी आहे;
  - ती मर्यादित घटना की परिभाषित नमुन्याविषयी आहे;
  - संबंधित वर्तन व परिणाम कधी आणि कुठे घडले;
- **तथ्ये व स्थिती:**
  - कोणती तथ्ये सत्यापित व कोणती वादग्रस्त आहेत;
  - कोणते पुरावे, श्रेय-निर्धारण व आक्षेप मार्ग त्या निष्कर्षांना आधार देतात; आणि
  - स्थान नोंदीची सध्याची पुनरावलोकन, दुरुस्ती व प्रतिस्थापन स्थिती.

आकृती घटना स्थान नोंदीस चालना देते का व नोंदीत काय असते हे दाखवते. पुढील उपविभाग प्रत्येक नियम सांगतात. “नाही” ही शाखा मुख्य मार्गातून उजवीकडे जाते.

```mermaid
flowchart TB
    SP1["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SP2["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    E(["Event<br/><br/>A bounded event, or a defined pattern<br/>of repeated conduct"])
    D{"§4.3, §4.5, §6<br/>Verified trigger?"}
    O["§7 नोंद उघडा<br/><br/>नामनिर्दिष्ट प्राधिकरण मान्यता देते.<br/>स्वतंत्र नोंदपाल नोंद करतो.<br/>§4.2 विषयाला सूचना"]
    C["§4 प्रत्येक नोंद काय सांगते<br/><br/>विषय, व्याप्ती व कालावधी<br/>एक मर्यादित घटना किंवा परिभाषित नमुना<br/>सत्यापित व वादग्रस्त तथ्ये<br/>पुरावे, श्रेय व आक्षेप मार्ग<br/>पुनरावलोकन, दुरुस्ती व प्रतिस्थापन स्थिती"]
    subgraph K["§4.1 दोन नोंद प्रकार, निव्वळ गुणात कधीही मिसळत नाहीत"]
        Con["§4.1 Contribution Standing Record<br/><br/>Verified help<br/>Subcore 10-D §4.2 Measured on the Contribution Axis"]
        Vio["§4.1 Violation Standing Record<br/><br/>Verified harm, including accountability failures<br/>Subcore 10-D §4.2 Measured on the Violation Axis"]
        Con ~~~ Vio
    end
    L["§4.4 जोडलेल्या नोंदी<br/><br/>एका विषयाच्या काळानुसार अनेक नोंदी असू शकतात.<br/>संबंधित नोंदी परस्पर संदर्भ देतात पण भरपाई करत नाहीत"]
    X[["उपप्रकरण 10-F — प्रश्न ३<br/><br/>या फाइलबाहेर<br/><br/>परिणाम नोंदींतून घेतले जातात<br/>आणि त्या पुन्हा लिहीत नाहीत"]]
    N["§4.3 चालना नाहीत<br/><br/>आरोप, लोकप्रियता<br/>किंवा संरक्षित असहमती"]
    S(["§4.2 Silence is the default<br/><br/>No record. Having none is the ordinary state<br/>and says nothing about anyone"])
    E --> D
    D ~~~ SP1
    SP1 ~~~ SP2
    D -->|होय| O
    D -->|नाही| N
    N --> S
    O --> C
    C --> K
    K --> L
    L -.->|"§4.1 — every consequence<br/>must trace back to a record"| X
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#ea580c,color:#ffffff
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#ea580c,color:#ffffff
    style O fill:#1e293b,stroke:#ea580c,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style Con fill:#1e293b,stroke:#db2777,color:#ffffff
    style Vio fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style L fill:#1e293b,stroke:#db2777,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style SP1 fill:none,stroke:none,color:#111111
    style SP2 fill:none,stroke:none,color:#111111
```

