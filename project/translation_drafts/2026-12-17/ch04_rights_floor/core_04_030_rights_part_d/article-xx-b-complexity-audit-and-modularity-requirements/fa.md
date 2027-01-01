<!-- locale: fa -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: de5c8d6c06d1adf34dd77dc965d87dbcea1750654c94f3b8dbeea098534860fb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### ماده XX-B: ممیزی پیچیدگی و الزامات ماژولار بودن
<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- مبانی بالادستی: اصول فصل دوم
  - [§4 ایمنی](core_02.000_values_principles.md#4-safety-harm-constraint)،
  - [زیرمجموعه 8-B §4 ارزیابی گواهی کل سامانه](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4)، از طریق
  - [زیرمجموعه 8-B §6 ارزیابی‌های کف حقوق و حوزه‌ها](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)، و
  - [فصل دوم §17.5 معماری ماژولار و انضباط وابستگی](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) (2.050 §17.5)، و
  - [فصل دوم §20 کاربرد یکپارچه](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">تعریف‌ها (O · M · A · C)</span></strong></summary>

- [ممیزی‌پذیری](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [وابستگی](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [یکپارچگی مرز سامانه](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-c)

</details>

<strong><span style="color: #2563eb;">اجرا:</span></strong> [فهم‌پذیری و سرپرستی پیچیدگی](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship).

*به زبان ساده: پیچیدگی را نمی‌توان — از راه‌های فنی، سازمانی، قراردادی یا رویه‌ای — به دیواری در برابر ممیزی، اعتراض یا اصلاح تبدیل کرد.*

این ماده حداقل‌های ممیزی پیچیدگی، ماژولار بودن، منع لایه‌گذاریِ مانع و هم‌ترازی پروتکل را تعیین می‌کند:

- **ممیزی پیچیدگی و ماژولار بودن:** سامانه‌های حیاتی باید امکان ارزیابی مستقل موارد زیر را فراهم کنند:
  - پیچیدگی؛
  - درهم‌تنیدگی وابستگی‌ها؛
  - شیوه‌های شکست؛
  - مرزهایی که در آن مسئولیت یا مشاهده‌پذیری واگذار می‌شود.
- **معماری ماژولار:** سامانه‌های حیاتی **باید** چنان ساختاربندی شوند که مؤلفه‌ها، مسئولیت هر مؤلفه و وابستگی میان مؤلفه‌ها مستقلاً قابل شناسایی و بررسی باشند. وابستگی‌ها باید در رابط‌ها اعلام شوند، از آنچه کارکرد لازم دارد گسترده‌تر نباشند و با همان مرزهای مورد ممیزی نقشه‌برداری شوند. مسئولیت و مشاهده‌پذیری باید در هر مرز داخلی حفظ شود. ساختار ماژولاری که مسئولیت را پنهان کند یا ممیزی کل سامانه را ناکام بگذارد، طبق بند بعدی لایه‌گذاریِ مانع است و این الزام را برآورده نمی‌کند.
- **منع لایه‌گذاریِ مانع:** پیچیدگی را نمی‌توان از طریق لایه‌گذاری فنی، سازمانی، قراردادی یا رویه‌ای برای ناکام گذاشتن ممیزی، اعتراض یا اصلاح به کار برد. این کف حقوق برای انضباط سطح اصول در [فصل دوم §5.2.4 (*انضباط منع استفاده از پیچیدگی برای ناکام گذاشتن حقوق*)](core_02.000_values_principles.md#524-complexity-as-defeat-discipline) است.
- **هم‌ترازی پروتکل:** ارزیابی باید با موارد زیر سازگار باشد:
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*فهم‌پذیری و سرپرستی پیچیدگی*) — *فهم‌پذیری و سرپرستی پیچیدگی***؛
  - الزامات پذیرفته‌شده برای پیاده‌سازی ارائه و معماری.

  هرگاه CS-4.315 (*فهم‌پذیری و سرپرستی پیچیدگی*) و پیاده‌سازیِ گنجانده‌شده تعارض داشته باشند، الزام دارای [کامل‌ترین اثر حمایتی](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i8-fullest-protective-effect) حاکم است.
