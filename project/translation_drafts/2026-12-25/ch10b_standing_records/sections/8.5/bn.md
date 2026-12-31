<!-- locale: bn -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 54be406a480ddd0b9b61e8b50a16d7a0367b9be658c2f4f344efcbcb250a40bb -->
<!-- source-title: 8.5 Physical Backup and Certified Copies -->
<!-- source-anchor: #85-physical-backup-and-certified-copies -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="85-physical-backup-and-certified-copies"></a>

#### 8.5 ভৌত ব্যাকআপ ও প্রত্যয়িত অনুলিপি

অবস্থান নথি প্রথমে তা রাখা ব্যবস্থার চেয়ে বেশি দিন থাকে এবং যে সত্তাকে নিয়ে নথি তাঁর নিজের কাছে তা রাখার স্বার্থ আছে।

- **উচ্চ স্তরের অবস্থান নথি অপরিহার্য নথি:** অবদান বা লঙ্ঘন অক্ষে স্তর 5 বা তার ওপরে থাকা নথি ([উপমূল 10-D §6.1 সারণি 1 — স্তরের প্রদর্শন লেবেল](subcore_10.040_standing_measurement.md#61-table-1--slot-display-labels)) একটি [Essential Record](definitions/subcore_03.accountability_forums_and_routing.md#defa24-essential-record)।
  - **কখন:** স্তর 5 বা তার ওপরে থাকা প্রতিটি সংস্করণের ভৌত ব্যাকআপ হেফাজতকারী ব্যবস্থা করেন, প্রথম স্তর নির্ধারণকারী সংস্করণ থেকে ([§6.4 সংস্করণ ব্যবস্থাপনা](#64-versioning))। নিয়ম অনুসারে ব্যবস্থা তা করে, পৃথক অনুরোধ লাগে না।
  - **কোথায়:** [Subcore 15-D §4 Retention Classes and Physical Backup](subcore_16.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) অনুসারে অপরিহার্য নথির ভৌত ব্যাকআপ ভিন্ন অঞ্চলে অন্তত তিনটি পৃথক স্থানে পৃথক হেফাজতকারীর কাছে থাকে। নথির হেফাজতকারী বা বিষয় বা হেফাজতকারীর [Material Control Line](definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line)-এর কেউ তা রাখেন না ([§7.4 নিজের নথির হেফাজত নয়](#74-no-self-custody))।
  - **যা অপরিবর্তিত:** [§7.3 নথির হেফাজতকারী](#73-record-custodian) অনুসারে হেফাজতকারী কার্যকর নথি রাখেন। শুধু ব্যাকআপ অন্যত্র থাকে।
- **অনুরোধে প্রত্যয়িত অনুলিপি:** যেকোনো সত্তা যেকোনো স্তরে নিজের প্রতিটি অবস্থান নথির প্রত্যয়িত ভৌত অনুলিপি চাইতে পারেন।
  - **অনুলিপি ও ব্যয়:**
    - **কী:** কাগজ বা অন্য টেকসই ভৌত মাধ্যমে বর্তমান সংস্করণের হুবহু অনুলিপি, সংস্করণ, তারিখ ও হ্যাশসহ, যা হেফাজতকারী সত্য অনুলিপি বলে প্রত্যয়ন করেন।
    - **প্রকৃত ব্যয়ে:** তৈরি, প্রত্যয়ন ও পৌঁছানোর প্রকৃত খরচের বেশি হেফাজতকারী নিতে পারেন না। ব্যয় দিয়ে অনুরোধ নিরুৎসাহিত, বিলম্বিত বা অন্য কিছুর ওপর নির্ভরশীল করা যাবে না।
    - **ব্যয় মওকুফ:** কোনো সত্তা দিতে পারবেন না বললে হেফাজতকারী ব্যয় মওকুফ করেন। তাঁর বক্তব্যই যথেষ্ট, আর্থিক প্রমাণ, শুনানি বা ফেরত দেওয়ার শর্ত নেই। নথি রাখা সংস্থা ব্যয় বহন করে এবং সত্তার কাছ থেকে ফেরত নিতে পারে না।
  - **গতি, বিষয়বস্তু ও ফল:**
    - **কত দ্রুত:** অনুলিপির অনুরোধ ব্যবস্থা বা প্রতিষ্ঠানের ধাপ নয় এবং নিজস্ব সময়সীমা নেই, তাই পূর্বনির্ধারিত সময় প্রযোজ্য ([Chapter Two §15.6 Default Window](core_02.040_stewardship_capacity_principles.md#156-default-window))। হেফাজতকারী শ্রেণি C-এর গ্রহণ লক্ষ্যমাত্রার মধ্যে উত্তর, মওকুফের সিদ্ধান্ত ও অনুলিপি শুরু করেন এবং শ্রেণি C-এর চূড়ান্ত সীমার মধ্যে পাঠান ([ষোড়শ অধ্যায় §5 সময়মতো নিষ্পত্তি, গুরুত্বের স্তর ও বিলম্বরোধী শৃঙ্খলা](core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline); [Subcore 15-B §3 Stage Targets and Outer Bounds](subcore_16.020_stage_targets_outer_bounds.md#3-stage-targets-and-outer-bounds))।
    - **যা বাদ দেওয়া যায়:** অন্য সত্তার তথ্য ও সীমিত তথ্য [Article XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*আন্তঃকার্যক্ষমতা, বহনযোগ্যতা ও প্রস্থানের অখণ্ডতা*) এবং **CF-15.415 §10** (*সীমিত তথ্যের কর্তৃত্ব*) অনুসারে গোপন বা অপসারিত হয়। উল্লেখ নিজেই গুরুত্বপূর্ণ ঝুঁকি না তৈরি করলে কোথায় ও কেন বাদ দেওয়া হয়েছে অনুলিপি তা জানায়।
    - **চ্যালেঞ্জ নয়:** অনুলিপির অনুরোধ চ্যালেঞ্জ নয়, কিছু স্থগিত করে না এবং কারণ জানাতে হয় না।
- **প্রত্যাখ্যান অপব্যবহার:** প্রত্যয়িত অনুলিপির অনুরোধ প্রত্যাখ্যান, বিলম্ব বা অতিরিক্ত মূল্য নেওয়া [§8.4 হেফাজত বিলম্ব বা মালিকানা নয়](#84-custody-is-not-delay-and-custody-is-not-ownership) অনুসারে হেফাজতের অপব্যবহার।

**পরবর্তী ধাপ।** প্রশ্ন 2-এর পরিমাপ [উপমূল 10-D](subcore_10.040_standing_measurement.md#subcore-10-d-standing-measurement--question-2-how-good-or-bad-was-it)-এ চলতে থাকে, শুরু হয় [Subcore 10-D — section 3 — Question 2: how good or bad was it?](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) থেকে।

