<!-- locale: ta -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### கட்டுரை XVII-F: மீள்திறன் மற்றும் சுய-குணமடைதல் அடித்தளம்

<details>
<summary><strong><span style="color: #2563eb;">தொடர்பு</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">வரையறைகள் (O · M · A · C)</span></strong></summary>

- [Self-Healing](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">செயலாக்கம் (பிணைப்பற்றது)</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*எளிய சொற்களில்: ஏதேனும் தவறு நடந்தால், அமைப்பு அதை உணர்ந்து, தீங்கு பரவுவதை நிறுத்தி, மீள வேண்டும். ஆனால் “தன்னைத்தானே சரிசெய்தல்” என்பது என்ன தவறு நடந்தது என்பதை மறைக்கவோ, யாருடைய உரிமைகளையும் அமைதியாகப் பறிக்கவோ, அது ஏன் உடைந்தது என்பதைக் கண்டறிவதைத் தவிர்க்கவோ ஒருபோதும் பயன்படுத்தப்படக் கூடாது. பழுது நீக்கம் செயல்படுமா என்று உறுதியாகத் தெரியாவிட்டால் ஊகிப்பதைவிட அமைப்பு பாதுகாப்பாக நிறுத்த வேண்டும்.*

கண்டறிதலிலிருந்து மூலக் காரணத்தை முடிவுறச் செய்வது வரை மீட்பு அடித்தளத்தை இந்தக் கட்டுரை வகுக்கிறது:

- **இதற்கு என்ன தேவை:** இந்தக் கட்டுரைக்குள் வரும் ஒவ்வொரு அமைப்பும் தோல்விகளிலிருந்து மீளத் திறனுடையதாக இருக்க வேண்டும். அமைப்பின் தாக்கம் பெரிதாகவும், பிறர் அதனை அதிகம் சார்ந்தும், இடர் உயர்ந்தும் இருக்கும் அளவுக்கு அதன் மீட்புத் திறன் வலுவாக வேண்டும். இது **II**-இல் உள்ள [**10 மீள்திறன் மற்றும் சுய-குணமடைதல் வடிவமைப்பு**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) மற்றும் **III**-இல் உள்ள [**சுய-குணமடைதல்**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) ஆகியவற்றைப் பின்பற்றுகிறது.
- **சிக்கல்களைச் சரியான நேரத்தில் கவனியுங்கள்:** **கட்டுரை XVIII-A** (*தணிக்கை செய்யத்தன்மை மற்றும் காணக்கூடிய சான்று*)-இல் உள்ள பதிவேட்டு தரநிலையைப் பூர்த்தி செய்யத் தேவையான விரைவிலும் தெளிவிலும், கோளாறுகள், வேகக் குறைவு, பகுதி முறிவுகள், அரசியலமைப்பு வரம்பு மீறல்கள் ஆகியவற்றை அமைப்பு கண்டறிய வேண்டும் ([தணிக்கை செய்யத்தன்மை](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)). இது வழக்கமான இயக்கத்திற்கு மட்டுமல்ல, மீட்பு செயல்முறைக்கும் பொருந்தும்.
- **தீங்கைக் கட்டுப்படுத்துங்கள்:** தோல்வி எவ்வளவு தூரம் பரவுகிறது என்பதை மீட்பு வரையறுக்க வேண்டும். மீட்கும்போது அமைப்பு:
  - தோல்வியை பிற பகுதிகளுக்கோ பிற அமைப்புகளுக்கோ பரப்பக் கூடாது (பார்க்க [தொடர் தோல்வி](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure));
  - sentients, இயக்குநர்கள் அல்லது பிற அமைப்புகளுக்குச் சொந்தமான சேமிக்கப்பட்ட தரவு, சான்றுகள், கடமைகள் அல்லது அமைப்புகளை, பழுதடைந்து சரிசெய்யப்படுவதாக அறிவித்த பகுதியின் **வெளியே** மாற்றக் கூடாது;
    - ஒரே விதிவிலக்கு, **கட்டுரை XVIII-A** (*தணிக்கை செய்யத்தன்மை மற்றும் காணக்கூடிய சான்று*) கீழ் பதிவுசெய்யப்பட்டு, அதைச் செய்தவரைத் தடமறியக்கூடிய மாற்றமாகும் ([தணிக்கை செய்யத்தன்மை](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)); மேலும் பிறருக்கு பொருள்சார் தாக்கம் ஏற்பட்டால் **IV** உடன் ஒத்திசைந்து, விகிதாசார அறிவிப்பு, அனுமதி அல்லது அவர்கள் சவால் செய்யக்கூடிய ஒப்படைப்பு இருக்க வேண்டும்;
  - தோல்விக்கு முன் கொண்டிருந்த அளவைவிடத் தன் அதிகாரத்தை — அனுமதிகள், அணுகல், மேற்கொள்ளக்கூடிய செயல்களின் வரம்பு — விரிவாக்கக் கூடாது.
- **உறுதியில்லாதபோது பாதுகாப்பாகத் தோல்வியுறுங்கள்:** தானியக்கப் பழுது நீக்கம் செயல்படுமா என்பது தெளிவாக இல்லாவிட்டால், ஊகத்தை மட்டுமே சார்ந்த பழுது நீக்க முயல்வதற்குப் பதிலாக அமைப்பு பாதுகாப்பாக நிறுத்த வேண்டும், சிக்கலைத் தனிமைப்படுத்த வேண்டும் (தனிமைப்படுத்தல்) அல்லது கட்டுப்பாட்டை ஒழுங்காக ஒப்படைக்க வேண்டும். மற்றபடி விருப்பங்கள் சமமாக இருந்தால், **கட்டுரை XXI-B** (*தணிக்கை செய்யத்தன்மை, சவால், மீள்திருப்பத்தன்மை முன்னுரிமை*)-இல் உள்ள [மீள்திருப்பத்தன்மை](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) விருப்பப்படி எளிதில் திரும்பப் பெறக்கூடியதைத் தேர்ந்தெடுக்க வேண்டும்.
- **மறைத்தல் இல்லை:** **கட்டுரை XXI** (*மூலக் காரணப் பகுப்பாய்வு மற்றும் தகவமைவுப் பதில்*) கீழ் தோல்வி ஏன் ஏற்பட்டது என்பதைக் கண்டறியத் தேவையான சான்றை தானியக்க மீட்பு மறைக்கவோ அழிக்கவோ தாமதப்படுத்தவோ கூடாது.
  - ஒவ்வொரு மீட்பு நடவடிக்கை, ஒவ்வொரு மீட்பு முயற்சி, தடுக்கப்பட்ட அல்லது நிறுத்தப்பட்ட முயற்சி ஆகியவை **கட்டுரை XVIII-A** (*தணிக்கை செய்யத்தன்மை மற்றும் காணக்கூடிய சான்று*) கீழ் பதிவுசெய்யப்பட வேண்டும்; ஒவ்வொன்றையும் சவால் செய்யலாம் (பார்க்க [சவால் செய்யத்தன்மை](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)).
- **குறைக்கப்பட்ட பயன்முறையிலும் உரிமைகள் பாதுகாப்பு:** அமைப்பு குறைக்கப்பட்ட அல்லது காப்புப் பயன்முறையில் இயங்கினாலும் **IV** உரிமை அடித்தளத்தைப் பாதுகாக்க வேண்டும். அது முடியாவிட்டால் அந்தப் பாதுகாப்புகளை அமைதியாகக் குறைக்காமல் சிக்கலை வெளிப்படையாக மேல்நிலைக்கு உயர்த்த வேண்டும்.
  - “சுய-குணமடைதல்” என்ற பெயரில் உரிமை அடித்தளப் பாதுகாப்புகளை அமைதியாகப் பலவீனப்படுத்துவது இந்த அரசியலமைப்பை மீறுகிறது. இத்தகைய நிகழ்வுகள் **கட்டுரை XVII-C** (*பொய்யான நம்பிக்கைக்கும் தவறாக வழிநடத்தும் சார்புக்கும் தடை*) (பொய்யான நம்பிக்கைத் தடை) மற்றும் **கட்டுரை XXXIII** (*மாற்ற ஆட்சி, தொடர்ச்சி, மறுஅடித்தளப்படுத்தல்*) (மாற்ற ஆட்சி) கீழ் வருகின்றன.
- **தானாகச் செயல்படும் அமைப்புகளுக்கான வரம்புகள்:** உயர்-தன்னாட்சி அமைப்பு தன்னைத்தானே சரிசெய்யும்போது **கட்டுரை XVII-E** (*உயர்-தன்னாட்சி அமைப்புகள் மற்றும் கருவி-மத்தியஸ்த செயல்முறை ஒருமைப்பாடு*) பொருந்தும்.
  - மீட்பு அதிகாரத்தை யாருடைய சவால் உரிமையையும் (பார்க்க [சவால் செய்யத்தன்மை](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)), **கட்டுரை XVII-A** (*நம்பகத்தன்மை அடித்தளம்*) கீழான சவால்களையும் அல்லது **கட்டுரை XVIII** (*தணிக்கை, வெளிப்படைத்தன்மை, சுயாதீன சரிபார்ப்பு*) கீழான சுயாதீனச் சோதனையையும் தவிர்க்கப் பயன்படுத்த முடியாது.
- **மாற்றுவழி என்பது பழுது நீக்கம் அல்ல:** தானியக்க மீட்பு அமைப்பை மீண்டும் இயக்கினாலும் அறியப்பட்ட குறைபாடு நீடித்தால், அமைப்பின் நிலை இறுதியானதல்ல; தற்காலிகமானது. அது பின்வருவனவற்றைத் தொடர்ந்து கொண்டிருக்க வேண்டும்:
  - **கட்டுரை XXI** (*மூலக் காரணப் பகுப்பாய்வு மற்றும் தகவமைவுப் பதில்*) கீழான மூலக் காரணம் கண்டறியும் திறந்த கடமை;
  - குறைபாடு எப்போது சரிசெய்யப்படும் என எதிர்பார்க்கப்படும் என்பதற்கான வெளிப்படுத்தப்பட்ட காலவரிசை, **கட்டுரை XVIII-A** (*தணிக்கை செய்யத்தன்மை மற்றும் காணக்கூடிய சான்று*) கீழ்.
- **முடிவற்ற தாமதம் இல்லை:** இயக்குநர்களின் பணிச்சுமையைக் குறைப்பது (பார்க்க [தவிர்க்கக்கூடிய சுமை](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) மற்றும் [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)) பாதுகாப்பையோ உரிமை அடித்தளத்தையோ பொருள்சார் வகையில் பாதிக்கும் குறைபாடுகளை காலவரையின்றித் திருத்தாமல் இருப்பதற்கான காரணமாகப் பயன்படுத்தப்படக் கூடாது.
