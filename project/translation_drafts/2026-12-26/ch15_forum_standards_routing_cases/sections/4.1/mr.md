<!-- locale: mr -->
<!-- source-file-sha256: 3ca93385c98973ad0937b9f3687c546ba3b1fc7f99528dd5be9e2054ba65b239 -->
<!-- canonical-section-sha256: 3d9323847c78b6c8bcccffded4d11b5b4930408983dd7d2f0c859621f415249a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 वादांचा क्रम

<a id="dispute-sequencing"></a>
आधीच अधिकृत प्रणाली, संस्था किंवा निर्णयक्षेत्रातील सामान्य वाद दोन टप्प्यांत जातो:

- प्रथम तो आक्षेप व योग्य प्रक्रियेसाठी प्रकाशित [हितधारक प्रणाली सहभाग](definitions/subcore_03.participation_collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight) मार्ग वापरतो.
- तो मार्ग पुढीलपैकी असेल तेव्हा हे प्रकरण **विभाग 4** नुसार मुख्य मुद्द्यास अनुरूप मंचाकडे विषय पाठवते:
  - निकाल वादग्रस्त ठेवतो;
  - अस्तित्वात नाही;
  - ताब्यात गेला आहे; किंवा
  - आवश्यक उपाय कायदेशीररीत्या देऊ शकत नाही.

तीन नियम हा क्रम विलंबाचे साधन होऊ देत नाहीत:

- **अखंडता**, **तांत्रिक मंच क्षेत्रे**, **पर्यावरण** व **घटनात्मक** मंच त्यांचे क्षेत्र मुख्य मुद्दा असताना पूर्वनिर्धारितपणे नेतृत्व करतात. हा सामान्य क्रम आहे आणि प्रक्रिया वगळण्याची सूट नाही.
- अपूर्ण अंतर्गत प्रक्रिया, "उपाय संपवणे" हे लेबल किंवा अंतर्गत पुनरावलोकन अपूर्ण असल्याचा दावा मुख्य मंचांना रोखू नये, त्यांचा गुणदोष निर्णय बाजूला सारू नये किंवा **अनुच्छेद XXX-C** मधील वेळमर्यादा संपवू नये (*वेळेवर निराकरण व विलंब प्रतिबंधाची किमान पातळी*).
- वाट पाहिल्याने हक्क, पुरावे, स्वातंत्र्य किंवा गमावलेले प्रत्यक्ष पुनर्स्थापित करण्याच्या मार्गाला ठोस धोका असेल तर थेट प्रवेश खुला राहतो.

```mermaid
flowchart TB
  dispute["आधीच अधिकृत प्रणालीतील सामान्य वाद"]
  challengePath[["प्रकाशित हितधारक प्रणाली सहभाग आक्षेप मार्ग<br/><br/>या अध्यायाबाहेर"]]
  stillOpen["अजून आक्षेपित, अनुपस्थित, ताब्यात गेलेला किंवा उपाय देण्यास असमर्थ"]
  route["अध्याय पंधरा प्रमुख हितानुसार मार्गक्रम ठरवतो"]
  lead["प्रमुख कुटुंब: संवेदनक्षम, तांत्रिक, संस्थात्मक, पर्यावरण, सचोटी किंवा घटनात्मक"]
  direct["विलंबामुळे हक्क, पुरावे, स्वातंत्र्य किंवा पुनर्स्थापना धोक्यात आल्यास थेट प्रवेश"]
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
