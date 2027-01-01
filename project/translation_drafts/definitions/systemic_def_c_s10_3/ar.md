# Def.C-S10.3 - ar

<!-- AI-assisted draft, unreviewed. Source: definitions/capture_and_resistance.md, definition SHA-256 80f984458253bf2b8d675c5d4bf30a284cc9890c713698979591e837e7ed8826. -->

<a id="systemic"></a>

#### Def.C-S10.3 نظامي

<details>
<summary><strong><span style="color: #2563eb;">التتبع</span></strong></summary>

- مكون المجموعة: [الآثار النظامية والاستحواذ](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s10-systemic-effects-and-capture).
- يُقرأ مع:
  - [الجوهرية النظامية](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality),
  - [الاعتماد](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
  - [المخاطر](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk),
  - [الإخفاق المتسلسل](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure), [الجوهرية](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

</details>

<br>

*ببساطة، هي آثار تنشأ من تفاعل الأنظمة واعتمادها بعضها على بعض، لا من جزء منفرد.*

- **ما هو**
  - **داخل النطاق:**
    - **يشمل آثار تفاعل الأنظمة وعلاقات الاعتماد، ومنها ما ينشأ من [الاعتماد](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency):**
      - تفاعل مكونين أو أكثر;
      - الانتشار بين الأنظمة المرتبط بالاعتماد;
      - التغذية الراجعة بين المكونات واعتمادها;
      - تراكم آثار فردية دون العتبة.
    - القاعدة: تقييم آثار تفاعل الأنظمة وعلاقات الاعتماد.
    - ليس دفاعًا: الأثر المنفرد لا يثبت تفاعلًا نظاميًا.
  - **خارج النطاق:**
    - آثار مكون واحد دون تفاعل;
    - آثار دون انتشار بين الأنظمة مرتبط بالاعتماد.
<a id="systemic-a"></a>
- **القياس والتقييم**
  - **المقياس الأساسي:** [عائلة قياس الاستمرارية](../../../../z_subcore_definitions/subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *هل تستطيع الكائنات والأنظمة الاستمرار بيئيًا وبموثوقية وعبر الإخفاق؟*

    **التقييم الأساسي: تتبع آثار التفاعل بين**
    - المكونات;
    - علاقات الاعتماد [الاعتماد](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - حلقات التغذية الراجعة بينها.

    يطبق التتبع عندما يقلل التحليل المنفرد من تقدير مسارات التفاعل الجوهرية المتعلقة بـ:
    - [الجوهرية](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality);
    - [المخاطر](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
    - [الجوهرية النظامية](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality).
  - المقياس الثانوي: مقاييس مصاحبة تكشف التفاعلات التي يغفلها تحليل مكون واحد:
    - [الجوهرية النظامية](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality);
    - [الاعتماد](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - [الإخفاق المتسلسل](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
    - [الجوهرية](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

    التقييم الثانوي: عند فحص النتائج الأساسية، تستخدم المقاييس ذات الصلة وتدمج نتائج التفاعل والانتشار في مراجعة الجوهرية والمخاطر. لا يتوقف التقييم لمجرد أن كل جزء يبدو سليمًا وحده.
<a id="systemic-c"></a>
- **ما يجب أن يتحقق**
  - الإخفاق الأساسي: استبعاد الأنماط النظامية لمجرد أن عنصرًا واحدًا لم يتجاوز العتبة، بما في ذلك:
    - تقييم كل مكون دون تقييم التفاعل;
    - ترك الانتشار المرتبط بالاعتماد دون تقييم;
    - تقييم الآثار الفردية دون العتبة منفصلة حين يكون تراكمها جوهريًا.
  - الإخفاق الثانوي: إنهاء التقييم بتحليل عنصر منفرد حيث تقتضي [الجوهرية النظامية](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality) أو قواعد المجموعة المشتركة تقييم التفاعل والانتشار.

---
