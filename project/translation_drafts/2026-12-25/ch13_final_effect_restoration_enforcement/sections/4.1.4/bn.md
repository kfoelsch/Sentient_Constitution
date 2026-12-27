<!-- locale: bn -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 পুনর্বহালের পরিধি ও পুনরাবৃত্তি-স্থায়িত্বের বিধিনিষেধ

পুনর্বহাল স্বয়ংক্রিয় ক্ষমা, নথি মোছা বা অবদান দিয়ে ক্ষতি পুষিয়ে দেওয়া নয়। অবশিষ্ট সুরক্ষা যথেষ্ট হলেই আংশিক সম্পাদন সংকীর্ণতর বিধিনিষেধের কারণ হতে পারে। প্রতিকার সম্পন্ন হলেও প্রতিরোধের প্রয়োজন শেষ হয় না। অন্যভাবে প্রতিকার শেষের পর একই ক্ষতি বা ধারা পুনরাবৃত্তি হয়েছে বলে যাচাই হলে, অথবা যাচাইকৃত পুনরাবৃত্তির ঝুঁকি থাকলে, [§3.2 প্রতিরোধ — অবস্থানের ওপর সাধারণ বিধিনিষেধ](core_12.000_violation_consequences.md#32-prevention--general-standing-locks) অনুযায়ী সাধারণ অবস্থান বিধিনিষেধ আরোপ বা চালু রাখা যায় (পুনরাবৃত্তি অব্যাহত থাকার বিধিনিষেধ)। এটি আলাদা ধরন নয় এবং [§4 বিধিনিষেধের নকশা ও প্রয়োগ](core_12.000_violation_consequences.md#4-lock-design-and-enforcement) পূরণ করতে হয়। ফোরাম সেবা, অংশীজন অংশগ্রহণ, প্রাতিষ্ঠানিক কর্তৃত্ব ও সংবিধানবিরোধী আস্থার বিধিনিষেধের বিশেষ পুনর্বহাল বিধি সাধারণ বিধির ওপর প্রাধান্য পায়। বিলুপ্তির পর পুনর্গঠন বিধিনিষেধ [§4.2 স্থায়ী বিধিনিষেধ](#42-permanent-locks)-এর স্থায়িত্ব বিধি অনুসরণ করে।
