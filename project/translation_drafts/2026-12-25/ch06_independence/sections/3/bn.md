<!-- locale: bn -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 5c5bdf482880c3642b97f0cb7c99fb45a906f093f4f52214fec573c182b82634 -->
<!-- source-title: 3. Four-Seat Constitutional Requirement -->
<!-- source-anchor: #3-four-seat-constitutional-requirement -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. চার-সিটের সাংবিধানিক প্রয়োজনীয়তা

<details>
<summary><strong><span style="color: #2563eb;">সূত্র-অনুসরণ</span></strong></summary>

- পূর্বসূত্র: [§1](#1-purpose-role-and-scope); [2.050 §17.3](core_02.050_governance_incentive_application.md#173-separation-of-duties); [2.040 §16.1](core_02.040_stewardship_capacity_principles.md#161-shared-stewardship-standard)।
- পরবর্তী: [§4](#4-independence-conflict-and-control-lines) থেকে [§10](#10-relationship-to-later-processes); [S6-A §6](subcore_06.010_constitutional_lanes.md#6-seat-catalog--process-role-archetypes-and-operational-boundaries) (*আসন তালিকা — প্রক্রিয়া-ভূমিকার আদর্শরূপ ও অপারেশনাল সীমা*)।
- একমাত্র অনুমোদিত সম্মিলিত ব্যবস্থাপনার পথের জন্য সঙ্গে পড়ুন [§7](#7-proportional-scaling-and-merged-hosting)।

</details>

<br>

*সহজ ভাষায়: প্রতিটি বস্তুগতভাবে বাধ্যতামূলক কাজে চারটি ভূমিকা থাকে—অনুরোধ বা কাজ করা, যাচাই, সরকারি নথি রাখা এবং আপত্তি শোনা। ছোট সংস্থাকে একটি দপ্তরে অনুমোদিত জোড়া ভূমিকা রাখার অনুমতি দেওয়া হলেও ভূমিকা আলাদা থাকে।*

<details>
<summary><strong><span style="color: #2563eb;">পাঠক-নির্দেশনা (অপারেশনাল নয়): চার-আসনের মানচিত্র</span></strong></summary>

> **পাঠক মানচিত্র (অপারেশনাল নয়)।** এই চিত্রে চারটি আসন এবং একটি প্রচলিত নথি-জীবনচক্র দেখানো হয়েছে। এটি পঞ্চম বাস্তবায়ন-আসন যোগ করে না, প্রতিটি কাজের আগে পর্যালোচনা শেষ করার শর্ত দেয় না, বা এই অংশ ও §§3–6-এর কার্যকর নিয়ম পরিবর্তন করে না।

</details>

<br>

```mermaid
flowchart TB
    subgraph Scope["পরিধি ও বস্তুগত গুরুত্ব"]
        direction LR
        A["গুরুত্বপূর্ণ সিদ্ধান্ত<br/><br/>অথবা সরকারি নথি"]
        H["সংবেদনশীল ও AI তত্ত্বাবধায়কদের জন্য<br/><br/>একই পৃথকীকরণ নিয়ম"]
        M["সম্ভাব্য ক্ষতি, নির্ভরতা,<br/><br/>বা পরিসর বাড়লে আরও শক্ত পৃথকীকরণ দরকার"]
        A --> M
        H --> M
    end
    X["সূচনা-আসন নিজের কাজ যাচাই করতে পারে না;<br/><br/>যাচাইকারী একই সঙ্গে নথি রাখতে পারে না<br/>বা আপত্তি শুনতে পারে না"]
    Map["চার্টারের ভূমিকা মানচিত্র<br/><br/>এই কাজের জন্য আসন বরাদ্দ করে"]
    subgraph Seats["চারটি মূল আসন"]
        direction TB
        I["সূচনা-আসন<br/><br/>অনুরোধ, প্রস্তাব, পরিচালনা,<br/>দাবি বা কাজ শুরু করা"]
        V["যাচাই-বা-অনুমোদন আসন<br/><br/>প্রমাণ ও কর্তৃত্ব যাচাই;<br/>অনুমোদন, শর্ত আরোপ বা প্রত্যাখ্যান"]
        E["নথি-আসন<br/><br/>সরকারি নথি প্রবেশ, সংস্করণ, সংরক্ষণ<br/>ও প্রকাশ করা"]
        C["আপত্তি-আসন<br/><br/>আপত্তি গ্রহণ ও পর্যালোচনা;<br/>সংশোধন, সীমিত বা প্রেরণ"]
        I -.->|সাধারণ নথি-জীবনচক্র| V
        V -.->|অনুমোদন| E
        E -.-> C
        Z["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    end
    Act["অনুমোদিত সিদ্ধান্ত<br/><br/>বাস্তবায়ন বা প্রয়োগ"]
    M --> X
    X --> Map
    Map --> I
    Map --> V
    Map --> E
    Map --> C
    E -.->|নথিভুক্ত পরিধি| Act
    C -.->|নিশ্চিত বা সংশোধিত ফল| Act
    style A fill:#1e293b,stroke:#64748b,color:#ffffff
    style H fill:#1e293b,stroke:#0f766e,color:#ffffff
    style M fill:#1e293b,stroke:#64748b,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Map fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style E fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Act fill:#1e293b,stroke:#9333ea,color:#ffffff
    style Z fill:none,stroke:none
```

আসন-বাক্সের ভেতরের বিন্দুযুক্ত তীর সাধারণ নথি-জীবনচক্র দেখায়। বাস্তবায়নের দিকে তীরগুলো অনুসরণ-সংযোগ, পর্যালোচনা শেষ না হওয়া পর্যন্ত অপেক্ষার বাধ্যতামূলক ক্রম নয়।

প্রতিটি বস্তুগতভাবে বাধ্যতামূলক কাজে কার্যগতভাবে পৃথক চারটি আসন থাকে। অধ্যায় তিন তাদের প্রামাণিক অর্থ দেয়; এই অংশ প্রক্রিয়াগুলোর মধ্যে আসন-বিন্যাস ও অসামঞ্জস্যের নিয়ম নির্ধারণ করে:

1. **[সূচনা-আসন](definitions/subcore_03.accountability_governance_architecture.md#defa-s32-initiating-seat)** — কাজের অনুরোধ, প্রস্তাব, পরিচালনা, দাবি বা অন্যভাবে সূচনা করে।
2. **[যাচাই-বা-অনুমোদন আসন](definitions/subcore_03.accountability_governance_architecture.md#defa-s39-verify-or-authorize-seat)** — শাসনকারী মানদণ্ড অনুযায়ী প্রমাণ ও কর্তৃত্ব যাচাই করে এবং কাজ যাচাই, অনুমোদন, প্রত্যাখ্যান বা শর্তযুক্ত করে।
3. **[নথি-আসন](definitions/subcore_03.accountability_governance_architecture.md#defa-s37-record-seat)** — যাচাই-বা-অনুমোদন আসনের সিদ্ধান্তের [কাজের নথি](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) প্রবেশ, সংস্করণ, ধারণ, সংরক্ষণ ও প্রকাশ করে।
4. **[আপত্তি-আসন](definitions/subcore_03.accountability_governance_architecture.md#defa-s31-contest-seat)** — আপত্তি গ্রহণ ও পর্যালোচনা করে, অনুমোদিত হলে সংশোধন বা সীমা নির্ধারণের আদেশ দেয়, এবং কর্তৃত্বের বাইরের বিষয় অন্যত্র পাঠায়।

এই আসনগুলো মানব এবং AI তত্ত্বাবধায়ক—উভয়ের ক্ষেত্রেই সমভাবে প্রযোজ্য। কোনো সিস্টেম কাজটি সম্পন্ন করে, এতে সম্মতি দেয় এবং পরে নিজের লগকেই প্রমাণ হিসেবে ব্যবহার করলে, সেটি একই সঙ্গে সূচনা, যাচাই ও নথি-আসনে বসে আছে। প্রক্রিয়া স্বয়ংক্রিয় করলেই যাচাই স্বাধীন হয় না।

একই কাজের ক্ষেত্রে নিচের সমন্বয়গুলো নিষিদ্ধ:

- সূচনা-আসন নিজের কাজ যাচাই বা অনুমোদন করতে পারবে না;
- যাচাই-বা-অনুমোদন আসন নথি-আসন ধারণ করতে পারবে না;
- যাচাই-বা-অনুমোদন আসন আপত্তি-আসন ধারণ করতে পারবে না; এবং
- কোনো ব্যবস্থার অপারেটর সেই ব্যবস্থা সম্পর্কিত কাজ, অথবা কোনো প্রতিষ্ঠানের পরিচালন কর্তৃপক্ষ সেই প্রতিষ্ঠান সম্পর্কিত কাজ যাচাই বা অনুমোদন করতে পারে না।

পরবর্তী অধ্যায় বা অন্তর্ভুক্ত বাস্তবায়ন-পাঠ নির্দিষ্ট প্রক্রিয়ার জন্য অতিরিক্ত জুটি নিষিদ্ধ করতে পারে। এখানে নিষিদ্ধ জুটির অনুমতি দিতে পারে না।

কার্যগত চার-আসনের ন্যূনতম মান সব শ্রেণিতে প্রযোজ্য। শ্রেণি অনুযায়ী প্রশ্ন হলো, আসনগুলো একত্র করা বা একই ধারকের কাছে রাখা যাবে কি না: শ্রেণি C-এর পরিধিতে কাজ করা প্রতিষ্ঠান বা সিস্টেমের জন্য চার আসনের পূর্ণ পৃথকীকরণ সর্বদা সুপারিশ করা হয়; শ্রেণি B-এর পরিধিতে প্রায় সবসময় এটি বাধ্যতামূলক হওয়া উচিত; আর শ্রেণি A-তে এটি সর্বদা বাধ্যতামূলক। পরিধি মিশ্র হলে বা শ্রেণিবিন্যাস অনিশ্চিত হলে, নথি কম মাত্রার পক্ষে প্রমাণ না দেওয়া পর্যন্ত প্রযোজ্য সর্বোচ্চ অবস্থানটি প্রয়োগ করুন।
