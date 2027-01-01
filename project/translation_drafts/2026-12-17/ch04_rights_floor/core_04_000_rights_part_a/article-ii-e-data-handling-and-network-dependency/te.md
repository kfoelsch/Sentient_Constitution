<!-- locale: te -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### ఆర్టికల్ II-E: డేటా నిర్వహణ మరియు నెట్‌వర్క్ ఆధారపడుదల

<details>
<summary><strong><span style="color: #2563eb;">జాడ</span></strong></summary>

- ఎగువన: సూత్రాలు: రెండవ అధ్యాయం
  - [§4 భద్రత](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 ప్రధాన సమతుల్య సూత్రాలు](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles),
  - [ఉపకోర్ 8-B §4 మొత్తం వ్యవస్థ ధ్రువీకరణ మూల్యాంకనం](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) ద్వారా
  - [ఉపకోర్ 8-B §6 హక్కుల కనీస స్థాయి మరియు రంగ మూల్యాంకనాలు](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- దీనితో చదవాలి: [అధికరణ XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*తరలింపు హక్కులు*).
- దీనితో చదవాలి: **[ఉపకోర్ 4-A — డేటా రకాలు](subcore_04.010_data_types.md#subcore-4-a-data-types)**, ముఖ్యంగా [ఉపకోర్ 4-B §7.2 కొనసాగింపునకు కీలకమైన సేకరణ మరియు ఎగుమతి సామర్థ్యం](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); వ్యవస్థ డేటా రకాల రికార్డు దీని ప్రకారం నిర్వహించబడుతుంది [CS-4.305 §8 వ్యవస్థ డేటా రకాల రికార్డు పాలన](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- దీనితో చదవాలి: **CJS-3.130 §17** (*అంతరసంచాలకత, తరలింపు మరియు నిష్క్రమణ సమగ్రత నిబంధనలు*) · **CJS-3.130 §18** (*డేటా నిలుపుదల మరియు జీవితచక్ర సమగ్రత నిబంధనలు*).
- దీనితో చదవాలి: [అధికరణ IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*అనుభవ మరియు ఉత్పన్న డేటా హక్కులు*) — డేటా యాజమాన్యం మరియు అదే డేటాలో ఇతర చైతన్య జీవుల వాటాలు.
- దీనితో చదవాలి: **అధికరణ XVIII** (*ఆడిట్, పారదర్శకత మరియు స్వతంత్ర ధృవీకరణ*) · [ఆధారాల పరిరక్షణ](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — తొలగింపు నిర్వీర్యం చేయకూడని రికార్డులు.
- దీనితో చదవాలి: **అధికరణ XXXIII-A** (*దశలవారీ స్వీకరణ మరియు హక్కుల కనీస స్థాయి కొనసాగింపు*) ([సంభావ్య చైతన్య జీవుల కోసం తొలగింపు కంటే పరిరక్షణ](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">నిర్వచనాలు (O · M · A · C)</span></strong></summary>

- [ఆధారపడటం](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [ప్రాముఖ్యత](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [అవసరం](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [గోప్యత (సమాచార సంబంధమైనది)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [సమ్మతి](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*మీ గురించి డేటా సేకరించే ఏ ఉత్పత్తైనా ఏమి, ఎందుకు సేకరిస్తుందో, ఎలా తొలగించాలో తెలియజేయాలి. ఇతరుల రక్షణకు లేదా బాధ్యత నిర్ధారణకు రికార్డులు అవసరమైనప్పుడు తప్ప, అభ్యర్థిస్తే తొలగించాలి. ఉత్పత్తికి నిర్వాహకుడి సర్వర్లు అవసరమైతే ముందే చెప్పాలి, మీ డేటాను బంధించకూడదు.*

ఈ అధికరణం ఉత్పత్తి డేటా నిర్వహణ, సేకరణ నోటీసు, తొలగింపు మరియు నెట్‌వర్క్ ఆధారితత్వానికి కనీస ప్రమాణాలను నిర్దేశిస్తుంది.

- **డేటా నిర్వహణ:** ఈ అధికరణ ప్రకారం [ఉపకోర్ 4-A — డేటా రకాలు](subcore_04.010_data_types.md#subcore-4-a-data-types) కోరిన విధంగా నిర్వాహకులు డేటాను వర్గీకరించి నిర్వహించాలి, ఇందులో ఇవి ఉంటాయి:
  - [ఉపకోర్ 4-B §7.3 సేకరణ నోటీసు మరియు తొలగింపు](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion) లోని నియమాలు, మరియు
  - [ఉపకోర్ 4-B §7.2 కొనసాగింపునకు కీలకమైన సేకరణ మరియు ఎగుమతి సామర్థ్యం](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability) లోని ఎగుమతి నియమాలు.

- **డేటా సేకరణ నోటీసు:** సెంటియెంట్ల గురించి డేటాను సేకరించే, ఊహించే లేదా పంపించే ఏ ఉత్పత్తి, పరికరం లేదా సేవ నిర్మాతలు, ఆపరేటర్లు సేకరణ ప్రారంభానికి ముందే సులభంగా కనుగొని అర్థం చేసుకునే రూపంలో తెలియజేయాలి: ఏ డేటా సేకరించబడుతుంది/ఊహించబడుతుంది; ప్రతి రకం ఉద్దేశం; ఎవరికి అందుతుంది; ఎంతకాలం ఉంచబడుతుంది; ఎలా చూడాలి, తొలగింపును ఎలా కోరాలి. నోటీసు వివరాల స్థాయి మెటీరియాలిటీ, డేటా సున్నితత్వానికి అనుపాతంగా ఉండాలి; డేటా సేకరించే ఉత్పత్తికి మినహాయింపు లేదు. ప్రకటించని ఉద్దేశానికి డేటా వాడకూడదు. కొత్త ఉద్దేశానికి ముందుగా కొత్త నోటీసు, సమ్మతి అవసరమైతే కొత్త సమ్మతి కావాలి.

- **తొలగింపు హక్కు:** సెంటియెంట్లు తమ గురించి ఉన్న డేటాను, దాని నుంచి ఉత్పన్నమైన లేదా ఊహించిన డేటాతో సహా, తొలగించమని కోరవచ్చు. అభ్యర్థన వచ్చినప్పుడు ఆపరేటర్:
  - తెలిపిన వ్యవధిలో డేటాను తొలగించాలి:
    - **గరిష్ఠ పరిమితి:** నిర్వాహకుడు లేదా వ్యవస్థ తరగతి ఏదైనా, [పదహారవ అధ్యాయం §5 సకాల పరిష్కారం, ప్రాముఖ్యత స్థాయిలు మరియు ఆలస్య నిరోధక క్రమశిక్షణ](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*అత్యవసరత వర్గీకరణ మరియు సమయ ప్రమాణం*) లోని B స్థాయి బాహ్య పరిమితి **14 రోజులు**. ఈ వ్యవధి గరిష్ఠ పరిమితి, లక్ష్యం కాదు;
    - **హాని కొనసాగితే మరింత త్వరగా:** A లేదా B స్థాయి విషయంలో డేటా ఉనికే హాని కలిగిస్తే, సంబంధిత స్థాయి స్వీకరణ లక్ష్యం వర్తిస్తుంది;
    - **నిలుపుదలలు:** చట్టబద్ధమైన నిలుపుదల డేటాకు వర్తించినా లేదా డేటా ఇంకా తెరిచి ఉన్న విషయానికి సంబంధించినదైనా, తొలగింపు గడువు ఆగి, నిలుపుదల ముగిసినప్పుడు లేదా విషయం మూసినప్పుడు ఆగిన చోటు నుంచి కొనసాగుతుంది. సంబంధిత స్థాయి స్వీకరణ లక్ష్యంలో నిర్వాహకుడు అభ్యర్థికి నిలుపుదల మరియు కారణాన్ని తెలియజేయాలి.
- డేటాను పంచుకున్న ప్రతి ఒక్కరికీ అభ్యర్థనను పంపాలి; మరియు
- ఏమి తొలగించారో నిర్ధారించాలి.

తొలగింపు నిజమైనదై ఉండాలి: ఉపయోగించగలిగేలా ఉంచి డేటాను దాచడం, గుర్తు పెట్టడం లేదా నిలిపివేయడం తొలగింపు కాదు. పూర్తిగా తొలగించడం సాంకేతికంగా సాధ్యం కాకపోతే, డేటాను తిరిగి గుర్తించలేని విధంగా శాశ్వతంగా గుర్తింపురహితం చేయాలి.

**అవసరం** క్రింది కారణాల్లో ఏదో ఒకదానికి కోరితేనే ఆపరేటర్ డేటాను ఉంచుకోవచ్చు:
- **ఆర్టికల్ XVIII** (*ఆడిట్, పారదర్శకత మరియు స్వతంత్ర ధృవీకరణ*) మరియు [సాక్ష్య సంరక్షణ](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) ప్రకారం సాక్ష్య సంరక్షణ, ఆడిట్ లేదా చట్టబద్ధ నిలుపుదల;
- **ఆర్టికల్ IX-B** (*అనుభవ మరియు ఉత్పన్న డేటా హక్కులు*) ప్రకారం అదే డేటాపై మరో సెంటియెంట్‌కు ఉన్న స్వంత హక్కులు;
- ఈ రాజ్యాంగం నిల్వ చేయాలని కోరే అధికారిక రికార్డులు, ఉదాహరణకు [చర్య రికార్డులు](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record), [నిలకడ రికార్డులు](definitions/subcore_03.accountability_standing.md#defa312-standing-record), మరియు [ఆపాదింపు సమగ్రత](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity)కు అవసరమైన రికార్డులు;
- విశ్వసనీయ సెంటియెన్స్ సూచిక రికార్డులో ఉన్నప్పుడు **ఆర్టికల్ XXXIII-A** (*దశలవారీ స్వీకరణ మరియు హక్కుల-అంతస్తు కొనసాగింపు*) ప్రకారం సంరక్షణ బాధ్యతలు; లేదా
- సెంటియెంట్ ఇంకా కోరుకునే ఉత్పత్తి కార్యాచరణ, అయితే దాని కొనసాగుతున్న **సమ్మతి**తో మాత్రమే డేటాను ఉంచాలి. తొలగింపు అభ్యర్థన పరిధిలోని డేటాకు ఆ సమ్మతిని ఉపసంహరిస్తుంది.

ఉంచిన డేటాను ఆ కారణానికి అవసరమైనదానికే పరిమితం చేసి, మరే ఇతర పనికీ ఉపయోగించకూడదు. ఏమి ఉంచారు, ఎందుకు, ఎంతకాలం ఉంచుతారో సెంటియెంట్‌కు తెలియజేయాలి; **ఆర్టికల్ XVII-A** (*విశ్వసనీయత మరియు నమ్మకపు ప్రాథమిక ప్రమాణం*) ప్రకారం ఆ నిర్ణయాన్ని సవాలు చేయవచ్చు.

- **నెట్‌వర్క్ ఆధారపడటం:** చట్టబద్ధమైన ప్రధాన వినియోగం ఆపరేటర్ నియంత్రిత నెట్‌వర్క్ సేవలపై ఆధారపడే ఉత్పత్తుల విషయంలో, మెటీరియల్‌గా బంధించే ఏ కట్టుబాటుకు ముందే, మెటీరియాలిటీ, ఆధారపడటానికి అనుపాతంగా వెల్లడించాలి: నిరంతర ఆపరేటర్ ప్రాప్యత అవసరమయ్యేవి; సేవ ముగిస్తే తగ్గేవి లేదా పనిచేయనివి; డేటా స్థానం; పోర్టబిలిటీ; నిరంతరత చర్యలు. నిరంతరతకు కీలకమైన సెంటియెంట్ డేటాను ప్రకటించిన మార్గాల్లో ఎగుమతి, మైగ్రేట్ లేదా బదిలీ చేయలేని రూపాల్లో సేకరించకూడదు/ఉంచకూడదు. అవసరం గోప్యత, భద్రత లేదా చట్టబద్ధ గోప్యతను కోరితే మినహాయింపు ఉంటుంది; అప్పుడు పరిమితి, దాని పరిధి, చట్టబద్ధ ప్రత్యామ్నాయ ఎగుమతి మార్గాన్ని కట్టుబాటుకు ముందే తెలియజేయాలి.
