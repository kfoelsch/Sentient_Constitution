<!-- locale: ta -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: e8ceb463e0f6bf9558917ae2e88aa73453faffa2f48b8c1e697b12203385afcd -->
<!-- source-title: Article XXIII-A: Sandboxed Scope -->
<!-- source-anchor: #article-xxiii-a-sandboxed-scope -->
<!-- translation-status: AI-assisted, unreviewed -->

#### கட்டுரை XXIII-A: சாண்ட்பாக்ஸ் வரம்பு
<details>
<summary><strong><span style="color: #2563eb;">தொடர்பு</span></strong></summary>
- மேல்நிலை: அத்தியாயம் இரண்டு கொள்கைகள் [§4 பாதுகாப்பு](core_02.000_values_principles.md#4-safety-harm-constraint), [அத்தியாயம் இரண்டு §7 சுதந்திரம்](core_02.000_values_principles.md#7-freedom-bounded-agency) (2.000 §7), மற்றும் [துணைமையம் 8-B §4 முழு-அமைப்பு சான்றளிப்பு மதிப்பீடு](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) வழியாக [துணைமையம் 8-B §6 உரிமைத் தளம் மற்றும் துறை மதிப்பீடுகள்](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>
<details>
<summary><strong><span style="color: #2563eb;">வரையறைகள் (O · M · A · C)</span></strong></summary>
- [வகைப்பாடு-அளவிலான நிர்வாகம்](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [ஆபத்து](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [பொருள் தாக்கம்](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact-c)
</details>
<strong><span style="color: #2563eb;">செயலாக்கம்:</span></strong> [அமைப்பு வாழ்க்கைச் சுழற்சி](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle).
*எளிய சொற்களில்: உண்மையான வெளிப்புற தாக்கம் இல்லாதபோது அல்லது அது கட்டுப்படுத்தப்பட்டிருப்பது நிரூபிக்கப்படும்போது மட்டுமே, பரிசோதனையும் படைப்புப் பணியும் குறைந்த விதிகளுடன் இயங்கலாம். “சாண்ட்பாக்ஸ்” என்ற பெயர் மட்டும் போதாது.*
இந்தக் கட்டுரை புதுமை மற்றும் பரிசோதனை உரிமையையும், சாண்ட்பாக்ஸ் சிகிச்சை எப்போது பொருந்தும் என்பதையும் விளக்குகிறது:
- **புதுமை மற்றும் பரிசோதனை உரிமை:** பொருள் வாய்ந்த வெளிப்புற தாக்கம் இல்லாதபோது அல்லது அது கட்டுப்படுத்தப்பட்டிருப்பது நிரூபிக்கப்படும்போது, குறைந்த கட்டமைப்புத் தேவைகளுடன் இயங்கும் அமைப்புகள் மூலம் புதுமை செய்யவும், பரிசோதிக்கவும், தங்களை வெளிப்படுத்தவும் உணர்வுடையவர்களுக்கு உரிமை உண்டு.
- **சாண்ட்பாக்ஸ் தகுதி:** பொருந்தும் இடங்களில் செல்லுபடியாகும் **Class P** வகைப்பாடு ([CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*அமைப்பு வகைப்பாட்டு இயந்திரம்*) மற்றும் [துணைமையம் 8-A — அமைப்பு வகைப்பாடு](subcore_08.010_system_classification.md#subcore-8-a-system-classification)) உட்பட, சாண்ட்பாக்ஸ் சிகிச்சை பின்வருவனவற்றைப் பொறுத்தது:
  - உண்மையான கட்டுப்படுத்தல்;
  - மீள்தன்மை;
  - பகிரப்பட்ட அமைப்புகளுடன் வரையறுக்கப்பட்ட ஒருங்கிணைப்பு.
  பெயரிடுவதால் மட்டும் இதைக் கோர முடியாது.
- **கட்டுப்பாடுகளில் தளர்வு இல்லை:** சாண்ட்பாக்ஸ் சிகிச்சை கட்டமைப்பையும் செயல்முறையையும் குறைக்கிறது. அரசியலமைப்புக் கட்டுப்பாடு எதையும் அது குறைக்காது: பாதுகாப்பு, உண்மை, உரிமைத் தளம் ஆகியவை சாண்ட்பாக்ஸ் அமைப்புக்கும் முழுமையாகப் பொருந்தும்.
