<!-- locale: bn -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 510c8e147dd75d64fdbf5447182895a0d10263efe0a0dacf13c04936a7b57a07 -->
<!-- source-title: 7. Record Custody and Opening Authority -->
<!-- source-anchor: #7-record-custody-and-opening-authority -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-record-custody-and-opening-authority"></a>

### 7. নথির হেফাজত ও খোলার কর্তৃত্ব

<details>
<summary><strong><span style="color: #2563eb;">অনুসরণ</span></strong></summary>

- পূর্ববর্তী:
  - **নীতি:**
    - [ষষ্ঠ অধ্যায় §3 *চার আসনের সাংবিধানিক শর্ত*](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3) (*এই বিভাগ অবস্থান নথিতে নীতির যে শর্ত প্রয়োগ করে, এখানে তা সংকুচিত করা যায় না*);
    - [দ্বিতীয় অধ্যায় §19.3 *বহুমুখী শনাক্তকরণ ও পর্যালোচনা*](core_02.050_governance_incentive_application.md#193-misalignment-detection) (2.050 §19.3);
  - **এই ফাইল:**
    - [§4.2](#42-silence-is-the-default) (*যাচাইকৃত সূচক ও বিষয়কে বিজ্ঞপ্তি*);
    - [§6.1](#61-minimum-record-contents) (*ন্যূনতম বিষয়বস্তু*);
    - [§6.4](#64-versioning) (*সংস্করণ ব্যবস্থাপনা*);
    - [§4.7](#47-forum-boundary) (*ফোরাম খুলতে, হালনাগাদ, সংশোধন বা বাতিল করতে পারে*);
  - **সংজ্ঞা ও প্রমাণ:**
    - [উপমূল 3-A থেকে 3-C](subcore_03.010_definition_structure.md) (*নথি, যাচাই ও অনুসরণযোগ্যতা*);
    - [প্রমাণ সংরক্ষণ](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*প্রমাণের হেফাজতধারা*)।
- স্তম্ভগুলো **জবাবদিহি** (প্রতিটি এন্ট্রির জন্য নির্দিষ্ট কর্তা জবাব দেন) ও **তদারকি** (কেউ নিজের দাবি যাচাই করেন না)। প্রধান লক্ষ্য **সমৃদ্ধি** ও **ধারাবাহিকতা**।
- সঙ্গে পড়ুন:
  - **ব্যবস্থা ও প্রতিষ্ঠানের সনদ:**
    - [*ব্যবস্থা সনদ*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) ও
    - [*প্রতিষ্ঠানের সনদ*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s96-institutional-charter) (*প্রকাশিত পরিসর নথি যার ভূমিকা মানচিত্রে সনদভুক্ত পরিসরের নথি খোলার কর্তৃপক্ষ ও হেফাজতকারী নির্দিষ্ট থাকে*);
    - [পঞ্চম অধ্যায় §6 *সনদের ভূমিকা মানচিত্র ও অবস্থান নথির হেফাজত*](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
    - **CI-6.205 §6** (*ব্যবস্থা ও প্রতিষ্ঠানের সনদের বিষয়বস্তু, পর্যালোচনা ও গঠন ছক*) — অবস্থান নথির হেফাজত ক্ষেত্র;
  - **আসন ও ভূমিকা মানচিত্র:**
    - [Subcore 6-A — **Subcore 6-A §3** *Seat Placement and Functional Separation*](subcore_06.010_constitutional_lanes.md#3-seat-placement-and-functional-separation) (*ভূমিকা মানচিত্রে আবশ্যিক আসন স্থাপন ও কর্তব্য পৃথকীকরণ*);
    - **CI-6.205 §2** (*কার্যকরী পৃথকীকরণ ও প্রাতিষ্ঠানিক আসন স্থাপন*);
    - **CI-6.205 §3** (*কর্তৃত্বের ধারা ও অর্পণ নিয়ন্ত্রণ*);
    - [উপখণ্ড 6-A §7 আসনের তালিকা — প্রক্রিয়াগত ভূমিকার ধরন ও কার্যকরী সীমানা](subcore_06.010_constitutional_lanes.md#7-seat-catalog--process-role-archetypes-and-operational-boundaries) — ভুল আসনের নিয়মসহ চারটি নথি আসন, ধরন 1–4;
  - **তদন্ত ও ব্যাকআপ:**
    - [Subcore 6-A §9 No Self-Investigation](subcore_06.010_constitutional_lanes.md#9-no-self-investigation) ও
    - **CF-15.435 §9** (*নথি, প্রেরণ ও ব্যাকআপ পথ*) যাচাইকৃত ফল হস্তান্তরের জন্য;
    - [Subcore 15-A — §6 Lead-Default Limits](subcore_15.010_forum_intake_default_venue.md#6-lead-default-limits) (S15-A §7) (*নিজের বিষয়ে বিচারের বিরুদ্ধে ব্যাকআপ*);
  - **তত্ত্বাবধান:**
    - [CS-19.305 §10 inspectable attributable action](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action) (*কে অনুমোদন দিয়েছেন, লগ অবস্থান নথি নয়*);
    - [Chapter Two §16.5](core_02.040_stewardship_capacity_principles.md#165-duty-to-resist) (2.040 §16.5) (*থামানো, প্রত্যাখ্যান, নথিভুক্ত ও ঊর্ধ্বতন পর্যায়ে পাঠানো*)।
- পরবর্তী উৎস: [§8](#8-handling-a-standing-record) (*হেফাজত স্থির হলে হেফাজতকারীদের কাজ*); [Subcore 10-D §3 Question 2 measures only Standing Records entered under this section and §8](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [উপমূল 10-F অবস্থান সমন্বয়](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*প্রশ্ন 3-এর ফল দায় চিহ্নিত নথি পর্যন্ত অনুসরণ*)।

</details>

<br>

*সহজ কথায়, এই বিভাগ [অধ্যায় 6 §3 চার-সিটের সাংবিধানিক প্রয়োজনীয়তা](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement)-এর চার আসনের নিয়ম অবস্থান নথিতে প্রয়োগ করে। পরিবর্তন চাওয়া, তথ্য যাচাই, নথি লেখা ও রাখা এবং চ্যালেঞ্জ শোনা পৃথক কাজ। যাচাইকারী কর্তৃপক্ষ নথিতে এন্ট্রি দেয় না বা তার চ্যালেঞ্জ শোনে না ([§7.1 কর্তব্যের পৃথকীকরণ](#71-separation-of-duties))। ব্যবস্থা বা প্রতিষ্ঠানের সনদ [অধ্যায় 5 §6 চার্টার ভূমিকা-মানচিত্র ও প্রস্থিতি-নথির হেফাজত](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody)-এর সনদের ভূমিকা মানচিত্রে প্রতিটি আসনের অধিকারীকে চিহ্নিত করে। এই বিভাগ জানায় কাদের বাদ দেওয়া হয় ([§7.4 নিজের নথির হেফাজত নয়](#74-no-self-custody)), পরিচালকের ও সংশ্লিষ্ট পক্ষের নথিতে ([§7.5 বিষয় অনুসারে অবস্থান নথির দুই ধরন](#75-two-kinds-of-standing-record-by-subject)) এবং একটি নথিতে স্বার্থসংঘাত থাকা হেফাজতকারীর ক্ষেত্রে ([§7.6 একটি অবস্থান নথিতে হেফাজতকারীর স্বার্থসংঘাত](#76-conflicted-custodian-on-a-single-standing-record)) বাদ দেওয়ার পার্থক্য, আসনের নাম না থাকলে ([§7.7 ব্যবস্থা বা প্রতিষ্ঠানের সনদে আসনের নাম না থাকলে](#77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed)) বা কোনো সনদ প্রযোজ্য না হলে ([§7.8 কোনো ব্যবস্থা বা প্রতিষ্ঠানের সনদ নথিতে প্রযোজ্য না হলে](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)) নথি কোথায় যায়, অনানুষ্ঠানিক ও সীমিত কাজে নিয়মের প্রয়োগ ([§7.9 অনানুষ্ঠানিক ও সীমিত পরিসরের নথি](#79-informal-and-small-scope-records)), এবং কারা আসন পেতে পারেন ও কী পরীক্ষায় উত্তীর্ণ হতে হয় ([§7.10 অবস্থান নথির আসন কারা পেতে পারেন](#710-who-may-hold-a-standing-record-seat))। হেফাজত স্থির হলে হেফাজতকারীরা কী করেন তা [§8 অবস্থান নথি পরিচালনা](#8-handling-a-standing-record) জানায়।*

