<!-- locale: bn -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. ব্যবস্থার শ্রেণির পরীক্ষা

<details>
<summary><strong><span style="color: #2563eb;">সূত্র</span></strong></summary>

- **বিষয়ভিত্তিক সূত্র:**
  - [§3](#3-how-to-classify-a-system) (*ব্যবস্থা কীভাবে শ্রেণিবদ্ধ করতে হয়*).
  - [§6](#6-dependency-types-dep-ap) (*নির্ভরতার ধরন* — প্রায়ই ব্যবস্থার শ্রেণির সঙ্গে মেলে).
  - [§3.3 টিকে থাকার সময়সীমা](#33-survival-timeframes), [উপমূল 8-G §9.1 ব্যর্থতা ও স্থিতিস্থাপকতা](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), এবং [উপমূল 8-G §9.2 ধারাবাহিকতা](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*শ্রেণিবিন্যাস শাসন, প্রকাশ ও চ্যালেঞ্জ*).
- **সঙ্গে পড়ুন:**
  - **বাস্তবায়নের পরিভাষা:**
    - **বোধগম্যতা ও প্রকাশ:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*বোধগম্যতা ও জটিলতার অভিভাবকত্ব*); **অনুচ্ছেদ XX** (*বোধগম্যতা ও জটিলতার অভিভাবকত্ব*);
      - **CJS-3.120 §8** (*অংশগ্রহণ: বোধগম্যতা ও জ্ঞানগত অভিগম্যতার পরিভাষা*)–
      - **CJS-3.120 §10** (*অংশগ্রহণ: প্রকাশের পর্যাপ্ততা ও পর্যবেক্ষণযোগ্যতার পরিভাষা*),
    - **যাচাই (শ্রেণি C):** **CJS-3.110 §5** (*তদারকি: স্বাধীন যাচাই ও দাবির সততার পরিভাষা*);
    - **ধারাবাহিকতা:**
      - **CJS-3.130 §16** (*ধারাবাহিকতা: নির্ভরতার অখণ্ডতা ও প্রকাশের পরিভাষা*),
      - **CJS-3.130 §19** (*ধারাবাহিকতা: ধীর অবনতি ও ব্যর্থতার ধরনের অখণ্ডতার পরিভাষা*),
      - **CJS-3.130 §21** (*ধারাবাহিকতা: প্রতিপক্ষের বিরুদ্ধে স্থিতি ও অপব্যবহার প্রতিরোধের পরিভাষা*).
  - [CS-19.305 §11 সমন্বিত ঝুঁকি শাসন (শ্রেণি A/B)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*গুরুত্বপূর্ণ শ্রেণিবিন্যাস নথির সততা*).
  - [অস্তিত্বগত ঝুঁকি](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk); [ধারাবাহিক ব্যর্থতা](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 স্থানীয় “ব্যবস্থাগত”](#cs-local-systemic-classification-language).

</details>

<br>

*সহজ কথায়, এটি শ্রেণি A থেকে P পর্যন্ত প্রতিটি ব্যবস্থার পূর্ণ পরীক্ষা। আগের অংশের তুলনামূলক সারণি এর সংক্ষিপ্ত রূপ।*

এই অংশ কেবল উপযুক্ত ব্যবস্থার শ্রেণি নির্ধারণ করে। পরবর্তী সারণিগুলো শ্রেণি A থেকে P পর্যন্ত প্রতিটির পরবর্তী বিষয় জানায়:

- [§6 নির্ভরতার ধরন (Dep-A–P)](#6-dependency-types-dep-ap): ব্যবস্থার শ্রেণির পাশে নথিভুক্ত করার দ্বিতীয় ফল
- [উপমূল 8-G ব্যবস্থার শ্রেণি অনুযায়ী কর্তব্য](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): প্রতিটি শ্রেণির ব্যবস্থার জন্য পরিচালনাকারী পক্ষের কর্তব্য ও সেগুলোর কঠোরতা
- [§8 পুনঃশ্রেণিবিন্যাস](#8-reclassification): কখন ব্যবস্থা আবার পরীক্ষা করতে হবে এবং কীভাবে উচ্চতর শ্রেণিতে যায়
