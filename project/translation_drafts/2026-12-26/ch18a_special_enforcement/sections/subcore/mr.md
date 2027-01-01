<!-- locale: mr -->
<!-- source-file-sha256: 5e98aca1faf5d12534088dbf89b9ba6b220c47180f8a672e5cb827f1f68a9b92 -->
<!-- canonical-section-sha256: a2083d33c5ce68e61647ce6f445afd15bd31bfe0ada506573d81c2d59f32af44 -->
<!-- source-title: SUBCORE 17-A: SPECIAL ENFORCEMENT -->
<!-- source-anchor: #subcore-18-a-special-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="subcore-19-a-special-enforcement"></a>
# उपखंड 18-A: विशेष अंमलबजावणी
<details>
<summary><strong><span style="color: #2563eb;">मजकुराचे स्थान (अबंधनकारक): फाइल रचना आणि वाचन नियम</span></strong></summary>

> ही फाइल **संवेदनशील जीवांच्या संविधानाचा भाग** आहे आणि मुख्य मजकूर व उर्वरित उपखंडासोबत एकत्र वाचल्यावरच **बंधनकारक** आहे. यात **उपखंड 18-A** आहे. पैसा, मालमत्ता किंवा बळाशी संबंधित आदेश राबवण्याचे अतिरिक्त नियम आणि अंमलबजावणीच्या अपयशाची मूळ कारणे शोधून दूर करण्याचे नियम यात आहेत. [प्रकरण अठरा: अंमलबजावणी](core_18.000_enforcement.md#chapter-eighteen-enforcement) नंतर तो येतो, ते [Chapter Eighteen §8 Routing to Special Enforcement](core_18.000_enforcement.md#8-routing-to-special-enforcement) नुसार पावले येथे पाठवते आणि [प्रकरण एकोणीस: प्रशासन आणि वैधता](core_19.000_governance.md#chapter-nineteen-constitutional-contract-legitimacy-authorization-and-stewardship) आधी तो वाचला जातो. क्रमांक व संदर्भ `tools/architecture/chapter_numbers.json` नोंदणीशी जुळतात.
>
> - **संवैधानिक विषय:** पैसा व जप्ती, बळाचा कोणताही वापर किंवा धमकी आणि अंमलबजावणी अपयशाच्या मूळ कारणांचे मूल्यमापन यांसाठी अतिरिक्त संरक्षणे.
> - **नियम न हलवण्याचा नियम:** ही फाइल [प्रकरण अठरा: अंमलबजावणी](core_18.000_enforcement.md#chapter-eighteen-enforcement) मध्ये भर घालते व ती कमी करत नाही. आदेश कसे निघतात, वाद कोण ठरवतो किंवा हक्कांच्या निर्बंधमर्यादा काय आहेत हे पुन्हा सांगत नाही, त्या त्यांच्या जागी राहतात.
>
> **पूर्वसंदर्भ:** [Chapter Eighteen §8 Routing to Special Enforcement](core_18.000_enforcement.md#8-routing-to-special-enforcement).
> **पुढील संदर्भ:** [Subcore 17-B Special Enforcement Procedure](subcore_18.020_special_enforcement_procedure.md#subcore-18-b-special-enforcement-procedure).

मागोवा

<details>
<summary><strong><span style="color: #2563eb;">मागोवा</span></strong></summary>

- पूर्वसंदर्भ:
  - [Chapter Eighteen](core_18.000_enforcement.md#chapter-eighteen-enforcement) (18.000) (*सामान्य अंमलबजावणी आणि §8 नुसार येथे संदर्भ*);
  - [Chapter Thirteen §5 Enforcement Realism and Remedy Systems](core_13.000_final_effect_restoration_enforcement.md#5-enforcement-realism-and-remedy-systems) (13.000 §5) (*उपाय क्षमता, निधी व प्रत्यक्ष नियंत्रण पाहण्याचा अधिकार*);
  - [Chapter Twelve §4](core_12.000_violation_consequences.md#4-lock-design-and-enforcement) (12.000 §4) (*निर्बंध रचना व अंमलबजावणी*).
- या फाइलमध्ये उद्देश, भूमिका व व्याप्ती (§1), विशेष अंमलबजावणीचे कारण (§2), सामायिक मर्यादा (§3), पैसा, मालमत्ता व जप्ती (§4), संभाव्य हिंसा व बळ (§5), मूळ कारणांचे मूल्यमापन (§6) आहे. §§4–6 ची पूर्ण प्रक्रिया [उपविभाग 18-B: विशेष अंमलबजावणीची प्रक्रिया](subcore_18.020_special_enforcement_procedure.md#subcore-18-b-special-enforcement-procedure) मध्ये आहे.
- पुढील संदर्भ: [Chapter Twenty §5](core_20.000_non_regression.md#5-anti-evasion-clause) (20.000 §5) (*ही फाइल संकुचित करू शकत नाही असे चकवाविरोधी कलम*).
- सोबत वाचा:
  - [Article XXIX: Justice After Verified Violation](core_04.050_rights_part_f.md#article-xxix-justice-after-verified-violation) (*निर्बंधांच्या किमान मर्यादांसह*).
  - [Chapter Six](core_06.000_functional_independence_separation_of_duties.md#chapter-six-functional-independence-and-separation-of-duties) (6.000) (*निर्णय घेणारे व राबवणारे यांचे विभाजन*).
  - [Subcore 12-C Consequence Orders and Dissolution](subcore_12.030_consequence_orders_dissolution.md#subcore-12-c-consequence-orders-and-dissolution).
</details>

<br>

उपखंड 18-A हा **विशेष अंमलबजावणीचा** संवैधानिक आधार आहे. [binding order](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s14-binding-order) राबवताना पैसा वा मालमत्ता गोठवणे किंवा जप्त करणे, बळ वापरणे वा वापरले जाऊ शकणे आणि अंमलबजावणी त्याच प्रकारे वारंवार अपयशी होणे यांसाठी अतिरिक्त संरक्षणे यात आहेत.
