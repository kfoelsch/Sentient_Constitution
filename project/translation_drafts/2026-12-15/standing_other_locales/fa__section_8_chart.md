<!-- Unreviewed §8 chart. Source subcore_10.040_standing_measurement.md; SHA-256 45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8. Source topology and styles retained. -->

```mermaid
flowchart TB
    subgraph PRE["جدول 2 را فقط پس از تکمیل هر سه به کار ببرید"]
        direction LR
        P1["پرسش 1: تأیید رخداد"]
        P2["§3–§5، §6.2 پرسش 2: سنجش منفعت یا زیان تأییدشده"]
        P3["§7 منابع قانون اساسی: شناسایی منابع لازم"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["ابعاد: عمق، دامنه موجودات دارای احساس، آسیب‌پذیری، مدت،<br/>دوام یا برگشت‌ناپذیری، گستره و اهمیت قانون اساسی"]
    K["پیامدهای تأییدشده را با ابعاد کامل بسنجید. آسیب جسمی،<br/>ترومای روانی، اجبار، محرومیت یا خطر آزادی، آسیب انباشته و<br/>دیگر منفعت یا زیان قابل شناسایی"]
    E["تناسب را برای برآورد اثر یکپارچه LEQU اعمال کنید. ابعاد<br/>برآورد را شکل می‌دهند و امتیاز مستقل نیستند"]
    A["یک سطح از برآورد یکپارچه با جدول 2 تعیین کنید. اثر هر بُعد<br/>مهم و علت تعیین‌کننده نبودن ابعاد حذف‌شده را توضیح دهید"]
    M["هر تعیین باید قابل ردیابی، حسابرسی و اعتراض و مطابق کف<br/>حقوق باشد. مشارکت نباید بار را بیرونی کند و باید با قانون<br/>اساسی همسو باشد"]
    D["ماهیت رفتار را در توصیفگرهای جداگانه قابل ردیابی ثبت کنید.<br/>می‌توانند انتساب، شدت بازبینی، حفاظت، جبران یا تعیین فصل<br/>سیزده را کنترل کنند"]
    G["فقط به دلیل وظیفه، سهل‌انگاری، قصد، پنهان‌کاری، تکرار،<br/>تشدید، اجبار، خشونت، خطر آزادی، اصلاح‌پذیری یا پیامد<br/>ترجیحی سطح را تغییر ندهید. ماهیت را از بزرگی استنباط یا<br/>جایگزین بزرگی تأییدشده نکنید"]
    Q{"آیا پیامدهای تأییدشده اثر یکپارچه LEQU را تغییر می‌دهند؟"}
    Y(["سطح فقط به اندازه تغییر برآورد تغییر می‌کند"])
    N(["ماهیت رفتار سطح را تغییر نمی‌دهد"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|بله| Y
    Q -->|خیر| N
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
