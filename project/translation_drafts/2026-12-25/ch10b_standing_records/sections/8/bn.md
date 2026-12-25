<!-- locale: bn -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 60c7491a897a97b7bfdc274b8c25e086ab5ccb7522ce3afd34dadf53b21feae5 -->
<!-- source-title: 8. Handling a Standing Record -->
<!-- source-anchor: #8-handling-a-standing-record -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="8-handling-a-standing-record"></a>

### 8. অবস্থান নথি পরিচালনা

<details>
<summary><strong><span style="color: #2563eb;">অনুসরণ</span></strong></summary>

- পূর্ববর্তী:
  - **এই ফাইল:**
    - [§7](#7-record-custody-and-opening-authority) (*প্রতিটি আসনের অধিকারী ও বাদ পড়া পক্ষ*);
    - [§4.2](#42-silence-is-the-default) (*যাচাইকৃত সূচক ও বিষয়কে বিজ্ঞপ্তি*);
    - [§6.1](#61-minimum-record-contents) (*ন্যূনতম বিষয়বস্তু ও পর্যালোচনার অবস্থা*);
    - [§6.4](#64-versioning) (*সংস্করণ ব্যবস্থাপনা*);
  - **প্রমাণ:**
    - [প্রমাণ সংরক্ষণ](definitions/transparency_and_audit.md#defo13-evidence-preservation) (*প্রমাণের হেফাজতধারা*)।
- স্তম্ভগুলো **জবাবদিহি** (প্রতিটি এন্ট্রির জন্য নির্দিষ্ট কর্তা জবাব দেন) ও **তদারকি** (কেউ নিজের দাবি যাচাই করেন না)। প্রধান লক্ষ্য **সমৃদ্ধি** ও **ধারাবাহিকতা**।
- সঙ্গে পড়ুন:
  - **প্রমাণ ও সৎ বিশ্বাস:**
    - [Subcore 3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C §7) (*নথিকারক ও পক্ষের বক্তব্যে যাচাই আসনের প্রয়োগ করা প্রমাণের মান*);
    - [Good Faith](definitions/truth_and_publication.md#defa-i4-good-faith) (*অকপটতার অনুমান, নির্ভুলতার নয়*);
  - **চ্যালেঞ্জ:**
    - [চ্যালেঞ্জযোগ্যতা](definitions/accountability_and_redress.md#defa-s17-contestability) ও
    - [অনুচ্ছেদ XVII-A](core_04.030_rights_part_d.md#article-xvii-a-reliability-and-trustworthiness-baseline) (*নথিতে উত্থাপিত চ্যালেঞ্জ দাখিলের আগেই লগ ও প্রেরণ হয়*);
    - [Chapter Sixteen §5](core_16.000_forum.md#5-forum-cases-intakes-seats-records-and-contests) (16.000 §5) (*ফোরামে পৌঁছানোর পর নথির চ্যালেঞ্জ*);
  - **সময় ও অনুলিপি:**
    - [Chapter Seventeen §5](core_17.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (17.000 §5) (*হেফাজতকারী যে শ্রেণিভিত্তিক সময়সীমা বাড়াতে পারেন না*) ও
    - [Article XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*আন্তঃকার্যক্ষমতা, বহনযোগ্যতা ও প্রস্থানের অখণ্ডতা*) (*নিজের নথির অনুলিপিতে যা বাদ দেওয়া যায়*);
    - [Article XXX-C](core_04.050_rights_part_f.md#article-xxx-c-timely-resolution-and-anti-delay-floor) (*সময়মতো নিষ্পত্তি ও বিলম্ববিরোধী সীমা*); এবং
    - [Subcore 17-D §4 Retention Classes and Physical Backup](subcore_17.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) (*অপরিহার্য নথি ও তাদের ভৌত ব্যাকআপের স্থান*)।
- পরবর্তী উৎস: [Subcore 10-D §3 Question 2 measures only Standing Records entered under §7 and this section](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [উপমূল 10-F অবস্থান সমন্বয়](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*প্রশ্ন 3-এর ফল দায় চিহ্নিত নথি পর্যন্ত অনুসরণ*)।

</details>

<br>

*সহজ কথায়, হেফাজত স্থির হলে পাঁচটি নিয়ম নথি পরিচালনা নিয়ন্ত্রণ করে। আগের নথিকারকের বক্তব্য ওজন করে দেখা প্রমাণ, সিদ্ধান্ত নয় ([§8.1 Recorder Statements Are Inputs](#81-recorder-statements-are-inputs))। প্রতিটি পরিবর্তনে কে, কোন কর্তৃত্বে ও কার অনুরোধে করেছেন তা থাকে ([§8.2 Attributed Entry](#82-attributed-entry))। চ্যালেঞ্জ পৌঁছানোর দিন লগ ও প্রেরণ হয় ([§8.3 Challenge Received on the Standing Record](#83-challenge-received-on-the-standing-record))। হেফাজতের প্রশ্ন অপেক্ষার কারণ নয় এবং রাখা মানে মালিকানা নয় ([§8.4 Custody Is Not Delay, and Custody Is Not Ownership](#84-custody-is-not-delay-and-custody-is-not-ownership))। সর্বোচ্চ স্তরের নথির একাধিক অঞ্চলে ভৌত ব্যাকআপ থাকে এবং যেকোনো সত্তা নিজের নথির প্রত্যয়িত ভৌত অনুলিপি খরচে চাইতে পারেন ([§8.5 Physical Backup and Certified Copies](#85-physical-backup-and-certified-copies))।*

