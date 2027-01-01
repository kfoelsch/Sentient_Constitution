<!-- locale: bn -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### অনুচ্ছেদ XVII-F: স্থিতিস্থাপকতা ও স্ব-নিরাময়ের ভিত্তি

<details>
<summary><strong><span style="color: #2563eb;">অনুসরণ</span></strong></summary>

- [§4 নিরাপত্তা](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5 Truth](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">সংজ্ঞা (O · M · A · C)</span></strong></summary>

- [সেল্ফ-হিলিং](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">বাস্তবায়ন (অবাধ্যতামূলক)</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*সহজ ভাষায়: কিছু ভুল হলে ব্যবস্থাকে তা শনাক্ত করতে, ক্ষতি ছড়ানো ঠেকাতে এবং পুনরুদ্ধার করতে হবে। কিন্তু “নিজেকে ঠিক করা” কখনোই কী ভুল হয়েছে তা লুকানো, নীরবে কারও অধিকার কেড়ে নেওয়া বা কেন ব্যবস্থা ভেঙেছে তা খুঁজে দেখা এড়ানোর উপায় হতে পারে না। মেরামত কাজ করবে কি না নিশ্চিত না হলে, অনুমান করার বদলে ব্যবস্থার নিরাপদে থেমে যাওয়া উচিত।*

এই অনুচ্ছেদ শনাক্তকরণ থেকে মূল-কারণ নিষ্পত্তি পর্যন্ত পুনরুদ্ধারের ভিত্তি নির্ধারণ করে:

- **কী প্রয়োজন:** এই অনুচ্ছেদের আওতায় থাকা প্রতিটি ব্যবস্থাকে ব্যর্থতা থেকে পুনরুদ্ধার করতে সক্ষম হতে হবে। ব্যবস্থার প্রভাব, তার ওপর অন্যদের নির্ভরতা ও তার ঝুঁকি যত বেশি, পুনরুদ্ধার-সক্ষমতাও তত শক্তিশালী হতে হবে। এটি **II**-এর [**§10 স্থিতিস্থাপকতা ও স্ব-নিরাময় নকশা**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) এবং **III**-এর [**স্ব-নিরাময়**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing)-এর অনুসারী।
- **সময়মতো সমস্যা শনাক্ত করুন:** ত্রুটি, গতি কমে যাওয়া, আংশিক ভেঙে পড়া এবং সাংবিধানিক সীমা লঙ্ঘন এত দ্রুত ও দৃশ্যমানভাবে শনাক্ত করতে হবে যাতে **অনুচ্ছেদ XVIII-A** (*নিরীক্ষাযোগ্যতা ও পর্যবেক্ষণযোগ্য প্রমাণ*) ([নিরীক্ষাযোগ্যতা](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability))-এর নথি-রক্ষার মান পূরণ হয়। এটি শুধু স্বাভাবিক পরিচালনায় নয়, পুনরুদ্ধার-প্রক্রিয়াতেও প্রযোজ্য।
- **ক্ষতি সীমাবদ্ধ রাখুন:** পুনরুদ্ধারে ব্যর্থতার বিস্তার সীমিত করতে হবে। পুনরুদ্ধারের সময় কোনো ব্যবস্থা:
  - ব্যর্থতা অন্য অংশ বা ব্যবস্থায় ছড়াতে পারবে না (দেখুন [ক্রমবর্ধমান ব্যর্থতা](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure));
  - সংজ্ঞ, পরিচালনাকারী বা অন্য ব্যবস্থার মালিকানাধীন সঞ্চিত তথ্য, পরিচয়পত্র, দায়বদ্ধতা বা সেটিংস বদলাতে পারবে না—যদি সেগুলো ব্যবস্থার ঘোষিত ভাঙা ও মেরামতাধীন এলাকার **বাইরে** থাকে;
    - একমাত্র ব্যতিক্রম হলো এমন পরিবর্তন, যা **অনুচ্ছেদ XVIII-A** (*নিরীক্ষাযোগ্যতা ও পর্যবেক্ষণযোগ্য প্রমাণ*) ([নিরীক্ষাযোগ্যতা](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability))-এর অধীনে নথিভুক্ত এবং পরিবর্তনকারীর কাছে অনুসরণযোগ্য; এবং অন্যরা বস্তুগতভাবে প্রভাবিত হলে **IV**-এর সঙ্গে সামঞ্জস্য রেখে আনুপাতিক নোটিশ, অনুমতি বা চ্যালেঞ্জযোগ্য হস্তান্তরসহ করা হয়;
  - নিজের কর্তৃত্ব—অনুমতি, প্রবেশাধিকার বা নেওয়া যেতে পারে এমন পদক্ষেপের পরিসর—ব্যর্থতার আগের স্তরের বাইরে বাড়াতে পারবে না।
- **অনিশ্চিত হলে নিরাপদে ব্যর্থ হোন:** স্বয়ংক্রিয় মেরামত কাজ করবে কি না স্পষ্ট না হলে, অনুমানভিত্তিক মেরামতের চেষ্টা না করে ব্যবস্থাকে নিরাপদে থামতে, সমস্যাটি বিচ্ছিন্ন (কোয়ারেন্টাইনে) করতে বা সুশৃঙ্খলভাবে নিয়ন্ত্রণ হস্তান্তর করতে হবে। অন্য বিকল্পগুলো সমান হলে **অনুচ্ছেদ XXI-B** (*নিরীক্ষাযোগ্যতা, আপত্তি ও প্রত্যাবর্তনযোগ্যতা-পছন্দ*)-এর অধীনে [প্রত্যাবর্তনযোগ্যতা](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) অনুযায়ী সহজে ফেরানো যায়—এমন বিকল্প প্রাধান্য পাবে।
- **ঢেকে রাখা নয়:** স্বয়ংক্রিয় পুনরুদ্ধারকে **অনুচ্ছেদ XXI** (*মূল-কারণ বিশ্লেষণ ও অভিযোজনশীল প্রতিক্রিয়া*) অনুযায়ী ব্যর্থতার কারণ বোঝার জন্য প্রয়োজনীয় প্রমাণ লুকানো, মুছে ফেলা বা বিলম্বিত করতে দেওয়া যাবে না।
  - প্রতিটি পুনরুদ্ধার-পদক্ষেপ, প্রতিটি পুনরুদ্ধার-চেষ্টা এবং আটকে দেওয়া বা বাধাগ্রস্ত প্রতিটি প্রচেষ্টাকে **অনুচ্ছেদ XVIII-A** (*নিরীক্ষাযোগ্যতা ও পর্যবেক্ষণযোগ্য প্রমাণ*)-এর অধীনে নথিভুক্ত করতে হবে; প্রত্যেকটিকে চ্যালেঞ্জ করা যায় (দেখুন [আপত্তি জানানোর সুযোগ](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability))।
- **সীমিত কার্যক্ষমতার মোডেও অধিকার সুরক্ষিত থাকবে:** কোনো ব্যবস্থা সীমিত বা ব্যাকআপ মোডে চললেও **IV**-এর অধিকার-তল সুরক্ষিত রাখতে হবে। তা সম্ভব না হলে, সুরক্ষাগুলো নীরবে কমানোর পরিবর্তে সমস্যাটি খোলাখুলিভাবে ঊর্ধ্বতন পর্যায়ে পাঠাতে হবে।
  - “স্ব-নিরাময়”-এর নামে অধিকার-তলের সুরক্ষা নীরবে দুর্বল করা এই সংবিধানের লঙ্ঘন। এসব বিষয় **অনুচ্ছেদ XVII-C** (*মিথ্যা আস্থা ও বিভ্রান্তিকর নির্ভরতার নিষেধাজ্ঞা*) এবং **অনুচ্ছেদ XXXIII** (*রূপান্তর শাসন, ধারাবাহিকতা ও পুনঃভিত্তি স্থাপন*)-এর আওতায় পড়ে।
- **নিজে কাজ করে এমন ব্যবস্থার সীমা:** উচ্চ-স্বায়ত্তশাসিত ব্যবস্থা নিজেকে মেরামত করলে **অনুচ্ছেদ XVII-E** (*উচ্চ-স্বায়ত্তশাসিত ব্যবস্থা ও টুল-মধ্যস্থ প্রক্রিয়ার অখণ্ডতা*) প্রযোজ্য।
  - পুনরুদ্ধারের ক্ষমতা কখনোই কারও চ্যালেঞ্জ করার অধিকার এড়াতে ব্যবহার করা যাবে না (দেখুন [আপত্তি জানানোর সুযোগ](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)), **অনুচ্ছেদ XVII-A** (*নির্ভরযোগ্যতা ও বিশ্বাসযোগ্যতার ভিত্তি*)-এর অধীনে চ্যালেঞ্জ বা **অনুচ্ছেদ XVIII** (*নিরীক্ষা, স্বচ্ছতা ও স্বাধীন যাচাই*)-এর অধীনে স্বাধীন পরীক্ষা এড়াতেও নয়।
- **বিকল্প ব্যবস্থা মেরামত নয়:** স্বয়ংক্রিয় পুনরুদ্ধারে ব্যবস্থা আবার চললেও কোনো জানা ত্রুটি থেকে গেলে ব্যবস্থার অবস্থা চূড়ান্ত নয়, সাময়িক। তাকে বজায় রাখতে হবে:
  - **অনুচ্ছেদ XXI** (*মূল-কারণ বিশ্লেষণ ও অভিযোজনশীল প্রতিক্রিয়া*)-এর অধীনে মূল কারণ খুঁজে বের করার চলমান দায়;
  - ত্রুটি মেরামতের সম্ভাব্য সময়সীমা, যা **অনুচ্ছেদ XVIII-A** (*নিরীক্ষাযোগ্যতা ও পর্যবেক্ষণযোগ্য প্রমাণ*)-এর অধীনে প্রকাশ করতে হবে।
- **অনন্ত বিলম্ব নয়:** পরিচালনাকারীদের কাজের চাপ কমানো (দেখুন [এড়ানো সম্ভব এমন বোঝা](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) এবং [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)) নিরাপত্তা বা অধিকার-তলকে বস্তুগতভাবে প্রভাবিত করা ত্রুটি মেরামত অনির্দিষ্টকাল পিছিয়ে দেওয়ার কারণ হতে পারে না।
