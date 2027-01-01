<!-- locale: bn -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 42042cc2d4e08248b9be9fd27a84ab363c916d62fe155ee782a43b5db5302437 -->
<!-- source-title: 1. Purpose, Role, and Scope -->
<!-- source-anchor: #1-purpose-role-and-scope -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="1-purpose-role-and-scope"></a>
### 1. উদ্দেশ্য, ভূমিকা ও পরিসর

<details>
<summary><strong><span style="color: #2563eb;">সূত্র</span></strong></summary>

- মূল সূত্র: [অষ্টম অধ্যায় ব্যবস্থা সামঞ্জস্য প্রত্যয়ন](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) (8.000); [উপমূল 8-B ব্যবস্থা সামঞ্জস্য প্রত্যয়ন মূল্যায়ন](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- সঙ্গে পড়ুন:
  - [ঝুঁকি](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
  - [গুরুত্বপূর্ণ প্রভাব](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact);
  - [নির্ভরতা](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency); এবং
  - [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*ব্যবস্থা শ্রেণিবিন্যাসের প্রক্রিয়া*).

</details>

<br>

*সহজ কথায়, এই ফাইল বলে একটি ব্যবস্থার ক্ষেত্রে কত বড় বিষয় জড়িত। বাস্তব প্রভাব অনুযায়ী প্রতিটি ব্যবস্থা একটি প্রভাবের শ্রেণি ও নির্ভরতার ধরন পায়, আর সেই শ্রেণি সংবিধানজুড়ে তার তদারকি, কর্তব্য ও অভিভাবকত্বের যত্ন নির্ধারণ করে।*

**উদ্দেশ্য:** উপমূল 8-A প্রকৃত ঝুঁকি, প্রভাব ও নির্ভরতা অনুযায়ী ব্যবস্থা শ্রেণিবিন্যাসের একক সাংবিধানিক মান নির্ধারণ করে, যাতে কর্তব্য, তদারকি ও অভিভাবকত্ব জড়িত বিষয়ের অনুপাতে হয়।

**ভূমিকা:** অবস্থান:

- [অষ্টম অধ্যায় ব্যবস্থা সামঞ্জস্য প্রত্যয়ন](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) এবং [উপমূল 8-B — ব্যবস্থা সামঞ্জস্য প্রত্যয়ন — মূল্যায়ন](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) ব্যবস্থা শ্রেণিবিন্যাসকে প্রত্যয়ন ও পর্যালোচনায় প্রয়োগ করে।
- [তৃতীয় অধ্যায় ভিত্তিমূলক সংজ্ঞা](core_03.000_definitions_home.md#chapter-three-foundational-definitions) প্রামাণ্য সংজ্ঞাগুলো নির্ধারণ করে *ঝুঁকি*, *গুরুত্বপূর্ণ প্রভাব*, এবং *নির্ভরতা*; এই উপমূল সেই অর্থ ব্যবহার করে ব্যবস্থা কীভাবে শ্রেণিবদ্ধ হয় তা নির্ধারণ করে।
- [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*ব্যবস্থা শ্রেণিবিন্যাসের প্রক্রিয়া*) শ্রেণিবিন্যাস নথিভুক্ত, প্রকাশ, নিরীক্ষা ও চ্যালেঞ্জ করার পদ্ধতি নির্ধারণ করে। §9 (*সরল শ্রেণিবিন্যাস চ্যালেঞ্জ পদ্ধতি*) এ বিষয়ে চ্যালেঞ্জ কীভাবে [ক্ষেত্রবিশেষের গুরুত্ব](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) সেই পথে চলে তা নির্ধারণ করে।
- [CS-19.305](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship) (*অত্যাবশ্যক ব্যবস্থার অভিভাবকত্ব*) অভিভাবকের বাধ্যবাধকতা নির্ধারণ করে। [উপমূল 9-A §6 অভিভাবক হিসেবে শ্রেণিবিন্যাস](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) কে অভিভাবক তা নির্ধারণ করে।

**উপমূলের পরিসর:** এই উপমূল অন্তর্ভুক্ত করে:

- **ব্যবস্থা শ্রেণিবিন্যাস:**
  - [§3 ব্যবস্থা কীভাবে শ্রেণিবদ্ধ করতে হয়](#3-how-to-classify-a-system) ধাপ, ব্যবস্থার সীমানা, মূল মাত্রা (ঝুঁকি, প্রভাব, নির্ভরতা ও সামগ্রিক প্রভাব), টিকে থাকার সময়সীমা, পরিচালনাগত গুরুত্ব এবং সময়গত ও প্রতিপক্ষগত গতিশীলতা নির্ধারণ করে;
  - [§4 ব্যবস্থার শ্রেণি নির্ধারণ](#4-finding-the-system-class) পরীক্ষার ক্রম, সর্বোচ্চ প্রযোজ্য শ্রেণির নিয়ম ও ঝুঁকির রেখা নির্ধারণ করে এবং ঝুঁকি, প্রভাব ও নির্ভরতা অনুযায়ী পাঁচটি প্রভাবের শ্রেণি তুলনা করে;
  - [§5 ব্যবস্থার শ্রেণির পরীক্ষা](#5-the-system-class-tests) পূর্ণ পরীক্ষা দেয় **শ্রেণি A**, **শ্রেণি B**, **শ্রেণি C**, **শ্রেণি L**, এবং **শ্রেণি P**;
  - [§6 নির্ভরতার ধরন (Dep-A–P)](#6-dependency-types-dep-ap) মানসম্মত নির্ভরতার বিভাগ নির্ধারণ করে (**Dep-A** থেকে **Dep-P**);
- **কর্তব্য ও পুনঃশ্রেণিবিন্যাস:**
  - [§7 প্রতিটি ব্যবস্থার শ্রেণির কর্তব্য](#7-duties-for-each-system-class) অনুপাতভিত্তিক কর্তব্যের নির্দেশ দেয়, যা [উপমূল 8-G ব্যবস্থার শ্রেণি অনুযায়ী কর্তব্য](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) নির্ধারণ করে;
  - [§8 পুনঃশ্রেণিবিন্যাস](#8-reclassification) কখন ব্যবস্থা পুনর্মূল্যায়িত হবে, মূল্যায়ন কত গভীর হবে, কী তাকে উচ্চতর শ্রেণিতে নেবে এবং ভেতরের লোকেরা কীভাবে সীমা অতিক্রমের কথা জানাবে তা নির্ধারণ করে;
- **চ্যালেঞ্জ ও উদাহরণ:**
  - [§9 সরল শ্রেণিবিন্যাস চ্যালেঞ্জ পদ্ধতি](#9-light-classification-challenge-procedure) কাউকে বন্ধ না করে কীভাবে শ্রেণিবিন্যাস চ্যালেঞ্জ করা হয় তা নির্ধারণ করে; এবং
  - [§10 সাধারণ প্রয়োগের উদাহরণ](#10-ordinary-application-examples) পরীক্ষাগুলো বাজার, প্ল্যাটফর্ম ও অন্যান্য মধ্যস্থতাকারীর ক্ষেত্রে কীভাবে প্রযোজ্য তা দেখায়।
