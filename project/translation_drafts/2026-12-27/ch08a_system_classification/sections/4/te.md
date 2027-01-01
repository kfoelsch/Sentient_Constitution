<!-- locale: te -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. వ్యవస్థ తరగతిని కనుగొనడం

<details>
<summary><strong><span style="color: #2563eb;">సంబంధాలు</span></strong></summary>

- **అంశాల మార్గం**
  - [§3](#3-how-to-classify-a-system) (*వ్యవస్థను ఎలా వర్గీకరించాలి* — అర్థాలను మూడవ అధ్యాయం (*పునాది నిర్వచనాలు*) నిర్దేశిస్తుంది. ఈ ఉపకోర్ వాటిని వర్తింపజేస్తుంది).
  - [§6](#6-dependency-types-dep-ap) (*ఆధారపడే రకాలు* — ఈ జాబితాతో పాటు రెండవ అక్షం).
- **తరువాతి అంశాలు**
  - **ప్రతి వ్యవస్థ తరగతికి నియమాలు:** [§5 వ్యవస్థ తరగతి పరీక్షలు](#5-the-system-class-tests).
  - **వ్యవస్థ తరగతి వల్ల వర్తించేవి:** [§7 ప్రతి వ్యవస్థ తరగతికి బాధ్యతలు](#7-duties-for-each-system-class); [§8 పునర్వర్గీకరణ](#8-reclassification).
- **దీనితో చదవాలి**
  - **నిర్వచనాలు**
    - [గణనీయ ప్రభావం](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [గణనీయత](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [వర్గీకరణ ఆధారిత పాలన](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **అమలు పదాలు**
      - [ప్రమాదం](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [ఆధారపడటం](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [శ్రేణీబద్ధ వైఫల్యం](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [అస్తిత్వ ప్రమాదం](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [వ్యవస్థాగతం](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [వ్యవస్థాగత గణనీయత](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [వ్యవస్థ వర్గీకరణ రికార్డు](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **సంబంధిత విభాగాలు**
    - [పదహారవ అధ్యాయం §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*వేదిక గణనీయత స్థాయులు A/B/C/L/P — అక్షరాల పోలిక మాత్రమే*).
    - [Subcore 9-A §6 సంరక్షకుడిగా వర్గీకరణ](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSS ప్రభావ తరగతి, Dep-A / Dep-Bలను అనుసరిస్తుంది. Class Cకి పరిమితులు వర్తిస్తాయి).

</details>

<br>

*సరళంగా చెప్పాలంటే, ఇది వ్యవస్థ వర్గీకరణలో రెండవ దశ. ప్రమాద ఫలితంతో మొదలుపెట్టి, ప్రతి వ్యవస్థ తరగతితో పోల్చి, సరిపోయే అత్యున్నత తరగతిని తీసుకోవాలి.*

[§3 వ్యవస్థను ఎలా వర్గీకరించాలి](#3-how-to-classify-a-system) ప్రకారం అంచనా వేసిన ప్రమాదం, ప్రభావం, ఆధారపడటం ఆధారంగా ఈ విభాగం వ్యవస్థ **ప్రభావ తరగతిని** కనుగొంటుంది. దాని ప్రభావాలు ఎంత తీవ్రమైనవి, నిర్మాణాత్మకమైనవి, ఏ ఉమ్మడి స్థాయీకృత బాధ్యతలు వర్తిస్తాయో నిర్ణయిస్తుంది. ఈ క్రమంలో పనిచేయాలి.

1. **ముందుగా ప్రమాదాన్ని పరీక్షించాలి.** ఏటా ప్రమాదంలో ఉన్న LEQU వ్యవస్థకు ఉండగల అత్యల్ప తరగతిని నిర్ణయిస్తుంది ([§4.1 ప్రమాద రేఖ](#41-risk-line)).
2. **ఇతర పరీక్షలను వర్తింపజేయాలి.** Class A ([§5.1 Class A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) నుంచి మొదలుపెట్టి Class P ([§5.5 Class P](#55-class-p-personal-private-use-isolated-and-experimental-systems)) వరకు దిగువకు వెళ్లాలి.
3. **వర్తించే అత్యున్నత తరగతిని తీసుకోవాలి.** ఒకటి కంటే ఎక్కువ వ్యవస్థ తరగతులు సరిపోతే **వర్తించే అత్యున్నత** వర్గీకరణ అమలవుతుంది. విశ్వసనీయ ప్రమాదం ఈ క్రింది వాటిలో దేనినైనా తాకినప్పుడు దీన్ని ఉపయోగించాలి.
   - **మనుగడకు కీలకమైన** వ్యవస్థలు
   - **పునాదిగా ఉన్న** మౌలిక సదుపాయాలు
   - **పెద్ద స్థాయిలో** జీవుల శ్రేయస్సు
4. **అనిశ్చితి ఉన్నప్పుడు** అది పరిష్కారమయ్యే వరకు సాధ్యమైన అత్యున్నత వ్యవస్థ తరగతి ప్రకారం పాలన చేయాలి ([CS-8.305 §1.2 వర్గీకరణ, అస్తిత్వ ప్రమాదం](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
