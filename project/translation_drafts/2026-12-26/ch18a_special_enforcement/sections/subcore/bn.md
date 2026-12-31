<!-- locale: bn -->
<!-- source-file-sha256: 5e98aca1faf5d12534088dbf89b9ba6b220c47180f8a672e5cb827f1f68a9b92 -->
<!-- canonical-section-sha256: a2083d33c5ce68e61647ce6f445afd15bd31bfe0ada506573d81c2d59f32af44 -->
<!-- source-title: SUBCORE 17-A: SPECIAL ENFORCEMENT -->
<!-- source-anchor: #subcore-18-a-special-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="subcore-19-a-special-enforcement"></a>
# উপ-অধ্যায় 17-A: বিশেষ বাস্তবায়ন
<details>
<summary><strong><span style="color: #2563eb;">সংকলনে অবস্থান (কার্যকর বিধান নয়): ফাইলের গঠন ও পাঠের নিয়ম</span></strong></summary>

> এই ফাইল **সংবেদনশীল সত্তাদের সংবিধানের অংশ** এবং মূল পাঠ্য ও উপ-অধ্যায়ের বাকি অংশের সঙ্গে একত্রে পড়লেই **বাধ্যতামূলক**। এতে **উপ-অধ্যায় 17-A** আছে, যা অর্থ, সম্পদ বা বল জড়িত পদক্ষেপে আদেশ বাস্তবায়ন এবং বাস্তবায়ন ব্যর্থতার মূল কারণ খুঁজে দূর করার অতিরিক্ত নিয়ম বলে। এটি [অষ্টাদশ অধ্যায় প্রয়োগ](core_18.000_enforcement.md#chapter-eighteen-enforcement)-এর পরে, যা [অধ্যায় আঠারো §8 বিশেষ বাস্তবায়নে প্রেরণ](core_18.000_enforcement.md#8-routing-to-special-enforcement) অনুসারে এসব পদক্ষেপ এখানে পাঠায়, এবং [ঊনবিংশ অধ্যায় শাসন ও বৈধতা](core_19.000_governance.md#chapter-nineteen-constitutional-contract-legitimacy-authorization-and-stewardship)-এর আগে পড়তে হয়। নম্বর ও আন্তঃউল্লেখ `tools/architecture/chapter_numbers.json` নিবন্ধনের সঙ্গে মেলে।
>
> - **সাংবিধানিক দায়িত্ব:** অর্থ ও জব্দ, বলের প্রয়োগ বা হুমকি এবং বাস্তবায়ন ব্যর্থতার মূল কারণ মূল্যায়নের অতিরিক্ত সুরক্ষা।
> - **স্থানান্তর প্রতিরোধের নিয়ম:** এই ফাইল [অষ্টাদশ অধ্যায় প্রয়োগ](core_18.000_enforcement.md#chapter-eighteen-enforcement)-এ যোগ করে এবং কখনো তার মান কমায় না। আদেশ কীভাবে জারি হয়, বিরোধে কে সিদ্ধান্ত নেয় বা বিধিনিষেধে অধিকারের ন্যূনতম সীমা কী, তা পুনরাবৃত্তি করে না।
>
> **পূর্বসূত্র:** [অধ্যায় আঠারো §8 বিশেষ বাস্তবায়নে প্রেরণ](core_18.000_enforcement.md#8-routing-to-special-enforcement)।
> **পরবর্তী সূত্র:** [উপ-অধ্যায় 17-B বিশেষ বাস্তবায়ন পদ্ধতি](subcore_18.020_special_enforcement_procedure.md#subcore-18-b-special-enforcement-procedure)।

</details>

<details>
<summary><strong><span style="color: #2563eb;">অনুসরণ</span></strong></summary>

- পূর্বসূত্র:
  - [অধ্যায় আঠারো](core_18.000_enforcement.md#chapter-eighteen-enforcement) (18.000) (*সাধারণ বাস্তবায়ন ও §8 অনুযায়ী এই ফাইলে প্রেরণ*);
  - [অধ্যায় তেরো §5 বাস্তবায়নের বাস্তবতা ও প্রতিকার ব্যবস্থা](core_13.000_final_effect_restoration_enforcement.md#5-enforcement-realism-and-remedy-systems) (13.000 §5) (*প্রতিকার সক্ষমতা, অর্থায়ন ও প্রকৃত নিয়ন্ত্রণ পরীক্ষার কর্তৃত্ব*);
  - [অধ্যায় বারো §4](core_12.000_violation_consequences.md#4-lock-design-and-enforcement) (12.000 §4) (*লকের নকশা ও বাস্তবায়ন*)।
- এই ফাইল: উদ্দেশ্য, ভূমিকা ও পরিসর (§1); বিশেষ বাস্তবায়ন কেন প্রয়োজন (§2); অভিন্ন ন্যূনতম মান (§3); অর্থ, সম্পদ ও জব্দ (§4); সম্ভাব্য সহিংসতা ও বল (§5); মূল কারণ মূল্যায়ন (§6)। §§4–6-এর পূর্ণ পদ্ধতি [উপখণ্ড 18-B বিশেষ প্রয়োগ পদ্ধতি](subcore_18.020_special_enforcement_procedure.md#subcore-18-b-special-enforcement-procedure)-তে আছে।
- পরবর্তী সূত্র: [অধ্যায় বিশ §5](core_20.000_non_regression.md#5-anti-evasion-clause) (20.000 §5) (*এড়ানো প্রতিরোধের ধারা, যা এই ফাইল সংকুচিত করতে পারে না*)।
- সঙ্গে পড়ুন:
  - [অনুচ্ছেদ XXIX: যাচাইকৃত লঙ্ঘনের পর ন্যায়বিচার](core_04.050_rights_part_f.md#article-xxix-justice-after-verified-violation) (*বিধিনিষেধের ন্যূনতম মানসহ*);
  - [অধ্যায় ছয়](core_06.000_functional_independence_separation_of_duties.md#chapter-six-functional-independence-and-separation-of-duties) (6.000) (*বিচারকারী ও বাস্তবায়নকারীর পৃথকীকরণ*);
  - [উপ-অধ্যায় 12-C পরিণামের আদেশ ও বিলুপ্তি](subcore_12.030_consequence_orders_dissolution.md#subcore-12-c-consequence-orders-and-dissolution)।
</details>

<br>

উপ-অধ্যায় 17-A **বিশেষ বাস্তবায়নের** সাংবিধানিক দায় নির্ধারণ করে। [বাধ্যতামূলক আদেশ](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s14-binding-order) বাস্তবায়নে অর্থ বা সম্পদ স্থগিত বা জব্দ করা হলে, বল ব্যবহৃত বা সম্ভাব্য হলে এবং বাস্তবায়ন একইভাবে বারবার ব্যর্থ হলে অতিরিক্ত সুরক্ষা প্রযোজ্য।
