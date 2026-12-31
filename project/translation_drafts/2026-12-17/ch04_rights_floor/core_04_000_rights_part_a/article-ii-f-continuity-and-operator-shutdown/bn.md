<!-- locale: bn -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: cdfb4ff7442fd477fbbc8ad9b5089f71cb030b08c57f6793d28902ffc112025d -->
<!-- source-title: Article II-F: Continuity and Operator Shutdown -->
<!-- source-anchor: #article-ii-f-continuity-and-operator-shutdown -->
<!-- translation-status: AI-assisted, unreviewed -->

#### অনুচ্ছেদ II-F: ধারাবাহিকতা ও পরিচালকের সেবা বন্ধ

<details>
<summary><strong><span style="color: #2563eb;">সংলগ্ন অনুচ্ছেদ</span></strong></summary>

দ্বিতীয় অনুচ্ছেদের প্রতিকার অধ্যায়ের শুরুতে উল্লিখিত ব্যাখ্যার কেন্দ্রগুলো অনুসরণ করে, যার মধ্যে আপত্তি, প্রতিকার, ন্যায় ও উত্থাপন রয়েছে। [§2.1.3](#213-interpretive-hubs) · XVII-A · XVII-B · XXIX
</details>

<details>
<summary><strong><span style="color: #2563eb;">সূত্র</span></strong></summary>

- উৎস: নীতি: দ্বিতীয় অধ্যায়
  - [§4 নিরাপত্তা](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 মূল সমঝোতা নীতি](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles)
  - [Subcore 8-B §4](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
  - [Subcore 8-B §6](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- সঙ্গে পড়ুন: [II-E](#article-ii-e-data-handling-and-network-dependency) · এই অনুচ্ছেদের প্রকাশ ও রপ্তানির পথ
- সঙ্গে পড়ুন: **CJS-3.130 §17** (*আন্তঃকার্যক্ষমতা, বহনযোগ্যতা ও প্রস্থান অখণ্ডতা*) · **CJS-3.130 §18** (*তথ্য সংরক্ষণ ও জীবনচক্রের অখণ্ডতা*).
- সঙ্গে পড়ুন: [2.050 §19.6](core_02.050_governance_incentive_application.md#196-keeping-responsibility-when-ownership-or-structure-changes) (2.050 §19.6).
- সঙ্গে পড়ুন: [13.000 §5.1](core_13.000_final_effect_restoration_enforcement.md#51-remediation-capacity-and-funding) (13.000 §5.1) · [অধ্যায় তেরো §5.4 ফাঁকি-রোধ ও পরোক্ষ অনুসন্ধানের ক্ষমতা](core_13.000_final_effect_restoration_enforcement.md#54-anti-evasion-and-look-through-authority).
</details>

<details>
<summary><strong><span style="color: #2563eb;">সংজ্ঞা (O · M · A · C)</span></strong></summary>

- [নির্ভরতা](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [আন্তঃপ্রজন্ম দায়িত্ব](definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s45-intergenerational-responsibility) · [O](definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s45-intergenerational-responsibility) · [M](definitions/subcore_03.continuity_ecology_and_sustainability.md#intergenerational-responsibility-constitutional-a) · [A](definitions/subcore_03.continuity_ecology_and_sustainability.md#intergenerational-responsibility-constitutional-a) · [C](definitions/subcore_03.continuity_ecology_and_sustainability.md#intergenerational-responsibility-constitutional-c)
- [বস্তুগত গুরুত্ব](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [অবহেলা](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s115-negligence) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s115-negligence) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#negligence-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#negligence-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#negligence-c)

</details>

<br>

*সহজ কথায়: সেবা বন্ধের পরিকল্পনা করতে হবে, বন্ধ হলে ন্যায্য আগাম নোটিশ ও স্থানান্তরের সময় দিতে হবে, আর দেউলিয়াত্ব বা বিক্রির কারণে এসব দায় মুছে যায় না।*

সেবা বন্ধের আগে, সময়ে ও পরে অপারেটরের ধারাবাহিকতার দায় এই অনুচ্ছেদে নির্ধারিত:
- **ধারাবাহিকতা পরিকল্পনা:** অন্তর্ভুক্ত উচ্চ-নির্ভরতা পণ্যশ্রেণির জন্য সেবা বা অপারেটর চলে গেলে কী হবে সে বিষয়ে কার্যকর পরিকল্পনা রাখতে হবে। যেমন: এসক্রো, উত্তরসূরির কাছে হস্তান্তর, স্থানীয় বা সহকর্মী-মোড, রপ্তানি-পথ, বা অনুরূপ অঙ্গীকার। দীর্ঘমেয়াদি ক্ষতি সংবেদনশীল সত্তাদের ওপর চাপানো বা ব্যবহার-অযোগ্য পণ্যে আটকে রাখা ঠেকাতে হবে; আন্তঃপ্রজন্ম দায় ও অনুচ্ছেদ I-C পূরণ করতে হবে।
- **সেবা বন্ধ:** গুরুত্বপূর্ণ সেবা শেষ করতে হলে নথিভুক্ত নোটিশ, আনুপাতিক স্থানান্তর বা ন্যূনতম-পরিচালনা সময়সীমা এবং অনুচ্ছেদ II-E-তে প্রকাশিত রপ্তানি-পথ অনুযায়ী ধারাবাহিকতার জন্য জরুরি ডেটা ব্যবহারযোগ্যভাবে রপ্তানি বা হস্তান্তর করতে হবে। বন্ধ ও স্থানান্তরের পুরো সময়ে তা বজায় রাখতে হবে—শুধু চেষ্টা করার ঐচ্ছিক প্রতিশ্রুতি নয়। অধ্যায় তিন অনুযায়ী অপারেটরের আচরণ অবহেলা হলে সংবিধানগত মান প্রযোজ্য থাকবে; রক্ষণাবেক্ষণ, সহায়তা বা ধারাবাহিকতার দায় অবহেলায় সময়ের সঙ্গে জমা হওয়া ক্ষতিও এর অন্তর্ভুক্ত।
- **উত্তরসূরি ও আনুষ্ঠানিক কাঠামোর দায়:** পুনর্গঠন, বিক্রি, রিসিভারশিপ বা দেউলিয়াত্ব একা এই অনুচ্ছেদ বা অনুচ্ছেদ II-E-এর দায় শেষ করে না।
