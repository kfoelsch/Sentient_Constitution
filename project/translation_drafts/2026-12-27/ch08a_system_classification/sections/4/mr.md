<!-- locale: mr -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. प्रणालीचा वर्ग ठरवणे

<details>
<summary><strong><span style="color: #2563eb;">मागोवा</span></strong></summary>

- **विषयाचे मार्गदर्शन:**
  - [§3](#3-how-to-classify-a-system) (*प्रणालीचे वर्गीकरण कसे करावे* — प्रकरण तीन (*मूलभूत व्याख्या*) अर्थ निश्चित करते आणि हे उपप्रकरण ते लागू करते).
  - [§6](#6-dependency-types-dep-ap) (*अवलंबित्वाचे प्रकार* — या सूचीसोबत दुहेरी आयाम).
- **पुढील परिणाम:**
  - **प्रत्येक प्रणाली वर्गाचे नियम:** [§5 प्रणाली वर्गाच्या चाचण्या](#5-the-system-class-tests).
  - **प्रणाली वर्गातून निष्पन्न होणारी कर्तव्ये:** [§7 प्रत्येक प्रणाली वर्गाची कर्तव्ये](#7-duties-for-each-system-class); [§8 पुनर्वर्गीकरण](#8-reclassification).
- **यासोबत वाचा:**
  - **व्याख्या:**
    - [महत्त्वपूर्ण परिणाम](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [महत्त्व](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [वर्गीकरणानुसार शासन](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **अंमलबजावणीतील संज्ञा:**
      - [जोखीम](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [अवलंबित्व](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [साखळी अपयश](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [अस्तित्वाची जोखीम](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [प्रणालीगत](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [प्रणालीगत महत्त्व](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [प्रणाली वर्गीकरण नोंद](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **संबंधित विभाग:**
    - [प्रकरण सोळा §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*मंचाच्या महत्त्व पातळ्या A/B/C/L/P — केवळ अक्षरांचे साम्य*).
    - [उपप्रकरण 9-A §6 विश्वस्त म्हणून वर्गीकरण](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSS परिणाम वर्ग आणि Dep-A / Dep-B नुसार चालतो; वर्ग C सशर्त आहे).

</details>

<br>

*सोप्या शब्दांत: हे प्रणाली वर्गीकरणाचे पाऊल 2 आहे. जोखमीच्या निष्कर्षापासून सुरुवात करा, प्रणालीची प्रत्येक वर्गाशी तुलना करा आणि लागू होणारा सर्वोच्च वर्ग निवडा.*

[§3 प्रणालीचे वर्गीकरण कसे करावे](#3-how-to-classify-a-system) नुसार मूल्यांकन केलेली जोखीम, परिणाम आणि अवलंबित्व यांच्या आधारे हा विभाग प्रणालीचा **परिणाम वर्ग** ठरवतो. यात परिणामांची तीव्रता व संरचनात्मक स्वरूप आणि तिच्यावर असलेली सामायिक, वर्गानुसार ठरणारी कर्तव्ये येतात. या क्रमाने कार्य करा:

1. **प्रथम जोखीम तपासा:** वार्षिक जोखमीतील LEQU प्रणालीचा किमान वर्ग ठरवतात ([§4.1 जोखीम रेषा](#41-risk-line)).
2. **इतर चाचण्या लागू करा:** वर्ग A ([§5.1 वर्ग A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) पासून सुरुवात करून वर्ग P ([§5.5 वर्ग P](#55-class-p-personal-private-use-isolated-and-experimental-systems)) पर्यंत खाली जा.
3. **लागू होणारा सर्वोच्च वर्ग घ्या:** एकाहून अधिक वर्ग लागू होऊ शकत असल्यास **लागू होणारा सर्वोच्च** वर्ग ग्राह्य ठरतो. विश्वासार्ह जोखीम पुढीलपैकी कोणत्याही बाबीला स्पर्श करत असल्यास तो वापरा:
   - **जगण्यासाठी अत्यावश्यक** प्रणाली
   - **मूलभूत** पायाभूत सुविधा
   - संवेदनक्षम जीवांचे **मोठ्या प्रमाणावरील** कल्याण
4. **अनिश्चितता असल्यास:** ती दूर होईपर्यंत सर्वोच्च संभाव्य प्रणाली वर्गानुसार शासन करा ([CS-8.305 §1.2 वर्गीकरण आणि अस्तित्वाची जोखीम](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
