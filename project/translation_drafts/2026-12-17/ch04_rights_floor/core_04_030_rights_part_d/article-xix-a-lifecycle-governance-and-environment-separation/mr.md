<!-- locale: mr -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### अनुच्छेद XIX-A: जीवनचक्र शासन आणि पर्यावरणांचे विभाजन
<details>
<summary><strong><span style="color: #2563eb;">संदर्भ</span></strong></summary>

- उच्चस्तरीय आधार: अध्याय दोन
  - [§4 सुरक्षा](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [उपकोर 8-B §4 संपूर्ण-प्रणाली प्रमाणन मूल्यमापन](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) यामार्गे
  - [उपकोर 8-B §6 अधिकार-तळ आणि क्षेत्र मूल्यमापन](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), आणि
  - [अध्याय दोन §20 एकात्मिक अनुप्रयोग](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">व्याख्या (O · M · A · C)</span></strong></summary>

- [वर्गीकरणानुसार प्रमाणबद्ध शासन](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [जोखीम](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [उत्तरदायित्व](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)
</details>

<br>

*सोप्या शब्दांत: प्रणाली जितकी महत्त्वाची, तितके तिचे बांधकाम, परीक्षण आणि प्रत्यक्ष वापरातील आवृत्त्या अधिक काटेकोरपणे वेगळ्या ठेवाव्या. सर्वाधिक महत्त्वाच्या प्रणालींसाठी संपूर्ण स्वतंत्र पर्यावरण-साखळी आवश्यक असते. लहान स्थानिक प्रणालींसाठी सहभागींचे नुकसान करणारा बदल रोखेल इतके विभाजन आवश्यक असते. कोणत्याही परिस्थितीत, थेट वापराच्या आवृत्तीबाहेर चालणाऱ्या गोष्टींचा वापर तिचे संरक्षणात्मक उपाय चुकवण्यासाठी करता येत नाही.*

हा अनुच्छेद पर्यावरण-अखंडतेचा किमान निकष ठरवतो:

- **वर्ग A, वर्ग B आणि वर्ग C प्रणाली — पूर्ण विभाजन:** **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*प्रणाली वर्गीकरण यंत्रणा*) आणि [उपकोर 8-A — प्रणाली वर्गीकरण](subcore_08.010_system_classification.md#subcore-8-a-system-classification)** नुसार वर्गीकृत या प्रणाली स्वतंत्र पर्यावरणांत चालल्या पाहिजेत; उदाहरणार्थ:
  - विकास;
  - परीक्षण;
  - स्टेजिंग;
  - थेट वापर («उत्पादन»); आणि
  - योग्य तेथे पायलट.

  त्या पर्यावरणांसाठी पुढील बाबी आवश्यक आहेत:
  - एका पर्यावरणातून पुढील पर्यावरणात बदल कसा जातो याचे लिखित नियम;
  - पर्यावरणांमध्ये वास्तविक विलगीकरण; आणि
  - थेट वापराच्या पर्यावरणाबाहेर चालणाऱ्या कोणत्याही गोष्टीला त्याचे संरक्षणात्मक उपाय चुकवता येणार नाहीत अशी नियंत्रणे.
- **वर्ग L प्रणाली — प्रमाणबद्ध विभाजन:** वर्ग L प्रणालीसाठी स्वतंत्र पर्यावरणांची पूर्ण साखळी आवश्यक नाही. तिचे चालक प्रणालीच्या जागीच बांधकाम, परीक्षण आणि बदल करू शकतात; नियम, मजकूर, सेटिंग्ज आणि कोडमध्ये वारंवार बदलही करू शकतात. मात्र त्यांनी:
  - प्रत्येक बदल प्रत्यक्षात आणण्यापूर्वी किंवा आणताना, सहभागींचे वाजवीपणे पूर्वानुमान करता येणारे नुकसान ओळखण्याइतकी तपासणी करावी;
  - खराब किंवा प्रायोगिक बदलामुळे सहभागींचा डेटा, ओळख आणि प्रणालीतील मौल्यवान वस्तूंचे नुकसान होऊ नये म्हणून त्यांचे संरक्षण करावे — उदाहरणार्थ, पुनर्स्थापित करता येणारे बॅकअप ठेवून; आणि
  - थेट प्रणालीला लागू असलेले संरक्षणात्मक उपाय चुकवण्यासाठी परीक्षण किंवा प्रायोगिक आवृत्ती वापरू नये.
- **वर्ग P प्रणाली:** वर्ग P प्रणाली मर्यादित राहतील तोपर्यंत **अनुच्छेद XXIII** (*नवोन्मेष, प्रयोग आणि सर्जनशील स्वातंत्र्य*) पाळतात.
