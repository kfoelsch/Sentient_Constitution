<!-- locale: bn -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 645f0ce578a4dddf051cf5bc2cf5d264dbdd2a9a0a2ab4fc6b10753f86787091 -->
<!-- source-title: 9. Act Records and Attributable Handoffs -->
<!-- source-anchor: #9-act-records-and-attributable-handoffs -->
<!-- translation-status: AI-assisted, unreviewed -->

### 9. কাজের নথি ও দায় আরোপযোগ্য হস্তান্তর

<a id="9-act-records-and-attributable-handoffs"></a>

<details>
<summary><strong><span style="color: #2563eb;">সূত্র-অনুসরণ</span></strong></summary>

- পূর্বসূত্র:
  - [§3](#3-four-seat-constitutional-requirement) – [§8](#8-emergency-and-urgent-action);
  - [বস্তুগতভাবে বাধ্যতামূলক কাজের নথি](definitions/governance_architecture.md#defa-s34-materially-binding-act-record);
  - [দায় আরোপযোগ্য কাজ](definitions/accountability_and_redress.md#defa-s12-attributable-action);
  - [দায়-আরোপের অখণ্ডতা](definitions/accountability_and_redress.md#defa-s13-attribution-integrity);
  - [নথির অখণ্ডতা](definitions/accountability_and_redress.md#defa-s118-record-integrity).
- পরবর্তী প্রয়োগ: [CS-20.305 §10 পরিদর্শনযোগ্য, দায় আরোপযোগ্য কাজ](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-103-inspectable-attributable-action); [S6-A §6 — যৌথ আসনের নিয়ম](subcore_06.010_constitutional_lanes.md#ci-46-shared-seat-rules); §9; [`materially_binding_act_record.schema.json`](implementation/schemas/materially_binding_act_record.schema.json) (*যন্ত্রে যাচাইযোগ্য মূল ফর্ম, প্রক্রিয়ার সহায়তা করে, দ্বিতীয় সংজ্ঞা নয়*).
- সঙ্গে পড়ুন: [§5 ভুল আসনে প্রেরণ](#5-wrong-seat-routing); [S3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard).
</details>

*সহজ ভাষায়: প্রতিটি বস্তুগতভাবে বাধ্যতামূলক কাজের একটি কাজের নথি থাকবে, যাতে বোঝা যায় কী ঘটেছে, প্রতিটি আসনে কে ছিল, কী সিদ্ধান্ত হয়েছে এবং আপত্তি কোথায় পাঠাতে হবে।*

প্রতিটি বস্তুগতভাবে বাধ্যতামূলক কাজের একটি শনাক্তযোগ্য [Materially Binding Act Record](definitions/governance_architecture.md#defa-s34-materially-binding-act-record) (**Act Record**) থাকতে হবে। Act Record একটি প্রযোজ্য প্রক্রিয়া-নির্দিষ্ট সরকারি নথিতে, অথবা কার্য-আরোপযোগ্য ও অখণ্ডতা-রক্ষাকারী সংযুক্ত সরকারি নথির সেটে থাকতে পারে। বিদ্যমান সরকারি নথি বা সংযুক্ত সেট যদি সব প্রয়োজনীয় উপাদান স্পষ্টভাবে শনাক্ত করে, তাদের লিংক ও সংস্করণ-ইতিহাস সংরক্ষণ করে এবং অনুমোদিত সরকারি নথি-পথে প্রবেশযোগ্য থাকে, তবে আলাদা নকল নথি প্রয়োজন নেই।

Act Record-এ অন্তত নিম্নলিখিত বিষয়গুলো শনাক্ত থাকতে হবে:

- স্থিতিশীল নথি-পরিচয়, বর্তমান সংস্করণ, এবং সৃষ্টির ও পরিবর্তনের গুরুত্বপূর্ণ সময়মুদ্রা;
- কাজটি, তার বস্তুগত পরিসর, অবস্থা ও নিয়ামক কর্তৃপক্ষ;
- সূচনা-আসন, ধারক ও কর্তৃত্ব;
- যাচাই-বা-অনুমোদন আসন, ধারক, নিয়ামক মানদণ্ড, সিদ্ধান্ত, গুরুত্বপূর্ণ শর্ত বা কারণ এবং সিদ্ধান্তের সময়;
- রেকর্ড আসন, ধারক, হেফাজতের কর্তৃত্ব এবং নথিভুক্ত সংস্করণ;
- আপত্তি-শুনানি আসন বা প্রকাশিত চ্যালেঞ্জ-পথ এবং বর্তমান চ্যালেঞ্জ বা সংশোধনের অবস্থা;
- প্রতিটি অর্পণ, স্বেচ্ছা-বিরত থাকা, বিকল্প নিয়োগ, অনুমোদিত একীভবন বা জরুরি বিচ্যুতি; এবং
- কাজটি পুনর্গঠনের জন্য প্রয়োজনীয় গুরুত্বপূর্ণ প্রমাণ ও নথি-লিংক, হস্তান্তর, প্রত্যাখ্যান, শর্ত, অমীমাংসিত আপত্তি, সময়সীমা, প্রতিস্থাপিত সংস্করণ এবং সংশোধন।

বৈধ গোপনীয়তা, আস্থাভিত্তিক গোপনীয়তা ও নিরাপত্তার নিয়ম নির্ধারণ করে সুরক্ষিত উপাদান কে দেখতে পারবে এবং তা কীভাবে ভাগ করা হবে। কোনো অনুমোদিত পর্যালোচকের কাজটি যাচাই, চ্যালেঞ্জ, সংশোধন বা প্রতিকার চাইতে প্রয়োজন হলে এসব নিয়ম কখনোই আনুষ্ঠানিক নথির ধারাবাহিকতা মুছে ফেলা বা ব্যবহার-অযোগ্য করার যুক্তি হতে পারে না।

লগে কে কী করেছে তা দেখা যায়, কিন্তু লগ একাই প্রমাণ করে না যে কাজটি বৈধ ছিল। কাজটি করা sentient বা system-এর তৈরি লগ, স্বাক্ষর, মডেল ট্রেস, চেকলিস্ট বা প্রত্যয়নের ভূমিকা সীমিত:

- এসব উপাদান প্রমাণ হিসেবে কাজ করতে পারে বা Act Record-এর সঙ্গে যুক্ত হতে পারে।
- এসব উপাদান স্বাধীন পর্যালোচনা ও সিদ্ধান্ত, অথবা স্বয়ং আনুষ্ঠানিক Act Record-এর বিকল্প হতে পারে না।
