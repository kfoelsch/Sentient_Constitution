<!-- locale: hi -->
<!-- source-file-sha256: a166ae6e7dc53ff1dc159432f5a65da9ffcf1532b9b29862f5c47e1f49f6811f -->
<!-- canonical-section-sha256: 04d338aee393204ba1d843c74aab944e4821bc6879f6d7dd653411596bc2eec0 -->
<!-- source-title: 4.2 Weakening Defeats a Definition -->
<!-- source-anchor: #42-weakening-defeats-a-definition -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 परिभाषा को कमजोर करना उसकी पूर्ति रोकता है

यह खंड परिभाषाओं के निर्माण और पाठ का नियम है। व्यवहार में कोई प्रणाली परिभाषा पूरी करने में विफल हुई या नहीं और बचाव के कौन से पैटर्न गिने जाते हैं, यह [Subcore 3-B §3 परिभाषा की सत्यनिष्ठा और बचाव-विरोधी सीमाएँ](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) और [§4 प्रत्यक्ष प्रणाली व्यवहार से गैर-अनुपालन](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) निर्धारित करते हैं।

परिभाषा पूरी नहीं होती यदि उसका निर्माण, पाठ या प्रयोग एक भाग को पूरा होने दे जबकि वह

- दूसरे भाग को कमजोर करता है, उससे बचता है या उससे टकराता है
- ऐसे परिणाम देता है जो पूरी प्रणाली के चलने पर परिभाषा के पूर्ण अर्थ, आकलन और वास्तविक दुनिया की आवश्यकताओं को पूरा नहीं करेंगे
- केवल आंशिक रूप से, चुने हुए मामलों में या कुछ परिस्थितियों में उत्तीर्ण होने देता है, जबकि ये परिणाम परिभाषा द्वारा वास्तव में अपेक्षित परिस्थितियों में कायम नहीं रहेंगे।
