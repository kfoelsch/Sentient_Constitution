<!-- locale: bn -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: de5c8d6c06d1adf34dd77dc965d87dbcea1750654c94f3b8dbeea098534860fb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### অনুচ্ছেদ XX-B: জটিলতা নিরীক্ষা ও মডিউলার কাঠামোর আবশ্যকতা
<details>
<summary><strong><span style="color: #2563eb;">সূত্র-সংযোগ</span></strong></summary>

- উর্ধ্বতন ভিত্তি: দ্বিতীয় অধ্যায়ের নীতিমালা: [§4 নিরাপত্তা](core_02.000_values_principles.md#4-safety-harm-constraint), [সাবকোর 8-B §4 সমগ্র-ব্যবস্থা প্রত্যয়ন মূল্যায়ন](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation), [সাবকোর 8-B §6 অধিকার-তল ও ক্ষেত্র মূল্যায়ন](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), [§17.5 মডিউলার স্থাপত্য ও নির্ভরতা শৃঙ্খলা](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline), এবং [§20 সমন্বিত প্রয়োগ](core_02.050_governance_incentive_application.md#20-integrated-application)।
</details>

<details>
<summary><strong><span style="color: #2563eb;">সংজ্ঞা (O · M · A · C)</span></strong></summary>

- [নিরীক্ষাযোগ্যতা](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [নির্ভরতা](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [ব্যবস্থা-সীমানার অখণ্ডতা](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-c)

</details>

<strong><span style="color: #2563eb;">বাস্তবায়ন:</span></strong> [বোধগম্যতা ও জটিলতা-পরিচালনা](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship)।

*সহজ কথায়: প্রযুক্তিগত, সাংগঠনিক, চুক্তিগত বা প্রক্রিয়াগত জটিলতা নিরীক্ষা, আপত্তি বা সংশোধনের পথে দেয়াল হতে পারে না।*

এই অনুচ্ছেদ জটিলতা নিরীক্ষা, মডিউলার কাঠামো, স্তর দিয়ে আড়াল রোধ এবং প্রোটোকল সামঞ্জস্যের ন্যূনতম মান নির্ধারণ করে:

- **জটিলতা নিরীক্ষা ও মডিউলার কাঠামো:** গুরুত্বপূর্ণ ব্যবস্থায় জটিলতা, নির্ভরতার জড়াজড়ি, ব্যর্থতার ধরন এবং যেখানে দায়িত্ব বা পর্যবেক্ষণযোগ্যতা হস্তান্তর হয় সেই সীমানার স্বাধীন মূল্যায়ন সম্ভব হতে হবে।
- **মডিউলার স্থাপত্য:** উপাদান, প্রতিটির দায়িত্ব এবং পারস্পরিক নির্ভরতা আলাদাভাবে শনাক্ত ও পরীক্ষা করা যায় এমনভাবে গুরুত্বপূর্ণ ব্যবস্থা গড়তে হবে। নির্ভরতাগুলো ইন্টারফেসে ঘোষণা করতে হবে, কাজের প্রয়োজনের চেয়ে বিস্তৃত করা যাবে না এবং নিরীক্ষিত একই সীমানায় মানচিত্রভুক্ত করতে হবে। প্রতিটি অভ্যন্তরীণ সীমানায় দায়িত্ব ও পর্যবেক্ষণযোগ্যতা বজায় থাকবে। দায়িত্ব লুকানো বা সমগ্র ব্যবস্থার নিরীক্ষা ব্যর্থ করা মডিউলার কাঠামো পরের বিধানের অধীনে স্তর-আড়াল; এটি এই শর্ত পূরণ করে না।
- **স্তর-আড়াল রোধ:** প্রযুক্তিগত, সাংগঠনিক, চুক্তিগত বা প্রক্রিয়াগত স্তর ব্যবহার করে নিরীক্ষা, আপত্তি বা সংশোধন ব্যর্থ করা যাবে না। এটি [দ্বিতীয় অধ্যায় §5.2.4 (পরাজয়ের উপায় হিসেবে জটিলতা)](core_02.000_values_principles.md#524-complexity-as-defeat-discipline)-এর নীতিগত শৃঙ্খলার অধিকার-তল।
- **প্রোটোকল সামঞ্জস্য:** মূল্যায়ন [CS-4.315 (বোধগম্যতা ও জটিলতা-পরিচালনা)](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) এবং গৃহীত উপস্থাপন ও স্থাপত্য বাস্তবায়ন-শর্তের সঙ্গে সঙ্গতিপূর্ণ হবে। অন্তর্ভুক্ত বাস্তবায়নের সঙ্গে বিরোধ হলে [সর্বাধিক সুরক্ষামূলক প্রভাব](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i8-fullest-protective-effect)-যুক্ত প্রযোজ্য শর্ত কার্যকর হবে।
