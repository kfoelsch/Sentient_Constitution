<!-- locale: bn -->
<!-- source-file-sha256: 3ca93385c98973ad0937b9f3687c546ba3b1fc7f99528dd5be9e2054ba65b239 -->
<!-- canonical-section-sha256: 3d9323847c78b6c8bcccffded4d11b5b4930408983dd7d2f0c859621f415249a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 বিরোধের ক্রম

<a id="dispute-sequencing"></a>
ইতিমধ্যে অনুমোদিত ব্যবস্থা, প্রতিষ্ঠান বা সিদ্ধান্তের ক্ষেত্রে সাধারণ বিরোধ দুই ধাপে চলে

- প্রথমে আপত্তি ও যথাযথ প্রক্রিয়ার প্রকাশিত [ব্যবস্থায় অংশীজনের অংশগ্রহণ](definitions/subcore_03.participation_collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight) পথ ব্যবহার করে।
- সেই পথের ক্ষেত্রে নিচের কোনোটি হলে অধ্যায়টি **বিভাগ 4** অনুযায়ী প্রধান স্বার্থঝুঁকির উপযুক্ত ফোরামে বিষয় পাঠায়
  - ফল অমীমাংসিত থাকে;
  - পথটি নেই;
  - পথটি দখলকৃত; অথবা
  - আইনত প্রয়োজনীয় প্রতিকার দিতে অক্ষম।

তিনটি নিয়ম এই ক্রমকে বিলম্বের উপায় হতে দেয় না

- **সততা**, **প্রযুক্তিগত ফোরাম ক্ষেত্র**, **পরিবেশ** ও **সাংবিধানিক** ফোরাম নিজ ক্ষেত্র প্রধান স্বার্থঝুঁকি হলে ডিফল্টভাবে নেতৃত্ব দেয়। এটিই সাধারণ ক্রম, যা এড়ানোর অনুমতি নেই।
- অসমাপ্ত অভ্যন্তরীণ প্রক্রিয়া, «নিঃশেষ» নাম বা অভ্যন্তরীণ পর্যালোচনা শেষ হয়নি এমন দাবি ওই প্রধান ফোরামগুলোকে বিলম্বিত, তাদের মূল বিষয়ের সিদ্ধান্ত সরিয়ে দিতে বা **অনুচ্ছেদ XXX-C** (*সময়মতো নিষ্পত্তি ও বিলম্বরোধের ভিত্তি*)-এর সময়সীমা শেষ করতে পারে না।
- অপেক্ষা অধিকার, প্রমাণ, স্বাধীনতা বা হারানো বিষয় পুনরুদ্ধারের বাস্তব উপায়কে গুরুতর ঝুঁকিতে ফেললে সরাসরি প্রবেশ খোলা থাকে।

```mermaid
flowchart TB
  dispute[ইতিমধ্যে অনুমোদিত ব্যবস্থায় সাধারণ বিরোধ]
  challengePath[["ব্যবস্থায় অংশীজনের অংশগ্রহণের প্রকাশিত আপত্তিপথ<br/><br/>এই অধ্যায়ের বাইরে"]]
  stillOpen["এখনও বিতর্কিত, অনুপস্থিত, দখলকৃত বা প্রতিকার দিতে অক্ষম"]
  route[পঞ্চদশ অধ্যায় প্রধান স্বার্থঝুঁকি অনুযায়ী পাঠায়]
  lead["প্রধান পরিবার: সচেতন সত্তা, প্রযুক্তিগত, প্রাতিষ্ঠানিক, পরিবেশ, সততা বা সাংবিধানিক"]
  direct["বিলম্ব অধিকার, প্রমাণ, স্বাধীনতা বা পুনরুদ্ধার বিপন্ন করলে সরাসরি প্রবেশ"]
  dispute -.-> challengePath
  challengePath -.-> stillOpen
  stillOpen --> route
  route --> lead
  dispute --> direct
  direct --> route
  style dispute fill:#1e293b,stroke:#64748b,color:#ffffff
  style challengePath fill:#1e293b,stroke:#0f766e,color:#ffffff
  style stillOpen fill:#1e293b,stroke:#ea580c,color:#ffffff
  style route fill:#1e293b,stroke:#ea580c,color:#ffffff
  style lead fill:#1e293b,stroke:#ea580c,color:#ffffff
  style direct fill:#1e293b,stroke:#ea580c,color:#ffffff
```
