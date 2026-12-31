<!-- locale: fa -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 6812435768539f5a2fa3b25c6ad29f81afad88c73a460acf4440f77099fdf46e -->
<!-- source-title: 4.2 The System Classes Compared -->
<!-- source-anchor: #42-the-system-classes-compared -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-the-system-classes-compared"></a>
#### 4.2 مقایسه رده‌های سامانه

*به زبان ساده: از رده A به پایین بخوانید و در نخستین رده‌ای که هر آزمونی در آن برآورده می‌شود توقف کنید. اگر هیچ‌کدام برآورده نشود، سامانه رده P است. سپس آزمون کامل آن را بخوانید.*

این جدول آزمون‌ها را بر حسب بُعد خلاصه می‌کند. آزمون‌های کامل در [§5 آزمون‌های رده سامانه](#5-the-system-class-tests) حاکم‌اند:

| رده سامانه | خطر | اثر | وابستگی |
|--------------|------|--------|------------|
| **رده A** | دست‌کم 25 LEQU در سال، یا [خطر وجودی](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) معتبری که سامانه به‌تنهایی می‌تواند ایجاد کند یا هیچ چیز مستقل از آن نمی‌تواند به‌موقع متوقف کند | شکست مستقیماً موجب از دست رفتن شرایط بقا می‌شود (فقط همراه آزمون وابستگی حساب می‌شود) | در بازه‌های زمانی مرتبط با بقا جایگزین عملی وجود ندارد (فقط همراه آزمون اثر حساب می‌شود) |
| **رده B** | دست‌کم 5 LEQU در سال، یا سهمی بااهمیت در [خطر وجودی](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) معتبر که به شکست مستقل دیگری نیز نیاز دارد و یک اقدام حفاظتی مستقل می‌تواند به‌موقع آن را متوقف کند | شکست کارکرد اصلی وابستگان را متوقف می‌کند، اما به‌تنهایی موجب از دست رفتن فوری شرایط بقا نمی‌شود (فقط همراه آزمون وابستگی حساب می‌شود) | برای کارکرد عادی وابستگان لازم است، هرچند جایگزینی در بازه‌های مرتبط با بقا هنوز ممکن است (فقط همراه آزمون اثر حساب می‌شود) |
| **رده C** | دست‌کم 1 LEQU در سال، یا توان [شکست آبشاری](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) میان حوزه‌ها | هماهنگی میان جمعیت‌ها یا نهادها را به‌طور بااهمیت شکل می‌دهد، یا آثار بااهمیتی دارد که به جوامع بسیاری می‌رسند | وابستگی گسترده و پایدار که جایگزینی آن میان جمعیت‌ها، سازمان‌ها یا سامانه‌های بزرگ‌تر دشوار است |
| **رده L** | دست‌کم 1/5 LEQU در سال | آثار بااهمیت بیرون از واحد خصوصی، اما محلی و قابل مهار | اتکای بیرونی معنادار، اما محدود و قابل جایگزینی |
| **رده P** (هر سه شرط باید برقرار باشد) | کمتر از 1/5 LEQU در سال | آثار خصوصی می‌مانند یا زیر همه مرزهای [اهمیت خاص حوزه](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) هستند | اتکای بیرونی معناداری وجود ندارد |

<a id="cs-local-systemic-classification-language"></a>
**«سیستمی» در اینجا (رویکرد رده‌بندی):** در این فهرست رده‌های اثر، **«سیستمی»** توان [شکست آبشاری](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) میان حوزه‌ها در میان وابستگان را می‌رساند، نه صرفاً اثر گسترده یا بزرگ‌مقیاس. این زبان رویکردی از دو چیز دیگر **متمایز** است:

- [سیستمی](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic) و [اهمیت سیستمی](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality) در تداوم، که معانی تعامل و تقویت را دارند؛
- بازه‌های اختلاف در **سطوح A/B/C/L/P** در [فصل شانزدهم §5 حل به‌موقع، سطوح اهمیت و انضباط ضد تأخیر](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) که فقط از حروف مشابه استفاده می‌کنند.
