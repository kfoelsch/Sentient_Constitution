<!-- locale: ta -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: de5c8d6c06d1adf34dd77dc965d87dbcea1750654c94f3b8dbeea098534860fb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### கட்டுரை XX-B: சிக்கல்தன்மைத் தணிக்கை மற்றும் தொகுதிமயமாக்கல் தேவைகள்
<details>
<summary><strong><span style="color: #2563eb;">தடமறிதல்</span></strong></summary>

- மேல்நிலை: கொள்கைகள்: இரண்டாம் அத்தியாயம்
  - [§4 பாதுகாப்பு](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [துணைமையம் 8-B §4 முழு-அமைப்பு சான்றளிப்பு மதிப்பீடு](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) வழியாக
  - [துணைமையம் 8-B §6 உரிமை-அடித்தளம் மற்றும் துறை மதிப்பீடுகள்](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), மேலும்
  - [இரண்டாம் அத்தியாயம் §17.5 தொகுதி கட்டமைப்பு மற்றும் சார்பு ஒழுங்கு](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) (2.050 §17.5), மற்றும்
  - [இரண்டாம் அத்தியாயம் §20 ஒருங்கிணைந்த பயன்பாடு](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">வரையறைகள் (O · M · A · C)</span></strong></summary>

- [தணிக்கைத்திறன்](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [சார்பு](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [அமைப்பு எல்லை ஒருமைப்பாடு](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-c)
</details>

<strong><span style="color: #2563eb;">செயலாக்கம்:</span></strong> [புரிந்துகொள்ளத்தன்மை மற்றும் சிக்கல்தன்மை பொறுப்பாட்சி](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship).

*எளிய சொற்களில்: தொழில்நுட்ப, நிறுவன, ஒப்பந்த அல்லது நடைமுறை அடுக்குகளைப் பயன்படுத்தி தணிக்கை, எதிர்ப்பு அல்லது திருத்தத்துக்கு தடையாக சிக்கல்தன்மையைப் பயன்படுத்தக் கூடாது.*

இந்தக் கட்டுரை சிக்கல்தன்மைத் தணிக்கை, தொகுதிமயமாக்கல், அடுக்கு தடுப்பு மற்றும் நெறிமுறை ஒத்திசைவுக்கான அடித்தள விதிகளை நிறுவுகிறது:

- **சிக்கல்தன்மைத் தணிக்கையும் தொகுதிமயமாக்கலும்:** முக்கியமான அமைப்புகள் பின்வருவனவற்றை சுயாதீனமாக மதிப்பிட ஆதரிக்க வேண்டும்:
  - சிக்கல்தன்மை;
  - சார்புகளின் பிணைப்பு;
  - தோல்வி முறைகள்;
  - பொறுப்பு அல்லது கண்காணிக்கத்தன்மை ஒப்படைக்கப்படும் எல்லைகள்.
- **தொகுதி கட்டமைப்பு:** முக்கியமான அமைப்புகள், அவற்றின் கூறுகள், ஒவ்வொரு கூறின் பொறுப்புகள், கூறுகளுக்கிடையிலான சார்புகள் ஆகியவற்றைத் தனித்தனியாக அடையாளம் கண்டு ஆய்வு செய்யக்கூடிய வகையில் **கட்டாயம்** அமைக்கப்பட வேண்டும். சார்புகள் இடைமுகங்களில் அறிவிக்கப்பட வேண்டும்; செயல்பாட்டுக்குத் தேவையான அளவை மீறக் கூடாது; தணிக்கை செய்யப்படும் அதே எல்லைகளுடன் வரைபடமிடப்பட வேண்டும். ஒவ்வொரு உள் எல்லையிலும் பொறுப்பும் கண்காணிக்கத்தன்மையும் காக்கப்பட வேண்டும். பொறுப்பை மறைக்கும் அல்லது முழு-அமைப்பு தணிக்கையைத் தோற்கடிக்கும் தொகுதி அமைப்பு, அடுத்த விதியின் கீழ் அடுக்கு தடுப்பை மீறுவதாகும்; இந்தத் தேவையை நிறைவேற்றாது.
- **அடுக்கு தடுப்பு:** தொழில்நுட்ப, நிறுவன, ஒப்பந்த அல்லது நடைமுறை அடுக்குகள் மூலம் தணிக்கை, எதிர்ப்பு அல்லது திருத்தத்தைத் தோற்கடிக்க சிக்கல்தன்மையைப் பயன்படுத்தக் கூடாது. இது [இரண்டாம் அத்தியாயம் §5.2.4 (*தோல்வியாகச் சிக்கலாக்கும் ஒழுங்கு*)](core_02.000_values_principles.md#524-complexity-as-defeat-discipline) என்ற கொள்கை-நிலை ஒழுங்குக்கான உரிமை-அடித்தளமாகும்.
- **நெறிமுறை ஒத்திசைவு:** மதிப்பீடு பின்வருவனவற்றுடன் ஒத்திருக்க வேண்டும்:
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*புரிந்துகொள்ளத்தன்மை மற்றும் சிக்கல்தன்மை பொறுப்பாட்சி*) — *Comprehensibility and complexity stewardship***;
  - ஏற்றுக்கொள்ளப்பட்ட விளக்கக்காட்சி மற்றும் கட்டமைப்பு செயலாக்கத் தேவைகள்.

  CS-4.315 (*புரிந்துகொள்ளத்தன்மை மற்றும் சிக்கல்தன்மை பொறுப்பாட்சி*) மற்றும் இணைக்கப்பட்ட செயலாக்கம் முரண்பட்டால், [முழுமையான பாதுகாப்பு விளைவு](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i8-fullest-protective-effect) கொண்ட பொருந்தக்கூடிய தேவை மேலோங்கும்.
