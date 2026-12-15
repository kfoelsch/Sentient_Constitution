<!-- Current-source integration draft; AI-assisted, unreviewed, not ready for synchronization.
Source: subcore_03.010_definition_structure.md SHA-256: 82b22b97f8ea0c20b7be38249887a3ef2328c9f313fd7c13705f9028f918fc89
Historical input: project/translation_drafts/2026-12-15/group_b_extracted/mr__subcore_03.010_definition_structure.md
Sections 1–4.1 carried forward pending comparison; §§4.2–4.4 and §5 prose updated. Navigation and trace require review.
-->

<!-- Extracted staging only; AI-assisted, unreviewed, not ready for synchronization.
Input: project/translation_drafts/2026-11-27/ch03_subcore_resync/mr__subcore_03.010_definition_structure.md
Input SHA-256: 428c758116350c4de7166e4178f1eada51d24f416824afde08f268b03b000d67
Source: subcore_03.010_definition_structure.md; commit da1576d8d; SHA-256 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0
-->

<!-- Staging addition: pinned Subcore 3-A §§1–5 translation. Source: subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements; base commit da1576d8d; SHA-256 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Source hrefs retained exactly; destination routing is a separate integration task. -->
<a id="subcore-3-a-definition-structure-and-component-requirements"></a>
# SUBCORE 3-A: व्याख्या संरचना आणि घटकांच्या आवश्यकता

<details>
<summary><strong><span style="color: #2563eb;">Corpus मधील स्थान (अकार्यकारी): फाइल रचना आणि वाचन नियम</span></strong></summary>

