<!-- locale: ta -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### கட்டுரை XIX-A: வாழ்வுச்சுழற்சி நிர்வாகமும் சூழல் பிரிப்பும்
<details>
<summary><strong><span style="color: #2563eb;">தொடர்பு</span></strong></summary>

- மேல்நிலை: கொள்கைகள்: அத்தியாயம் இரண்டு
  - [§4 பாதுகாப்பு](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [துணைமையம் 8-B §4 முழு-அமைப்பு சான்றளிப்பு மதிப்பீடு](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) வழியாக
  - [துணைமையம் 8-B §6 உரிமைத் தளமும் துறை மதிப்பீடுகளும்](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), மற்றும்
  - [அத்தியாயம் இரண்டு §20 ஒருங்கிணைந்த பயன்பாடு](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">வரையறைகள் (O · M · A · C)</span></strong></summary>

- [வகைப்பாடு-அளவிலான நிர்வாகம்](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [ஆபத்து](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [பொறுப்புக்கூறல்](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)

</details>

<br>

*எளிய சொற்களில்: ஒரு அமைப்பு எவ்வளவு முக்கியமோ, உருவாக்கப்படும், சோதிக்கப்படும், உண்மையில் பயன்படுத்தப்படும் பதிப்புகள் அவ்வளவு கடுமையாகப் பிரிக்கப்பட வேண்டும். மிக முக்கியமான அமைப்புகளுக்கு முழுமையாகத் தனித்த சூழல்களின் தொடர் தேவை. சிறிய உள்ளூர் அமைப்புகளுக்கு, தவறான மாற்றம் பங்கேற்பாளர்களின் உள்ளடக்கத்தைச் சேதப்படுத்தாத அளவு பிரிப்பு தேவை. எதுவாயினும், நேரடி பதிப்புக்கு வெளியே இயங்குவது அதன் பாதுகாப்புகளைத் தவிர்க்கப் பயன்படுத்தப்படக் கூடாது.*

இந்தக் கட்டுரை சூழல் ஒருமைப்பாட்டிற்கான குறைந்தபட்சத் தளத்தை வகுக்கிறது:

- **வகுப்பு A, வகுப்பு B, வகுப்பு C அமைப்புகள் — முழுப் பிரிப்பு:** **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*அமைப்பு வகைப்பாட்டு இயந்திரம்*) மற்றும் [துணைமையம் 8-A — அமைப்பு வகைப்பாடு](subcore_08.010_system_classification.md#subcore-8-a-system-classification)** கீழ் வகைப்படுத்தப்பட்ட இவ்வமைப்புகள் தனித்த சூழல்களில் இயங்க வேண்டும் — உதாரணமாக:
  - மேம்பாடு;
  - சோதனை;
  - முன்நிலை;
  - நேரடி பயன்பாடு ("உற்பத்தி"); மற்றும்
  - பொருத்தமான இடங்களில் முன்னோட்டச் சோதனைகள்.

  அந்தச் சூழல்களுக்கு:
  - ஒரு சூழலிலிருந்து அடுத்ததற்கு மாற்றம் எவ்வாறு செல்லும் என்பதற்கான எழுதப்பட்ட விதிகள்;
  - சூழல்களுக்கிடையிலான உண்மையான தனிமைப்படுத்தல்; மற்றும்
  - நேரடி சூழலுக்கு வெளியே இயங்குவது அதன் பாதுகாப்புகளைத் தவிர்க்க முடியாத கட்டுப்பாடுகள் இருக்க வேண்டும்.
- **வகுப்பு L அமைப்புகள் — விகிதாசாரப் பிரிப்பு:** வகுப்பு L அமைப்புக்கு தனித்த சூழல்களின் முழுத் தொடர் தேவையில்லை. இயக்குநர்கள் விதிகள், உள்ளடக்கம், அமைப்புகள், குறியீடு ஆகியவற்றை அடிக்கடி மாற்றுவது உட்பட, அதே இடத்தில் உருவாக்கவும் சோதிக்கவும் மாற்றவும்லாம். ஆனால் அவர்கள்:
  - நேரடியாகச் செயல்படுத்தும் முன் அல்லது அதே நேரத்தில், நியாயமாக முன்கூட்டியே கணிக்கக்கூடிய பங்கேற்பாளர் பாதிப்பைப் பிடிக்க ஒவ்வொரு மாற்றத்தையும் போதுமான அளவு சோதிக்க வேண்டும்;
  - தவறான அல்லது சோதனை மாற்றத்தால் அமைப்பிலுள்ள பங்கேற்பாளர்களின் தரவு, அடையாளங்கள், மதிப்புள்ள பொருட்கள் சேதமடையாமல் காக்க வேண்டும் — மீட்டெடுக்கக்கூடிய காப்புப்பிரதிகளை வைத்திருப்பது போன்ற முறையில்; மற்றும்
  - நேரடி அமைப்புக்குப் பொருந்தும் பாதுகாப்புகளைத் தவிர்க்க சோதனை அல்லது பரிசோதனைப் பதிப்பைப் பயன்படுத்தக் கூடாது.
- **வகுப்பு P அமைப்புகள்:** செல்லுபடியாகும் **வகுப்பு P** அமைப்புகள் கட்டுப்பாட்டில் இருக்கும் வரை **கட்டுரை XXIII** (*புதுமை, பரிசோதனை மற்றும் படைப்புச் சுதந்திரம்*) என்பதைக் கடைப்பிடிக்கும்.
