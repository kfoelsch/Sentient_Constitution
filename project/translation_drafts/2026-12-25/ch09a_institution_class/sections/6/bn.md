<!-- locale: bn -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 7fd47c7ab5be843b2abac64e9f74980656296a16ad22135da6b491b2d083076a -->
<!-- source-title: 6. Classification as Steward -->
<!-- source-anchor: #6-classification-as-steward -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-classification-as-steward"></a>

### 6. তত্ত্বাবধায়ক হিসেবে শ্রেণিবিন্যাস

<details>
<summary><strong><span style="color: #2563eb;">অনুসরণসূত্র</span></strong></summary>

- ঊর্ধ্বসূত্র:
  - **খসড়া ও ভূমিকা:**
    - [CJS-23.105 §8](corpus_joint_structure/cjs_23.105_drafting_contracts.md#cjs-23105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*খসড়া ও ভূমিকা*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*খসড়া ও ভূমিকা*);
    - [গুরুত্বপূর্ণ সিস্টেমের তত্ত্বাবধায়ক](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [তত্ত্বাবধানের ভূমিকা](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **শ্রেণি:**
    - [উপ-অধ্যায় 8-A §6 নির্ভরতার ধরন](subcore_08.010_system_classification.md#6-dependency-types-dep-ap);
    - [উপ-অধ্যায় 8-A §4 সিস্টেম শ্রেণি নির্ধারণ](subcore_08.010_system_classification.md#4-finding-the-system-class).
- পরবর্তী সূত্র: [§7 তত্ত্বাবধানের গুরুত্বের স্তর](#7-stewardship-criticality-levels); [সিস্টেম শ্রেণির সঙ্গে সম্পর্ক](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).
- সঙ্গে পড়ুন:
  - [উপ-অধ্যায় 8-A §3.3 বেঁচে থাকার সময়সীমা](subcore_08.010_system_classification.md#33-survival-timeframes), [উপ-অধ্যায় 8-G §9.1 ব্যর্থতা ও স্থিতিস্থাপকতা](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience)، ও [উপ-অধ্যায় 8-G §9.2 ধারাবাহিকতা](subcore_08.070_duties_by_system_class.md#92-continuity);
  - **CJS-3.130 §16** (*শ্রেণি*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*তত্ত্বাবধানের গুরুত্বের স্তর*).

</details>

<br>

*সহজ কথায়: আপনি বাস্তবে যা চালান, পুনরুদ্ধার করেন বা যার প্রবেশ নিয়ন্ত্রণ করেন তার সিস্টেম শ্রেণি অনুযায়ী তত্ত্বাবধায়ক মর্যাদা নির্ধারিত হয়। শ্রেণি A বা B, অথবা তার Dep-A বা Dep-B নির্ভরতা আপনাকে গুরুত্বপূর্ণ সিস্টেমের তত্ত্বাবধায়ক করে। শ্রেণি C কেবল তখনই যখন আপনি বাধার প্রধান বিন্দু হয়েছেন। নিচের চার পরীক্ষা এই সম্পর্ক প্রমাণ করে, আলাদা শ্রেণিবিন্যাস গড়ে না।*

[গুরুত্বপূর্ণ সিস্টেমের তত্ত্বাবধায়ক](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward) ভূমিকা নির্ধারণ করে কে তত্ত্বাবধায়ক। এই বিভাগ সেই ভূমিকার জন্য সিস্টেম-স্তরের পরীক্ষা যোগ করে। [তত্ত্বাবধানের গুরুত্বের স্তর](#7-stewardship-criticality-levels) দায়িত্বের মাত্রা নির্ধারণ করে।

পরীক্ষাগুলো প্রভাবিত সিস্টেমের [সিস্টেম শ্রেণিবিন্যাস নথি](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) ব্যবহার করে, তার **প্রভাব শ্রেণি** ([সিস্টেম শ্রেণি নির্ধারণ](subcore_08.010_system_classification.md#4-finding-the-system-class)) ও **নির্ভরতার ধরন** ([নির্ভরতার ধরন](subcore_08.010_system_classification.md#6-dependency-types-dep-ap))। এগুলো আলাদা সিস্টেম শ্রেণির মাপকাঠি তৈরি করে না। মালিকানা ও শৃঙ্খলার নিয়ম [সিস্টেম শ্রেণির সঙ্গে সম্পর্ক](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes)-এ আছে।

নিচের যেকোনো একটি সত্য হলে সংগঠনটি **গুরুত্বপূর্ণ সিস্টেমের তত্ত্বাবধায়ক**:

- **এটি শ্রেণি A বা B সিস্টেমের তত্ত্বাবধান করে:** এর অর্থ সিস্টেম চালানো, শাসন করা, পুনরুদ্ধার করা বা তার ওপর গুরুত্বপূর্ণ কর্তৃত্ব রাখা।
- **এটি শ্রেণি A বা B সিস্টেমের Dep-A বা Dep-B নির্ভরতার তত্ত্বাবধান করে:** এর মধ্যে কেন্দ্রীভূত উপাদান, অবকাঠামো স্তর বা পুনরুদ্ধারের পথ আছে যা ছাড়া সিস্টেম চালানো, পুনরুদ্ধার বা শাসন করা যায় না। দেখুন [Dep-A নির্ভরতা](subcore_08.010_system_classification.md#dep-a-absolute-dependency) ও [Dep-B নির্ভরতা](subcore_08.010_system_classification.md#dep-b-operational-dependency)।
- **এটি শ্রেণি C সিস্টেম বা নির্ভরতার তত্ত্বাবধান করে এবং নিচের অন্তত একটি সম্পর্কসূচক পূরণ করে:** এটি শর্তযুক্ত শ্রেণি C।
  - **প্রতিবন্ধক বিন্দু:** সাধারণত সংগঠনটি শ্রেণি A বা B-র ওপর নির্ভরশীলদের, অথবা শ্রেণি C সমন্বয়ের এমন বাধাবিন্দু যা সচেতন সত্তারা নির্ধারিত সময়ে বাস্তবে প্রতিস্থাপন করতে পারে না।
  - **তুলনীয় ক্ষতি:** সংগঠনটির ব্যর্থতা বা প্রত্যাহারে নির্ভরশীলদের শ্রেণি B ব্যর্থতার সমান ক্ষতি হলে এবং দুর্বল অবস্থাতেও মূল কাজ চালানো না গেলে এটি প্রযোজ্য।

এর পরের অন্য নিয়ম:

- সম্পর্কসূচক পূরণ না করা শ্রেণি C পরিচালনাকারী [সিস্টেম শ্রেণি অনুযায়ী দায়িত্ব](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class)-এর সাধারণ দায়িত্বের অধীনে থাকে, **CS-19.305** (*গুরুত্বপূর্ণ সিস্টেমের তত্ত্বাবধান*) অতিরিক্তভাবে প্রযোজ্য নয়।
- শ্রেণি C স্তর ছাড়া শ্রেণি A বা B-র কাজ চলতে না পারলে [শ্রেণি B](subcore_08.010_system_classification.md#52-class-b-critical-high-dependency-systemically-significant-systems) অনুযায়ী সিস্টেম পুনঃশ্রেণিবিন্যাস করে A বা B অনুমান প্রয়োগ করুন।
- শ্রেণি L ও P নিজেরাই কোনো সংগঠনকে তত্ত্বাবধায়ক করে না।

**সম্পর্কের সূচক।** A/B বা শর্তযুক্ত C সম্পর্ক দেখাতে যেকোনো একটি যথেষ্ট। কোনোটিই সিস্টেম শ্রেণির সিদ্ধান্তের বিকল্প নয়:

- পরিচালনা, রক্ষণাবেক্ষণ বা গুরুত্বপূর্ণ উপাদানের ওপর এর একচেটিয়া বা অত্যন্ত কেন্দ্রীভূত নিয়ন্ত্রণ আছে।
- ধারাবাহিকতা বা পুনরুদ্ধারে অন্য কেউ দিতে পারে না এমন দক্ষতা, প্রবেশাধিকার বা কর্তৃত্ব এর আছে।
- হস্তক্ষেপ, অগ্রাহ্যকরণ বা পুনরুদ্ধারের এমন পথে এটি বাধাবিন্দু যা নির্ধারিত সময়ে এড়ানো যায় না।
- এর ব্যর্থতা প্রভাবিত সিস্টেম শ্রেণির আংশিক ব্যর্থতার সমতুল্য সিস্টেম-স্তরের ঝুঁকি তৈরি করবে।

**সব সরবরাহকারী নয়।** [Dep-L নির্ভরতা](subcore_08.010_system_classification.md#dep-l-limited-dependency) বা [Dep-P নির্ভরতা](subcore_08.010_system_classification.md#dep-p-no-meaningful-external-dependency) সরবরাহকারী কিংবা অন্য কোনো সীমিত, প্রতিস্থাপনযোগ্য অবদানকারী শুধু A/B নির্ভরতা শৃঙ্খলে থাকার কারণে তত্ত্বাবধায়ক হয় না।
