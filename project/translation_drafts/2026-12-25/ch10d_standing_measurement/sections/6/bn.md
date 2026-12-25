<!-- locale: bn -->
<!-- source-file-sha256: ea0ca0b79dfa47394eda875aa282c7e9e457e98ac85f36c69b6e38b8ea17ac8c -->
<!-- canonical-section-sha256: 9431bc9dfd87607870e1ef359e60bd34c21e51880a82db829558af29df5bde03 -->
<!-- source-title: 6. Slot Grammar and Shared Scaling -->
<!-- source-anchor: #6-slot-grammar-and-shared-scaling -->
<!-- translation-status: AI-assisted, unreviewed -->

### 6. স্লট ব্যাকরণ ও অভিন্ন স্কেলিং

<details>
<summary><strong><span style="color: #2563eb;">অনুসরণ</span></strong></summary>

- পূর্ববর্তী: [§4 মাত্রা ও তীব্রতার উপকরণের মাত্রা](#4-magnitude-and-severity-input-dimensions).
- সঙ্গে পড়ুন: [§8 অভিন্ন আনুপাতিক LEQU স্কেল — অবদান ও লঙ্ঘন অক্ষ](#8-unified-proportional-lequ-scale--contribution-and-violation-axes).

</details>

<br>

<a id="651-what-the-slot-grammar-does"></a>
<a id="661-what-the-slot-grammar-does"></a>
<a id="671-what-the-slot-grammar-does"></a>
<a id="711-what-the-slot-grammar-does"></a>

*সহজ কথায়, এই বিভাগ দুটি পৃথক অক্ষের প্রতিটিতে নয়টি সম্ভাব্য অবস্থানের সামঞ্জস্যপূর্ণ নাম দেয় এবং প্রভাব কীভাবে মাপা হয় তা ব্যাখ্যা করে। একটি অক্ষে যাচাইকৃত অবদান এবং অন্যটিতে যাচাইকৃত লঙ্ঘন নথিভুক্ত হয়। একই নম্বর অক্ষ দুটিকে এক করে না বা সাহায্য দিয়ে ক্ষতি পুষিয়ে নিতে দেয় না। **বিভাগ 8**-এর অভিন্ন মাপ আনুপাতিক LEQU প্রভাব অনুযায়ী উভয় অক্ষে অবস্থান নির্ধারণ করে।*

স্লট ব্যাকরণে **1** থেকে **9** পর্যন্ত `s` স্লট নম্বর ব্যবহৃত হয়। প্রতিটি অক্ষের নিজস্ব স্লট অবস্থান রয়েছে:

- **Contribution Axis** ইতিবাচক অবদানের প্রকৃতি নথিভুক্ত করে; এবং
- **Violation Axis** যাচাইকৃত লঙ্ঘন-নির্ণয় নথিভুক্ত করে।

একই স্লট নম্বর দুই অক্ষেই থাকতে পারে, কিন্তু অক্ষ দুটি পৃথক থাকে। অবদানের স্লট লঙ্ঘনের স্লট নয়, এবং লঙ্ঘনের স্লট অবদানের স্লট নয়।
