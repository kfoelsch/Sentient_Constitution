<!-- locale: mr -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### अनुच्छेद II-E: डेटा हाताळणी आणि नेटवर्क अवलंबित्व

<details>
<summary><strong><span style="color: #2563eb;">मागोवा</span></strong></summary>

- उगम: तत्त्वे: प्रकरण दोन
  - [§4 सुरक्षितता](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 मूलभूत तडजोडीची तत्त्वे](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles),
  - [उपसंहिता 8-B §4 संपूर्ण प्रणाली प्रमाणन मूल्यांकन](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) याद्वारे
  - [उपसंहिता 8-B §6 अधिकार-तळ आणि क्षेत्र मूल्यांकन](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- यासोबत वाचा: [अनुच्छेद XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*सुवाह्यता अधिकार*).
- यासोबत वाचा: **[उपसंहिता 4-A — डेटाचे प्रकार](subcore_04.010_data_types.md#subcore-4-a-data-types)**, विशेषतः [उपसंहिता 4-B §7.2 सातत्यासाठी महत्त्वाचे संकलन आणि निर्यातक्षमता](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); प्रणाली डेटा प्रकार नोंद यानुसार ठेवली जाते [CS-4.305 §8 प्रणाली डेटा प्रकार नोंदीचे प्रशासन](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- यासोबत वाचा: **CJS-3.130 §17** (*आंतरकार्यक्षमता, सुवाह्यता आणि निर्गमन अखंडतेच्या अटी*) · **CJS-3.130 §18** (*डेटा धारण आणि जीवनचक्र अखंडतेच्या अटी*).
- यासोबत वाचा: [अनुच्छेद IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*अनुभवजन्य आणि व्युत्पन्न डेटा अधिकार*) — डेटाची मालकी आणि त्याच डेटातील इतर संवेदनशील सत्तांचे हिस्से.
- यासोबत वाचा: **अनुच्छेद XVIII** (*लेखापरीक्षा, पारदर्शकता आणि स्वतंत्र पडताळणी*) · [पुरावा जतन](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — विलोपनाने निष्फळ न करता येणाऱ्या नोंदी.
- यासोबत वाचा: **अनुच्छेद XXXIII-A** (*टप्प्याटप्प्याने स्वीकार आणि अधिकार-तळाचे सातत्य*) ([संभाव्य संवेदनशील सत्तांसाठी विलोपनाऐवजी जतन](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">व्याख्या (O · M · A · C)</span></strong></summary>

- [अवलंबित्व](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [महत्त्व](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [आवश्यकता](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [गोपनीयता (माहितीविषयक)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [संमती](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*तुमच्याविषयी डेटा गोळा करणाऱ्या उत्पादनाने काय आणि का गोळा करते व तो कसा हटवायचा हे सांगावे. इतरांचे संरक्षण किंवा उत्तरदायित्वासाठी नोंदी आवश्यक असतील ते वगळता विनंतीवर डेटा हटवावा. उत्पादनाला संचालकाचे सर्व्हर लागत असल्यास ते आधी सांगावे आणि डेटा अडकवू नये.*

या अनुच्छेदात उत्पादन डेटा हाताळणी, संकलन सूचना, विलोपन आणि नेटवर्क अवलंबित्वाचे किमान निकष दिले आहेत.

- **डेटा हाताळणी:** संचालकांनी या अनुच्छेदानुसार [उपसंहिता 4-A — डेटाचे प्रकार](subcore_04.010_data_types.md#subcore-4-a-data-types) यांच्या अपेक्षेप्रमाणे डेटाचे वर्गीकरण व हाताळणी करावी, त्यात पुढील बाबी येतात:
  - [उपसंहिता 4-B §7.3 संकलनाची सूचना आणि विलोपन](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion) मधील नियम; आणि
  - [उपसंहिता 4-B §7.2 सातत्यासाठी महत्त्वाचे संकलन आणि निर्यातक्षमता](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability) मधील निर्यातीचे नियम.

- **डेटा संकलन सूचना:** संवेदनशील सत्त्वांविषयी डेटा गोळा, अनुमानित किंवा पाठवणाऱ्या कोणत्याही उत्पादन, उपकरण किंवा सेवेच्या उत्पादक व ऑपरेटरने संकलन सुरू होण्यापूर्वी सहज सापडेल व समजेल अशा स्वरूपात सांगावे: कोणता डेटा गोळा/अनुमानित होतो; प्रत्येक प्रकाराचा उद्देश; प्राप्तकर्ता; साठवण कालावधी; आणि डेटा पाहण्याची व हटवण्याची विनंती कशी करावी. सूचनेचा तपशील महत्त्व आणि डेटाच्या संवेदनशीलतेनुसार असावा, पण डेटा गोळा करणाऱ्या कोणत्याही उत्पादनाला सूट नाही. न उघड केलेल्या उद्देशासाठी डेटा वापरू नये. नवीन उद्देशासाठी आधी नवीन सूचना आणि संमती आवश्यक असल्यास नवीन संमती आवश्यक.

- **मिटवण्याचा अधिकार:** संवेदनशील सत्तांना स्वतःबद्दलचा डेटा, त्यातून तयार किंवा अनुमानित केलेल्या डेटासह, मिटवण्याची मागणी करता येते. विनंती मिळाल्यावर ऑपरेटरने:
  - जाहीर केलेल्या कालावधीत डेटा हटवावा:
    - **कमाल मर्यादा:** संचालक किंवा प्रणालीचा वर्ग कोणताही असो, [प्रकरण सोळावे §5 वेळेवर निराकरण, महत्त्वाचे स्तर आणि विलंबविरोधी शिस्त](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*तातडीचे वर्गीकरण आणि कालमान*) यातील स्तर B ची बाह्य मर्यादा **१४ दिवस** आहे. ही कमाल मर्यादा आहे, लक्ष्य नाही;
    - **हानी सुरू असल्यास अधिक जलद:** स्तर A किंवा B च्या प्रकरणात डेटाचे अस्तित्वच हानी करत असल्यास संबंधित स्तराचे स्वीकार लक्ष्य लागू होते;
    - **जतनासाठी स्थगिती:** कायदेशीर जतन आदेशात डेटा येत असल्यास किंवा डेटा अजून खुल्या प्रकरणाशी संबंधित असल्यास विलोपनाचे घड्याळ थांबते आणि आदेश संपल्यावर किंवा प्रकरण बंद झाल्यावर तेथून पुन्हा सुरू होते. संबंधित स्तराच्या स्वीकार लक्ष्याच्या आत संचालकाने अर्जदाराला स्थगिती आणि तिचे कारण कळवावे.
- ज्यांच्याशी डेटा सामायिक केला त्या सर्वांकडे विनंती पाठवावी; आणि
- काय मिटवले याची पुष्टी करावी.

मिटवणे वास्तविक असले पाहिजे: डेटा लपवणे, खूण करणे किंवा निलंबित करणे, पण तो वापरण्यायोग्य ठेवणे, हे मिटवणे नाही. संपूर्णपणे मिटवणे तांत्रिकदृष्ट्या शक्य नसेल तर डेटा अपरिवर्तनीयरीत्या ओळखविरहित करावा.

**आवश्यकता** पुढीलपैकी एखाद्या कारणासाठी मागणी करत असेल तरच ऑपरेटर डेटा ठेवू शकतो:
- **अनुच्छेद XVIII** (*लेखापरीक्षण, पारदर्शकता आणि स्वतंत्र पडताळणी*) आणि [पुरावा जतन](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) अंतर्गत पुरावा जतन, लेखापरीक्षण किंवा कायदेशीर रोख;
- **अनुच्छेद IX-B** (*अनुभवाधारित आणि व्युत्पन्न डेटा अधिकार*) अंतर्गत त्याच डेटावरील दुसऱ्या संवेदनशील सत्तेचे स्वतःचे अधिकार;
- या संविधानाने जतन करणे आवश्यक केलेल्या अधिकृत नोंदी, जसे [कृती नोंदी](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record), [स्थायी नोंदी](definitions/subcore_03.accountability_standing.md#defa312-standing-record), आणि [आरोपण अखंडतेसाठी](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity) आवश्यक नोंदी;
- विश्वासार्ह संवेदनशीलता-सूचक नोंदीत असल्यास **अनुच्छेद XXXIII-A** (*टप्प्याटप्प्याने स्वीकार आणि अधिकार-तळाची सातत्यता*) अंतर्गत जतनाची कर्तव्ये; किंवा
- संवेदनशील सत्ता अजूनही इच्छित असलेली उत्पादन-कार्यक्षमता, पण तिच्या चालू **संमतीनेच** डेटा ठेवून. मिटवण्याची विनंती त्यात समाविष्ट डेटासाठी ती संमती मागे घेते.

ठेवलेला डेटा त्या कारणासाठी आवश्यक तेवढाच असावा आणि इतर कशासाठीही वापरू नये. काय ठेवले, का आणि किती काळ याची संवेदनशील सत्तेला माहिती द्यावी; ती **अनुच्छेद XVII-A** (*विश्वसनीयता आणि विश्वासाचा पाया*) अंतर्गत निर्णयाला आव्हान देऊ शकते.

- **नेटवर्क अवलंबित्व:** कायदेशीर मूलभूत वापर ऑपरेटर-नियंत्रित नेटवर्क सेवांवर अवलंबून असलेल्या उत्पादनांसाठी, महत्त्वपूर्ण बंधनकारक बांधिलकीपूर्वी महत्त्व व अवलंबित्वाच्या प्रमाणात पुढील माहिती द्यावी: ऑपरेटरचा सतत प्रवेश कुठे आवश्यक; सेवा संपल्यास काय कमी/बंद होईल; डेटा कुठे आहे; स्थलांतरक्षमता काय; सातत्याची कोणती उपाययोजना आहे. सातत्यासाठी महत्त्वाचा संवेदनशील सत्तांचा डेटा उघड केलेल्या मार्गांनी निर्यात, स्थलांतर किंवा हस्तांतरित न होणाऱ्या स्वरूपात गोळा/ठेवू नये. आवश्यकता गोपनीयता, सुरक्षा किंवा कायदेशीर अप्रकटीकरण मागत असल्यास अपवाद लागू; तेव्हा मर्यादा, व्याप्ती आणि कायदेशीर पर्यायी निर्यातमार्ग बांधिलकीपूर्वी उघड करावा.
