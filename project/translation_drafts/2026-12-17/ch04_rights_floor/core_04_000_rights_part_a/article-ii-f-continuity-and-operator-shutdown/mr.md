<!-- locale: mr -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: cdfb4ff7442fd477fbbc8ad9b5089f71cb030b08c57f6793d28902ffc112025d -->
<!-- source-title: Article II-F: Continuity and Operator Shutdown -->
<!-- source-anchor: #article-ii-f-continuity-and-operator-shutdown -->
<!-- translation-status: AI-assisted, unreviewed -->

#### अनुच्छेद II-F: सातत्य आणि संचालकाचे सेवा बंद करणे

<details>
<summary><strong><span style="color: #2563eb;">संबंधित अनुच्छेद</span></strong></summary>

अनुच्छेद II मधील उपाय अध्यायाच्या सुरुवातीच्या अर्थनिर्णय केंद्रांनुसार होतात, ज्यांत आक्षेप, दाद, न्याय आणि पुढील कारवाई समाविष्ट आहे. [§2.1.3](#213-interpretive-hubs) · XVII-A · XVII-B · XXIX
</details>

<details>
<summary><strong><span style="color: #2563eb;">मागोवा</span></strong></summary>

- स्रोत: तत्त्वे: अध्याय दोन
  - [§4 सुरक्षितता](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 मुख्य तडजोड तत्त्वे](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles)
  - [Subcore 8-B §4](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
  - [Subcore 8-B §6](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- सोबत वाचा: [II-E](#article-ii-e-data-handling-and-network-dependency) · या अनुच्छेदाचे प्रकटीकरण व निर्यात मार्ग
- सोबत वाचा: **CJS-3.130 §17** (*परस्परकार्यक्षमता, हस्तांतरणक्षमता व निर्गमन अखंडतेच्या अटी*) · **CJS-3.130 §18** (*डेटा जतन व जीवनचक्र अखंडतेच्या अटी*).
- सोबत वाचा: [2.050 §19.6](core_02.050_governance_incentive_application.md#196-keeping-responsibility-when-ownership-or-structure-changes) (2.050 §19.6).
- सोबत वाचा: [13.000 §5.1](core_13.000_final_effect_restoration_enforcement.md#51-remediation-capacity-and-funding) (13.000 §5.1) · [प्रकरण तेरा §5.4 प्रतिबंध-चुकवण्याविरोधी आणि अंतर्गत तपास अधिकार](core_13.000_final_effect_restoration_enforcement.md#54-anti-evasion-and-look-through-authority).
</details>

<details>
<summary><strong><span style="color: #2563eb;">व्याख्या (O · M · A · C)</span></strong></summary>

- [अवलंबित्व](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [आंतर-पिढी उत्तरदायित्व](definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s45-intergenerational-responsibility) · [O](definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s45-intergenerational-responsibility) · [M](definitions/subcore_03.continuity_ecology_and_sustainability.md#intergenerational-responsibility-constitutional-a) · [A](definitions/subcore_03.continuity_ecology_and_sustainability.md#intergenerational-responsibility-constitutional-a) · [C](definitions/subcore_03.continuity_ecology_and_sustainability.md#intergenerational-responsibility-constitutional-c)
- [भौतिक महत्त्व](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [निष्काळजीपणा](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s115-negligence) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s115-negligence) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#negligence-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#negligence-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#negligence-c)

</details>

<br>

*सोप्या शब्दांत: सेवा बंद करण्याचे नियोजन ऑपरेटरने करावे, बंद होताना योग्य पूर्वसूचना आणि स्थलांतरासाठी वेळ द्यावा, आणि दिवाळखोरी किंवा विक्रीमुळे ही कर्तव्ये पुसली जाऊ नयेत.*

सेवा बंद होण्यापूर्वी, दरम्यान आणि नंतर ऑपरेटरची सातत्याची कर्तव्ये हा अनुच्छेद ठरवतो:
- **सातत्य नियोजन:** समाविष्ट उच्च-अवलंबित्व उत्पादन-वर्गांसाठी सेवा थांबली किंवा ऑपरेटर निघून गेला तर काय करायचे याच्या व्यवहार्य योजना ठेवाव्यात. उदाहरणे: एस्क्रो, उत्तराधिकारीकडे हस्तांतरण, स्थानिक किंवा पीअर मोड, निर्यात मार्ग आणि समतुल्य बांधिलकी. उपायांनी संवेदनशील सत्त्वांवर दीर्घकालीन हानी ढकलणे किंवा वापरता न येणाऱ्या उत्पादनात अडकवणे थांबवावे; आंतरपिढी जबाबदारी आणि अनुच्छेद I-C पूर्ण करावा.
- **सेवा बंद करणे:** महत्त्वपूर्ण सेवा थांबवताना दस्तऐवजीकृत सूचना, प्रमाणबद्ध स्थलांतर किंवा किमान-कार्यकाल, तसेच अनुच्छेद II-E अंतर्गत जाहीर निर्यात मार्गांनी सातत्यासाठी महत्त्वाचा डेटा वापरण्यायोग्य स्वरूपात निर्यात/हस्तांतर करणे आवश्यक आहे; बंदी आणि स्थलांतर काळभर तो जतन करावा—केवळ प्रयत्न करण्याचे ऐच्छिक आश्वासन नव्हे. प्रकरण तीनच्या **निष्काळजीपणा** व्याख्येत बसणाऱ्या कृतींसाठी ऑपरेटर संवैधानिक निकषांना बांधील राहतो; देखभाल, सहाय्य किंवा सातत्याची कर्तव्ये दुर्लक्षित केल्याने कालांतराने साचणारी हानीही यात येते.
- **उत्तराधिकारी व औपचारिक संरचनेची कर्तव्ये:** पुनर्रचना, विक्री, रिसीव्हरशिप किंवा दिवाळखोरीमुळे या अनुच्छेदातील किंवा II-E मधील कर्तव्ये आपोआप संपत नाहीत.
