<!-- locale: hi -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 बहाली का दायरा और निरंतर पुनरावृत्ति के प्रतिबंध

बहाली अपने आप क्षमा, अभिलेख मिटाना या योगदान से भरपाई नहीं है। आंशिक पूर्णता संकीर्ण लॉक को तभी उचित ठहराती है जब शेष सुरक्षा पर्याप्त हो। पूरा प्रतिकार रोकथाम की जरूरत समाप्त नहीं करता। यदि वही हानि या पैटर्न प्रतिकार पूरा होने के बाद फिर सत्यापित हो, या सत्यापित पुनरावृत्ति जोखिम बना रहे, तो [§3.2 रोकथाम — सामान्य स्थायी प्रतिबंध](core_12.000_violation_consequences.md#32-prevention--general-standing-locks) के तहत सामान्य स्थायी लॉक लगाया या जारी रखा जा सकता है (पुनरावृत्ति-निरंतरता लॉक)। यह अलग लॉक प्रकार नहीं है और इसे [§4 प्रतिबंध का डिजाइन और प्रवर्तन](core_12.000_violation_consequences.md#4-lock-design-and-enforcement) भी पूरा करना होगा। मंच-सेवा, हितधारक-भागीदारी, संस्थागत प्राधिकार और संविधान-विरोधी विश्वास लॉक के विशेष बहाली नियम इस सामान्य नियम पर प्रभावी हैं। विघटन पुनर्गठन लॉक [§4.2 स्थायी प्रतिबंध](#42-permanent-locks) के स्थायित्व नियम का पालन करता है।
