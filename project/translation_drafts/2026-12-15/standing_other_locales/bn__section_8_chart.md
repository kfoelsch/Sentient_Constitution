<!-- Unreviewed §8 chart. Source subcore_10.040_standing_measurement.md; SHA-256 45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8. Source topology and styles retained. -->

```mermaid
flowchart TB
    subgraph PRE["তিনটি শেষ হলেই সারণি 2 ব্যবহার করুন"]
        direction LR
        P1["প্রশ্ন 1: যা ঘটেছে নিশ্চিত করুন"]
        P2["§3–§5, §6.2 প্রশ্ন 2: যাচাইকৃত সুবিধা বা ক্ষতি মাপুন"]
        P3["§7 সাংবিধানিক উৎস: প্রয়োজনীয় উৎস চিহ্নিত করুন"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["মাত্রা: গভীরতা, সংবেদনশীল সত্তার পরিসর, দুর্বলতা, সময়কাল,<br/>স্থায়িত্ব বা অপরিবর্তনীয়তা, বিস্তার ও সাংবিধানিক গুরুত্ব"]
    K["মাত্রা দিয়ে যাচাইকৃত ফল সম্পূর্ণ মূল্যায়ন করুন। শারীরিক<br/>আঘাত, মানসিক আঘাত, জবরদস্তি, স্বাধীনতা হরণ বা বিপদ, সঞ্চিত<br/>ক্ষতি ও অন্য স্বীকৃত সুবিধা বা ক্ষতি"]
    E["আনুপাতিকতায় সমন্বিত LEQU প্রভাব অনুমান করুন। মাত্রা<br/>অনুমান গড়ে, আলাদা স্লট বোনাস নয়"]
    A["সারণি 2 দিয়ে সমন্বিত অনুমান থেকে এক স্লট দিন।<br/>গুরুত্বপূর্ণ প্রতিটি মাত্রার প্রভাব ও বাদ দেওয়া মাত্রা<br/>কেন নির্ধারক নয় ব্যাখ্যা করুন"]
    M["প্রতিটি নির্ধারণ অনুসরণ, নিরীক্ষা ও চ্যালেঞ্জযোগ্য এবং<br/>অধিকারসীমা মেনে চলবে। অবদান বাইরের ওপর বোঝা চাপাবে না ও<br/>সংবিধানসম্মত হবে"]
    D["আচরণের প্রকৃতি আলাদা অনুসরণযোগ্য বর্ণনায় লিখুন। আরোপ,<br/>পর্যালোচনার তীব্রতা, সুরক্ষা, প্রতিকার বা অধ্যায় 13-এর<br/>মনোনয়ন তা নিয়ন্ত্রণ করতে পারে"]
    G["কর্তব্য, অবহেলা, উদ্দেশ্য, গোপন, পুনরাবৃত্তি, গুরুতরতা,<br/>জবরদস্তি, সহিংসতা, স্বাধীনতার বিপদ, সংশোধনযোগ্যতা বা<br/>পছন্দের ফলের জন্যই স্লট বদলাবেন না। মাত্রা থেকে প্রকৃতি<br/>অনুমান বা যাচাইকৃত মাত্রার বদলে প্রকৃতি বসাবেন না"]
    Q{"যাচাইকৃত ফল কি সমন্বিত LEQU প্রভাব বদলায়?"}
    Y(["অনুমান যতটা বদলায় স্লট ততটাই বদলায়"])
    N(["আচরণের প্রকৃতি স্লট বদলায় না"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|হ্যাঁ| Y
    Q -->|না| N
    style PRE fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style P1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P3 fill:#1e293b,stroke:#64748b,color:#ffffff
    style Dm fill:#1e293b,stroke:#64748b,color:#ffffff
    style K fill:#1e293b,stroke:#64748b,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style A fill:#1e293b,stroke:#db2777,color:#ffffff
    style M fill:#1e293b,stroke:#ea580c,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style G fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Y fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#64748b,color:#ffffff
```
