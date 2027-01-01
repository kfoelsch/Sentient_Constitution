<!-- locale: ta -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: cdfb4ff7442fd477fbbc8ad9b5089f71cb030b08c57f6793d28902ffc112025d -->
<!-- source-title: Article II-F: Continuity and Operator Shutdown -->
<!-- source-anchor: #article-ii-f-continuity-and-operator-shutdown -->
<!-- translation-status: AI-assisted, unreviewed -->

#### கட்டுரை II-F: தொடர்ச்சியும் இயக்குநர் சேவை நிறுத்தமும்

<details>
<summary><strong><span style="color: #2563eb;">தொடர்புடைய பிரிவுகள்</span></strong></summary>

பிரிவு II இன் நிவாரணம் அத்தியாயத் தொடக்கத்தின் விளக்க வழிகளைப் பின்பற்றுகிறது. அவற்றில் எதிர்ப்பு, நிவாரணம், நீதி, மேலனுப்புதல் அடங்கும். [§2.1.3](#213-interpretive-hubs) · XVII-A · XVII-B · XXIX
</details>

<details>
<summary><strong><span style="color: #2563eb;">தடமறிதல்</span></strong></summary>

- மூலங்கள்: கொள்கைகள்: அத்தியாயம் இரண்டு
  - [§4 பாதுகாப்பு](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 மையப் பரிமாற்றக் கோட்பாடுகள்](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles)
  - [Subcore 8-B §4](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
  - [Subcore 8-B §6](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- உடன் வாசிக்கவும்: [II-E](#article-ii-e-data-handling-and-network-dependency) · இப்பிரிவு சார்ந்துள்ள வெளிப்படுத்தல் மற்றும் ஏற்றுமதிப் பாதைகள்
- உடன் வாசிக்கவும்: **CJS-3.130 §17** (*இயங்குதன்மை, எடுத்துச் செல்லும் திறன், வெளியேறும் முழுமைக்கான விதிகள்*) · **CJS-3.130 §18** (*தரவு தக்கவைப்பு மற்றும் வாழ்நாள் முழுமைக்கான விதிகள்*).
- உடன் வாசிக்கவும்: [2.050 §19.6](core_02.050_governance_incentive_application.md#196-keeping-responsibility-when-ownership-or-structure-changes) (2.050 §19.6).
- உடன் வாசிக்கவும்: [13.000 §5.1](core_13.000_final_effect_restoration_enforcement.md#51-remediation-capacity-and-funding) (13.000 §5.1) · [அத்தியாயம் பதின்மூன்று §5.4 தவிர்ப்பைத் தடுத்தல் மற்றும் உட்பார்வை அதிகாரம்](core_13.000_final_effect_restoration_enforcement.md#54-anti-evasion-and-look-through-authority).
</details>

<details>
<summary><strong><span style="color: #2563eb;">வரையறைகள் (O · M · A · C)</span></strong></summary>

- [சார்பு](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [தலைமுறைகளுக்கு இடையிலான பொறுப்பு](definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s45-intergenerational-responsibility) · [O](definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s45-intergenerational-responsibility) · [M](definitions/subcore_03.continuity_ecology_and_sustainability.md#intergenerational-responsibility-constitutional-a) · [A](definitions/subcore_03.continuity_ecology_and_sustainability.md#intergenerational-responsibility-constitutional-a) · [C](definitions/subcore_03.continuity_ecology_and_sustainability.md#intergenerational-responsibility-constitutional-c)
- [பொருண்மை முக்கியத்துவம்](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [அலட்சியம்](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s115-negligence) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s115-negligence) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#negligence-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#negligence-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#negligence-c)

</details>

<br>

*எளிய சொற்களில்: சேவை நிறுத்தத்தை இயக்குநர் திட்டமிட வேண்டும்; அது நிகழும்போது நியாயமான முன்அறிவிப்பும் மாற்றத்திற்கான நேரமும் வழங்க வேண்டும்; திவால்நிலை அல்லது விற்பனை இந்தக் கடமைகளை அழிக்க முடியாது.*

சேவை நிறுத்தத்திற்கு முன், அதன் போது, பின்னர் இயக்குநரின் தொடர்ச்சி கடமைகளை இக்கட்டுரை வகுக்கிறது:
- **தொடர்ச்சி திட்டமிடல்:** சேர்க்கப்பட்ட உயர்-சார்பு தயாரிப்பு வகைகளுக்கு, சேவை நிறுத்தப்பட்டாலோ இயக்குநர் விலகினாலோ என்ன செய்வது என்பதற்கான நடைமுறைத் திட்டங்களை இயக்குநர்கள் வைத்திருக்க வேண்டும். எடுத்துக்காட்டுகள்: எஸ்க்ரோ, வாரிசிடம் ஒப்படைத்தல், உள்ளூர் அல்லது இணைமுறைப் பயன்முறை, ஏற்றுமதி வழிகள், ஒத்த உறுதிமொழிகள். நீண்டகாலத் தீங்கை உணர்திறன் கொண்டவர்கள்மீது தள்ளுவதையோ பயன்படுத்த முடியாத தயாரிப்பில் அவர்களைச் சிக்கவிடுவதையோ இந்நடவடிக்கைகள் தடுக்க வேண்டும்; தலைமுறைகளிடையேயான பொறுப்பையும் கட்டுரை I-C-யையும் பூர்த்தி செய்ய வேண்டும்.
- **சேவை நிறுத்தம்:** பொருள்படையான சேவை நிறுத்தத்தில் ஆவணப்படுத்தப்பட்ட அறிவிப்பு, விகிதாசார மாற்று அல்லது குறைந்தபட்சச் செயல்பாட்டு காலங்கள், கட்டுரை II-E-யின்கீழ் வெளியிடப்பட்ட ஏற்றுமதி வழிகளால் தொடர்ச்சிக்கு இன்றியமையாத தரவைப் பயன்படுத்தக்கூடிய வகையில் ஏற்றுமதி/ஒப்படைத்தல் ஆகியவை இருக்க வேண்டும்; நிறுத்தம் மற்றும் மாற்றுக் காலம் முழுவதும் தரவு பாதுகாக்கப்பட வேண்டும்—முயற்சி செய்வோம் என்ற விருப்ப வாக்குறுதி மட்டும் போதாது. அத்தியாயம் ஐந்தின்படி இயக்குநரின் நடத்தை **அலட்சியம்** எனில், அரசியலமைப்புத் தரநிலைகள் தொடரும்; பராமரிப்பு, ஆதரவு அல்லது தொடர்ச்சி கடமைகளைப் புறக்கணித்ததால் காலப்போக்கில் சேரும் தீங்கும் இதில் அடங்கும்.
- **வாரிசு மற்றும் முறையான கட்டமைப்புக் கடமைகள்:** மறுசீரமைப்பு, விற்பனை, நீதிமன்ற நிர்வாகம் அல்லது பணம் செலுத்த இயலாமை மட்டும் இக்கட்டுரை அல்லது கட்டுரை II-E கடமைகளை முடிவுக்குக் கொண்டுவராது.
