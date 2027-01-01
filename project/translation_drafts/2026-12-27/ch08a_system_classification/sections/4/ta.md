<!-- locale: ta -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. அமைப்பு வகுப்பைக் கண்டறிதல்

<details>
<summary><strong><span style="color: #2563eb;">தடமறிதல்</span></strong></summary>

- **தலைப்பின் வழிகாட்டல்:**
  - [§3](#3-how-to-classify-a-system) (*ஓர் அமைப்பை எவ்வாறு வகைப்படுத்துவது* — மூன்றாம் அத்தியாயத்தின் (*அடிப்படை வரையறைகள்*) பொருள்களை இந்தத் துணைப்பிரிவு பயன்படுத்துகிறது).
  - [§6](#6-dependency-types-dep-ap) (*சார்பு வகைகள்* — இந்தப் பட்டியலுடன் இரு பரிமாணங்களைக் கொண்டது).
- **அடுத்து வருபவை:**
  - **ஒவ்வொரு அமைப்பு வகுப்புக்குமான விதிகள்:** [§5 அமைப்பு வகுப்புச் சோதனைகள்](#5-the-system-class-tests).
  - **அமைப்பு வகுப்பிலிருந்து பெறப்படுபவை:** [§7 ஒவ்வொரு அமைப்பு வகுப்பின் கடமைகள்](#7-duties-for-each-system-class); [§8 மறுவகைப்பாடு](#8-reclassification).
- **இதனுடன் படிக்கவும்:**
  - **வரையறைகள்:**
    - [கணிசமான தாக்கம்](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [கணிசத்தன்மை](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [வகைப்பாட்டிற்கு ஏற்ப ஆளுகை](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **செயலாக்கச் சொற்கள்:**
      - [அபாயம்](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [சார்பு](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [தொடர் செயலிழப்பு](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [இருப்புக்கான அபாயம்](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [அமைப்புசார்](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [அமைப்புசார் கணிசத்தன்மை](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [அமைப்பு வகைப்பாட்டுப் பதிவு](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **தொடர்புடைய பிரிவுகள்:**
    - [பதினாறாம் அத்தியாயம் §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*மன்றத்தின் கணிசத்தன்மை நிலைகள் A/B/C/L/P — எழுத்துகள் மட்டுமே ஒத்தவை*).
    - [துணைப்பிரிவு 9-A §6 பொறுப்பாளராக வகைப்பாடு](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSS தாக்க வகுப்பையும் Dep-A / Dep-B ஐயும் பின்பற்றுகிறது; வகுப்பு C நிபந்தனைக்கு உட்பட்டது).

</details>

<br>

*எளிய சொற்களில்: இது அமைப்பை வகைப்படுத்தும் படி 2. அபாய முடிவில் தொடங்கி, ஒவ்வொரு வகுப்புடனும் அமைப்பை ஒப்பிட்டு, பொருந்தும் மிக உயர்ந்த வகுப்பைத் தேர்ந்தெடுக்கவும்.*

[§3 ஓர் அமைப்பை எவ்வாறு வகைப்படுத்துவது](#3-how-to-classify-a-system) இன் கீழ் மதிப்பிடப்பட்ட அபாயம், தாக்கம், சார்பு ஆகியவற்றைக் கொண்டு இப்பிரிவு அமைப்பின் **தாக்க வகுப்பை** கண்டறிகிறது. அதன் தாக்கங்கள் எவ்வளவு தீவிரமானவை, கட்டமைப்புசார் தன்மை கொண்டவை, எந்தப் பகிரப்பட்ட வகுப்பு சார்ந்த கடமைகள் அதற்கு உள்ளன என்பதே இதன் பொருள். இந்த வரிசையில் செயல்படவும்:

1. **முதலில் அபாயத்தைச் சோதிக்கவும்:** ஆண்டுதோறும் அபாயத்தில் உள்ள LEQU அமைப்பின் மிகக் குறைந்த வகுப்பை நிர்ணயிக்கிறது ([§4.1 அபாய வரம்பு](#41-risk-line)).
2. **பிற சோதனைகளைப் பயன்படுத்தவும்:** வகுப்பு A ([§5.1 வகுப்பு A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) இல் தொடங்கி வகுப்பு P ([§5.5 வகுப்பு P](#55-class-p-personal-private-use-isolated-and-experimental-systems)) வரை இறங்கவும்.
3. **பொருந்தும் மிக உயர்ந்த வகுப்பை எடுக்கவும்:** ஒன்றுக்கு மேற்பட்ட வகுப்புகள் பொருந்தினால் **பொருந்தக்கூடிய மிக உயர்ந்த** வகைப்பாடே ஆளும். நம்பத்தகுந்த அபாயம் பின்வருவனவற்றில் எதையேனும் தொடும்போது இதைப் பயன்படுத்தவும்:
   - **உயிர்வாழ்வதற்கு முக்கியமான** அமைப்புகள்
   - **அடிப்படையான** உள்கட்டமைப்பு
   - உணர்வுள்ள உயிர்களின் **பெரிய அளவிலான** நலன்
4. **உறுதியில்லாதபோது:** அது தீர்க்கப்படும் வரை நியாயமாகச் சாத்தியமான மிக உயர்ந்த அமைப்பு வகுப்பின்படி ஆளவும் ([CS-8.305 §1.2 வகைப்பாடும் இருப்புக்கான அபாயமும்](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
