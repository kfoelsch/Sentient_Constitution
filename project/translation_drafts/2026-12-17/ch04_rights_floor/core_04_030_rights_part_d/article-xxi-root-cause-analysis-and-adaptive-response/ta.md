<!-- locale: ta -->
<!-- source-file-sha256: a21ef7070b1a46eb48e5e93895cafbffe813b077914593b6b1a5cb8d10877cb5 -->
<!-- canonical-section-sha256: 309c811a755c5ec4dc26a4ba3e04c40417e4612ef675a91a025ef14b3e7664c8 -->
<!-- source-title: Article XXI: Root Cause Analysis and Adaptive Response -->
<!-- source-anchor: #article-xxi-root-cause-analysis-and-adaptive-response -->
<!-- translation-status: AI-assisted, unreviewed -->

### கட்டுரை XXI: மூலக் காரணப் பகுப்பாய்வும் தழுவல் பதிலும்

<details>
<summary><strong><span style="color: #2563eb;">தடம்</span></strong></summary>

- **சான்றும் சவாலும்:** **கட்டுரை XVIII** (*தணிக்கை, வெளிப்படைத்தன்மை, சுயாதீன சரிபார்ப்பு*), **கட்டுரை XVII-A** (*நம்பகத்தன்மை மற்றும் நம்பிக்கைத்தன்மை அடித்தளம்*) — மூலக் காரணப் பதிவுகள் அந்த அடித்தளங்களைக் குறுக்காமல் தணிக்கை மற்றும் எதிர்வாதத்திற்குத் திறந்திருக்க வேண்டும்.
- **வாழ்க்கைச்சுழற்சியும் மீட்பும்:** **கட்டுரை XIX** (*அமைப்பு வாழ்க்கைச்சுழற்சி, சூழல்கள், மீள்தன்மை*) — இந்தக் கட்டுரையின் மீள்தன்மை விருப்பத்துடன் பொருந்துமாறு, மூலக் காரணப் பகுப்பாய்வுக்குத் தேவையான சான்றைத் தானியங்கி மீட்பு ஒடுக்கக்கூடாது.
- **CS-4.325 / CS-4.345** — CS-4.325 (*தழுவல் நிலைத்தன்மையும் சூழலமைப்பு மீள்திறனும்*), CS-4.345 (*அமைப்பு வாழ்க்கைச் சுழற்சி, சூழல்கள், மீள்திருப்பத்தன்மை*) — இங்கே கூறிய உரிமை அடித்தளங்களுக்கு மாற்றாக இல்லாமல் தழுவல் பதிலைச் செயல்படுத்தும்.
</details>

<details>
<summary><strong><span style="color: #2563eb;">தடம்</span></strong></summary>

