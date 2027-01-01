<!-- locale: hi -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### अनुच्छेद II-E: डेटा प्रबंधन और नेटवर्क निर्भरता

<details>
<summary><strong><span style="color: #2563eb;">अनुरेख</span></strong></summary>

- स्रोत: सिद्धांत: अध्याय दो
  - [§4 सुरक्षा](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 मूल संतुलन सिद्धांत](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles),
  - [उपसंहिता 8-B §4 संपूर्ण प्रणाली प्रमाणन मूल्यांकन](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) से
  - [उपसंहिता 8-B §6 अधिकार-तल और क्षेत्र मूल्यांकन](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- साथ पढ़ें: [अनुच्छेद XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*सुवाह्यता अधिकार*).
- साथ पढ़ें: **[उपसंहिता 4-A — डेटा के प्रकार](subcore_04.010_data_types.md#subcore-4-a-data-types)**, विशेषकर [उपसंहिता 4-B §7.2 सातत्य के लिए महत्वपूर्ण संग्रह और निर्यात-क्षमता](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); प्रणाली डेटा प्रकार रिकॉर्ड इसके अंतर्गत रखा जाता है [CS-4.305 §8 प्रणाली डेटा प्रकार अभिलेख का शासन](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- साथ पढ़ें: **CJS-3.130 §17** (*अंतरसंचालनीयता, सुवाह्यता और निकास-अखंडता की शर्तें*) · **CJS-3.130 §18** (*डेटा-धारण और जीवनचक्र-अखंडता की शर्तें*).
- साथ पढ़ें: [अनुच्छेद IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*अनुभवजन्य और व्युत्पन्न डेटा अधिकार*) — डेटा का स्वामित्व और उसी डेटा में अन्य संवेदनशील सत्ताओं के हिस्से.
- साथ पढ़ें: **अनुच्छेद XVIII** (*लेखापरीक्षा, पारदर्शिता और स्वतंत्र सत्यापन*) · [साक्ष्य संरक्षण](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — अभिलेख जिन्हें मिटाना निष्फल नहीं कर सकता.
- साथ पढ़ें: **अनुच्छेद XXXIII-A** (*चरणबद्ध अंगीकरण और अधिकार-तल की निरंतरता*) ([संभावित संवेदनशील सत्ताओं के लिए मिटाने की अपेक्षा संरक्षण](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">परिभाषाएँ (O · M · A · C)</span></strong></summary>

- [निर्भरता](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [तात्विकता](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [आवश्यकता](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [निजता (सूचनात्मक)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [सहमति](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*आपके बारे में डेटा इकट्ठा करने वाले किसी भी उत्पाद को बताना होगा कि वह क्या और क्यों लेता है और उसे कैसे मिटाया जाए। अनुरोध पर उसे डेटा मिटाना होगा, सिवाय जहाँ दूसरों की रक्षा या जवाबदेही के लिए अभिलेख रखना जरूरी हो। यदि उत्पाद को काम करने के लिए संचालक के सर्वर चाहिए, तो उसे यह पहले बताना होगा और आपके डेटा को फँसाना नहीं होगा।*

यह अनुच्छेद उत्पाद डेटा प्रबंधन, संग्रह सूचना, मिटाने और नेटवर्क निर्भरता के न्यूनतम मानक तय करता है।

- **डेटा प्रबंधन:** संचालकों को इस अनुच्छेद के अनुसार [उपसंहिता 4-A — डेटा प्रकार](subcore_04.010_data_types.md#subcore-4-a-data-types) की अपेक्षा के अनुरूप डेटा का वर्गीकरण और प्रबंधन करना होगा, जिसमें शामिल हैं:
  - [उपसंहिता 4-B §7.3, संग्रह सूचना और मिटाना](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion) के नियम, और
  - [उपसंहिता 4-B §7.2, निरंतरता के लिए महत्वपूर्ण संग्रह और निर्यात-क्षमता](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability) के निर्यात नियम।

- **डेटा-संग्रह सूचना:** संवेदनशील प्राणियों के बारे में डेटा एकत्र, अनुमानित या प्रसारित करने वाले किसी भी उत्पाद, उपकरण या सेवा के निर्माता और ऑपरेटर को संग्रह शुरू होने से पहले, आसानी से मिलने और समझ में आने वाले रूप में बताना होगा: कौन-सा डेटा लिया/अनुमानित होता है; हर प्रकार का उद्देश्य; उसे कौन प्राप्त करता है; कितने समय तक रखा जाता है; उसे कैसे देखा और हटाने का अनुरोध किया जाए। सूचना का विस्तार सामग्रीगत महत्व और डेटा की संवेदनशीलता के अनुसार होगा, पर डेटा-संग्रह करने वाला कोई उत्पाद छूट नहीं पाएगा। अघोषित उद्देश्य के लिए डेटा उपयोग नहीं होगा। नए उद्देश्य से पहले नया नोटिस और जहाँ सहमति आवश्यक हो वहाँ नई सहमति चाहिए।

- **मिटाने का अधिकार:** संवेदनशील सत्ताएँ अपने बारे में मौजूद डेटा, जिसमें उससे निकला या अनुमानित डेटा भी शामिल है, मिटाने की मांग कर सकती हैं। अनुरोध पर संचालक को:
  - बताई गई अवधि में डेटा मिटाएँ:
    - **अधिकतम सीमा:** संचालक या प्रणाली की श्रेणी चाहे जो हो, [अध्याय सोलह §5 समय पर समाधान, महत्त्व स्तर और विलंब-विरोधी अनुशासन](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*तात्कालिकता वर्गीकरण और समयमान*) में स्तर B की बाहरी सीमा **14 दिन** है। यह अवधि अधिकतम सीमा है, लक्ष्य नहीं;
    - **हानि जारी हो तो अधिक शीघ्र:** स्तर A या B के मामले में यदि डेटा का बने रहना ही हानि पहुँचा रहा है, तो संबंधित स्तर का प्राप्ति लक्ष्य लागू होगा;
    - **रोक:** यदि वैध संरक्षण आदेश डेटा पर लागू हो या डेटा किसी खुले मामले से संबंधित हो, तो मिटाने की समयगणना रुकती है और आदेश समाप्त होने या मामला बंद होने पर वहीं से फिर चलती है। संचालक को संबंधित स्तर के प्राप्ति लक्ष्य के भीतर अनुरोधकर्ता को रोक और उसका कारण बताना होगा।
- अनुरोध उन सभी को भेजना होगा जिनके साथ डेटा साझा किया गया; और
- पुष्टि करनी होगी कि क्या मिटाया गया।

मिटाना वास्तविक होना चाहिए: डेटा को छिपाना, चिह्नित करना या निलंबित करना, जबकि वह उपयोग योग्य बना रहे, मिटाना नहीं है। पूरा मिटाना तकनीकी रूप से संभव न हो तो डेटा की पहचान को अपरिवर्तनीय रूप से हटाया जाना चाहिए।

संचालक डेटा केवल तभी रख सकता है जब **आवश्यकता** इन कारणों में से किसी के लिए ऐसा अनिवार्य करे:
- **अनुच्छेद XVIII** (*लेखापरीक्षा, पारदर्शिता और स्वतंत्र सत्यापन*) और [साक्ष्य संरक्षण](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) के तहत साक्ष्य-संरक्षण, लेखापरीक्षा या वैध रोक;
- **अनुच्छेद IX-B** (*अनुभवजन्य और व्युत्पन्न डेटा अधिकार*) के तहत उसी डेटा में किसी अन्य संवेदनशील सत्ता के अपने अधिकार;
- इस संविधान द्वारा रखे जाने आवश्यक आधिकारिक अभिलेख, जैसे [कृत्य अभिलेख](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record), [स्थायी अभिलेख](definitions/subcore_03.accountability_standing.md#defa312-standing-record), और [आरोपण अखंडता](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity) के लिए जरूरी अभिलेख;
- **अनुच्छेद XXXIII-A** (*चरणबद्ध अंगीकरण और अधिकार-तल की निरंतरता*) के तहत संरक्षण-दायित्व, जब संवेदनशीलता का विश्वसनीय संकेत रिकॉर्ड पर हो; या
- उत्पाद की ऐसी कार्यक्षमता जिसे संवेदनशील सत्ता अभी भी चाहती हो, और डेटा केवल उसकी जारी **सहमति** से रखा जाए। मिटाने का अनुरोध उस दायरे के डेटा के लिए सहमति वापस लेता है।

रखे गए डेटा को उस कारण की जरूरत तक सीमित रखना होगा और किसी अन्य काम में उपयोग नहीं करना होगा। संवेदनशील सत्ता को बताया जाएगा कि क्या रखा गया, क्यों और कितने समय के लिए; वह **अनुच्छेद XVII-A** (*विश्वसनीयता और भरोसे का आधार*) के तहत निर्णय को चुनौती दे सकती है।

- **नेटवर्क निर्भरता:** जिन उत्पादों का वैध मूल उपयोग ऑपरेटर-नियंत्रित नेटवर्क सेवाओं पर निर्भर है, उनके लिए किसी महत्वपूर्ण रूप से बाध्यकारी प्रतिबद्धता से पहले, महत्व और निर्भरता के अनुपात में बताना होगा: किसे ऑपरेटर की निरंतर पहुँच चाहिए; सेवा समाप्त होने पर क्या घटेगा या बंद होगा; डेटा कहाँ है; क्या पोर्टेबिलिटी उपलब्ध है; और निरंतरता के कौन-से उपाय हैं। निरंतरता-महत्वपूर्ण संवेदनशील सत्ताओं का डेटा ऐसे रूप में एकत्र या रखा नहीं जा सकता जिसे घोषित रास्तों से निर्यात, स्थानांतरित या माइग्रेट न किया जा सके। गोपनीयता, सुरक्षा या वैध गैर-प्रकटीकरण हेतु आवश्यकता अपवाद हो सकती है; तब प्रतिबद्धता से पहले सीमा, उसका दायरा और कोई वैध वैकल्पिक निर्यात-पथ बताना होगा।
