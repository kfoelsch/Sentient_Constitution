<!-- locale: hi -->
<!-- source-file-sha256: 30aaee79b095b24cbd057860d84040a195bccddc41fef8d7cb3a85d30ee36501 -->
<!-- canonical-section-sha256: 1214656add031928ceb02b4a24561889a28a36feaf97d0ef1d5a22353ed3e632 -->
<!-- source-title: Article XXIV-D: Open Formats and Standards -->
<!-- source-anchor: #article-xxiv-d-open-formats-and-standards -->
<!-- translation-status: AI-assisted, unreviewed -->

#### अनुच्छेद XXIV-D: खुले प्रारूप और मानक

*सरल शब्दों में: प्रणालियों को खुले प्रारूप, इंटरफ़ेस और प्रोटोकॉल इस्तेमाल करने चाहिए—जिन्हें कोई भी अनुमति या शुल्क के बिना पढ़ और बना सके—जब तक कोई खुला विकल्प काम न करे। बाहर निकलने के रास्ते में, जहाँ उपयुक्त हो, खुला प्रारूप हमेशा शामिल होना चाहिए। यह नियम प्रणालियों पर लागू होता है, व्यक्तियों द्वारा अपने काम के लिए प्रारूप चुनने पर नहीं; खुला प्रारूप होने का अर्थ सामग्री का खुला होना नहीं है।*

यह अनुच्छेद प्रणालियों के लिए खुले प्रारूपों का न्यूनतम अधिकार-स्तर निर्धारित करता है:

- **खुले विकल्प को प्राथमिकता:** प्रणालियों को खुले प्रारूप, इंटरफ़ेस और प्रोटोकॉल इस्तेमाल करने चाहिए। प्रभाव और निर्भरता बढ़ने पर यह दायित्व भी मजबूत होता है।
- **खुलेपन का अर्थ:** कोई प्रारूप, इंटरफ़ेस या प्रोटोकॉल खुला है यदि:
  - उसका पूरा विनिर्देश सार्वजनिक रूप से उपलब्ध हो;
  - कोई भी उसे लागू कर सके, बिना अनुमति, शुल्क या रॉयल्टी के; और
  - कोई एक पक्ष उसे एकतरफ़ा बदल न सके, या उस पक्ष के समर्थन से हटने पर अन्य लोग स्वतंत्र रूप से उसका अलग रूप बनाकर उसे बनाए रख सकें।

  जो दस्तावेज़ित प्रारूप इनमें से किसी कसौटी पर खरे नहीं उतरते, वे इस उप-अनुच्छेद के लिए बंद माने जाएँगे, हालांकि वे बिना दस्तावेज़ वाले प्रारूपों से बेहतर हैं।
