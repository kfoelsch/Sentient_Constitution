<!-- locale: ta -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### கட்டுரை II-E: தரவு கையாளலும் வலைப்பின்னல் சார்பும்

<details>
<summary><strong><span style="color: #2563eb;">தடம்</span></strong></summary>

- மேல்நிலை: கொள்கைகள்: இரண்டாம் அத்தியாயம்
  - [§4 பாதுகாப்பு](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 முக்கிய சமநிலைக் கொள்கைகள்](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles),
  - [துணைக்கரு 8-B §4 முழு அமைப்புச் சான்றளிப்பு மதிப்பீடு](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) வழியாக
  - [துணைக்கரு 8-B §6 உரிமைத் தளமும் துறை மதிப்பீடுகளும்](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- இதனுடன் வாசிக்கவும்: [உறுப்புரை XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*எடுத்துச் செல்லும் உரிமைகள்*).
- இதனுடன் வாசிக்கவும்: **[துணைக்கரு 4-A — தரவு வகைகள்](subcore_04.010_data_types.md#subcore-4-a-data-types)**, குறிப்பாக [துணைக்கரு 4-B §7.2 தொடர்ச்சிக்கு இன்றியமையாத சேகரிப்பும் ஏற்றுமதித் திறனும்](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); அமைப்பின் தரவு வகைப் பதிவு இதன்படி பராமரிக்கப்படுகிறது [CS-4.305 §8 அமைப்பின் தரவு வகைப் பதிவின் ஆளுகை](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- இதனுடன் வாசிக்கவும்: **CJS-3.130 §17** (*இயங்கிணக்கம், எடுத்துச் செல்லும் திறன் மற்றும் வெளியேற்ற ஒருமைப்பாட்டின் விதிகள்*) · **CJS-3.130 §18** (*தரவு தக்கவைப்பு மற்றும் வாழ்க்கைச்சுழற்சி ஒருமைப்பாட்டு விதிகள்*).
- இதனுடன் வாசிக்கவும்: [உறுப்புரை IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*அனுபவ மற்றும் பெறப்பட்ட தரவு உரிமைகள்*) — தரவு உரிமையும் அதே தரவில் பிற உணர்வுடையோரின் பங்குகளும்.
- இதனுடன் வாசிக்கவும்: **உறுப்புரை XVIII** (*தணிக்கை, வெளிப்படைத்தன்மை மற்றும் சுயாதீன சரிபார்ப்பு*) · [ஆதாரப் பாதுகாப்பு](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — நீக்கத்தால் செல்லாததாக்கக் கூடாத பதிவுகள்.
- இதனுடன் வாசிக்கவும்: **உறுப்புரை XXXIII-A** (*படிப்படியான ஏற்பும் உரிமைத் தளத்தின் தொடர்ச்சியும்*) ([உணர்வுடையவராக இருக்கக்கூடியோருக்கு நீக்கத்தைவிடப் பாதுகாத்தல்](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">வரையறைகள் (O · M · A · C)</span></strong></summary>

- [சார்பு](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [முக்கியத்துவம்](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [தேவை](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [தனியுரிமை (தகவல் சார்ந்தது)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [ஒப்புதல்](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*உங்களைப் பற்றிய தரவைச் சேகரிக்கும் எந்தப் பொருளும் எதை, ஏன் சேகரிக்கிறது, எப்படி நீக்குவது எனத் தெரிவிக்க வேண்டும். பிறரைப் பாதுகாக்கவோ பொறுப்புக்கூறச் செய்யவோ பதிவுகள் தேவைப்படும் இடங்களைத் தவிர, கோரும்போது நீக்க வேண்டும். செயல்பட இயக்குநரின் சேவையகங்கள் தேவைப்பட்டால் அதை முன்கூட்டியே தெரிவித்து உங்கள் தரவைச் சிக்கவைக்கக் கூடாது.*

இப்பிரிவு பொருள் தரவு கையாளுதல், சேகரிப்பு அறிவிப்பு, நீக்குதல் மற்றும் வலையமைப்புச் சார்புக்கான குறைந்தபட்சங்களை வகுக்கிறது.

- **தரவு கையாளுதல்:** இப்பிரிவின்படி [துணைக்கரு 4-A — தரவு வகைகள்](subcore_04.010_data_types.md#subcore-4-a-data-types) கோருவதுபோல் இயக்குநர்கள் தரவை வகைப்படுத்திக் கையாள வேண்டும். இதில் அடங்குவன:
  - [துணைக்கரு 4-B §7.3 சேகரிப்பு அறிவிப்பும் நீக்குதலும்](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion) உள்ள விதிகளும்,
  - [துணைக்கரு 4-B §7.2 தொடர்ச்சிக்கு இன்றியமையாத சேகரிப்பும் ஏற்றுமதித் திறனும்](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability) உள்ள ஏற்றுமதி விதிகளும்.

- **தரவு சேகரிப்பு அறிவிப்பு:** உணர்திறன் கொண்டவர்களைப் பற்றிய தரவைச் சேகரிக்கும், ஊகிக்கும் அல்லது அனுப்பும் எந்தவொரு தயாரிப்பு, சாதனம், சேவையின் உற்பத்தியாளர்களும் இயக்குநர்களும் சேகரிப்பு தொடங்குவதற்கு முன் எளிதில் கண்டறிந்து புரிந்துகொள்ளக்கூடிய வடிவில் தெரிவிக்க வேண்டும்: எந்தத் தரவு சேகரிக்கப்படுகிறது/ஊகிக்கப்படுகிறது; ஒவ்வொரு வகையின் நோக்கம்; பெறுபவர்கள்; சேமிக்கும் காலம்; அதைப் பார்ப்பது மற்றும் நீக்கக் கோருவது எப்படி. அறிவிப்பின் விரிவான தன்மை பொருள்தன்மை மற்றும் தரவின் உணர்திறனைப் பொறுத்தது; தரவு சேகரிக்கும் தயாரிப்புக்கு விலக்கு இல்லை. வெளியிடாத நோக்கத்திற்குத் தரவைப் பயன்படுத்தக்கூடாது. புதிய நோக்கத்திற்கு முன் புதிய அறிவிப்பும், ஒப்புதல் தேவைப்படும் இடத்தில் புதிய ஒப்புதலும் வேண்டும்.

- **அழிக்கும் உரிமை:** உணர்வுள்ளவர்கள் தங்களைப் பற்றிய தரவை—அதிலிருந்து பெறப்பட்ட அல்லது ஊகிக்கப்பட்ட தரவையும் சேர்த்து—அழிக்கக் கோரலாம். கோரிக்கை வந்ததும் இயக்குநர்:
  - அறிவிக்கப்பட்ட காலத்திற்குள் தரவை நீக்க வேண்டும்:
    - **உச்ச வரம்பு:** இயக்குநர் அல்லது அமைப்பின் வகை எதுவாயினும், [பதினாறாம் அத்தியாயம் §5 உரிய நேரத் தீர்வு, முக்கியத்துவ நிலைகள் மற்றும் தாமதத் தடுப்பு ஒழுங்கு](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*அவசர வகைப்பாடும் கால அளவுகோலும்*) என்பதிலுள்ள B நிலையின் வெளிவரம்பான **14 நாட்களுக்குள்** நீக்க வேண்டும். இது உச்ச வரம்பு, இலக்கு அல்ல;
    - **தீங்கு தொடர்ந்தால் விரைவாக:** A அல்லது B நிலை விவகாரத்தில் தரவு தொடர்ந்து இருப்பதே தீங்கு விளைவித்தால், அதற்குரிய நிலையின் பெறுதல் இலக்கு பொருந்தும்;
    - **தக்கவைப்பு:** சட்டபூர்வத் தக்கவைப்பு தரவை உள்ளடக்கினாலோ தரவு இன்னும் திறந்துள்ள விவகாரத்துடன் தொடர்புடையதாக இருந்தாலோ, நீக்கக் காலம் நின்று, தக்கவைப்பு முடிந்ததும் அல்லது விவகாரம் மூடப்பட்டதும் நின்ற இடத்திலிருந்து தொடரும். உரிய நிலையின் பெறுதல் இலக்குக்குள் இயக்குநர் விண்ணப்பதாரருக்கு இடைநிறுத்தத்தையும் காரணத்தையும் தெரிவிக்க வேண்டும்.
- தரவைப் பகிர்ந்த அனைவருக்கும் கோரிக்கையை அனுப்ப வேண்டும்; மற்றும்
- என்ன அழிக்கப்பட்டது என்பதை உறுதிப்படுத்த வேண்டும்.

அழித்தல் உண்மையானதாக இருக்க வேண்டும்: தரவை மறைத்தல், குறியிடுதல் அல்லது இடைநிறுத்துதல், அது இன்னும் பயன்படுத்தக்கூடியதாக இருந்தால், அழித்தல் அல்ல. தொழில்நுட்ப ரீதியாக முழுமையாக அழிக்க முடியாவிட்டால், தரவு மீளமுடியாத வகையில் அடையாளநீக்கம் செய்யப்பட வேண்டும்.

**தேவை** பின்வரும் காரணங்களில் ஒன்றிற்காக அவசியப்படுத்தினால் மட்டுமே இயக்குநர் தரவை வைத்திருக்கலாம்:
- **கட்டுரை XVIII** (*தணிக்கை, வெளிப்படைத்தன்மை மற்றும் சுயாதீன சரிபார்ப்பு*) மற்றும் [சான்றுப் பாதுகாப்பு](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) கீழ் சான்றுப் பாதுகாப்பு, தணிக்கை அல்லது சட்டபூர்வத் தடை;
- **கட்டுரை IX-B** (*அனுபவ மற்றும் வழிபிறந்த தரவு உரிமைகள்*) கீழ் அதே தரவில் மற்றொரு உணர்வுள்ளவரின் சொந்த உரிமைகள்;
- இந்த அரசியலமைப்பு வைத்திருக்கக் கோரும் அதிகாரப்பூர்வ பதிவுகள், எடுத்துக்காட்டாக [செயல் பதிவுகள்](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record), [நிலையான பதிவுகள்](definitions/subcore_03.accountability_standing.md#defa312-standing-record), மற்றும் [பண்பளிப்பு ஒருமைப்பாட்டிற்கு](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity) தேவையான பதிவுகள்;
- நம்பத்தகுந்த உணர்திறன் குறியீடு பதிவில் இருக்கும்போது **கட்டுரை XXXIII-A** (*கட்டப்படியான ஏற்பும் உரிமைத் தளத் தொடர்ச்சியும்*) கீழ் பாதுகாப்புக் கடமைகள்; அல்லது
- உணர்வுள்ளவர் இன்னும் விரும்பும் தயாரிப்பு செயல்பாடு, ஆனால் தொடரும் **ஒப்புதல்** இருந்தால் மட்டுமே தரவை வைத்திருக்கலாம். அழிப்பு கோரிக்கை அதில் உள்ளடங்கிய தரவுக்கான ஒப்புதலைத் திரும்பப் பெறுகிறது.

வைத்திருக்கும் தரவு அந்தக் காரணத்திற்குத் தேவையான அளவுக்குள் மட்டுப்படுத்தப்பட வேண்டும்; வேறு எதற்கும் பயன்படுத்தக்கூடாது. என்ன வைத்திருக்கப்படுகிறது, ஏன், எவ்வளவு காலம் என்பதை உணர்வுள்ளவருக்குத் தெரிவிக்க வேண்டும்; அவர் **கட்டுரை XVII-A** (*நம்பகத்தன்மை மற்றும் நம்பிக்கையின் அடித்தளம்*) கீழ் முடிவை எதிர்க்கலாம்.

- **வலையமைப்பு சார்பு:** சட்டபூர்வமான அடிப்படைப் பயன்பாடு இயக்குநர் கட்டுப்பாட்டிலுள்ள வலையமைப்புச் சேவைகளைச் சார்ந்த தயாரிப்புகளுக்கு, பொருள்படக் கட்டுப்படுத்தும் உறுதிமொழிக்கு முன், பொருள்தன்மை மற்றும் சார்புக்கு ஏற்ப தெரிவிக்க வேண்டும்: எதற்கு இயக்குநரின் தொடர்ந்த அணுகல் தேவை; சேவை முடிந்தால் எது குறையும் அல்லது செயலிழக்கும்; தரவு இருக்கும் இடம்; கிடைக்கும் எடுத்துச் செல்லும் வசதி; தொடர்ச்சி நடவடிக்கைகள். தொடர்ச்சிக்கு முக்கியமான தரவை வெளியிட்ட பாதைகளால் ஏற்றுமதி, இடமாற்றம், மாற்றம் செய்ய முடியாத வடிவில் சேகரிக்கவோ வைத்திருக்கவோ கூடாது. அவசியம் ரகசியம், பாதுகாப்பு அல்லது சட்டபூர்வ மறைப்பைத் தேவைப்படுத்தினால் விதிவிலக்கு உண்டு; அப்போது வரம்பு, அதன் அளவு, சட்டபூர்வ மாற்று ஏற்றுமதிப் பாதை ஆகியவற்றை உறுதிமொழிக்கு முன் தெரிவிக்க வேண்டும்.
