<!-- locale: ta -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: f7393408e3393d210dc9575f56d7a3cfc955af67c53c8843609be3ec356517af -->
<!-- source-title: 8. Handling a Standing Record -->
<!-- source-anchor: #8-handling-a-standing-record -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="8-handling-a-standing-record"></a>

### 8. நிலைப் பதிவைக் கையாளுதல்

<details>
<summary><strong><span style="color: #2563eb;">தடமறிதல்</span></strong></summary>

- மேல்நிலை:
  - **இக்கோப்பு:**
    - [§7](#7-record-custody-and-opening-authority) (*ஒவ்வொரு இருக்கையையும் யார் வகிக்கிறார்கள், யார் விலக்கப்படுகிறார்கள்*);
    - [§4.2](#42-silence-is-the-default) (*சரிபார்க்கப்பட்ட தூண்டுதல்; பொருளுக்கான அறிவிப்பு*);
    - [§6.1](#61-minimum-record-contents) (*குறைந்தபட்ச உள்ளடக்கம்; மதிப்பாய்வு நிலை*);
    - [§6.4](#64-versioning) (*பதிப்பாக்கம்*);
  - **சான்றுகள்:**
    - [சான்றுப் பாதுகாப்பு](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*சான்றுக்கான காவல் சங்கிலி*).
- நான்மத்தின் உறுப்பு(கள்): **பொறுப்புக்கூறல்** (ஒவ்வொரு பதிவுக்கும் பெயரிடப்பட்ட செயற்பாட்டாளர் பதிலளிக்கிறார்); **மேற்பார்வை** (எந்தத் தரப்பும் தன் சொந்தக் கோரிக்கையைச் சரிபார்க்காது). முதன்மை நோக்கம்(கள்): **செழிப்பு** மற்றும் **தொடர்ச்சி**.
- இதனுடன் படிக்கவும்:
  - **சான்றுகளும் நன்னம்பிக்கையும்:**
    - [துணைப்பிரிவு 3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C §7) (*பதிவாளர் மற்றும் தரப்புக் கூற்றுகளுக்குச் சரிபார்ப்பு இடம் பயன்படுத்தும் சான்றுத் தரம்*)
    - [நல்ல நம்பிக்கை](definitions/subcore_03.oversight_truth_and_publication.md#defa-i4-good-faith) (*வெளிப்படைத்தன்மைக்கான முன்னூகம்; துல்லியத்திற்கானதல்ல*);
  - **முறையீடு:**
    - [சவால் செய்யக்கூடிய தன்மை](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) மற்றும்
    - [உறுப்புரை XVII-A](core_04.030_rights_part_d.md#article-xvii-a-reliability-and-trustworthiness-baseline) (*பதிவில் எழுப்பிய முறையீடு எந்தத் தாக்கலுக்கும் முன் பதிவு செய்யப்பட்டு அனுப்பப்படும்*)
    - [பதினைந்தாம் அத்தியாயம் §5](core_15.000_forum.md#5-forum-cases-intakes-seats-records-and-contests) (15.000 §5) (*மன்றத்தை அடைந்த பதிவுகளின் முறையீடுகள்*)
  - **காலமும் பிரதிகளும்:**
    - [பதினாறாம் அத்தியாயம் §5](core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*காப்பால் நீட்டிக்க முடியாத அடுக்குக் காலங்கள்*) மற்றும்
    - [உறுப்புரை XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*இயங்கிணைவு, எடுத்துச் செல்லும் திறன், வெளியேற்ற ஒருமைப்பாடு*) (*ஒருவரின் பதிவுப் பிரதியில் விடக்கூடியவை*)
    - [உறுப்புரை XXX-C](core_04.050_rights_part_f.md#article-xxx-c-timely-resolution-and-anti-delay-floor) (*காலத்தே தீர்வும் தாமதத் தடைக் குறைந்தபட்சமும்*); மற்றும்
    - [துணைப்பிரிவு 16-D §4 தக்கவைப்பு வகுப்புகளும் உடல் காப்பும்](subcore_16.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) (*இன்றியமையாத பதிவுகளும் அவற்றின் உடல் பிரதிகள் உள்ள இடங்களும்*)
- கீழ்நிலைச் சுட்டிகள்: [துணைப்பிரிவு 10-D §3 கேள்வி 2 §7 மற்றும் இப்பகுதியில் உள்ளிடப்பட்ட பதிவுகளை மட்டுமே அளவிடுகிறது](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [துணைப்பிரிவு 10-F நிலை ஒருங்கிணைப்பு](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*கேள்வி 3 விளைவுகள் பெயரிடப்பட்ட பதிவைச் சென்றடைகின்றன*).

</details>

<br>

*எளிமையாக, காப்பு தீர்மானிக்கப்பட்டதும் நிலைப் பதிவை வைத்துள்ள உயிர்களும் அலுவலகங்களும் ஐந்து விதிகளின்படி கையாளுகின்றனர். முந்தைய பதிவாளரின் கூற்று எடைமதிக்க வேண்டிய சான்று ([§8.1 பதிவாளர் கூற்றுகள் உள்ளீடுகள்](#81-recorder-statements-are-inputs)). ஒவ்வொரு மாற்றமும் யார், எந்த அதிகாரத்தில், யார் கோரிக்கையில் செய்தார் எனப் பெயரிடுகிறது ([§8.2 பெயரிடப்பட்ட உள்ளீடு](#82-attributed-entry)). முறையீடு வந்த நாளே பதிவு செய்யப்பட்டு அனுப்பப்படுகிறது ([§8.3 நிலைப் பதிவில் பெறப்பட்ட முறையீடு](#83-challenge-received-on-the-standing-record)). காப்புக் கேள்வி காத்திருப்பதற்குக் காரணமல்ல, காப்பது உரிமை கொண்டாடுவதுமல்ல ([§8.4 காப்பு என்பது தாமதமோ உரிமையோ அல்ல](#84-custody-is-not-delay-and-custody-is-not-ownership)). உயர்ந்த இடப் பதிவுகளுக்குப் பல பகுதிகளில் உடல் காப்புப் பிரதிகள் உள்ளன. எவரும் தம் பதிவின் சான்றளிக்கப்பட்ட உடல் பிரதியைச் செலவில் கோரலாம் ([§8.5 உடல் காப்புப் பிரதிகளும் சான்றளிக்கப்பட்ட பிரதிகளும்](#85-physical-backup-and-certified-copies)).*