- **परत के अनुसार दायित्व:**
  - **निकास:** **अनुच्छेद XXIV-A** (*पोर्टेबिलिटी अधिकार*) के अंतर्गत निर्यात और स्थानांतरण के रास्तों में कम-से-कम एक खुला प्रारूप देना होगा, जहाँ उसमें डेटा की संरचना, मेटाडेटा, संबंधों या निष्ठा की कोई महत्वपूर्ण हानि न हो।
  - **अंतर-संचालनीयता:** **अनुच्छेद XXIV-B** (*पारस्परिक अंतर-संचालनीयता सीमाएँ*) के अंतर्गत एकीकरण सीमाओं में सामान्यतः खुले मानक और प्रोटोकॉल उपयोग होंगे; बंद विकल्प तभी जब इस उप-अनुच्छेद के अनुसार उचित ठहराए जाएँ।
  - **आंतरिक और मूल प्रारूप:** प्रणालियों को भंडारण और मूल कार्य प्रारूपों में खुले विकल्पों को प्राथमिकता देनी चाहिए। बंद प्रारूप के लिए प्रभाव और निर्भरता के अनुपात में अधिक मजबूत औचित्य देना होगा।
  - **सार्वजनिक डेटा:** सार्वजनिक पहुँच के लिए प्रकाशित डेटा—जिसमें **[Subcore 4-A — डेटा प्रकार](subcore_04.010_data_types.md#subcore-4-a-data-types) और [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*सूचना प्रकार और प्रबंधन*)** के प्रकार O, E और W शामिल हैं—सामान्यतः खुले प्रारूपों में प्रकाशित होना चाहिए।
- **उचित ठहराए गए बंद प्रारूप:** कोई बंद प्रारूप, इंटरफ़ेस या प्रोटोकॉल तभी उचित है जब कोई खुला विकल्प निष्ठा, प्रदर्शन, सुरक्षा, अभिगम्यता या किसी विशेष कार्य जैसी महत्वपूर्ण आवश्यकता पूरी न करे। उपयोग होने पर प्रणाली को:
  - औचित्य का लेखापरीक्षण योग्य अभिलेख रखना होगा;
  - सर्वोत्तम उपलब्ध खुला निर्यात फिर भी देना होगा और बताना होगा कि उसमें क्या खोता है;
  - स्थानांतरण संभव करने लायक बंद प्रारूप का दस्तावेज़ीकरण करना होगा, या वह दस्तावेज़ स्वतंत्र अभिरक्षक के पास जमा करना होगा; और
  - खुले विकल्प विकसित होने पर समय-समय पर तथा हर महत्वपूर्ण प्रमाणन या पुनःमान्यकरण पर चुनाव की समीक्षा करनी होगी।

  सुविधा, संचालक की लागत-बचत या मौजूदा पक्षों का लाभ अकेले बंद प्रारूप को उचित नहीं ठहराते। जिसका मुख्य प्रभाव बाहर निकलने या बदलने को रोकना हो, ऐसा बंद प्रारूप **अनुच्छेद XXIV-C** (*लॉक-इन विरोधी नियम*) का उल्लंघन करता है।
- **अंगीकरण संक्रमण:** जब यह उप-अनुच्छेद पहली बार किसी पहले से चालू प्रणाली पर लागू हो, तो प्रणाली को स्थानांतरण योजना बतानी होगी और सामान्यतः **एक वर्ष** के भीतर अंतर-संचालनीयता, आंतरिक प्रारूप और सार्वजनिक डेटा संबंधी दायित्व पूरे करने होंगे।
  - अंगीकारकर्ता प्रणालियों के वर्गों के लिए प्रकाशित औचित्य सहित दूसरी अवधि तय कर सकते हैं, [Chapter Twenty-Three](core_22.000_incorporation.md) में समावेशन के माध्यम से।
  - अपवादात्मक परिस्थितियों में ही, लागू औचित्य आवश्यकताओं के अधीन दस्तावेज़ित, समीक्षा योग्य और समय-सीमित कारण से विस्तार दिया जा सकता है।
  - निकास दायित्व अंगीकरण संक्रमण के अधीन नहीं है।
- **दायरा और सीमाएँ:**
  - यह उप-अनुच्छेद प्रणालियों पर लागू है। यह व्यक्तियों को उनके निजी काम के प्रारूप नहीं बताता, हालांकि खुले प्रारूप अपनाने को प्रोत्साहित करता है। जहाँ खुला प्रारूप उनकी जरूरतें पूरी करता हो, प्रणालियाँ व्यक्तियों को बंद प्रारूप इस्तेमाल करने के लिए बाध्य नहीं कर सकतीं।
  - खुले प्रारूप का अर्थ खुली सामग्री नहीं है। गोपनीयता, एन्क्रिप्शन और Subcore 4-A (*डेटा प्रकार*) के हर डेटा प्रकार के प्रबंधन-सुरक्षा उपाय अप्रभावित रहते हैं।
  - **अध्याय दो §15.3** (*खुलेपन की आकांक्षा*) के अनुसार खुलापन **सुरक्षा**, **सत्य**, उचित गोपनीयता या सुरक्षा संबंधी बाधाओं से ऊपर नहीं है।

<details><summary><strong>Trace</strong></summary>

- Upstream: [Chapter Two §15.3 Openness Aspiration](core_02.040_stewardship_capacity_principles.md#153-openness-aspiration), [Chapter Two §7 Freedom](core_02.000_values_principles.md#7-freedom-bounded-agency), and [§11 Market Structure](core_02.010_values_principles_continuity_aim.md#11-market-structure).
- Related: [Article XX](#article-xx-comprehensibility-and-complexity-stewardship); [Article XXIV-A](#article-xxiv-a-portability-rights); [Article XXIV-B](#article-xxiv-b-reciprocal-interoperability-boundaries); [Article XXIV-C](#article-xxiv-c-anti-lock-in-rule); [Subcore 4-A](subcore_04.010_data_types.md#subcore-4-a-data-types); [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling); CJS-3.130 §17.
</details>

<details><summary><strong>परिभाषाएँ (O · M · A · C)</strong></summary>

- [Systemic Lock-In](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-c)
- [Dependency](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Proportionality](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)
</details>

**पिछली फ़ाइल:** [core_04.020_rights_part_c.md](core_04.020_rights_part_c.md)

**अगली फ़ाइल:** [core_04.040_rights_part_e.md](core_04.040_rights_part_e.md)
