<!-- locale: bn -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 35960ab8baf977553ff6fb60be30e637056030028680c102325f5cf394efaf9f -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

#### অনুচ্ছেদ XIX-B: ধাপে ধাপে স্থাপন ও প্রত্যাবর্তনযোগ্যতা
<details>
<summary><strong><span style="color: #2563eb;">ট্রেস</span></strong></summary>

- ঊর্ধ্বতন ভিত্তি: দ্বিতীয় অধ্যায়ের নীতিমালা
  - [§4 নিরাপত্তা](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 মূল সমঝোতার নীতিমালা](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), এবং
  - [সাবকোর 8-B §4 পূর্ণ-ব্যবস্থা সার্টিফিকেশন মূল্যায়ন](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) অনুসরণ করে
  - [সাবকোর 8-B §6 অধিকার-ভিত্তি ও ক্ষেত্র মূল্যায়ন](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)।
</details>

<details>
<summary><strong><span style="color: #2563eb;">সংজ্ঞা (O · M · A · C)</span></strong></summary>

- [প্রত্যাবর্তনযোগ্যতা](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [ঝুঁকি](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [আনুপাতিকতা](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)

</details>

<br>

*সহজ ভাষায়: গুরুত্বপূর্ণ ব্যবস্থাগুলিতে পরিবর্তন ধাপে ধাপে প্রকাশ করতে হবে, প্রতিটি ধাপ লিখে রাখতে হবে এবং পরিবর্তন ফিরিয়ে নেওয়ার উপায় রাখতে হবে। ছোট স্থানীয় ব্যবস্থা ঘন ঘন বা একবারে পরিবর্তিত হতে পারে, যদি অংশগ্রহণকারীদের জানানো হয়, ক্ষতিকর পরিবর্তন দ্রুত ফিরিয়ে নেওয়া যায় এবং সতর্কতা ছাড়া অংশগ্রহণকারীরা তাদের গড়ে তোলা অর্জন না হারান। সম্পূর্ণভাবে ফিরিয়ে নেওয়া সম্ভব না হলে ক্ষতি নিয়ন্ত্রণ বা ক্ষতিপূরণের পরিকল্পনা থাকতে হবে।*

**Class A, Class B, এবং Class C** ব্যবস্থার ক্ষেত্রে, যে পরিবর্তনে ব্যবস্থার প্রভাব বাড়ে বা আরও বেশি মানুষ এর ওপর নির্ভরশীল হয়, তা নথিবদ্ধ ধাপে এগোতে হবে। প্রতিটি ধাপের যুক্তি লিখে রাখতে হবে, **[CS-4.345 — System lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)** অনুসরণ করতে হবে, এবং সম্ভব হলে পরিবর্তন ফিরিয়ে নেওয়া ও তার প্রভাব নিয়ন্ত্রণের উপায় রাখতে হবে।

- **ঘন ঘন পরিবর্তন (Class L):** Class L ব্যবস্থা ঘন ঘন — এমনকি প্রতিদিন — পরিবর্তন প্রকাশ করতে পারে; ধাপে ধাপে প্রকাশ জরুরি নয়, যদি:
  - অংশগ্রহণকারীদের ওপর উল্লেখযোগ্য প্রভাব ফেলে এমন পরিবর্তন — তারা কী করতে পারেন, কী ধারণ করেন, বা যে নিয়মে কাজ বা খেলা করেন — কার্যকর হওয়ার সময়ের মধ্যে জানানো হয় (সাধারণত প্রকাশ্য পরিবর্তন-নথিই যথেষ্ট);
  - ক্ষতিকর পরিবর্তন দ্রুত ফিরিয়ে নেওয়া বা মেরামত করা যায়;
  - কোনো পরিবর্তন নোটিশ ও বিরোধ জানানোর উপায় ছাড়া অংশগ্রহণকারীদের অর্জিত বা গড়ে তোলা কিছু — যেমন অগ্রগতি, অবস্থান, মূল্যবান সামগ্রী বা সুনাম — কেড়ে না নেয়; এবং
  - কোনো পরিবর্তন ব্যবস্থার প্রভাবকে নির্ধারিত সীমার বাইরে নিয়ে গেলে, বা অংশগ্রহণকারীদের এমনভাবে নির্ভরশীল করলে যে সরে আসা কঠিন হয়, **CS-8.305** (*System classification machinery*) এবং **Subcore 8-A** (*System Classification*) অনুযায়ী ব্যবস্থার শ্রেণি পুনর্মূল্যায়ন শুরু হয়। পর্যালোচনা শেষ না হওয়া পর্যন্ত পরিবর্তনটি উচ্চতর শ্রেণির নিয়ম মানবে।
- **ফিরিয়ে নেওয়ার উপায় (সব শ্রেণি):** সম্ভাব্য ক্ষতির মাত্রার অনুপাতে ক্ষতি ফিরিয়ে নেওয়ার উপায় রাখতে হবে। এর মধ্যে আছে:
  - পরিবর্তন ফিরিয়ে নেওয়া;
  - প্রভাব নিয়ন্ত্রণ; এবং
  - সম্পূর্ণভাবে ফিরিয়ে নেওয়া সম্ভব না হলে হারানো জিনিস পুনরুদ্ধার বা ক্ষতিপূরণ।

  Class L ব্যবস্থার জন্য আগের সংস্করণ বা পুনরুদ্ধারযোগ্য ব্যাকআপ রাখা প্রায়ই যথেষ্ট।
- **যখন প্রকাশ মেরামত অসম্ভব করতে পারে (সব শ্রেণি):** কোনো প্রকাশে [অপ্রত্যাবর্তনীয় ক্ষতি](definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm) হতে পারে বা অধিকার-ভিত্তি কিংবা অন্য সাংবিধানিক শর্ত পুনঃস্থাপন স্থায়ীভাবে বাধাগ্রস্ত হতে পারে, তবে কঠোরতর পূর্ব-প্রকাশ সতর্কতা ছাড়া তা প্রকাশ করা যাবে না — প্রয়োজনীয়তা দেখানো, কেন কোনো প্রত্যাবর্তনযোগ্য বিকল্প কাজ করে না তা ব্যাখ্যা করা, এবং কোন সুরক্ষা ঝুঁকি নিয়ন্ত্রণ করে তা নির্ধারণ করা। প্রকাশের আগে প্রভাবিত অংশীজনদের লিখিত কারণ জানাতে হবে, [দ্বিতীয় অধ্যায় §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) (*মূল সমঝোতার নীতিমালা*) এবং তৃতীয় অধ্যায়ের [প্রত্যাবর্তনযোগ্যতা](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) অনুযায়ী।
