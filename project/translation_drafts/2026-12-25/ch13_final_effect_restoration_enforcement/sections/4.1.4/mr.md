<!-- locale: mr -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 पुनर्स्थापनेची व्याप्ती आणि सातत्याने पुनरावृत्तीचे निर्बंध

पुनर्स्थापना म्हणजे आपोआप क्षमा, नोंद पुसणे किंवा योगदानाने भरपाई नव्हे. उरलेले संरक्षण पुरेसे असेल तरच अंशतः पूर्तता संकुचित कुलूप समर्थनीय ठरवू शकते. निवारण पूर्ण झाल्याने प्रतिबंधाची गरज संपत नाही. निवारण अन्यथा पूर्ण झाल्यावर तीच हानी किंवा नमुना पुन्हा घडल्याचे पडताळले गेले, किंवा पडताळलेली पुनरावृत्तीची जोखीम कायम असेल, तर [§3.2 प्रतिबंध — सामान्य स्थानाधिकार कुलपे](core_12.000_violation_consequences.md#32-prevention--general-standing-locks) अंतर्गत सामान्य स्थायी कुलूप ठरवता किंवा चालू ठेवता येते (पुनरावृत्ती टिकण्याचे कुलूप). हा स्वतंत्र कुलूपप्रकार नाही आणि त्याला [§4 कुलूप रचना व अंमलबजावणी](core_12.000_violation_consequences.md#4-lock-design-and-enforcement) पूर्ण करावेच लागते. मंच सेवा, हितधारक सहभाग, संस्थात्मक अधिकार आणि घटनाविरोधी विश्वास कुलपांचे विशेष पुनर्स्थापना नियम या सामान्य नियमावर प्राधान्य घेतात. विसर्जन सुधारणेचे कुलूप [§4.2 कायमची कुलपे](#42-permanent-locks) मधील कायमपणाच्या नियमानुसार चालते.
