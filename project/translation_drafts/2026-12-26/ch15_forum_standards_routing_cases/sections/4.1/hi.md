<!-- locale: hi -->
<!-- source-file-sha256: 3ca93385c98973ad0937b9f3687c546ba3b1fc7f99528dd5be9e2054ba65b239 -->
<!-- canonical-section-sha256: 3d9323847c78b6c8bcccffded4d11b5b4930408983dd7d2f0c859621f415249a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 विवादों का क्रम

<a id="dispute-sequencing"></a>
पहले से अधिकृत प्रणाली, संस्था या निर्णय क्षेत्र के भीतर साधारण विवाद दो चरणों में जाता है।

- पहले वह चुनौती और उचित प्रक्रिया के लिए प्रकाशित [प्रणाली में हितधारक भागीदारी](definitions/subcore_03.participation_collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight) मार्ग अपनाता है।
- निम्न स्थितियों में यह अध्याय **धारा 4** के अनुसार प्राथमिक विषय के अनुरूप मंच को मामला भेजता है।
  - परिणाम अब भी विवादित रहे;
  - मार्ग मौजूद न हो;
  - उस पर कब्जा हो गया हो; या
  - वह आवश्यक राहत कानूनन न दे सके।

तीन नियम इस क्रम को विलंब का साधन बनने से रोकते हैं।

- **सत्यनिष्ठा**, **तकनीकी मंच क्षेत्र**, **पर्यावरण** और **संवैधानिक** मंच अपने क्षेत्र के प्राथमिक विषय होने पर सामान्यतः प्रमुख होते हैं। यह सामान्य क्रम है।
- अधूरी आंतरिक प्रक्रिया, "सभी उपाय समाप्त" का लेबल या आंतरिक समीक्षा अधूरी होने का दावा इन प्रमुख मंचों को रोक नहीं सकता, उनके गुण-दोष निर्णय को हटा नहीं सकता या **अनुच्छेद XXX-C** (*समय पर समाधान और विलंब-रोधी न्यूनतम मानक*) की समय सीमा खर्च नहीं कर सकता।
- जब प्रतीक्षा से अधिकार, साक्ष्य, स्वतंत्रता या खोई चीज बहाल करने का व्यावहारिक मार्ग गंभीर खतरे में हो, सीधी पहुँच खुली रहती है।

```mermaid
flowchart TB
  dispute[पहले से अधिकृत प्रणाली में सामान्य विवाद]
  challengePath[["प्रकाशित हितधारक प्रणाली भागीदारी चुनौती मार्ग<br/><br/>इस अध्याय से बाहर"]]
  stillOpen["अब भी विवादित, अनुपस्थित, कब्जे में या राहत देने में असमर्थ"]
  route[अध्याय पंद्रह प्राथमिक हित के अनुसार भेजता है]
  lead["प्रमुख परिवार: संवेदनशील, तकनीकी, संस्थागत, पर्यावरण, सत्यनिष्ठा या संवैधानिक"]
  direct["विलंब से अधिकार, साक्ष्य, स्वतंत्रता या बहाली खतरे में हो तो सीधी पहुँच"]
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
