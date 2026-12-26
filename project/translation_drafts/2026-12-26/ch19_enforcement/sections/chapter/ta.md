<!-- locale: ta -->
<!-- source-file-sha256: f01085193e361d5624cd392d6560d6282795cee2116d9dce1195eef12acc3a4f -->
<!-- canonical-section-sha256: 690c8f9249fd5430cff8c282cd9ff3e61ee8f47e55725160121a81b9f8605cc6 -->
<!-- source-title: CHAPTER NINETEEN: ENFORCEMENT -->
<!-- source-anchor: #chapter-nineteen-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="chapter-nineteen-enforcement"></a>
# பத்தொன்பதாம் அத்தியாயம்: அமலாக்கம்
<details>
<summary><strong><span style="color: #2563eb;">உரையின் இடம் (கட்டுப்படுத்தாதது): கோப்பு அமைப்பும் வாசிப்பு விதிகளும்</span></strong></summary>

> இக்கோப்பு **உணர்வுள்ள உயிர்களின் அரசமைப்பின் பகுதி**, மீதமுள்ள முதன்மை உரையுடன் ஒன்றாக வாசிக்கும்போது மட்டுமே **கட்டுப்படுத்தும்**. இதில் **பத்தொன்பதாம் அத்தியாயம்** (*அமலாக்கம்*) உள்ளது. நிலைத் தீர்மானச் செயல்முறை, மன்றங்கள், சான்றளிப்பு உருவாக்கும் [binding orders](definitions/accountability_and_redress.md#defa-s14-binding-order) எவ்வாறு, யாரால் நிறைவேற்றப்படுகின்றன, தவிர்ப்பதும் தாமதிப்பதும் எவ்வாறு தடுக்கப்படுகின்றன என்பதை இது கூறுகிறது. யார் முடிவெடுப்பர் எனக் கூறும் [Chapter Sixteen Standards, Routing, and Forum Cases](core_16.000_forum.md#chapter-sixteen-standards-routing-and-forum-cases), [Chapter Seventeen Forum Families, Escalation, Timely Resolution, and Support](core_17.000_forum_families_escalation_timeliness_support.md#chapter-seventeen-forum-families-escalation-timely-resolution-and-support) ஆகியவற்றுக்குப் பின், சிறப்பு விதிகளைச் சேர்க்கும் [Subcore 19-A — Special Enforcement](subcore_19.010_special_enforcement.md#subcore-19-a-special-enforcement) மற்றும் அமலாக்க அதிகாரத்தை ஆளும் [Chapter Twenty Governance](core_20.000_governance.md#chapter-twenty-constitutional-contract-legitimacy-authorization-and-stewardship) ஆகியவற்றுக்கு முன் இதை வாசிக்க வேண்டும். அத்தியாய எண்களும் குறுக்குச் சுட்டிகளும் `tools/architecture/chapter_numbers.json` பதிவேட்டுடன் பொருந்துகின்றன.
>
> - **அரசமைப்புச் சார் பொருள்:** ஆணை எவ்வாறு உண்மையாகிறது, யார் எப்போது நிறைவேற்றுவர், தவிர்த்தல், தாமதம், மௌனமாகக் கைவிடுதல் ஆகியவற்றை எது தடுக்கிறது.
> - **விதிகளை இடமாற்றாத நெறி:** ஆணைகள் எவ்வாறு பெறப்படுகின்றன, தகராறுகளை யார் தீர்ப்பர் என்பவற்றை இவ்வத்தியாயம் மீண்டும் கூறாது. அவற்றை உருவாக்கும் அத்தியாயங்கள் தம் விதிகளை வைத்திருக்கின்றன, இவ்வத்தியாயத்தின் வரம்பை [§1](#1-purpose-role-and-scope) கூறுகிறது.

</details>

<details>
<summary><strong><span style="color: #2563eb;">தடம்</span></strong></summary>

- மேல்நிலை:
  - **நிலையும் விளைவுகளும்:**
    - [Subcore 10-F — Standing Integration — Question 3: What Follows](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (*விளைவை உருவாக்கும் முடிவு வரிசை*);
    - [Chapter Twelve §4](core_12.000_violation_consequences.md#4-lock-design-and-enforcement) (12.000 §4) (*கட்டுப்பாட்டு வடிவமைப்பும் அமலாக்கமும்*);
    - [Chapter Thirteen](core_13.000_final_effect_restoration_enforcement.md#chapter-thirteen-final-standing-effect-restoration-and-enforcement) (13.000) (*இறுதி நிலை விளைவும் §5 அமலாக்க யதார்த்தமும் நிவாரண அமைப்புகளும்*).
  - **தவறான நடத்தை மற்றும் மன்றங்கள்:**
    - [Subcore 14-A §6](subcore_14.010_misconduct_pattern_applications.md#6-shielding-misconduct-and-failing-to-enforce) (*தவறான நடத்தையை மறைத்தலும் அமலாக்கத் தவறும்*);
    - [Chapter Sixteen](core_16.000_forum.md#chapter-sixteen-standards-routing-and-forum-cases) (16.000) (*மன்றங்களும் அதிகாரவரம்பும்*).
- இக்கோப்பு நோக்கமும் காரணமும் (§§1–2), ஆணைகளும் அவற்றை நிறைவேற்றுவோரும் (§§3–4), காலவரம்பும் தவிர்த்தலும் (§§5–6), நிறைவேற்ற வரம்புகளும் (§7), சிறப்பு அமலாக்கத்துக்கு அனுப்புதலும் (§8) ஆகியவற்றைக் கொண்டுள்ளது.
- கீழ்நிலை:
  - **அமலாக்கத் துணைக்கூறுகள்:**
    - [Subcore 19-A — Special Enforcement](subcore_19.010_special_enforcement.md#subcore-19-a-special-enforcement) (S19-A);
    - [Subcore 19-B — Special Enforcement Procedure](subcore_19.020_special_enforcement_procedure.md#subcore-19-b-special-enforcement-procedure) (S19-B);
    - [Subcore 19-C — Domestic Violence and Coercive Control](subcore_19.030_domestic_violence_and_coercive_control.md#subcore-19-c-domestic-violence-and-coercive-control);
    - [Subcore 19-D — Safeguards for Those at Risk of Violence and Survivors](subcore_19.040_violence_risk_and_survivor_safeguards.md#subcore-19-d-safeguards-for-those-at-risk-of-violence-and-survivors).
  - **பொதுப் பாதுகாப்புகள்:** [Subcore 19-E — Trauma-Informed Participation, Safe Contact, and Data Protection](subcore_19.050_trauma_informed_participation_safe_contact_and_data_protection.md#subcore-19-e-trauma-informed-participation-safe-contact-and-data-protection).
  - **விதிவிலக்கு அதிகாரங்கள்:** [Subcore 19-F — Exceptional Powers Oversight](subcore_19.060_exceptional_powers_oversight.md#subcore-19-f-exceptional-powers-oversight) மற்றும் [Subcore 19-G — Defense](subcore_19.070_defense.md#subcore-19-g-defense).
  - **தவிர்ப்பு எதிர்ப்பு:** [Chapter Twenty-One §5](core_21.000_non_regression.md#5-anti-evasion-clause) (21.000 §5) (*இவ்வத்தியாயம் குறுக்கக்கூடாத தவிர்ப்பு எதிர்ப்புப் பிரிவு*).
- உடன் வாசிக்கவும்:
  - **பிரிப்பும் உரிமை வரம்புகளும்:**
    - [Chapter Six](core_06.000_functional_independence_separation_of_duties.md#chapter-six-functional-independence-and-separation-of-duties) (6.000) (*தீர்ப்பவர்களுக்கும் நிறைவேற்றுவோருக்கும் இடையிலான பிரிப்பு*);
    - [Chapter Four §2.1](core_04.000_rights_part_a.md#21-practical-enforcement) (4.000 §2.1) (*உரிமை அடிப்படை வரம்பின் நடைமுறை அமலாக்கம்*);
    - [Article XVII-B: Right to Redress and Remedy](core_04.030_rights_part_d.md#article-xvii-b-right-to-redress-and-remedy).
  - **பொது அலுவலகங்களும் மதிப்பீட்டு நெறிகளும்:**
    - [Subcore 7-L — Public Remedy and Restoration Office](subcore_07.120_public_remedy_and_restoration_office.md#subcore-7-l-public-remedy-and-restoration-office) (*ஆணைக்குப் பிந்தைய நிவாரண நிர்வாகமும் தவறுகளை அமலாக்கத்துக்கு அனுப்புதலும்*);
    - [Subcore 3-C §3](subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (*அமலாக்கம் என்பதன் வேறு பயன்பாடு, 3-A முதல் 3-C வரையிலான மதிப்பீட்டு நெறிகளின் ஒரே வழி, ஆணைகளை நிறைவேற்றுதல் அல்ல*).
</details>

<br>

**[binding orders](definitions/accountability_and_redress.md#defa-s14-binding-order) எவ்வாறு நிறைவேற்றப்படுகின்றன**, யார், எவ்வளவு நேரத்தில் செய்யலாம், தவிர்ப்பையும் தாமதத்தையும் தடுக்கும் பாதுகாப்புகள் என்ன என்பதற்கான அரசமைப்பு விதியைப் பத்தொன்பதாம் அத்தியாயம் கொண்டுள்ளது.