> ही फाइल **Sentient Constitution चा भाग आहे**: [Chapter Three](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions) शी जोडलेली [subcore](../../../../subcore_03.080_band_integrative.md#subcore) फाइल; त्या अध्यायाइतकाच तिचा प्रभाव आहे. क्रमांकित `core_*` फाइल्स आणि उर्वरित subcore एकत्रित मजकूर म्हणून वाचल्यावरच ती बंधनकारक आहे. 2026-11-20 पर्यंत ही स्वतंत्र chapter होती. यात **Subcore 3-A** आहे: व्याख्या संरचना आणि घटक-सुसंगती (O/M/A/C). **Subcore 3-B** — व्याख्या-अखंडता, चुकवणे आणि अनुपालनाचा अभाव — [`subcore_03.020_definition_integrity.md`](../../../../subcore_03.020_definition_integrity.md) येथे आहे. Chapter क्रमांक आणि परस्पर संदर्भ एकत्रित मजकुराशी जुळतात. वाचनक्रम, बंधनकारक/समर्थक मजकुरातील फरक, आणि corpus आवृत्ती-मेटाडेटा [README.md](../../../../README.md) मध्ये राखले जातात.
>
> **वरचा संदर्भ:** [Chapter Three](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions), ज्याला ही फाइल जोडलेली आहे.
> **खालचे संदर्भ:** [Subcore 3-B](../../../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance); [Subcore 3-C](../../../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification).

</details>

<details>
<summary><strong><span style="color: #2563eb;">वाचकांसाठी मार्गदर्शन (अकार्यकारी): व्याख्या-स्तर आणि Subcore 3-A चे स्थान</span></strong></summary>

> **Chapter Three आणि त्याचे subcore** मिळून घटनात्मक व्याख्या-स्तर तयार करतात; **[CJS](../../../../corpus_joint_structure.md)** त्यांची अंमलबजावणी करणाऱ्या कार्यकारी व्याख्या ठेवते:
> - **Subcore 3-A (ही फाइल)** — O/M/A/C व्याख्या-संरचना आणि घटक-सुसंगती: प्रत्येक व्याख्या **Ontological (O)** (ते काय आहे), **Measurement (M)** नोंद आणि त्यात गुंफलेले **Assessment (A)** कर्तव्य (कसे मोजायचे व तपासायचे), आणि **Compliance (C)** (काय प्रत्यक्षात असले पाहिजे) जोडते ([§3 व्याख्येचे घटक आणि संयुक्त पूर्तता](../../../../subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction); [§4 व्याख्या-अखंडतेची आवश्यकता](../../../../subcore_03.010_definition_structure.md#4-definition-integrity-requirement)).
> - **Subcore 3-B** — व्याख्या-अखंडता, चुकवणे आणि अनुपालनाचा अभाव ([Subcore 3-B](../../../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance)).
> - **Subcore 3-C** — पुराव्याचा भार, व्याख्या-शोधक्षमता, निरीक्षणयोग्यता, सुरक्षा मर्यादांतील पडताळणी आणि पडताळणीची सुलभता ([पुराव्याचा भार, शोधक्षमता आणि पडताळणी](../../../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification)).
> - **प्रकरण तीन आणि उपकोर 3-D ते 3-O** — मापन, मूल्यमापन आणि अनुपालन यांची सामायिक शब्दावली. प्रत्येक ध्येय व अंगासाठी एक शिखर फाइल ([उपकोर 3-D](../../../../subcore_03.040_apex_accountability_leg.md#subcore-3-d-accountability-tetrad-leg) ते 3-I) आणि प्रत्येक पट्ट्यासाठी एक फाइल ([उपकोर 3-K](../../../../subcore_03.070_band_accountability.md#subcore-3-k-accountability-definitions) ते 3-J); वाचनक्रम आणि नकाशा [Chapter Three compass](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map).
> - **CJS** — विविध अंमलबजावण्यांना लागू होणाऱ्या संज्ञांसाठी कार्यकारी व्याख्या ([CJS-3.105](../../../../corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-operational-cluster-library-odef) कार्यकारी क्लस्टर लायब्ररी); Chapter Three ची प्रमाणभूत घरे लागू करा — त्यांची नव्याने व्याख्या करू नका. **CS**, **CI**, आणि **CF** मधील विषय-श्रेणी व प्रोटोकॉलही हाच नियम पाळतात.
>
> अतिरिक्त नेव्हिगेशन:
> - **स्थलांतर-विरोधी नियम:** व्याख्येच्या व्याप्तीबाहेरील प्रक्रियात्मक कार्यप्रवाह, अंमलबजावणीची यंत्रणा आणि वर्गीकरण आराखडे या chapter मध्ये समाविष्ट करू नयेत.

</details>

<br>

Subcore 3-A ही **व्याख्या संरचना आणि घटक-सुसंगतीची** घटनात्मक मालक-फाइल आहे.

<a id="1-purpose-role-and-scope"></a>
### 1. उद्देश, भूमिका आणि व्याप्ती
<!-- English source navigation; localization pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - [Preamble §1 The Model](../../../../core_00.000_preamble.md#the-model);
  - [Chapter Two §1 Purpose, Role, and Scope](../../../../core_02.000_values_principles.md#1-purpose-role-and-scope) (2.000 §1) (*values and constraints this definition stack serves*);
  - [Chapter Two §14.2 Definitional Layer and Required Disciplines](../../../../core_02.030_constitutional_interpretation.md#142-definitional-layer-and-required-disciplines) (2.030 §14.2) (*Chapter Three and its subcore govern the meaning, evaluation, and satisfaction conditions of every term*).
- Tetrad leg(s): **oversight**, **accountability** (definitions must be assessable and enforceable on observable behavior). Primary aim(s): **Flourishing** and **Continuity**. [material stake](../../../../core_00.000_preamble.md#material-stake) scaling applies chapter-wide.
- Downstream:
  - within this Subcore:
    - [§3.2 Measurement Components](#32-measurement-components-m--how-it-must-be-measured) and
    - [§3.3 Assessment Components](#33-assessment-components-a--how-it-must-be-assessed) (*Measurement (M) register interwoven with the assessment duty; O/M/A/C entry shape used by Chapter Three's definitions*);
    - [§4 Definition Integrity Requirement](#4-definition-integrity-requirement);
  - in the rest of the definition stack:
    - [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
    - [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](../../../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C);
    - [Chapter Three Compass and Definition Map](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map) (3.000).
- Read with:
  - [Chapter One — constitutional owner register](../../../../core_01.000_constitutional_map.md#6-principles-definitions-and-rights) and
  - [Authority Stack and Internal Hierarchy](../../../../subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy);
  - [Constitutional Constraint](../../../../subcore_03.080_band_integrative.md#constitutional-constraint) — later enforcement, governance, implementation, measurement, audit, and classification mechanics must comply.

</details>

**उद्देश:** उपसंविधान 3-A प्रत्येक घटनात्मक व्याख्येची रचना ठरवते. व्याख्येने संज्ञा काय आहे (O), तिचे मापन (M) व मूल्यमापन (A) कसे करावे आणि प्रत्यक्ष काय खरे असावे (C) हे सांगितले पाहिजे. चारही भाग सुसंगत असावेत आणि प्रत्यक्ष चालणाऱ्या संपूर्ण प्रणालीसाठी पूर्ण व्हावेत.

**भूमिका:** 3-A हा व्याख्या रचनेचा पहिला स्तर आहे. पुढील अंमलबजावणी, शासन, कार्यान्वयन, मापन, लेखापरीक्षण व वर्गीकरण यंत्रणांनी येथील [घटनात्मक मर्यादा](../../../../subcore_03.080_band_integrative.md#constitutional-constraint) पाळावी. अध्याय दोन मूल्ये व मर्यादा सांगतो, 3-B लागू व्याख्या न पाळणे स्पष्ट करतो आणि 3-C अनुपालन कोणी व कसे सिद्ध करावे ते सांगतो. [अध्याय तीन](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions) व्याख्यांचा आढावा देतो. पूर्ण व्याख्या 3-D ते 3-O मध्ये प्रत्येक उद्दिष्ट व पायासाठी शिखर फाइल आणि प्रत्येक पट्ट्यासाठी फाइल अशा स्वरूपात आहेत. सूची [अध्याय तीनच्या दिशादर्शकात](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map) आहे.

**व्याप्ती:** यात चार घटक, त्यांची कामे व संयुक्त पूर्तता (विभाग 3, 3.1–3.4 सहित), व्याख्या अखंडतेची अट (विभाग 4) आणि संपूर्ण व्याख्या रचनेतील सुसंगती (विभाग 5) येतात. व्याख्या न पाळणे 3-B, सिद्धता व मागोवा आणि पडताळणी 3-C, तर अधिकृत व्याख्या अध्याय तीनकडे राहतात.

### 2. व्याख्यांना निश्चित रचना का आवश्यक आहे

*सोप्या भाषेत: सोयीप्रमाणे काहीही अर्थ देऊ शकणारा शब्द कोणाचेही संरक्षण करत नाही. प्रत्यक्षात काय घडते याच्या आधारे संविधानातील प्रत्येक संज्ञा तपासता यावी म्हणून ही फाइल आहे.*

नियमाची ताकद त्यातील शब्दांइतकीच असते. *सुरक्षा* किंवा *न्याय्य वागणूक* यांसारखी संज्ञा उद्दिष्ट सांगते, पण तिचे मोजमाप कसे करावे किंवा व्यवहारात काय सत्य असावे हे सांगत नसेल, तर कोणीही आपण ती पूर्ण केली असे म्हणू शकतो. ही फाइल प्रत्येक व्याख्येला तेच चार घटक देते (संज्ञा काय आहे, मोजमाप कसे करावे, मूल्यांकन कसे करावे आणि काय आवश्यक आहे) आणि प्रत्यक्ष चालणाऱ्या संपूर्ण प्रणालीसाठी चारही पूर्ण करण्याची अट घालते. त्यामुळे sentient प्रणालीकडून तिने मान्य केलेल्या शब्दांचे उत्तर मागू शकतो.

**यांचा आधार:**

- Preamble:
  - [घटनात्मक Tetrad](../../../../core_00.000_preamble.md#constitutional-tetrad): या फाइलने पुढे नेलेले पाय:
    - [Accountability](../../../../subcore_03.040_apex_accountability_leg.md#accountability): निर्णयात वापरलेल्या अटींच्या प्रत्येक भागासाठी उत्तरदायित्व ठरवता येते;
    - [Oversight](../../../../subcore_03.055_apex_oversight_leg.md#oversight): प्रत्येक संज्ञा प्रत्यक्ष घडामोडींशी पडताळता येते;
  - [दोन घटनात्मक उद्दिष्टे](../../../../core_00.000_preamble.md#two-constitutional-aims): या फाइलने साधायची दोन्ही उद्दिष्टे:
    - [Flourishing](../../../../core_00.000_preamble.md#flourishing): सोयीने अर्थ बदलता न येणाऱ्या संज्ञा sentients चे संरक्षण करतात;
    - [Continuity](../../../../core_00.000_preamble.md#continuity): निश्चित रचना मजकूर वाढला तरी व्याख्यांना ठाम ठेवते;
- Chapter Two ची तत्त्वे:
  - [§5 सत्य (ज्ञाननिष्ठ अखंडतेची मर्यादा)](../../../../core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint);
  - [§14.1 घटनात्मक No-Bypass तत्त्व](../../../../core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle);
  - [§14.2 व्याख्या स्तर आणि आवश्यक शिस्ती](../../../../core_02.030_constitutional_interpretation.md#142-definitional-layer-and-required-disciplines);
- Chapter Four चे Articles:
  - [Article XVIII](../../../../core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification) (*लेखापरीक्षण, पारदर्शकता आणि स्वतंत्र पडताळणी*);
  - [Article XX-A](../../../../core_04.030_rights_part_d.md#article-xx-a-proportional-comprehensibility-right) (*प्रमाणबद्ध आकलनीयतेचा हक्क*).

<a id="3-definition-components-and-joint-satisfaction"></a>
### 3. व्याख्येचे घटक आणि संयुक्त पूर्तता

*सोप्या भाषेत: प्रत्येक घटनात्मक व्याख्या जोडलेल्या घटकांनी बनते — संज्ञा काय आहे (O), तिचे मोजमाप व मूल्यांकन कसे करावे (मूल्यांकनात गुंफलेली Measurement नोंद, M/A), आणि व्यवहारात काय आवश्यक आहे (C) — आणि ते घटक सुसंगत राहिले पाहिजेत. दुसरा घटक चुकवून एक घटक पूर्ण करणे पुरेसे नाही. अंमलबजावणी, शासन आणि मोजमापाची कार्यवाही पुढील chapters मध्ये असून त्यांना या chapter चे पालन करावे लागते.*

प्रत्येक घटनात्मक व्याख्या जोडलेल्या घटकांनी बांधलीच पाहिजे; प्रत्येक घटकाचे एकच काम असावे:
- **Ontological (O)** — संज्ञा कशाबद्दल आहे.
- **Measurement (M)** — प्रत्येक स्तरावर कोणते मोजमाप लागू आहे. मोजमापाचे मार्गदर्शन योग्य पुराव्याकडे मूल्यांकन निर्देशित करते; ते पास/फेल ठरवत नाही.
- **Assessment (A)** — संज्ञेचे मूल्यांकन कसे करावे. Subcore 3-D ते 3-O मधील प्रत्येक व्याख्या नोंदीत **Measurement (M)** नोंद **Assessment (A)** घटकात गुंफलेली असते. [§3.3 मूल्यांकन घटक](#33-assessment-components-a--how-it-must-be-assessed) पहा.
- **Compliance (C)** — व्यवहारात काय सत्य असले पाहिजे.

हे घटक प्रत्येक व्याख्येत सुसंगत राहिलेच पाहिजेत. व्याख्येच्या व्याप्तीपलीकडील अंमलबजावणी, शासन, कार्यान्वयन, मोजमाप-कार्यवाही, लेखापरीक्षण आणि वर्गीकरण यंत्रणा पुढील chapters मध्ये येतात; त्यांनी येथे स्थापित [घटनात्मक बंधनांचे](../../../../subcore_03.080_band_integrative.md#constitutional-constraint) पालन केलेच पाहिजे.

लागू असलेली प्रत्येक व्याख्या प्रणाली प्रत्यक्ष जशी चालते त्या संपूर्ण प्रणालीसाठी पूर्ण झालीच पाहिजे — sentients, यंत्रे आणि ठिकाणे यांत पसरलेल्या प्रणालींसह. O, M, A, C हे सर्व घटक एकाच मूल्यांकन-व्याप्तीवर व त्याच चाचणी-अटींमध्ये एकत्र पास झाले पाहिजेत. प्रणालीचे तुकडे वगळून, काय मोजले जाते ते संकुचित करून किंवा दुसरा घटक कमकुवत करून एक घटक पास करणे पुरेसे नाही.

<a id="31-ontological-components-o--what-it-is"></a>
#### 3.1 Ontological घटक (O) — ते काय आहे

*सोप्या भाषेत: O घटक एका प्रश्नाचे उत्तर देतो — **ही संज्ञा कशाबद्दल आहे?** तो वस्तूचे नाव सांगतो आणि तिच्या सीमा आखतो. मोजमाप किंवा न्यायनिवाडा कसा करायचा, अथवा पास/फेल कशाला म्हणायचे हे तो सांगत नाही; ते पुढील घटकांत येते.*

Ontological घटक (O) संज्ञा कशाबद्दल आहे ते वर्णन करतो. संज्ञेचे मोजमाप किंवा मूल्यांकन कसे करायचे, अथवा पास/फेल कशाला म्हणायचे हे त्यात नसावे — ते Measurement (M), Assessment (A) आणि Compliance (C) मध्ये येते. तो प्रणालीच्या वास्तविक कार्यपद्धतीशीही जुळला पाहिजे: नाव, अधिकृत श्रेणी, अधिकारक्षेत्र किंवा जाहीर उद्देश यांवरून संज्ञेची व्याप्ती ठरत नाही, जर वास्तविक वर्तन वा परिणाम वेगळे दाखवत असतील.

व्याख्येतील O घटक लेबल असलेल्या लहान क्षेत्र-सूचीत लिहिला जातो. प्रत्येक क्षेत्र साध्या प्रश्नाचे उत्तर देते:

- **व्याप्तीत:** संज्ञा प्रत्यक्षात काय समाविष्ट करते. प्रणालीचे वास्तविक भाग, ते एकमेकांशी कसे काम करतात, त्यांची अवलंबिता आणि या संज्ञेसाठी महत्त्वाचे असलेले प्रत्यक्ष परिणाम सूचीबद्ध करा.
- **व्याप्तीबाहेर:** संज्ञेत काय समाविष्ट नाही. जवळच्या संकल्पना, भावंड-घरे किंवा विषयाबाहेरील सामान्य उदाहरणे द्या — पोकळ लेबले, कागदी पर्याय किंवा इतर अनुपालनहीन मांडणी नव्हे. ती C (**प्राथमिक अपयश**) मध्ये येतात.
- **अवलंबून आहे:** *(लागू असेल तेव्हाच)* ही संज्ञा ज्या आधीच-व्याख्यित घटकावर आधारलेली आहे तो — उदाहरणार्थ मर्यादा, किमान पातळी किंवा आधीपासून अस्तित्वात असल्याचे गृहीत धरलेले लक्ष्य. त्या गोष्टीशिवाय संज्ञेला अर्थच नसेल तर ती येथे नमूद करा.

काही गोष्टी हेतुपुरस्सर O घटकात **येत नाहीत**:

- संज्ञा पुढे कशाला आधार देते किंवा ती कोणत्या मोठ्या समूहात बसते — ते येथे नव्हे तर व्याख्येच्या परस्पर संदर्भांत येते;
- संज्ञेचे मोजमाप किंवा मूल्यांकन कसे करायचे — ते M आणि A मध्ये येते;
- संज्ञा पूर्ण किंवा उल्लंघित कधी मानायची — ते C मध्ये येते, त्यात वास्तविक परिणामांशिवाय पूर्ततेचा दावा करणारी लेबले किंवा कागदपत्रेही समाविष्ट आहेत.

उपकोर 3-D ते 3-O मधील प्रत्येक व्याख्या नोंदीने या विभागात दिलेल्या Ontological घटकाच्या नमुन्यात O च्या अटी समाविष्ट केल्या पाहिजेत.

<a id="32-measurement-components-m--how-it-must-be-measured"></a>

#### 3.2 Measurement घटक (M) — मोजमाप कसे करावे

*सोप्या भाषेत: M घटक एका प्रश्नाचे उत्तर देतो — **ही संज्ञा तपासण्यासाठी आपण काय पाहिले पाहिजे?** तो लागू मोजमापे सांगतो. संज्ञा पास की फेल हे तो सांगत नाही; ते पुढे ठरते.*

Measurement घटक (M) प्रत्येक स्तरावर संज्ञेला लागू होणारे मोजमाप सांगतो. तो मूल्यांकन योग्य पुराव्याकडे निर्देशित करतो. पास किंवा फेल कशाला म्हणायचे हे त्यात नसावे — ते फक्त Compliance (C) मध्ये येते.

Chapter Three च्या leaf definitions मध्ये M हा वाचकाभिमुख **How to measure and assess** शीर्षकाखाली Assessment (A) मध्ये गुंफलेला असतो. प्रत्येक स्तर आधी मोजमाप सांगतो आणि त्याच्याशी जुळणारे मूल्यांकन नेमके पुढील ओळीत देतो. क्षेत्रे अशी असतात:

- **प्राथमिक मोजमाप:** प्रथम पाहण्याची मुख्य बाब — या संदर्भात या संज्ञेसाठी मूल्यांकनकर्त्यांनी अनुसरावा असा पहिला पुरावा-मार्ग.
- **दुय्यम मोजमाप:** *(लागू असेल तेव्हा)* प्राथमिक मोजमापासोबत समाविष्ट करावयाची अतिरिक्त मोजमापे — ऐच्छिक बाबी नव्हेत. अरुंद पुरावा-भागामागे समस्या लपणार नाही यासाठी ती मूल्यांकनाची व्याप्ती वाढवतात.
- **तृतीयक मोजमाप:** *(लागू असेल तेव्हा)* मोजमापांच्याच अखंडतेची तपासणी — विशेषतः संख्या, लेबले, स्वयं-अहवाल किंवा औपचारिक श्रेणी वास्तविक परिणामांच्या जागी वापरल्या जाऊ शकतात तेव्हा.

प्रत्येक व्याख्येला तिन्ही स्तरांची गरज नसते. काही संज्ञा फक्त प्राथमिक मोजमाप देतात; तर काहींना व्यापक किंवा सखोल तपासणी आवश्यक असल्यास दुय्यम अथवा तृतीयक मोजमापे जोडतात.

काही गोष्टी हेतुपुरस्सर M घटकात **येत नाहीत**:

- संज्ञा पूर्ण किंवा उल्लंघित कधी मानायची — ते C मध्ये येते;
- संज्ञा कशाबद्दल आहे — ते O मध्ये येते;
- संपूर्ण मूल्यांकन-कर्तव्य स्वतः — ते A मध्ये येते (मात्र प्रत्येक मोजमाप त्याच्या मूल्यांकनाशी पुढील ओळीत जोडलेले असते).

उपकोर 3-D ते 3-O मधील प्रत्येक व्याख्या नोंदीने या विभागात दिलेल्या Measurement घटकाच्या नमुन्यात M च्या अटी समाविष्ट केल्या पाहिजेत.

<a id="33-assessment-components-a--how-it-must-be-assessed"></a>

#### 3.3 Assessment घटक (A) — मूल्यांकन कसे करावे
<!-- English source navigation; localization pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - Principles:
    - [Subcore 3-A opening](#subcore-3-a-definition-structure-and-component-requirements)
    - [§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction) — A component role within O/M/A/C decomposition.
- Downstream: [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B); [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](../../../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C) — exclusive enforcement pathway for evaluation requirements defined in Subcores 3-A and 3-B; [Subcore 3-C, section 7 — Compliance Evidence Standard](../../../../subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C) — evidence sufficiency for that enforcement.
- Read with: [Chapter Three §3 Independent Definitions](../../../../core_03.000_definitions_home.md#3-independent-definitions) (3.000) — applicable definitions that govern assessment scope and conditions; assessment requirements apply consistently with every applicable Chapter Three definition within its admission scope.

</details>

<br>

*सोप्या भाषेत: A घटक एका प्रश्नाचे उत्तर देतो — **या संज्ञेचा न्याय कसा करायचा?** मूल्यांकनकर्त्यांनी काय पाहावे, कोणत्या अटींमध्ये आणि अनिश्चितता कशी हाताळावी हे तो सांगतो. संज्ञा पास की फेल हे तो ठरवत नाही; ते पुढे ठरते.*

Assessment घटक (A) व्याख्येचे मूल्यांकन कसे करायचे ते सांगतो. पास किंवा फेल कशाला म्हणायचे हे त्यात नसावे — ते फक्त Compliance (C) मध्ये येते.

Chapter Three मधील वैयक्तिक संज्ञांच्या व्याख्यांमध्ये Measurement (M) आणि Assessment (A) हे **How to measure and assess** या एकाच विभागात येतात.

त्या विभागात प्रत्येक स्तर जोडी असतो: आधी मोजमाप आणि त्याच्या थेट खाली त्या मोजमापाचे मूल्यांकन. मूल्यांकनाची क्षेत्रे अशी:

- **प्राथमिक मूल्यांकन:** प्राथमिक मोजमापाचा न्याय कसा करायचा — मूल्यांकनकर्त्यांनी आधी काय तपासावे आणि त्या तपासणीत नेमके काय समाविष्ट झाले पाहिजे (फक्त लेबले वा कागदपत्रे नव्हे, तर वास्तविक आशय).
- **दुय्यम मूल्यांकन:** *(लागू असेल तेव्हा)* दुय्यम मोजमापांचे मूल्यांकन कसे करायचे — प्राथमिक मोजमाप ठीक दिसत असले तरी व्यापक पुरावा महत्त्वाचा असेल तेव्हा काय समाविष्ट करावे.
- **तृतीयक मूल्यांकन:** *(लागू असेल तेव्हा)* तृतीयक मोजमापांचे मूल्यांकन कसे करायचे — proxies, metrics किंवा औपचारिक श्रेणी वास्तविक परिणाम दाखवत राहतात का याची तपासणी.

सर्व स्तरांवर A घटकाने:

- काय तपासले पाहिजे ते सांगावे;
- कोणत्या परिस्थितीत मूल्यांकन झाले पाहिजे ते सांगावे;
- संबंधित ठिकाणी अनिश्चितता कशी हाताळावी ते सांगावे.

काही गोष्टी हेतुपुरस्सर A घटकात **येत नाहीत**:

- संज्ञा पूर्ण किंवा उल्लंघित कधी मानायची — ते C मध्ये येते;
- संज्ञा कशाबद्दल आहे — ते O मध्ये येते;
- प्रत्येक स्तरावर कोणते मोजमाप लागू आहे — ते M मध्ये येते (मात्र प्रत्येक मोजमाप त्याच्या मूल्यांकनाशी पुढील ओळीत जोडलेले असते).

उपकोर 3-D ते 3-O मधील प्रत्येक व्याख्या नोंदीने या विभागात दिलेल्या Assessment घटकाच्या नमुन्यात A च्या अटी समाविष्ट केल्या पाहिजेत.

या मूल्यांकन-नियमांची चाचणी होताना निर्णय पुरेशा वास्तविक पुराव्यावर आधारित असावा — केवळ दावे किंवा कागदपत्रांवर नव्हे — आणि संज्ञा जिथे लागू होते तिथे समान नियम लागू असले पाहिजेत.

<a id="34-compliance-components-c--what-must-be-true-in-practice"></a>
#### 3.4 Compliance घटक (C) — व्यवहारात काय सत्य असले पाहिजे

*सोप्या भाषेत: C घटक एका प्रश्नाचे उत्तर देतो — **प्रत्यक्षात काय असणे आवश्यक आहे, आणि ही संज्ञा कधी मोडली असेल?** कोणत्या वास्तविक परिस्थिती पूर्ण कराव्या लागतात आणि कोणते अपयश मोजले जातील हे तो सांगतो — प्रणाली स्वतःबद्दल काय म्हणते यावर नव्हे तर दिसणाऱ्या वर्तन व परिणामांवर आधारित.*

Compliance घटक (C) संज्ञा पूर्ण होण्यासाठी आवश्यक असलेल्या वास्तविक परिस्थिती सांगतो. तो निरीक्षण करता येणाऱ्या वर्तन आणि परिणामांवर आधारित असला पाहिजे — प्रणालीचे स्वतःचे दावे, कागदपत्रे किंवा जाहीर हेतू यांवर नव्हे.

Chapter Three मधील वैयक्तिक संज्ञांच्या व्याख्यांमध्ये Compliance घटक (C) **What must hold** या शीर्षकाखाली येतो. क्षेत्रे अशी:

- **प्राथमिक अपयश:** प्राथमिक स्तरावर संज्ञेचे उल्लंघन होण्याची स्थिती — उदाहरणार्थ मुख्य मोजमाप पोकळ, शोधता न येण्याजोगे किंवा प्रणालीच्या वास्तविक कार्यपद्धतीने खोडून काढलेले असणे.
- **दुय्यम अपयश:** *(लागू असेल तेव्हा)* दुय्यम स्तरावर उल्लंघन — उदाहरणार्थ प्राथमिक तपासणी स्थिर दिसत असली तरी व्यापक बाब संज्ञेला निष्फळ करते; जसे आधारभूत प्रणालीतील बिघाड किंवा परस्परक्रिया करणाऱ्या जोडलेल्या प्रणालीतील समस्या.
- **तृतीयक अपयश:** *(लागू असेल तेव्हा)* तृतीयक स्तरावर उल्लंघन — उदाहरणार्थ proxy किंवा metric स्वतःपुरते पुरेसे मानणे, किंवा ज्ञात विचलन दुर्लक्षित करणे अथवा न सुधारणे.

प्रत्येक व्याख्या तिन्ही अपयश-स्तर देत नाही. काही संज्ञा फक्त प्राथमिक अपयश सांगतात; तर काही स्तरानुरूप उल्लंघन-अटींसाठी दुय्यम वा तृतीयक अपयश जोडतात.

अपयशाचे स्तर आणि मापनाचे स्तर एकास एक जुळणे आवश्यक नाही. व्याख्या त्या स्तराचे मापन न सांगताही दुय्यम किंवा तृतीय अपयश नमूद करू शकते. ते अपयश व्याख्येत नमूद मापनांनुसार तपासले जाते आणि मापनाचा स्तर नसल्यामुळे अपयशाची व्याप्ती कधीही कमी होत नाही.

सर्व स्तरांवर C घटकाने:

- निरीक्षण करता येणारे आणि अंमलात आणता येणारे परिणाम नमूद करावेत;
- व्याख्या कधी पूर्ण किंवा उल्लंघित झाली ते सांगावे;
- केवळ लेबले, औपचारिक श्रेणी किंवा जाहीर उद्देशांऐवजी वास्तविक वर्तन आणि परिणामांशी जोडलेले राहावे.

काही गोष्टी हेतुपुरस्सर C घटकात **येत नाहीत**:

- संज्ञा कशाबद्दल आहे — ते O मध्ये येते;
- कोणती मोजमापे लागू आहेत किंवा मूल्यांकन कसे चालावे — ते M आणि A मध्ये येते.

उपकोर 3-D ते 3-O मधील प्रत्येक व्याख्या नोंदीने या विभागात दिलेल्या Compliance घटकाच्या नमुन्यात C च्या अटी समाविष्ट केल्या पाहिजेत.

<a id="4-definition-integrity-requirement"></a>
### 4. व्याख्या-अखंडतेची आवश्यकता
<!-- English source navigation; localization pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction) — O/M/A/C component structure and whole-system joint-satisfaction rule.
- Downstream:
  - within this Subcore:
    - [§4.4 Interpretation Rule under Ambiguity](#44-interpretation-rule-under-ambiguity);
    - [§5 Consistency across the Definition Stack](#5-consistency-across-the-definition-stack);
  - in Subcores 3-B and 3-C:
    - [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
    - [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](../../../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C);
    - [Subcore 3-C, section 7 — Compliance Evidence Standard](../../../../subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C).
- Read with: [Subcore 3-N — Foreseeability and Reasonably Foreseeable](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) (S3-N) — operative meaning for every “reasonably foreseeable” in Subcores 3-A to 3-C.

</details>

<br>

*सोप्या भाषेत: व्याख्या योग्य बांधणे पुरेसे नाही — लागू करतानाही ती अखंड राहिली पाहिजे. व्याख्या तुकड्यांत पूर्ण करता येत नाही, अर्थ लावून कमकुवत करता येत नाही किंवा व्याप्ती कापून खेळवता येत नाही — मोजमाप optimize करताना त्याने दर्शवलेला परिणाम घसरत असला तरीही. शब्दांचे एकापेक्षा अधिक वाजवी अर्थ असतील, तर संपूर्ण संरक्षणात्मक व्याप्ती राखणारा अर्थ निवडा.*

<a id="41-core-integrity-conditions"></a>
#### 4.1 अखंडतेच्या मुख्य अटी
प्रत्येक व्याख्या लागू करताना एकसंध राहिली पाहिजे. [§3 व्याख्येचे घटक आणि संयुक्त पूर्तता](#3-definition-components-and-joint-satisfaction) मध्ये आवश्यक असलेले परस्पर-जोडलेले घटक:
- एकमेकांशी सुसंगत राहिले पाहिजेत;
- सर्व एकत्र पूर्ण झाले पाहिजेत; एक वा दोन घटक पूर्ण करणे पुरेसे नाही;
- त्याच प्रणालीवर आणि त्याच परिस्थितींमध्ये पूर्ण झाले पाहिजेत — एका अरुंद तुकड्यावर एक घटक आणि दुसऱ्या तुकड्यावर दुसरा घटक पास करता येत नाही.

कोणताही घटक अपयशी ठरल्यास व्याख्या पूर्ण होत नाही.

<a id="42-non-compliance-by-structural-or-applied-weakening"></a>
<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 व्याख्या कमकुवत केल्यास ती पूर्ण होत नाही

हा विभाग व्याख्या कशा रचाव्यात आणि वाचाव्यात याचा नियम सांगतो. प्रत्यक्षात प्रणालीने व्याख्या पूर्ण केली नाही का आणि टाळण्याचे कोणते प्रकार ग्राह्य धरावेत हे [उपकोर 3-B §3 व्याख्येची अखंडता आणि टाळण्यावरील निर्बंध](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) आणि [§4 निरीक्षण करता येणाऱ्या प्रणालीच्या वर्तनावरून अनुपालनाचा अभाव](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) ठरवतात.

व्याख्या रचण्याची, वाचण्याची किंवा लागू करण्याची पद्धत एका भागाची पूर्तता करताना पुढीलपैकी काही घडू देत असेल, तर व्याख्या पूर्ण झालेली नाही.
- दुसरा भाग कमकुवत करणे, टाळणे किंवा त्याच्याशी विसंगत होणे
- संपूर्ण प्रणाली चालू असताना व्याख्येचा पूर्ण अर्थ, मूल्यमापन आणि वास्तवातील आवश्यकता पूर्ण न करणारे परिणाम निर्माण करणे
- फक्त अंशतः, निवडक प्रकरणांत किंवा ठरावीक परिस्थितीतच उत्तीर्ण होणे — व्याख्येने प्रत्यक्ष मागितलेल्या परिस्थितीत हे उत्तीर्ण होणे टिकणार नाही

<a id="43-construction-constraints"></a>
#### 4.3 रचना-मर्यादा
व्याख्या अशा लिहिल्या पाहिजेत की:
- सर्व घटक (O, M, A, C) केवळ प्रणालीचे वास्तविक वर्तन व परिणाम प्रतिबिंबित करणाऱ्या परिस्थितींमध्ये एकत्र पूर्ण होऊ शकतील;
- सामान्यीकरण, तुकडे करणे, मूल्यांकनाची व्याप्ती संकुचित करणे किंवा महत्त्वाचे प्रणाली-घटक, परस्परक्रिया किंवा परिणाम वगळणारे वर्णन यांद्वारे कोणताही घटक पूर्ण करता येणार नाही;
- कोणतेही मोजमाप त्याला अपेक्षित असलेल्या परिणामाची जागा घेत नाही:
  - प्रत्यक्ष परिणामापासून विचलित होणारे मोजमाप व्याख्या पूर्ण करू शकत नाही ([प्रतिनिधी मापनातील विचलन](../../../../subcore_03.085_band_oversight.md#proxy-divergence) पाहा)
  - मोजमापांची निवड मूल्यमापनाची किंवा प्रत्यक्ष पूर्ततेची व्याप्ती कमी करू शकत नाही
- न सांगितलेली गृहीतके, लपवलेली अवलंबिता किंवा वगळलेल्या अटींमुळे मूल्यांकन करायचे किंवा प्रत्यक्ष आवश्यक असलेले काही बदलणार अथवा कमकुवत होणार नाही.


<a id="44-interpretation-rule-under-ambiguity"></a>
#### 4.4 संदिग्धतेतील अर्थनिर्णयाचा नियम
व्याख्येचे एकापेक्षा अधिक वाजवी अर्थ शक्य असल्यास अध्याय दोन §14.3 नुसार तिचा संपूर्ण अर्थ जपणारा अर्थ वापरावा. [सर्वाधिक संरक्षणात्मक परिणाम](../../../../subcore_03.080_band_integrative.md#fullest-protective-effect) देणारा अर्थ वापरावा, [अमूर्त कठोरतेतून](../../../../subcore_03.080_band_integrative.md#abstract-strictness) आलेला नव्हे. हाच अर्थ व्याख्येचा वापर ठरवतो आणि मूल्यमापनाची काटेकोरता व प्रत्यक्ष जगातील अटी जपतो.
वापरामुळे पुढीलपैकी काही घडल्यास व्याख्येत दोष आहे.
- व्याख्या स्वतःशी विसंगत आहे.
- नमूद व्याप्ती प्रत्यक्ष आवश्यक व्याप्तीपेक्षा कमी आहे.
- एक भाग पूर्ण करताना दुसरा आवश्यक भाग वगळला जातो.
प्रणाली व्यवस्थित दिसत असली आणि अद्याप काही बिघडले नसले तरी दोषपूर्ण व्याख्या स्वतःच या उपसंविधानाशी अनुपालन करत नाही.
दोषपूर्ण व्याख्येवरून अनुपालनाचा निष्कर्ष कधीही काढता येत नाही. व्याख्येतील दोष मूल्यमापन टाळण्याचे किंवा लांबवण्याचे कारण नाही. अधिकृत ठिकाणी व्याख्या दुरुस्त होईपर्यंत तिचे शब्द व उद्देश परवानगी देतात त्या सर्वाधिक संरक्षणात्मक अर्थाने आणि इतर सर्व लागू व्याख्यांसह मूल्यमापन करावे.
शब्दरचना व रचना अनुमती देत असलेल्या दुसऱ्या वाजवी अर्थाच्या तुलनेत संरक्षण कमकुवत करणारा, तपासणी संकुचित करणारा किंवा अपेक्षित प्रत्यक्ष परिणाम कमी करणारा अर्थ मान्य नाही.

<a id="5-consistency-across-the-definition-stack"></a>
### 5. व्याख्या-स्तरभर सुसंगती
<!-- Trace and definition links use English labels pending localization. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - Principles:
    - [§4 Definition Integrity Requirement](#4-definition-integrity-requirement)
    - [§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction).
- Downstream: [Subcore 3-B, section 4 — Non-Compliance from Observable System Behavior](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) (S3-B); [Subcore 3-C, section 4 — Definition Traceability Requirement](../../../../subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement) (S3-C); Subcore 3-C sections **4**, **3**, **5**, and **6** where “reasonably foreseeable” appears without an inline Chapter Three pointer.
- Read with: [Subcore 3-N — Foreseeability and Reasonably Foreseeable](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) (S3-N) — the rule for every “reasonably foreseeable” in Subcores 3-A to 3-C. The term itself is defined at [Reasonably Foreseeable](../../../../subcore_03.085_band_oversight.md#reasonably-foreseeable) in Subcore 3-N.

</details>


<strong><span style="color: #2563eb;">व्याख्या:</span></strong> [Foreseeability](../../../../subcore_03.085_band_oversight.md#foreseeability) · [O](../../../../subcore_03.085_band_oversight.md#foreseeability) · [M](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [A](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [C](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-c)

*सोप्या शब्दांत, व्याख्येचे भाग केवळ कागदावर नव्हे तर प्रत्यक्ष व्याख्या-व्यवस्थेतही सुसंगत असावेत. सामान्य व अवनत कार्य, प्रतिकूल दबाव, काळानुसार बदल, इतर प्रणालींशी परस्परक्रिया, वाजवीपणे पूर्वानुमान करता येणारी प्रत्येक परिस्थिती आणि शब्दांचे प्रत्येक वाजवी वाचन यांत हे भाग सारखेच जुळले पाहिजेत.*

उपसंविधाने 3-A ते 3-C मध्ये कुठेही “वाजवीपणे पूर्वानुमान करता येण्याजोगे” आल्यास त्याचा अर्थ उपसंविधान 3-N मधील [पूर्वानुमानक्षमता आणि वाजवीपणे पूर्वानुमान करता येण्याजोगे](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) या व्याख्यांप्रमाणेच आहे (Def.O2 सत्य आणि ज्ञानविषयक अखंडतेचा भाग). प्रत्येक वापराने त्या व्याख्यांकडे स्पष्ट निर्देश करावा.
व्याख्येचे भाग पुढील सर्व बाबींमध्ये सुसंगत राहिले पाहिजेत.
- महत्त्वाच्या सर्व कार्यस्थिती, सामान्य व अवनत कार्य, प्रतिकूल दबाव, काळानुसार बदल आणि इतर प्रणालींशी परस्परक्रिया यांसह;
- प्रत्येक [वाजवीपणे पूर्वानुमान करता येणारी](../../../../subcore_03.085_band_oversight.md#reasonably-foreseeable) स्थिती;
- व्याख्येची शब्दरचना व रचना अनुमत करतात ते प्रत्येक वाजवी वाचन.

---

**Previous file:** [core_03.000_definitions_home.md](../../../../core_03.000_definitions_home.md)

**Next file:** [subcore_03.020_definition_integrity.md](../../../../subcore_03.020_definition_integrity.md)
