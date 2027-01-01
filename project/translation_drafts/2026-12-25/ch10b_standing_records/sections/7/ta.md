<!-- locale: ta -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 510c8e147dd75d64fdbf5447182895a0d10263efe0a0dacf13c04936a7b57a07 -->
<!-- source-title: 7. Record Custody and Opening Authority -->
<!-- source-anchor: #7-record-custody-and-opening-authority -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-record-custody-and-opening-authority"></a>

### 7. பதிவுப் பாதுகாப்பும் திறப்பு அதிகாரமும்

<details>
<summary><strong><span style="color: #2563eb;">தடமறிதல்</span></strong></summary>

- மேல்நிலை:
  - **கொள்கைகள்:**
    - [ஆறாம் அத்தியாயம் §3 *நான்கு இட அரசியலமைப்புத் தேவை*](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3) (*இப்பகுதி நிலைப் பதிவுகளுக்குப் பயன்படுத்தும் கொள்கைத் தேவை, இங்கு குறைக்க முடியாது*);
    - [இரண்டாம் அத்தியாயம் §19.3 *பன்மை கண்டறிதலும் மறுஆய்வும்*](core_02.050_governance_incentive_application.md#193-misalignment-detection) (2.050 §19.3);
  - **இக்கோப்பு:**
    - [§4.2](#42-silence-is-the-default) (*சரிபார்க்கப்பட்ட தூண்டுதல், பொருளுக்கு அறிவிப்பு*);
    - [§6.1](#61-minimum-record-contents) (*குறைந்தபட்ச உள்ளடக்கம்*);
    - [§6.4](#64-versioning) (*பதிப்பாக்கம்*);
    - [§4.7](#47-forum-boundary) (*மன்றங்கள் திறக்க, புதுப்பிக்க, திருத்த, ஒதுக்கலாம்*);
  - **வரையறைகளும் சான்றுகளும்:**
    - [துணைப்பிரிவுகள் 3-A முதல் 3-C வரை](subcore_03.010_definition_structure.md) (*பதிவு, சரிபார்ப்பு, தடமறிதல்*);
    - [சான்றுப் பாதுகாப்பு](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*சான்றின் பாதுகாப்புச் சங்கிலி*).
- நான்மத்தின் உறுப்பு(கள்): **பொறுப்புக்கூறல்** (ஒவ்வொரு பதிவுக்கும் பெயரிடப்பட்ட செயற்பாட்டாளர் பதிலளிக்கிறார்); **மேற்பார்வை** (எந்தத் தரப்பும் தன் சொந்தக் கோரிக்கையைச் சரிபார்க்காது). முதன்மை நோக்கம்(கள்): **செழிப்பு** மற்றும் **தொடர்ச்சி**.
- இதனுடன் படிக்கவும்:
  - **அமைப்பு மற்றும் நிறுவனச் சாசனங்கள்:**
    - [*அமைப்புச் சாசனம்*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) மற்றும்
    - [*நிறுவனச் சாசனம்*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s96-institutional-charter) (*சாசன வரம்புக்கான திறப்பு அதிகாரத்தையும் காவலரையும் பங்கு வரைபடம் பெயரிடும் வெளியிடப்பட்ட வரம்பு ஆவணங்கள்*);
    - [ஐந்தாம் அத்தியாயம் §6 *சாசனப் பங்கு வரைபடமும் நிலைப் பதிவுப் பாதுகாப்பும்*](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
    - **CI-6.205 §6** (*அமைப்பு, நிறுவனச் சாசன உள்ளடக்கம், மறுஆய்வு, உருவாக்க வார்ப்புரு*) — நிலைப் பதிவுப் பாதுகாப்புப் புலம்;
  - **இடங்களும் பங்கு வரைபடங்களும்:**
    - [துணைப்பிரிவு 6-A — **துணைப்பிரிவு 6-A §3** *இட ஒதுக்கீடும் செயல்பாட்டுப் பிரிப்பும்*](subcore_06.010_constitutional_lanes.md#3-seat-placement-and-functional-separation) (*சாசனப் பங்கு வரைபடத்தில் தேவையான இடம், கடமைகளின் பிரிப்பு*);
    - **CI-6.205 §2** (*செயல்பாட்டுப் பிரிப்பும் நிறுவன இட ஒதுக்கீடும்*);
    - **CI-6.205 §3** (*அதிகாரச் சங்கிலியும் ஒப்படைப்புக் கட்டுப்பாடுகளும்*);
    - [துணைப்பிரிவு 6-A §7 இடப் பட்டியல் — செயல்முறைப் பங்கு மாதிரிகளும் செயல்பாட்டு எல்லைகளும்](subcore_06.010_constitutional_lanes.md#7-seat-catalog--process-role-archetypes-and-operational-boundaries) — தவறான இட விதியுடன் 1–4 வகைகளாக நான்கு பதிவிடங்கள்;
  - **விசாரணையும் மாற்று ஏற்பாடும்:**
    - [துணைப்பிரிவு 6-A §9 சுயவிசாரணை இல்லை](subcore_06.010_constitutional_lanes.md#9-no-self-investigation) மற்றும்
    - **CF-15.435 §9** (*பதிவுகள், பரிந்துரைகள், மாற்று வழிகள்*) சரிபார்க்கப்பட்ட முடிவை ஒப்படைப்பதற்கு;
    - [துணைப்பிரிவு 15-A — §6 முதன்மை இயல்புநிலை வரம்புகள்](subcore_15.010_forum_intake_default_venue.md#6-lead-default-limits) (S15-A §7) (*சுயவிசாரணைத் தடுப்பு மாற்று*);
  - **பொறுப்பாளர் நடைமுறை:**
    - [CS-19.305 §10 ஆய்வுக்குரிய பொறுப்புக் குறிப்பிடத்தக்க செயல்](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action) (*யார் அங்கீகரித்தார், பதிவேடு நிலைப் பதிவு அல்ல*);
    - [இரண்டாம் அத்தியாயம் §16.5](core_02.040_stewardship_capacity_principles.md#165-duty-to-resist) (2.040 §16.5) (*நிறுத்தல், மறுத்தல், ஆவணப்படுத்தல், மேல்நிலைக்கு அனுப்பல்*).
- பிந்தைய தொடர்புகள்: [§8](#8-handling-a-standing-record) (*பாதுகாப்பு தீர்ந்த பின் காவலரின் பணி*); [துணைப்பிரிவு 10-D §3 கேள்வி 2 இப்பகுதி மற்றும் §8 இன் கீழ் பதிவானவற்றை மட்டுமே அளவிடுகிறது](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [துணைப்பிரிவு 10-F நிலை ஒருங்கிணைப்பு](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*கேள்வி 3 விளைவுகள் பொறுப்புக் குறிப்பிடப்பட்ட பதிவுக்குத் தடமறியப்படுகின்றன*).

</details>

<br>

*எளிய சொற்களில்: [ஆறாம் அத்தியாயம் §3 நான்கு இட அரசியலமைப்புத் தேவை](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) இன் நான்கு இட விதியை இப்பகுதி நிலைப் பதிவுகளுக்குப் பயன்படுத்துகிறது. மாற்றம் கோருதல், உண்மைகளைச் சரிபார்த்தல், பதிவை எழுதிப் பேணுதல், சவாலைக் கேட்பது தனிப் பணிகள். சரிபார்த்த அலுவலகம் பதிவை இடவோ சவாலை விசாரிக்கவோ கூடாது ([§7.1 கடமைகளின் பிரிப்பு](#71-separation-of-duties)). அமைப்பு அல்லது நிறுவனச் சாசனம் [ஐந்தாம் அத்தியாயம் §6 சாசனப் பங்கு வரைபடமும் நிலைப் பதிவுப் பாதுகாப்பும்](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) இன் பங்கு வரைபடம் வழியாக ஒவ்வோர் இடத்தையும் பெயரிடுகிறது. பதிவிலிருந்து விலக்கப்படுவோர் ([§7.4 சுயப் பாதுகாப்பு இல்லை](#74-no-self-custody)), இயக்குநர் மற்றும் பங்குதாரர் பதிவுகளின் வேறுபாடு ([§7.5 பொருளின்படி இருவகை நிலைப் பதிவுகள்](#75-two-kinds-of-standing-record-by-subject)), ஒரு பதிவில் முரண்பட்ட காவலர் ([§7.6 ஒரே பதிவில் முரண்பாடுள்ள காவலர்](#76-conflicted-custodian-on-a-single-standing-record)), பெயரிடாத இடத்தின் வழி ([§7.7 அமைப்பு அல்லது நிறுவனச் சாசனம் ஓர் இடத்தைப் பெயரிடாதபோது](#77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed)), பொருந்தும் சாசனம் இல்லாத வழி ([§7.8 எந்த அமைப்பு அல்லது நிறுவனச் சாசனமும் பதிவுக்குப் பொருந்தாதபோது மாற்று](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)), சிறிய முறைசாராப் பணிக்கான அளவாக்கம் ([§7.9 முறைசாரா மற்றும் சிறு வரம்புப் பதிவுகள்](#79-informal-and-small-scope-records)), இடம் வகிப்போரின் சோதனைகள் ([§7.10 நிலைப் பதிவின் இடத்தை யார் வகிக்கலாம்](#710-who-may-hold-a-standing-record-seat)) ஆகியவற்றை இப்பகுதி கூறுகிறது. பின்னர் [§8 நிலைப் பதிவைக் கையாளுதல்](#8-handling-a-standing-record) பாதுகாப்பு தீர்மானிக்கப்பட்டதும் செய்யப்படுவதைச் சொல்கிறது.*