- [§4 பாதுகாப்பு](core_02.000_values_principles.md#4-safety-harm-constraint) · [§5 உண்மை](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) · [§12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) · [S8-B §4](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) · [S8-B §6](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations) · [அரசியலமைப்பு நாற்கூறு](core_00.000_preamble.md#constitutional-tetrad) · [இரு அரசியலமைப்பு நோக்கங்கள்](core_00.000_preamble.md#two-constitutional-aims) · [XVII-A](#article-xvii-a-reliability-and-trustworthiness-baseline) · [XVIII](#article-xviii-audit-transparency-and-independent-verification) · [XIX](#article-xix-system-lifecycle-environments-and-reversibility) · [மீள்தன்மை](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [ஆபத்து](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [அமைப்பு கைப்பற்றல்](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture)
</details>

<details>
<summary><strong><span style="color: #2563eb;">வரையறைகள் · மதிப்பீடு · இணக்கம்</span></strong></summary>

- [பொருள்சார்தன்மை](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [அமைப்பு கைப்பற்றல்](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-c)
- [கைப்பற்றல்-எதிர்ப்பு](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-c)
- [தணிக்கத்தன்மை](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [எதிர்வாதத்திற்குட்படும் தன்மை](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
</details>

<details>
<summary><strong><span style="color: #2563eb;">வரையறைகள் · மதிப்பீடு · இணக்கம்</span></strong></summary>

- [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
</details>

<br>

*எளிய சொற்களில்: **கட்டுரை XXI** (*மூலக் காரணப் பகுப்பாய்வும் தழுவல் பதிலும்*) உண்மையான சிக்கலைக் கண்டுபிடித்து சரியாகச் சரிசெய்வதற்கான அடித்தளமாகும். ஏதாவது உடையும்போது, தரம் குறையும்போது அல்லது தொடர்ந்து தோல்வியடையும்போது, செய்திக் குறிப்பு அல்லது தற்காலிகத் தீர்வை விட அதிகமான உரிமை உங்களுக்கு உண்டு. தீங்கை உண்மையில் ஏற்படுத்தியது என்ன என்பதை அமைப்புகள் கண்டறிய வேண்டும் — தாமதமாக வெளிப்படும் அல்லது காலப்போக்கில் சேரும் காரணங்களும் உட்பட — சாத்தியமான இடங்களில் அவற்றை அணுகி, பிறர் சரிபார்த்துச் சவால் செய்யக்கூடிய பதிவை விட வேண்டும். விரைவான கட்டுப்படுத்தல் அனுமதிக்கப்படுகிறது; நேர்மையான கண்டறிதலின்றி நிரந்தரத் தீர்வு கூறுவது அனுமதிக்கப்படாது.*

தரக்குறைவு, நிலையின்மை அல்லது அமைப்பு சார்ந்த ஆபத்து கண்டறியப்பட்டால், உணர்வுள்ளவர்களுக்கும் அமைப்புகளுக்கும் **நடைமுறையிலான கண்டறிதல் கடுமை** கிடைக்க வேண்டும் — அடையாளப் பதில் அல்ல. பொருள்சார் தொடர்புடைய இடங்களில் நேரடியான, மறைமுகமான, தாமதமான அல்லது சேர்க்கையான முதன்மை மற்றும் பங்களிப்புக் காரணங்களை சரியான நேரத்தில் அடையாளம் கண்டு ஆவணப்படுத்துதல்; ஆபத்து அளவும் கைப்பற்றல் ஆபத்தும் கோரும் இடங்களில் பன்முக அல்லது சுயாதீன மதிப்பீடு; அறிகுறிகளை மட்டும் அல்ல காரணங்களை நோக்கிய திருத்த முயற்சி, தேவையான இடங்களில் இடைக்கால கட்டுப்படுத்தலும் கண்காணிப்பும் ஆகியவை அந்தக் கடுமைக்கு அவசியம்.

[இரு அரசியலமைப்பு நோக்கங்கள்](core_00.000_preamble.md#two-constitutional-aims) கீழ் மூலக் காரணப் பகுப்பாய்வு, தழுவல் பதிலுக்கான **அரசியலமைப்பு அடித்தளங்களை** இந்தக் கட்டுரை கூறுகிறது:

- **செழிப்பு:** தோல்வியால் பாதிக்கப்பட்ட உணர்வுள்ளோர் என்ன தவறாக நடந்தது என்பதை அறியவும், தாக்கத்துக்கு விகிதாசாரமாகக் கண்டறிதலில் பங்கேற்கவும், உண்மையான காரணங்களை நோக்கிய திருத்த நடவடிக்கையைப் பெறவும் முடியும் — அடிப்படைச் சிக்கலை அப்படியே விடும் அடையாளப் பதில், பழியை வேறிடத்திற்கு மாற்றுதல் அல்லது அறிகுறியை மட்டும் ஒட்டுப்போடுதல் அல்ல.
- **தொடர்ச்சி:** அளவும் சார்பும் ஆழமாகும் போது மீள்நிகழ்வைத் தடுக்கும் வகையில் அமைப்புகள் தரக்குறைவும் ஆபத்துக்கும் தழுவ வேண்டும் — திருத்தங்கள் சோதிக்கப்பட்டு செம்மைப்படுத்தப்படும்போது மீள்திறன், சான்று, மீள்தன்மை ஆகியவற்றைப் பேணுதல்.

[பொருள்சார் பங்கு](core_00.000_preamble.md#constitutional-tetrad)-க்கு ஏற்ப அளவிடப்பட்ட [அரசியலமைப்பு நாற்கூறு](core_00.000_preamble.md#material-stake) வழியாக முறையான முயற்சி நடைபெறும்:

- **பங்கேற்பு:** தோல்விகளைப் புகாரளித்தல், சான்றளித்தல், தாக்கத்திற்கும் சார்புக்கும் விகிதாசாரமாக மேலோட்டமான, கைப்பற்றப்பட்ட அல்லது முழுமையற்ற கண்டறிதல்களைச் சவால் செய்தல்.
- **மேற்பார்வை:** ஆவணப்படுத்தப்பட்ட காரணப் பகுப்பாய்வு, கைப்பற்றல் ஆபத்து அல்லது ஆபத்து அளவு கோரும் இடங்களில் பன்முக அல்லது சுயாதீன மதிப்பீடு, தானியங்கி மீட்பு அழிக்கக்கூடாத பாதுகாக்கப்பட்ட சான்றுப் பாதைகள்.
- **பொறுப்புக்கூறல்:** அறிகுறிகளை மட்டும் அணுகுதல், மூலக் காரண விசாரணையை ஒடுக்குதல், நம்பிக்கை அளவை மிகைப்படுத்துதல் அல்லது காரணம் அறியப்பட்டபின் விகிதாசாரத் திருத்தத்தைப் பயன்படுத்தத் தவறுதல் ஆகியவற்றுக்கு பதிலளிப்போர் பொறுப்பேற்க வேண்டும்.
- **காலத்தன்மை:** தாமதம் தீங்கைப் பரவவிடுவதற்கும், சான்று தரமிழப்பதற்கும் அல்லது அதே தோல்வி மீண்டும் நிகழ்வதற்கும் முன் கண்டறிதல் திறத்தல், இடைக்கால கட்டுப்படுத்தல், கண்காணிப்பு, திருத்தப் பணி ஆகியவை தொடங்க வேண்டும்.

கண்டறிதல் கடுமை தணிக்கக்கூடியதாகவும் சவால் செய்யக்கூடியதாகவும் இருக்க வேண்டும். அது [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience) (*தழுவல் நிலைத்தன்மையும் சூழலமைப்பு மீள்திறனும்*), [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle) (*அமைப்பு வாழ்க்கைச் சுழற்சி, சூழல்கள், மீள்திருப்பத்தன்மை*) கீழுள்ள சோதனை மற்றும் சரிபார்ப்பு சூழல்களுடன் ஒத்திருக்க வேண்டும்; **கட்டுரை XVIII-A** (*தணிக்கத்தன்மையும் கவனிக்கக்கூடிய சான்றும்*) உடனும் பொருந்த வேண்டும்.
