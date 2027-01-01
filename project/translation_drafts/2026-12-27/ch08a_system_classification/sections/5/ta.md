<!-- locale: ta -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. அமைப்பு வகுப்புச் சோதனைகள்

<details>
<summary><strong><span style="color: #2563eb;">தடமறிதல்</span></strong></summary>

- **தலைப்பின் வழிகாட்டல்:**
  - [§3](#3-how-to-classify-a-system) (*ஓர் அமைப்பை எவ்வாறு வகைப்படுத்துவது*).
  - [§6](#6-dependency-types-dep-ap) (*சார்பு வகைகள்* — பெரும்பாலும் அமைப்பு வகுப்புடன் பொருந்தும்).
  - [§3.3 உயிர்வாழ்வதற்கான காலவரம்புகள்](#33-survival-timeframes), [துணைப்பிரிவு 8-G §9.1 செயலிழப்பும் மீள்திறனும்](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience) மற்றும் [துணைப்பிரிவு 8-G §9.2 தொடர்ச்சி](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*வகைப்பாட்டு ஆளுகை, வெளியிடுதல் மற்றும் சவால்*).
- **இதனுடன் படிக்கவும்:**
  - **செயலாக்கச் சொற்கள்:**
    - **புரிந்துகொள்ளக்கூடிய தன்மையும் வெளியிடுதலும்:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*புரிந்துகொள்ளக்கூடிய தன்மை மற்றும் சிக்கல்தன்மையின் பொறுப்பாளர் பராமரிப்பு*); **உறுப்பு XX** (*புரிந்துகொள்ளக்கூடிய தன்மை மற்றும் சிக்கல்தன்மையின் பொறுப்பாளர் பராமரிப்பு*);
      - **CJS-3.120 §8** (*பங்கேற்பு: புரிந்துகொள்ளக்கூடிய தன்மை மற்றும் அறிவாற்றல் அணுகலுக்கான சொற்கள்*)–
      - **CJS-3.120 §10** (*பங்கேற்பு: வெளியீட்டின் போதுமான தன்மை மற்றும் காணக்கூடிய தன்மைக்கான சொற்கள்*),
    - **சரிபார்ப்பு (வகுப்பு C):** **CJS-3.110 §5** (*மேற்பார்வை: சுயாதீனச் சரிபார்ப்பு மற்றும் கூற்றுகளின் நேர்மை குறித்த சொற்கள்*);
    - **தொடர்ச்சி:**
      - **CJS-3.130 §16** (*தொடர்ச்சி: சார்பின் ஒருமைப்பாடு மற்றும் வெளியீட்டுச் சொற்கள்*),
      - **CJS-3.130 §19** (*தொடர்ச்சி: படிப்படியான செயல்திறன் குறைவு மற்றும் செயலிழப்பு வகைகளின் ஒருமைப்பாடு குறித்த சொற்கள்*),
      - **CJS-3.130 §21** (*தொடர்ச்சி: எதிர்ப்பைத் தாங்கும் திறன் மற்றும் தவறான பயன்பாட்டை எதிர்க்கும் திறன் குறித்த சொற்கள்*).
  - [CS-19.305 §11 ஒருங்கிணைந்த அபாய ஆளுகை (வகுப்பு A/B)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*கணிசமான வகைப்பாட்டுப் பதிவின் நேர்மை*).
  - [இருப்புக்கான அபாயம்](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk); [தொடர் செயலிழப்பு](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 உள்ளூர் “அமைப்புசார்”](#cs-local-systemic-classification-language).

</details>

<br>

*எளிய சொற்களில்: வகுப்பு A முதல் P வரை ஒவ்வோர் அமைப்பு வகுப்பிற்குமான முழுச் சோதனை இதுவே. முந்தைய பிரிவின் ஒப்பீட்டு அட்டவணை இதன் சுருக்கம்.*

எந்த அமைப்பு வகுப்பு பொருந்தும் என்பதை மட்டுமே இப்பிரிவு தீர்மானிக்கிறது. A முதல் P வரை ஒவ்வொரு வகுப்பிற்கும் அடுத்து என்ன வருகிறது என்பதைப் பின்வரும் அட்டவணைகள் கூறுகின்றன:

- [§6 சார்பு வகைகள் (Dep-A–P)](#6-dependency-types-dep-ap): அமைப்பு வகுப்புடன் பதிவு செய்ய வேண்டிய இரண்டாம் முடிவு
- [துணைப்பிரிவு 8-G அமைப்பு வகுப்பின்படி கடமைகள்](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): ஒவ்வொரு வகுப்பிலுள்ள அமைப்பிற்கும் இயக்கும் தரப்பு நிறைவேற்ற வேண்டிய கடமைகளும் அவற்றின் கடுமையும்
- [§8 மறுவகைப்பாடு](#8-reclassification): அமைப்பை எப்போது மீண்டும் சோதிக்க வேண்டும், அது எவ்வாறு உயர்ந்த வகுப்பிற்குச் செல்கிறது
