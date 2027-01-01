<!-- locale: bn -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. ব্যবস্থার শ্রেণি নির্ধারণ

<details>
<summary><strong><span style="color: #2563eb;">সূত্র</span></strong></summary>

- **বিষয়ভিত্তিক সূত্র:**
  - [§3](#3-how-to-classify-a-system) (*ব্যবস্থা কীভাবে শ্রেণিবদ্ধ করতে হয়* — তৃতীয় অধ্যায় (*ভিত্তিমূলক সংজ্ঞা*) অর্থ নির্ধারণ করে; এই উপমূল সেগুলো প্রয়োগ করে).
  - [§6](#6-dependency-types-dep-ap) (*নির্ভরতার ধরন* — এই তালিকার সঙ্গে দ্বৈত অক্ষ).
- **পরবর্তী অংশ:**
  - **প্রতিটি শ্রেণির নিয়ম:** [§5 ব্যবস্থার শ্রেণি পরীক্ষা](#5-the-system-class-tests).
  - **ব্যবস্থার শ্রেণি থেকে যা আসে:** [§7 প্রতিটি ব্যবস্থা শ্রেণির কর্তব্য](#7-duties-for-each-system-class); [§8 পুনঃশ্রেণিবিন্যাস](#8-reclassification).
- **সঙ্গে পড়ুন:**
  - **সংজ্ঞা:**
    - [বস্তুগত প্রভাব](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [বস্তুগততা](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [শ্রেণিবিন্যাসভিত্তিক শাসন](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **বাস্তবায়নের পরিভাষা:**
      - [ঝুঁকি](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [নির্ভরতা](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [ধারাবাহিক ব্যর্থতা](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [অস্তিত্বগত ঝুঁকি](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [ব্যবস্থাগত](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [ব্যবস্থাগত বস্তুগততা](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [ব্যবস্থার শ্রেণিবিন্যাস রেকর্ড](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **সম্পর্কিত অংশ:**
    - [অধ্যায় ষোলো §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*ফোরামের গুরুত্বস্তর A/B/C/L/P — কেবল বর্ণগত মিল*).
    - [উপখণ্ড 9-A §6 তত্ত্বাবধায়ক হিসেবে শ্রেণিবিন্যাস](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSS প্রভাবের শ্রেণি ও Dep-A / Dep-B অনুসরণ করে; C শ্রেণি শর্তাধীন).

</details>

<br>

*সহজ কথায়, এটি শ্রেণিবিন্যাসের 2 নম্বর ধাপ। ঝুঁকির ফল দিয়ে শুরু করুন, প্রতিটি শ্রেণির সঙ্গে ব্যবস্থা তুলনা করুন এবং প্রযোজ্য সর্বোচ্চটি নিন।*

এই অংশে মূল্যায়িত ঝুঁকি, প্রভাব ও নির্ভরতা নেওয়া হয় [§3 একটি ব্যবস্থা কীভাবে শ্রেণিবদ্ধ করতে হয়](#3-how-to-classify-a-system) এবং ব্যবস্থার **প্রভাবের শ্রেণি**: դիտարկվում է

1. **প্রথমে ঝুঁকি পরীক্ষা করুন:** ঝুঁকিতে থাকা বার্ষিক LEQU ব্যবস্থার সর্বনিম্ন শ্রেণি নির্ধারণ করে ([§4.1 ঝুঁকির রেখা](#41-risk-line)).
2. **অন্য পরীক্ষাগুলো প্রয়োগ করুন:** A শ্রেণি দিয়ে শুরু করুন ([§5.1 শ্রেণি A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) এবং P শ্রেণি পর্যন্ত যান ([§5.5 শ্রেণি P](#55-class-p-personal-private-use-isolated-and-experimental-systems)).
3. **প্রযোজ্য সর্বোচ্চটি নিন:** একাধিক শ্রেণি প্রযোজ্য হলে **সর্বোচ্চ প্রযোজ্য** শ্রেণি কার্যকর হয়। বিশ্বাসযোগ্য ঝুঁকি এগুলোর যেকোনোটি স্পর্শ করলে এটি ব্যবহার করুন:
   - **বেঁচে থাকার জন্য অপরিহার্য** ব্যবস্থা
   - **ভিত্তিমূলক** অবকাঠামো
   - **বৃহৎ পরিসরের** সংবেদনশীল সত্তাদের কল্যাণ
4. **অনিশ্চয়তা থাকলে:** সমাধান না হওয়া পর্যন্ত সম্ভাব্য সর্বোচ্চ শ্রেণি প্রয়োগ করুন ([CS-8.305 §1.2 শ্রেণিবিন্যাস ও অস্তিত্বগত ঝুঁকি](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
