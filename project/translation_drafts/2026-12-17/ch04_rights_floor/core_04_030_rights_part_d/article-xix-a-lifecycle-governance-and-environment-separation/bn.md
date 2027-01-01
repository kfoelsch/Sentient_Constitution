<!-- locale: bn -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### অনুচ্ছেদ XIX-A: জীবনচক্র পরিচালনা ও পরিবেশ পৃথকীকরণ
<details>
<summary><strong><span style="color: #2563eb;">অনুসরণসূত্র</span></strong></summary>

- ঊর্ধ্বতন ভিত্তি: দ্বিতীয় অধ্যায়ের নীতিমালা
  - [§4 নিরাপত্তা](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [সাবকোর 8-B §4 সামগ্রিক-ব্যবস্থা সার্টিফিকেশন মূল্যায়ন](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) এর মাধ্যমে
  - [সাবকোর 8-B §6 অধিকার-ভিত্তি ও ক্ষেত্র মূল্যায়ন](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), এবং
  - [দ্বিতীয় অধ্যায় §20 সমন্বিত প্রয়োগ](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20)।
</details>

<details>
<summary><strong><span style="color: #2563eb;">সংজ্ঞা (O · M · A · C)</span></strong></summary>

- [শ্রেণিবিন্যাস-অনুপাতে পরিচালনা](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [ঝুঁকি](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [জবাবদিহি](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)

</details>

<br>

*সহজ ভাষায়: কোনো ব্যবস্থা যত বেশি গুরুত্বপূর্ণ, বাস্তবে নির্মাণ, পরীক্ষা ও ব্যবহারের জন্য থাকা সংস্করণগুলোকে তত কঠোরভাবে আলাদা রাখতে হবে। সবচেয়ে গুরুত্বপূর্ণ ব্যবস্থার ক্ষেত্রে এর অর্থ পৃথক পরিবেশের সম্পূর্ণ ধারাবাহিকতা। ছোট স্থানীয় ব্যবস্থার ক্ষেত্রে যথেষ্ট পৃথকীকরণ দরকার, যাতে কোনো খারাপ পরিবর্তনে অংশগ্রহণকারীদের ব্যবস্থার ভেতরের বিষয় নষ্ট না হয়। যেকোনো ক্ষেত্রেই, লাইভ সংস্করণের বাইরে চলা কোনো কিছু দিয়ে তার সুরক্ষা এড়ানো যাবে না।*

এই অনুচ্ছেদ পরিবেশের অখণ্ডতার ন্যূনতম মান নির্ধারণ করে:

- **A, B ও C শ্রেণির ব্যবস্থা — সম্পূর্ণ পৃথকীকরণ:** **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*ব্যবস্থা শ্রেণিবিন্যাসের পদ্ধতি*) এবং [সাবকোর 8-A — ব্যবস্থা শ্রেণিবিন্যাস](subcore_08.010_system_classification.md#subcore-8-a-system-classification)** অনুযায়ী শ্রেণিবদ্ধ এই ব্যবস্থাগুলো পৃথক পরিবেশে চালাতে হবে, যেমন:
  - উন্নয়ন;
  - পরীক্ষা;
  - স্টেজিং;
  - লাইভ ব্যবহার («প্রোডাকশন»); এবং
  - প্রযোজ্য ক্ষেত্রে পাইলট।

  এসব পরিবেশে থাকতে হবে:
  - এক পরিবেশ থেকে পরের পরিবেশে পরিবর্তন কীভাবে যাবে তার লিখিত নিয়ম;
  - পরিবেশগুলোর মধ্যে কার্যকর বিচ্ছিন্নতা; এবং
  - লাইভ পরিবেশের বাইরে চলা কিছু যেন লাইভ পরিবেশের সুরক্ষা পাশ কাটাতে না পারে, সে জন্য নিয়ন্ত্রণ।
- **L শ্রেণির ব্যবস্থা — আনুপাতিক পৃথকীকরণ:** L শ্রেণির ব্যবস্থার জন্য পৃথক পরিবেশের সম্পূর্ণ ধারাবাহিকতা প্রয়োজন নেই। এর পরিচালকেরা একই পরিবেশে এটি নির্মাণ, পরীক্ষা ও পরিবর্তন করতে পারেন; নিয়ম, বিষয়বস্তু, সেটিংস ও কোডে ঘন ঘন পরিবর্তনও করতে পারেন। তবে তাঁদের অবশ্যই:
  - প্রতিটি পরিবর্তন চালুর আগে বা চালুর সময় যথেষ্ট পরীক্ষা করতে হবে, যাতে অংশগ্রহণকারীদের জন্য যুক্তিসঙ্গতভাবে অনুমেয় ক্ষতি ধরা পড়ে;
  - খারাপ বা পরীক্ষামূলক পরিবর্তনে ব্যবস্থার ভেতরে অংশগ্রহণকারীদের তথ্য, পরিচয় ও মূল্যবান বিষয় ক্ষতিগ্রস্ত হওয়া থেকে রক্ষা করতে হবে—যেমন পুনরুদ্ধারযোগ্য ব্যাকআপ রেখে; এবং
  - লাইভ ব্যবস্থার জন্য প্রযোজ্য সুরক্ষা এড়াতে পরীক্ষামূলক বা টেস্ট সংস্করণ ব্যবহার করা যাবে না।
- **P শ্রেণির ব্যবস্থা:** বৈধ **P শ্রেণির** ব্যবস্থা সীমাবদ্ধ থাকা পর্যন্ত **অনুচ্ছেদ XXIII** (*উদ্ভাবন, পরীক্ষা-নিরীক্ষা ও সৃজনশীল স্বাধীনতা*) অনুসরণ করে।
