<!-- locale: bn -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: e8ceb463e0f6bf9558917ae2e88aa73453faffa2f48b8c1e697b12203385afcd -->
<!-- source-title: Article XXIII-A: Sandboxed Scope -->
<!-- source-anchor: #article-xxiii-a-sandboxed-scope -->
<!-- translation-status: AI-assisted, unreviewed -->

#### অনুচ্ছেদ XXIII-A: স্যান্ডবক্সের পরিসর
<details>
<summary><strong><span style="color: #2563eb;">সূত্র-সংযোগ</span></strong></summary>

- ঊর্ধ্বতন ভিত্তি: দ্বিতীয় অধ্যায়
  - [§4 নিরাপত্তা](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [দ্বিতীয় অধ্যায় §7 স্বাধীনতা](core_02.000_values_principles.md#7-freedom-bounded-agency) (2.000 §7), এবং
  - [সাবকোর 8-B §4 পূর্ণ-ব্যবস্থা সনদায়ন মূল্যায়ন](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) এর মাধ্যমে
  - [সাবকোর 8-B §6 অধিকার-ভিত্তি ও ক্ষেত্র মূল্যায়ন](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)।
</details>

<details>
<summary><strong><span style="color: #2563eb;">সংজ্ঞা (O · M · A · C)</span></strong></summary>

- [শ্রেণিবিন্যাস-অনুপাতে শাসন](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [ঝুঁকি](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [গুরুত্বপূর্ণ প্রভাব](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact-c)

</details>

<strong><span style="color: #2563eb;">বাস্তবায়ন:</span></strong> [সিস্টেমের জীবনচক্র](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)।

*সহজভাবে: বাস্তব বাহ্যিক প্রভাব না থাকলে বা তা প্রমাণযোগ্যভাবে সীমাবদ্ধ থাকলে উদ্ভাবন ও সৃজনশীল কাজ হালকা নিয়মে চলতে পারে। শুধু “স্যান্ডবক্স” নাম দিলেই যথেষ্ট নয়।*

এই অনুচ্ছেদে উদ্ভাবন ও পরীক্ষা-নিরীক্ষার অধিকার এবং কখন স্যান্ডবক্স ব্যবস্থাপনা প্রযোজ্য তা নির্ধারণ করা হয়েছে:

- **উদ্ভাবন ও পরীক্ষা-নিরীক্ষার অধিকার:** গুরুত্বপূর্ণ বাহ্যিক প্রভাব অনুপস্থিত বা প্রমাণযোগ্যভাবে সীমাবদ্ধ থাকলে sentient-দের এমন সিস্টেমের মাধ্যমে উদ্ভাবন, পরীক্ষা-নিরীক্ষা ও আত্মপ্রকাশের অধিকার আছে, যেগুলোতে কাঠামোগত শর্ত কম প্রযোজ্য।
- **স্যান্ডবক্সের যোগ্যতা:** যেখানে প্রযোজ্য, **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*সিস্টেম শ্রেণিবিন্যাস যন্ত্র*) এবং [সাবকোর 8-A — সিস্টেম শ্রেণিবিন্যাস](subcore_08.010_system_classification.md#subcore-8-a-system-classification)** অনুযায়ী বৈধ **Class P** শ্রেণিবিন্যাসসহ স্যান্ডবক্স ব্যবস্থাপনা নির্ভর করে:
  - বাস্তব নিয়ন্ত্রণ;
  - প্রত্যাবর্তনযোগ্যতা;
  - যৌথ সিস্টেমের সঙ্গে সীমিত সংযুক্তি।

  শুধু নামের ভিত্তিতে এটি দাবি করা যাবে না।
- **বাধ্যবাধকতা লাঘব নয়:** স্যান্ডবক্স ব্যবস্থাপনা কাঠামো ও প্রক্রিয়ার শর্ত কমায়। কোনো সাংবিধানিক বাধ্যবাধকতা কমায় না: নিরাপত্তা, সত্য এবং অধিকার-ভিত্তি স্যান্ডবক্স ব্যবস্থায়ও সম্পূর্ণভাবে প্রযোজ্য।
