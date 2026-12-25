<!-- locale: bn -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 5db5d6afd71815375ea3b1e0aa84709f4d77442a04b82dd11707ed62637ebc76 -->
<!-- source-title: 7. Record Custody and Opening Authority -->
<!-- source-anchor: #7-record-custody-and-opening-authority -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-record-custody-and-opening-authority"></a>

### 7. নথির হেফাজত ও খোলার কর্তৃত্ব

<details>
<summary><strong><span style="color: #2563eb;">অনুসরণ</span></strong></summary>

- পূর্ববর্তী:
  - **নীতি:**
    - [Chapter Six §3 *Four-Seat Constitutional Requirement*](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3) (*এই বিভাগ অবস্থান নথিতে নীতির যে শর্ত প্রয়োগ করে, এখানে তা সংকুচিত করা যায় না*);
    - [Chapter Two §19.3 *Plural detection and review*](core_02.050_governance_incentive_application.md#193-misalignment-detection) (2.050 §19.3);
  - **এই ফাইল:**
    - [§4.2](#42-silence-is-the-default) (*যাচাইকৃত সূচক ও বিষয়কে বিজ্ঞপ্তি*);
    - [§6.1](#61-minimum-record-contents) (*ন্যূনতম বিষয়বস্তু*);
    - [§6.4](#64-versioning) (*সংস্করণ ব্যবস্থাপনা*);
    - [§4.7](#47-forum-boundary) (*ফোরাম খুলতে, হালনাগাদ, সংশোধন বা বাতিল করতে পারে*);
  - **সংজ্ঞা ও প্রমাণ:**
    - [উপমূল 3-A থেকে 3-C](subcore_03.010_definition_structure.md) (*নথি, যাচাই ও অনুসরণযোগ্যতা*);
    - [প্রমাণ সংরক্ষণ](definitions/transparency_and_audit.md#defo13-evidence-preservation) (*প্রমাণের হেফাজতধারা*)।
- স্তম্ভগুলো **জবাবদিহি** (প্রতিটি এন্ট্রির জন্য নির্দিষ্ট কর্তা জবাব দেন) ও **তদারকি** (কেউ নিজের দাবি যাচাই করেন না)। প্রধান লক্ষ্য **সমৃদ্ধি** ও **ধারাবাহিকতা**।
- সঙ্গে পড়ুন:
  - **ব্যবস্থা ও প্রতিষ্ঠানের সনদ:**
    - [*System Charter*](definitions/systems_institutions_charters.md#defc-s911-system-charter) ও
    - [*Institutional Charter*](definitions/systems_institutions_charters.md#defc-s96-institutional-charter) (*প্রকাশিত পরিসর নথি যার ভূমিকা মানচিত্রে সনদভুক্ত পরিসরের নথি খোলার কর্তৃপক্ষ ও হেফাজতকারী নির্দিষ্ট থাকে*);
    - [Chapter Five §6 *The Charter Role Map and Standing-Record Custody*](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
    - **CI-6.205 §6** (*ব্যবস্থা ও প্রতিষ্ঠানের সনদের বিষয়বস্তু, পর্যালোচনা ও গঠন ছক*) — অবস্থান নথির হেফাজত ক্ষেত্র;
  - **আসন ও ভূমিকা মানচিত্র:**
    - [Subcore 6-A — **Subcore 6-A §3** *Seat Placement and Functional Separation*](subcore_06.010_constitutional_lanes.md#3-seat-placement-and-functional-separation) (*ভূমিকা মানচিত্রে আবশ্যিক আসন স্থাপন ও কর্তব্য পৃথকীকরণ*);
    - **CI-6.205 §2** (*কার্যকরী পৃথকীকরণ ও প্রাতিষ্ঠানিক আসন স্থাপন*);
    - **CI-6.205 §3** (*কর্তৃত্বের ধারা ও অর্পণ নিয়ন্ত্রণ*);
    - [Subcore 6-A §7 Seat Catalog — Process-Role Archetypes and Operational Boundaries](subcore_06.010_constitutional_lanes.md#7-seat-catalog--process-role-archetypes-and-operational-boundaries) — ভুল আসনের নিয়মসহ চারটি নথি আসন, الأنواع 1–4;
  - **তদন্ত ও ব্যাকআপ:**
    - [Subcore 6-A §9 No Self-Investigation](subcore_06.010_constitutional_lanes.md#9-no-self-investigation) ও
    - **CF-16.435 §9** (*নথি, প্রেরণ ও ব্যাকআপ পথ*) যাচাইকৃত ফল হস্তান্তরের জন্য;
    - [Subcore 16-A — §6 Lead-Default Limits](subcore_16.010_forum_intake_default_venue.md#6-lead-default-limits) (S16-A §7) (*নিজের বিষয়ে বিচারের বিরুদ্ধে ব্যাকআপ*);
  - **তত্ত্বাবধান:**
    - [CS-20.305 §10 inspectable attributable action](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-103-inspectable-attributable-action) (*কে অনুমোদন দিয়েছেন, লগ অবস্থান নথি নয়*);
    - [Chapter Two §16.5](core_02.040_stewardship_capacity_principles.md#165-duty-to-resist) (2.040 §16.5) (*থামানো, প্রত্যাখ্যান, নথিভুক্ত ও ঊর্ধ্বতন পর্যায়ে পাঠানো*)।
- পরবর্তী উৎস: [§8](#8-handling-a-standing-record) (*হেফাজত স্থির হলে হেফাজতকারীদের কাজ*); [Subcore 10-D §3 Question 2 measures only Standing Records entered under this section and §8](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [উপমূল 10-F অবস্থান সমন্বয়](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*প্রশ্ন 3-এর ফল দায় চিহ্নিত নথি পর্যন্ত অনুসরণ*)।

</details>

<br>

*সহজ কথায়, এই বিভাগ [Chapter Six §3 Four-Seat Constitutional Requirement](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement)-এর চার আসনের নিয়ম অবস্থান নথিতে প্রয়োগ করে। পরিবর্তন চাওয়া, তথ্য যাচাই, নথি লেখা ও রাখা এবং চ্যালেঞ্জ শোনা পৃথক কাজ। যাচাইকারী কর্তৃপক্ষ নথিতে এন্ট্রি দেয় না বা তার চ্যালেঞ্জ শোনে না ([§7.1 Separation of Duties](#71-separation-of-duties))। ব্যবস্থা বা প্রতিষ্ঠানের সনদ [Chapter Five §6 The Charter Role Map and Standing-Record Custody](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody)-এর সনদের ভূমিকা মানচিত্রে প্রতিটি আসনের অধিকারীকে চিহ্নিত করে। এই বিভাগ জানায় কাদের বাদ দেওয়া হয় ([§7.4 No Self-Custody](#74-no-self-custody)), পরিচালকের ও সংশ্লিষ্ট পক্ষের নথিতে ([§7.5 Two Kinds of Standing Record by Subject](#75-two-kinds-of-standing-record-by-subject)) এবং একটি নথিতে স্বার্থসংঘাত থাকা হেফাজতকারীর ক্ষেত্রে ([§7.6 Conflicted Custodian on a Single Standing Record](#76-conflicted-custodian-on-a-single-standing-record)) বাদ দেওয়ার পার্থক্য, আসনের নাম না থাকলে ([§7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed](#77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed)) বা কোনো সনদ প্রযোজ্য না হলে ([§7.8 Fallback When No System Charter or Institutional Charter Reaches the Standing Record](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)) নথি কোথায় যায়, অনানুষ্ঠানিক ও সীমিত কাজে নিয়মের প্রয়োগ ([§7.9 Informal and Small-Scope Records](#79-informal-and-small-scope-records)), এবং কারা আসন পেতে পারেন ও কী পরীক্ষায় উত্তীর্ণ হতে হয় ([§7.10 Who May Hold a Standing-Record Seat](#710-who-may-hold-a-standing-record-seat))। হেফাজত স্থির হলে হেফাজতকারীরা কী করেন তা [§8 অবস্থান নথি পরিচালনা](#8-handling-a-standing-record) জানায়।*

