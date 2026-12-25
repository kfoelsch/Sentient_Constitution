<!-- locale: hi -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 645f0ce578a4dddf051cf5bc2cf5d264dbdd2a9a0a2ab4fc6b10753f86787091 -->
<!-- source-title: 9. Act Records and Attributable Handoffs -->
<!-- source-anchor: #9-act-records-and-attributable-handoffs -->
<!-- translation-status: AI-assisted, unreviewed -->

### 9. अधिनियम अभिलेख और उत्तरदायी हस्तांतरण

<a id="9-act-records-and-attributable-handoffs"></a>

<details>
<summary><strong><span style="color: #2563eb;">संदर्भ-पथ</span></strong></summary>

- पूर्ववर्ती:
  - [§3](#3-four-seat-constitutional-requirement) – [§8](#8-emergency-and-urgent-action);
  - [वस्तुतः बाध्यकारी अधिनियम अभिलेख](definitions/governance_architecture.md#defa-s34-materially-binding-act-record);
  - [उत्तरदायी कार्रवाई](definitions/accountability_and_redress.md#defa-s12-attributable-action);
  - [आरोपण अखंडता](definitions/accountability_and_redress.md#defa-s13-attribution-integrity);
  - [अभिलेख की अखंडता](definitions/accountability_and_redress.md#defa-s118-record-integrity).
- परवर्ती: [CS-20.305 §10 निरीक्षण योग्य उत्तरदायी कार्रवाई](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-103-inspectable-attributable-action); [S6-A §6 — साझा पद नियम](subcore_06.010_constitutional_lanes.md#ci-46-shared-seat-rules); §9; [`materially_binding_act_record.schema.json`](implementation/schemas/materially_binding_act_record.schema.json) (*मशीन से जाँचा जा सकने वाला मूल रूप, प्रक्रिया का सहायक, दूसरी परिभाषा नहीं*).
- साथ पढ़ें: [§5 गलत-आसन मार्ग-निर्देशन](#5-wrong-seat-routing); [S3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard).
</details>

*सरल शब्दों में: हर वस्तुतः बाध्यकारी अधिनियम का अधिनियम अभिलेख दिखाए कि क्या हुआ, हर आसन पर कौन था, क्या निर्णय लिया गया और चुनौती कहाँ भेजी जाए।*

हर भौतिक रूप से बाध्यकारी कार्य के लिए पहचान योग्य [Materially Binding Act Record](definitions/governance_architecture.md#defa-s34-materially-binding-act-record) (**Act Record**) होना आवश्यक है। Act Record एक लागू प्रक्रिया-विशिष्ट आधिकारिक अभिलेख में या आरोपण योग्य और अखंडता-संरक्षित परस्पर जुड़े आधिकारिक अभिलेखों के समूह में हो सकता है। यदि मौजूदा आधिकारिक अभिलेख या लिंक्ड समूह सभी आवश्यक तत्वों को स्पष्ट रूप से पहचानता है, उनके लिंक और संस्करण इतिहास सुरक्षित रखता है, और अधिकृत आधिकारिक अभिलेख-पथ से उपलब्ध रहता है, तो अलग डुप्लिकेट दस्तावेज़ आवश्यक नहीं है।

अधिनियम अभिलेख में कम-से-कम यह पहचानना होगा:

- स्थिर रिकॉर्ड पहचान, वर्तमान संस्करण, और निर्माण व परिवर्तन के महत्वपूर्ण समय-मुद्रण;
- कार्य, उसका भौतिक दायरा, स्थिति और शासकीय प्राधिकारी;
- आरंभकारी आसन, उसका धारक और प्राधिकार;
- सत्यापन-या-अनुमोदन सीट, धारक, लागू मानक, निर्धारण, महत्वपूर्ण शर्तें या कारण, और निर्धारण का समय;
- रिकॉर्ड सीट, धारक, अभिरक्षा प्राधिकारी और दर्ज किया गया संस्करण;
- चुनौती सीट या प्रकाशित चुनौती मार्ग तथा चुनौती या सुधार की वर्तमान स्थिति;
- प्रत्येक प्रत्यायोजन, स्वयं को अलग करना, प्रतिस्थापन, अनुमत विलय या आपातकालीन विचलन; और
- कार्य का पुनर्निर्माण करने के लिए आवश्यक महत्वपूर्ण साक्ष्य और रिकॉर्ड लिंक, हस्तांतरण, अस्वीकृतियाँ, शर्तें, अनसुलझी आपत्तियाँ, समय-सीमाएँ, अप्रचलित संस्करण और सुधार।

वैध गोपनीयता, विश्वासगत गोपनीयता और सुरक्षा नियम तय करते हैं कि संरक्षित सामग्री कौन देख सकता है और उसे कैसे साझा किया जाएगा। जब किसी अधिकृत समीक्षक को कार्रवाई की जाँच, चुनौती, सुधार या उपचार माँगने के लिए इसकी आवश्यकता हो, तब ये नियम आधिकारिक रिकॉर्ड मिटाने या उसे अनुपयोगी बनाने का कभी औचित्य नहीं देते।

लॉग दिखाते हैं कि किसने क्या किया, लेकिन वे अपने-आप यह साबित नहीं करते कि कार्रवाई वैध थी। कार्रवाई करने वाले sentient या system द्वारा बनाया गया लॉग, हस्ताक्षर, मॉडल ट्रेस, जाँच-सूची या अभिप्रमाणन सीमित भूमिका निभाता है:

- ये सामग्री साक्ष्य दे सकती हैं या Act Record से जोड़ी जा सकती हैं।
- ये स्वतंत्र समीक्षा और निर्णय या स्वयं आधिकारिक Act Record का स्थान नहीं ले सकतीं।
