<!-- locale: ta -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 1a8311fb930d003beaa7b3c85e868f1a4bd4abd8679b251eb7890e96fe8c03ee -->
<!-- source-title: Article XXI-B: Auditability, Challenge, and Reversibility Preference -->
<!-- source-anchor: #article-xxi-b-auditability-challenge-and-reversibility-preference -->
<!-- translation-status: AI-assisted, unreviewed -->

#### கட்டுரை XXI-B: தணிக்கைத்தன்மை, சவால் செய்தல், மற்றும் மீள்மாற்றத்தன்மைக்கு முன்னுரிமை
<details>
<summary><strong><span style="color: #2563eb;">தடமறிதல்</span></strong></summary>

- மேல்நிலை: கோட்பாடுகள்: அத்தியாயம் இரண்டு
  - [§4 பாதுகாப்பு](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 மையப் பரிமாற்றக் கோட்பாடுகள்](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), மற்றும்
  - [துணைமையம் 8-B §4 முழு-அமைப்பு சான்றளிப்பு மதிப்பீடு](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4), வழியாக
  - [துணைமையம் 8-B §6 உரிமைகள்-அடித்தளம் மற்றும் துறை மதிப்பீடுகள்](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>

<details>
<summary><strong><span style="color: #2563eb;">வரையறைகள் (O · M · A · C)</span></strong></summary>

- [மீள்மாற்றத்தன்மை](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [ஆபத்து](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [தணிக்கைத்தன்மை](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)

</details>

<br>

*எளிய சொற்களில்: உறுதியாகத் தெரியாதபோது, பின்னர் திரும்பப்பெறக்கூடிய தீர்வைத் தேர்ந்தெடுக்கவும். பாதுகாப்பை நிறுத்திவைக்கவோ, நிரந்தர நடவடிக்கைகள் உறுதியானவை எனப் பாசாங்கு செய்யவோ நிச்சயமின்மையை காரணமாக்க முடியாது.*

இந்தக் கட்டுரை, மீள்மாற்றத்தன்மைக்கு முன்னுரிமை அளிக்கும் விதியையும், தாமதத்தையும் மிகைப்படுத்திக் கூறுவதையும் தடுக்கும் பாதுகாப்பையும் வகுக்கிறது:

- **மீள்மாற்றத்தன்மைக்கு முன்னுரிமை:** காரணங்கள் நிச்சயமற்றதாக இருக்கும்போது அல்லது சான்றுகள் முழுமையடையாதபோது, முன்னுரிமை பின்வருவனவற்றுக்கு அளிக்கப்பட வேண்டும்:
  - பின்னர் சிறந்த தேர்வுகளை நிரந்தரமாகத் தடுக்காமல், திரும்பப்பெறக்கூடிய திருத்தங்கள்;
  - காரணம் இன்னும் தெளிவில்லாதபோது என்ன நடக்கிறது என்பதைப் பற்றிய கூடுதல் கண்காணிப்பு, பதிவேற்றம், மற்றும் வெளிப்படைத்தன்மை;
  - நிரந்தர மாற்றங்களைச் செய்வதற்கு முன், தெளிவான முடிவுக் காலவரையுடன் கூடிய தற்காலிக, வரையறுக்கப்பட்ட இடைக்கால நடவடிக்கைகள்.
- **தாமதத்தையும் மிகைப்படுத்திக் கூறுவதையும் தடுப்பது:** நிச்சயமின்மையைப் பின்வருவனவற்றை நியாயப்படுத்தப் பயன்படுத்தக் கூடாது:
  - விகிதாசாரமான பாதுகாப்பு நடவடிக்கையில் தவிர்க்கக்கூடிய தாமதம்;
  - நிரந்தர நடவடிக்கைகள் குறித்து மிகைப்படுத்தப்பட்ட நம்பிக்கை.

<a id="article-xix-sandboxed-innovation-experimentation-and-creative-freedom"></a>
