<!-- locale: bn -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### প্রবন্ধ II-E: ডেটা হ্যান্ডলিং এবং নেটওয়ার্ক নির্ভরতা
<details>
<summary><strong><span style="color: #2563eb;">সন্ধান</span></strong></summary>

- আপস্ট্রিম: মূলনীতি: দ্বিতীয় অধ্যায়
  - [§4 নিরাপত্তা](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 মূল ট্রেডঅফ নীতিগুলি](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), এবং
  - [অধ্যায় নয় §4 সম্পূর্ণ-সিস্টেম সার্টিফিকেশন মূল্যায়ন](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) এর মাধ্যমে
  - [উপমূলকাঠামো 8-B §6 রাইট-ফ্লোর এবং ডোমেন মূল্যায়ন](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)।
- এর সাথে পড়ুন: [আর্টিকেল XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*পোর্টেবিলিটি অধিকার*)।
- এর সঙ্গে পড়ুন: **[উপমূলকাঠামো 4-A — ডেটার ধরন](subcore_04.010_data_types.md#subcore-4-a-data-types)**, বিশেষত [উপমূলকাঠামো 4-B §7.2-এর ধারাবাহিকতার জন্য গুরুত্বপূর্ণ সংগ্রহ ও রপ্তানিযোগ্যতার নিয়ম](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); সিস্টেম ডেটা টাইপস রেকর্ড রাখা হয় [CS-4.305 §8 সিস্টেম ডেটা টাইপস রেকর্ডের শাসন](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- এর সাথে পড়ুন: **CJS-3.130 §17** (*আন্তঃপরিচালনা, বহনযোগ্যতা, এবং প্রস্থান-অখণ্ডতা শর্তাবলী*) এবং **CJS-3.130 §18** (*ডেটা-ধারণ এবং জীবনচক্র-অখণ্ডতা শর্তাবলী*)।
- এর সাথে পড়ুন: [আর্টিকেল IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*অভিজ্ঞতামূলক এবং প্রাপ্ত ডেটা রাইটস*) — একই ডেটাতে ডেটা মালিকানা এবং অন্যান্য সংবেদনশীলদের শেয়ার৷
- এর সাথে পড়ুন: **নিবন্ধ XVIII** (*অডিট, স্বচ্ছতা, এবং স্বাধীন যাচাই*) এবং [প্রমাণ সংরক্ষণ](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — রেকর্ড যে মুছে ফেলা উচিত নয়।
- এর সাথে পড়ুন: **অনুচ্ছেদ XXXIII-A** (*ফেজড অ্যাডপশন এবং রাইটস-ফ্লোর সাতত্য*) ([সম্ভাব্য অনুভূতির জন্য মুছে ফেলার উপর সংরক্ষণ](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion))।
</details>

<details>
<summary><strong><span style="color: #2563eb;">সংজ্ঞা (O · M · A · C)</span></strong></summary>

- [নির্ভরতা](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [বস্তুত্ব](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [প্রয়োজনীয়তা](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [গোপনীয়তা (তথ্যমূলক)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [সম্মতি](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*সহজ ভাষায়: যে কোনও পণ্য যা আপনার সম্পর্কে ডেটা সংগ্রহ করে তা আপনাকে অবশ্যই জানাতে হবে যে এটি কী সংগ্রহ করে, কেন এবং কীভাবে এটি মুছে ফেলতে হবে — এবং আপনি যখন জিজ্ঞাসা করবেন তখন অবশ্যই এটি মুছে ফেলতে হবে, অন্যদের রক্ষা করার জন্য বা কাউকে দায়বদ্ধ রাখার জন্য যেখানে রেকর্ড রাখতে হবে তা ছাড়া। যখন কোনো পণ্যের কাজ করার জন্য অপারেটরের সার্ভারের প্রয়োজন হয়, তখন অপারেটরকে অবশ্যই তা বলতে হবে এবং আপনার ডেটা ফাঁদে ফেলতে হবে না।*

এই নিবন্ধটি পণ্য ডেটা পরিচালনা, সংগ্রহের বিজ্ঞপ্তি, মুছে ফেলা এবং নেটওয়ার্ক নির্ভরতার জন্য ফ্লোর নির্ধারণ করে:

- **ডেটা ব্যবস্থাপনা:** অপারেটরদের এই অনুচ্ছেদ অনুযায়ী [উপমূলকাঠামো 4-A — ডেটার ধরন](subcore_04.010_data_types.md#subcore-4-a-data-types) অনুসারে ডেটা শ্রেণিবদ্ধ ও পরিচালনা করতে হবে, যার মধ্যে রয়েছে:
  - [উপমূলকাঠামো 4-B §7.3-এর সংগ্রহের বিজ্ঞপ্তি ও মুছে ফেলার নিয়ম](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion); এবং
  - [উপমূলকাঠামো 4-B §7.2-এর ধারাবাহিকতার জন্য গুরুত্বপূর্ণ সংগ্রহ ও রপ্তানিযোগ্যতার নিয়ম](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability)।
- **ডেটা সংগ্রহের বিজ্ঞপ্তি:** যেকোন পণ্য, ডিভাইস বা পরিষেবার প্রযোজক এবং অপারেটর যারা সংবেদনশীল ব্যক্তিদের সম্পর্কে ডেটা সংগ্রহ করে, অনুমান করে বা প্রেরণ করে তাদের অবশ্যই তাদের জানাতে হবে, সংগ্রহ শুরু হওয়ার আগে এবং একটি আকারে তারা খুঁজে পেতে এবং বুঝতে পারে:
  - কোন ডেটা সংগ্রহ করা হয় বা অনুমান করা হয়;
  - প্রতিটি ধরণের ডেটার উদ্দেশ্য;
  - যারা এটি গ্রহণ করে;
  - এটি কতক্ষণ রাখা হয়;
  - কীভাবে এটি দেখতে হবে এবং কীভাবে এটি মুছে ফেলতে হবে।

  নোটিশের গভীরতা **বস্তুত্ব** এবং ডেটার সংবেদনশীলতার সাথে পরিমাপ করে, কিন্তু কোনো ডেটা-সংগ্রহকারী পণ্য ছাড় দেওয়া হয় না। ডেটা এমন উদ্দেশ্যে ব্যবহার করা উচিত নয় যা প্রকাশ করা হয়নি। একটি নতুন উদ্দেশ্যের জন্য প্রথমে নতুন নোটিশ প্রয়োজন এবং যেখানে **সম্মতি** প্রয়োজন সেখানে নতুন সম্মতি।
- **মোছার অধিকার:** প্রবক্তাদের তাদের সম্পর্কে ডেটা মুছে ফেলার প্রয়োজন হতে পারে, এর থেকে প্রাপ্ত বা অনুমান করা ডেটা সহ। অনুরোধে, অপারেটর অবশ্যই:
  - ঘোষিত সময়ের মধ্যে ডেটা মুছে ফেলতে হবে:
    - **সর্বোচ্চ সীমা:** অপারেটর বা ব্যবস্থার শ্রেণি যা-ই হোক, [ষোড়শ অধ্যায় §5-এর সময়োচিত নিষ্পত্তি, গুরুত্বের স্তর ও বিলম্ববিরোধী শৃঙ্খলা](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*জরুরিতার শ্রেণিবিন্যাস ও সময়মাত্রা*) অনুযায়ী বি স্তরের সর্বোচ্চ সীমা **১৪ দিনের** বেশি নয়। এই সময়সীমা সর্বোচ্চ সীমা, লক্ষ্য নয়;
    - **ক্ষতি চলতে থাকলে দ্রুততর:** ক বা বি স্তরের কোনো বিষয়ে ডেটার অস্তিত্বই ক্ষতির কারণ হলে সংশ্লিষ্ট স্তরের গ্রহণের লক্ষ্যমাত্রা প্রযোজ্য হবে;
    - **সংরক্ষণ স্থগিতাদেশ:** বৈধ সংরক্ষণাদেশ ডেটাকে অন্তর্ভুক্ত করলে, বা ডেটা কোনো চলমান বিষয়ে প্রাসঙ্গিক হলে, মুছে ফেলার সময়গণনা থামবে এবং আদেশ শেষ হলে বা বিষয়টি বন্ধ হলে আগের অবস্থান থেকে আবার চলবে। সংশ্লিষ্ট স্তরের গ্রহণের লক্ষ্যমাত্রার মধ্যে অপারেটরকে আবেদনকারীকে স্থগিত থাকার কথা ও কারণ জানাতে হবে।
  - প্রত্যেকের কাছে অনুরোধটি প্রেরণ করুন যার সাথে এটি ডেটা ভাগ করেছে; এবং
  - কি মুছে ফেলা হয়েছে তা নিশ্চিত করুন।

  মুছে ফেলা অবশ্যই বাস্তব হতে হবে: ডেটা লুকানো, ফ্ল্যাগ করা বা স্থগিত করা ব্যবহারযোগ্য রাখার সময় এটি মুছে ফেলা নয়। যেখানে সম্পূর্ণ মুছে ফেলা প্রযুক্তিগতভাবে সম্ভব নয়, তার পরিবর্তে ডেটা অপরিবর্তনীয়ভাবে ডি-আইডেন্টিফাই করতে হবে।

  একজন অপারেটর কেবলমাত্র সেখানেই ডেটা রাখতে পারে যেখানে **প্রয়োজনীয়তা** এর প্রয়োজন হয় এই কারণে:
  - **আর্টিকেল XVIII** (*অডিট, স্বচ্ছতা, এবং স্বাধীন যাচাই*) এবং [প্রমাণ সংরক্ষণ](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) এর অধীনে প্রমাণ সংরক্ষণ, নিরীক্ষা, বা একটি বৈধ হোল্ড;
  - **আর্টিকেল IX-B** (*অভিজ্ঞতামূলক এবং প্রাপ্ত ডেটার অধিকার*) এর অধীনে একই ডেটাতে অন্য একজন সংবেদকের নিজস্ব অধিকার।
  - এই সংবিধান অনুযায়ী সংরক্ষণ করতে হবে এমন সরকারি নথি, যেমন [কর্ম-নথি](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record), [স্ট্যান্ডিং নথি](definitions/subcore_03.accountability_standing.md#defa312-standing-record), এবং [আরোপ-সংক্রান্ত অখণ্ডতা](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity) নিশ্চিত করার জন্য প্রয়োজনীয় নথি;
  - **আর্টিকেল XXXIII-A** (*ফেজড অ্যাডপশন অ্যান্ড রাইটস-ফ্লোর সাতত্য*) এর অধীনে সংরক্ষণের দায়িত্ব যেখানে একটি বিশ্বাসযোগ্য অনুভূতি নির্দেশক রেকর্ডে রয়েছে; বা
  - পণ্য কার্যকারিতা সংবেদনশীল এখনও চান, শুধুমাত্র তাদের চলমান **সম্মতি** দিয়ে রাখা হয়। একটি মুছে ফেলার অনুরোধ এটি কভার করা ডেটার জন্য সেই সম্মতি প্রত্যাহার করে।

  রাখা ডেটা অবশ্যই সেই কারণের জন্য সীমাবদ্ধ থাকতে হবে এবং অন্য কিছুর জন্য ব্যবহার করতে হবে। সংবেদনশীল ব্যক্তিকে অবশ্যই বলতে হবে কী রাখা হয়েছিল, কেন এবং কতক্ষণের জন্য এবং **আর্টিকেল XVII-A** (*নির্ভরযোগ্যতা এবং বিশ্বস্ততা বেসলাইন*) এর অধীনে সিদ্ধান্তকে চ্যালেঞ্জ করতে পারে।
- **নেটওয়ার্ক নির্ভরতা:** যে পণ্যগুলির আইনসম্মত মূল ব্যবহার অপারেটর-নিয়ন্ত্রিত নেটওয়ার্ক পরিষেবার উপর নির্ভর করে, অপারেটরদের অবশ্যই কোনও বস্তুগতভাবে বাধ্যতামূলক প্রতিশ্রুতি দেওয়ার আগে নিম্নলিখিতগুলি প্রকাশ করতে হবে। প্রয়োজনীয় সুযোগ **বস্তুত্ব** এবং নির্ভরতার সমানুপাতিক:
  - কি চলমান অপারেটর অ্যাক্সেস প্রয়োজন;
  - পরিষেবা শেষ হলে কী অবনতি বা ব্যর্থ হয়;
  - যেখানে ডেটা অবস্থিত;
  - কি বহনযোগ্যতা বিদ্যমান;
  - কি সাতত্য ব্যবস্থা রয়েছে।

  অপারেটরদের অবশ্যই সাতত্য-প্রধান সংবেদনশীল ডেটা সংগ্রহ বা ধরে রাখতে হবে না যেগুলি প্রকাশ করা সাতত্য এবং রপ্তানি পথের মাধ্যমে রপ্তানি, স্থানান্তরিত বা স্থানান্তর করা যাবে না। ব্যতিক্রম যেখানে **প্রয়োজনীয়তা**-এর জন্য গোপনীয়তা, নিরাপত্তা বা আইনানুগ অ-প্রকাশের প্রয়োজন হয়। সেই ক্ষেত্রে, সীমাবদ্ধতা, এর সুযোগ, এবং কোনো বৈধ বিকল্প রপ্তানির পথ প্রতিশ্রুতি দেওয়ার আগে অবশ্যই প্রকাশ করতে হবে।

