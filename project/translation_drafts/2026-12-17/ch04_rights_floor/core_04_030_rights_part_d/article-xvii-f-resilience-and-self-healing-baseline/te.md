<!-- locale: te -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### ఆర్టికల్ XVII-F: రెసిలెన్స్ మరియు సెల్ఫ్-హీలింగ్ బేస్‌లైన్

<details>
<summary><strong><span style="color: #2563eb;">జాడ</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">నిర్వచనాలు (O · M · A · C)</span></strong></summary>

- [Self-Healing](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">అమలు (బంధనరహితం)</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*సాదా పరంగా: ఏదైనా తప్పు జరిగినప్పుడు, సిస్టమ్ దానిని గమనించాలి, నష్టం వ్యాప్తి చెందకుండా ఆపాలి మరియు కోలుకోవాలి. కానీ తప్పు జరిగిన దాన్ని దాచడానికి, ఎవరి హక్కులను నిశ్శబ్దంగా తీసివేయడానికి లేదా అది ఎందుకు విచ్ఛిన్నమైందో కనుగొనకుండా దాటవేయడానికి "తనను తాను సరిదిద్దుకోవడం" ఎప్పటికీ ఉపయోగించబడదు. ఒక సిస్టమ్ రిపేర్ పని చేస్తుందని ఖచ్చితంగా తెలియకపోతే, అది ఊహించడం కంటే సురక్షితంగా ఆగిపోతుంది.*

ఈ ఆర్టికల్ రికవరీ బేస్‌లైన్‌ను నిర్దేశిస్తుంది, గుర్తించడం నుండి మూల కారణాన్ని మూసివేయడం ద్వారా:

- **దీనికి ఏమి అవసరం:** ఈ ఆర్టికల్ ద్వారా కవర్ చేయబడిన ప్రతి సిస్టమ్ తప్పనిసరిగా వైఫల్యాల నుండి తిరిగి పొందగలగాలి. సిస్టమ్ ఎంత ఎక్కువ ప్రభావం చూపుతుందో, ఇతరులు దానిపై ఎక్కువ ఆధారపడతారు మరియు అది ఎంత ప్రమాదకరమైతే, దాని పునరుద్ధరణ అంత బలంగా ఉండాలి. ఇది అనుసరిస్తుంది [**10 స్థితిస్థాపకత మరియు స్వీయ-స్వస్థత డిజైన్**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) లో **II** మరియు [**స్వీయ స్వస్థత**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) లో **III**.
- **సకాలంలో సమస్యలను గమనించండి:** ఒక వ్యవస్థ లోపాలను, మందగమనాలను, పాక్షిక విచ్ఛిన్నాలను మరియు రాజ్యాంగ పరిమితుల ఉల్లంఘనలను త్వరగా గుర్తించాలి, మరియు తగినంత దృశ్యమానంగా, రికార్డు కీపింగ్ ప్రమాణాన్ని చేరుకోవాలి. **ఆర్టికల్ XVIII-A** (*ఆడిటబిలిటీ మరియు పరిశీలించదగిన సాక్ష్యం*) ([ఆడిటబిలిటీ](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)) ఇది సాధారణ ఆపరేషన్‌కు మాత్రమే కాకుండా, రికవరీ ప్రక్రియకు కూడా వర్తిస్తుంది.
- **నష్టాన్ని కలిగి ఉండండి:** రికవరీ వైఫల్యం ఎంతవరకు వ్యాపిస్తుందో పరిమితం చేయాలి. కోలుకుంటున్నప్పుడు, సిస్టమ్ తప్పక:
  - వైఫల్యాన్ని ఇతర భాగాలు లేదా ఇతర వ్యవస్థలకు బదిలీ చేయండి (చూడండి [క్యాస్కేడింగ్ వైఫల్యం](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure));
  - సెంటియంట్స్, ఆపరేటర్లు లేదా ఇతర సిస్టమ్‌లకు చెందిన నిల్వ చేయబడిన డేటా, ఆధారాలు, బాధ్యతలు లేదా సెట్టింగ్‌లను మార్చండి **బయట** విరిగిన మరియు మరమ్మత్తులో ఉన్నట్లు ప్రకటించిన ప్రాంతం;
    - ఒక మార్పు మాత్రమే మినహాయింపుగా నమోదు చేయబడుతుంది మరియు దానిని కింద చేసిన వారి కోసం గుర్తించవచ్చు **ఆర్టికల్ XVIII-A** (*ఆడిటబిలిటీ మరియు పరిశీలించదగిన సాక్ష్యం*) ([ఆడిటబిలిటీ](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)) మరియు ఇతరులు భౌతికంగా ప్రభావితమైన చోట, దామాషా నోటీసు, అనుమతి లేదా హ్యాండ్‌ఆఫ్‌తో వారు సవాలు చేయగలరు, స్థిరంగా **IV**;
  - వైఫల్యానికి ముందు దాని స్వంత అధికారాన్ని - దాని అనుమతులు, యాక్సెస్ లేదా అది తీసుకోగల చర్యల పరిధిని విస్తరించండి.
- **ఖచ్చితంగా తెలియనప్పుడు, సురక్షితంగా విఫలం:** స్వయంచాలక మరమ్మత్తు పని చేస్తుందని స్పష్టంగా తెలియకపోతే, సిస్టమ్ సురక్షితంగా ఆగిపోవాలి, సమస్యను వేరుచేయాలి (దిగ్బంధం), లేదా ఒక క్రమమైన మార్గంలో నియంత్రణను అప్పగించాలి, బదులుగా కేవలం ఊహాత్మకమైన మరమ్మత్తును ప్రయత్నించాలి. ఆప్షన్‌లు సమానంగా ఉన్నప్పుడు, అన్‌డూ చేయడానికి సులభమైనది గెలుస్తుంది [రివర్సిబిలిటీ](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) లో ప్రాధాన్యత **ఆర్టికల్ XXI-B** (*ఆడిటబిలిటీ, ఛాలెంజ్ మరియు రివర్సిబిలిటీ ప్రాధాన్యత*).
- **కప్పిపుచ్చడం లేదు:** స్వయంచాలక పునరుద్ధరణలో వైఫల్యం ఎందుకు జరిగిందో తెలుసుకోవడానికి అవసరమైన సాక్ష్యాలను దాచకూడదు, తొలగించకూడదు లేదా ఆలస్యం చేయకూడదు **ఆర్టికల్ XXI** (*మూల కారణ విశ్లేషణ మరియు అనుకూల ప్రతిస్పందన*).
  - ప్రతి పునరుద్ధరణ చర్య, ప్రతి పునరుద్ధరణ ప్రయత్నం మరియు వెనుకబడిన లేదా నిరోధించబడిన ప్రతి పునరుద్ధరణ ప్రయత్నం తప్పనిసరిగా కింద రికార్డ్ చేయబడాలి **ఆర్టికల్ XVIII-A** (*ఆడిటబిలిటీ మరియు పరిశీలించదగిన సాక్ష్యం*), మరియు ప్రతి ఒక్కటి సవాలు చేయవచ్చు (చూడండి [పోటీతత్వం](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability))
- **తగ్గించబడిన మోడ్‌లో హక్కులు రక్షించబడతాయి:** సిస్టమ్ తగ్గించబడిన లేదా బ్యాకప్ మోడ్‌లో రన్ అవుతున్నప్పుడు, అది తప్పనిసరిగా రక్షించబడాలి **IV** హక్కుల అంతస్తు. అది కుదరకపోతే, ఆ రక్షణలను నిశ్శబ్దంగా తగ్గించుకోవడం కంటే బహిరంగంగా సమస్యను తీవ్రతరం చేయాలి.
  - "స్వీయ-స్వస్థత" పేరుతో హక్కుల అంతస్తుల రక్షణలను నిశ్శబ్దంగా బలహీనపరచడం ఈ రాజ్యాంగాన్ని ఉల్లంఘించడమే. అలాంటి కేసులు కిందకు వస్తాయి **ఆర్టికల్ XVII-C** (*తప్పుడు విశ్వాసం మరియు తప్పుదారి పట్టించే రిలయన్స్ నిషేధం*) (తప్పుడు విశ్వాసం యొక్క నిషేధం) మరియు **ఆర్టికల్ XXXIII** (*ట్రాన్సిషన్ గవర్నెన్స్, కంటిన్యుటీ మరియు రీ-బేస్‌లైనింగ్*) (ట్రాన్సిషన్ గవర్నెన్స్).
- **సొంతంగా పనిచేసే సిస్టమ్‌లపై పరిమితులు:** అధిక-స్వయంప్రతిపత్తి వ్యవస్థ స్వయంగా మరమ్మతులు చేసినప్పుడు, **ఆర్టికల్ XVII-E** (*హై-అటానమీ సిస్టమ్స్ మరియు టూల్-మెడియేటెడ్ ప్రాసెస్ ఇంటెగ్రిటీ*) వర్తిస్తుంది.
  - తిరిగి పొందే శక్తి ఎవరికీ సవాలు చేసే హక్కును అధిగమించడానికి ఉపయోగించబడదు (చూడండి [పోటీతత్వం](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)), కింద సవాళ్లు **ఆర్టికల్ XVII-A** (*విశ్వసనీయత మరియు విశ్వసనీయత బేస్‌లైన్*), లేదా కింద స్వతంత్ర తనిఖీ **ఆర్టికల్ XVIII** (*ఆడిట్, పారదర్శకత మరియు స్వతంత్ర ధృవీకరణ*).
- **ప్రత్యామ్నాయం పరిష్కారం కాదు:** స్వయంచాలక పునరుద్ధరణ సిస్టమ్ మళ్లీ అమలులోకి వచ్చినప్పటికీ, తెలిసిన లోపం ఇప్పటికీ స్థానంలో ఉంటే, సిస్టమ్ యొక్క స్థితి తాత్కాలికంగా ఉంటుంది, అంతిమమైనది కాదు. ఇది తప్పనిసరిగా తీసుకువెళ్లాలి:
  - కింద ఉన్న మూల కారణాన్ని కనుగొనడం బహిరంగ విధి **ఆర్టికల్ XXI** (*మూల కారణ విశ్లేషణ మరియు అనుకూల ప్రతిస్పందన*);
  - లోపం ఎప్పుడు పరిష్కరించబడుతుందనే దాని కోసం బహిర్గతం చేయబడిన కాలక్రమం, కింద **ఆర్టికల్ XVIII-A** (*ఆడిటబిలిటీ మరియు పరిశీలించదగిన సాక్ష్యం*).
- **అంతులేని జాప్యం లేదు:** ఆపరేటర్ల పనిభారాన్ని తగ్గించడం (చూడండి [తప్పించుకోదగిన భారం](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) మరియు [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)) భద్రత లేదా హక్కుల అంతస్తును భౌతికంగా ప్రభావితం చేసే లోపాలను పరిష్కరించడానికి, నిరవధికంగా నిలిపివేయడానికి ఒక కారణం వలె ఉపయోగించకూడదు.
