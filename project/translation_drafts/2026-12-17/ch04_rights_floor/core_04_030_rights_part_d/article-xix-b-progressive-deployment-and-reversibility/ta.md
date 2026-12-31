<!-- locale: ta -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 35960ab8baf977553ff6fb60be30e637056030028680c102325f5cf394efaf9f -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

#### கட்டுரை XIX-B: படிப்படியான பயன்படுத்தலும் மீள்தன்மையும்
<details>
<summary><strong><span style="color: #2563eb;">தடமறிதல்</span></strong></summary>

- மேல்நிலை: இரண்டாம் அத்தியாயக் கொள்கைகள்:
  - [§4 பாதுகாப்பு](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 மையப் பரிமாற்றக் கொள்கைகள்](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), மற்றும்
  - [துணைக்கோர் 8-B §4 முழு-அமைப்பு சான்றளிப்பு மதிப்பீடு](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) வழியாக
  - [துணைக்கோர் 8-B §6 உரிமைத் தளமும் துறை மதிப்பீடுகளும்](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>

<details>
<summary><strong><span style="color: #2563eb;">வரையறைகள் (O · M · A · C)</span></strong></summary>

- [மீள்தன்மை](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [ஆபத்து](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [விகிதாசாரம்](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)

</details>

<br>

*எளிய சொற்களில்: முக்கியமான அமைப்புகள் மாற்றங்களைப் படிப்படியாக வெளியிட வேண்டும், ஒவ்வொரு படியையும் பதிவு செய்ய வேண்டும், அவற்றைத் திரும்பப்பெறும் வழியை வைத்திருக்க வேண்டும். சிறிய உள்ளூர் அமைப்புகள் அடிக்கடி முழுமையாக மாற்றங்களைச் செய்யலாம்; ஆனால் பங்கேற்பாளர்களுக்கு அறிவிக்கப்பட வேண்டும், தீங்கான மாற்றங்களை விரைவாகத் திருப்ப முடியும், மேலும் அவர்கள் உருவாக்கியதை எச்சரிக்கையின்றி இழக்கக் கூடாது. முழுமையாகத் திரும்பப்பெற முடியாதபோது, தீங்கை வரையறுக்கும் அல்லது ஈடு செய்யும் திட்டம் இருக்க வேண்டும்.*

**வகுப்பு A, வகுப்பு B, வகுப்பு C** அமைப்புகளில், அமைப்பின் தாக்கத்தை விரிவாக்கும் அல்லது மேலும் பலர் அதனைச் சார்ந்திருக்கச் செய்யும் மாற்றம் பதிவுசெய்யப்பட்ட படிகளாக முன்னேற வேண்டும். ஒவ்வொரு படியும் நியாயப்படுத்தப்பட்டு எழுதப்பட வேண்டும், **[CS-4.345 — அமைப்பு வாழ்க்கைச் சுழற்சி](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)**-ஐப் பின்பற்ற வேண்டும், மேலும் சாத்தியமான இடங்களில் மாற்றத்தைத் திரும்பப்பெறவும் கட்டுப்படுத்தவும் வழி கொண்டிருக்க வேண்டும்.

- **அடிக்கடி மாற்றங்கள் (வகுப்பு L):** வகுப்பு L அமைப்பு அடிக்கடி, நாள்தோறும் கூட, மாற்றங்களை வெளியிடலாம்; அவற்றை படிப்படியாகப் பயன்படுத்த வேண்டியதில்லை, ஆனால்:
  - பங்கேற்பாளர்களை முக்கியமாகப் பாதிக்கும் மாற்றங்கள்—அவர்கள் செய்யக்கூடியவை, வைத்திருப்பவை, அல்லது விளையாடும்/பணியாற்றும் விதிகள்—அமலுக்கு வரும் நேரத்திற்குள் அறிவிக்கப்பட வேண்டும் (பொது மாற்றப் பதிவு பொதுவாகப் போதுமானது);
  - தீங்கான மாற்றத்தை விரைவாகத் திருப்பவோ சரிசெய்யவோ முடியும்;
  - அறிவிப்பும் தகராறு எழுப்பும் வழியும் இன்றி, பங்கேற்பாளர்கள் சம்பாதித்த அல்லது உருவாக்கிய முன்னேற்றம், நிலை, மதிப்புள்ள பொருட்கள் அல்லது நற்பெயர் பறிக்கப்படக் கூடாது; மற்றும்
  - அமைப்பின் விளைவுகளை அதன் வரையறுக்கப்பட்ட வரம்பைத் தாண்டச் செய்யும், அல்லது விலகிச் செல்ல கடினமான சார்பை உருவாக்கும் மாற்றம் **CS-8.305** (*அமைப்பு வகைப்படுத்தல் இயந்திரம்*) மற்றும் **துணைக்கோர் 8-A** (*அமைப்பு வகைப்படுத்தல்*) கீழ் வகுப்பை மீண்டும் மதிப்பிடத் தூண்டும். அந்த மதிப்பீடு முடியும் வரை, உயர்ந்த வகுப்புக்கான விதிகள் பொருந்தும்.
- **திரும்பப்பெறும் வழிகள் (அனைத்து வகுப்புகளும்):** ஏற்படக்கூடிய தீங்கின் அளவுக்கு ஏற்றவாறு, தீங்கைத் திருப்பும் வழிகள் அமைப்புகளிடம் இருக்க வேண்டும். அவை:
  - முந்தைய நிலைக்குத் திருப்புதல்;
  - கட்டுப்படுத்துதல்; மற்றும்
  - முழுமையாகத் திருப்புவது சாத்தியமில்லாதபோது இழந்ததை மீட்டளித்தல் அல்லது ஈடு செய்தல்.

  வகுப்பு L அமைப்புக்கு, முந்தைய பதிப்பை அல்லது மீட்டெடுக்கக்கூடிய காப்புப்பிரதியை வைத்திருப்பது பெரும்பாலும் போதுமானது.
- **வெளியீடு பழுதுபார்ப்பை இயலாததாக்கக்கூடும் போது (அனைத்து வகுப்புகளும்):** ஒரு வெளியீடு [மீளமுடியாத தீங்கை](definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm) ஏற்படுத்தக்கூடும் அல்லது உரிமைத் தளம்/பிற அரசியலமைப்புத் தேவையை மீட்டமைப்பதை நிரந்தரமாகத் தடுக்கக்கூடும் என்றால், உயர்த்தப்பட்ட வெளியீட்டுக்கு முந்தைய முன்னெச்சரிக்கைகள் இன்றி அது செல்லக்கூடாது—அவசியத்தை நிரூபித்தல், மீளக்கூடிய வழி ஏன் இயங்காது என்பதைக் காட்டுதல், ஆபத்தை கட்டுப்படுத்தும் பாதுகாப்புகளை விளக்குதல்—மேலும் வெளியீட்டுக்கு முன் பாதிக்கப்படும் தரப்பினருக்கு எழுதப்பட்ட காரணங்களை வெளிப்படுத்த வேண்டும்; இது [இரண்டாம் அத்தியாயம் §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) (*மையப் பரிமாற்றக் கொள்கைகள்*) மற்றும் மூன்றாம் அத்தியாயத்தில் உள்ள [மீள்தன்மை](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) ஆகியவற்றின் படி.
