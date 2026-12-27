<!-- locale: fa -->
<!-- source-file-sha256: a166ae6e7dc53ff1dc159432f5a65da9ffcf1532b9b29862f5c47e1f49f6811f -->
<!-- canonical-section-sha256: 04d338aee393204ba1d843c74aab944e4821bc6879f6d7dd653411596bc2eec0 -->
<!-- source-title: 4.2 Weakening Defeats a Definition -->
<!-- source-anchor: #42-weakening-defeats-a-definition -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 تضعیف تعریف مانع تحقق آن است

این بخش قاعده‌ای درباره ساخت و خواندن تعریف‌هاست. اینکه آیا سامانه در عمل در تحقق تعریفی شکست خورده و کدام الگوهای گریز محسوب می‌شوند، در [Subcore 3-B §3 یکپارچگی تعریف و محدودیت‌های ضد گریز](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) و [§4 عدم انطباق بر پایه رفتار مشاهده‌پذیر سامانه](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) تعیین می‌شود.

تعریف برآورده نشده است اگر ساخت، خواندن یا کاربرد آن اجازه دهد یک جزء برآورده شود، در حالی که

- جزء دیگری را تضعیف کند، دور بزند یا با آن تعارض داشته باشد
- نتایجی پدید آورد که در کارکرد کل سامانه، معنای کامل تعریف و الزامات ارزیابی و واقعیت آن را برآورده نکنند
- تنها جزئی، در موارد گزینشی یا در شرایط خاص پذیرفته شود، به‌گونه‌ای که این پذیرش در شرایط واقعاً لازم تعریف پایدار نباشد.
