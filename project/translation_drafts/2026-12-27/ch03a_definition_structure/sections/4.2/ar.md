<!-- locale: ar -->
<!-- source-file-sha256: a166ae6e7dc53ff1dc159432f5a65da9ffcf1532b9b29862f5c47e1f49f6811f -->
<!-- canonical-section-sha256: 04d338aee393204ba1d843c74aab944e4821bc6879f6d7dd653411596bc2eec0 -->
<!-- source-title: 4.2 Weakening Defeats a Definition -->
<!-- source-anchor: #42-weakening-defeats-a-definition -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 إضعاف التعريف يبطل استيفاءه

يضع هذا القسم قاعدة لبناء التعاريف وقراءتها. ويحدد [Subcore 3-B §3 نزاهة التعريف وقيود منع التحايل](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) و[§4 عدم الامتثال المستمد من سلوك النظام الملحوظ](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) ما إذا كان النظام قد أخفق عمليًا في استيفاء تعريف، وأي أنماط التحايل تُحتسب.

لا يكون التعريف مستوفى إذا أتاح بناؤه أو قراءته أو تطبيقه استيفاء جزء منه مع

- تقويض جزء آخر أو تجاوزه أو التعارض معه
- إنتاج نتائج لا تستوفي المعنى الكامل للتعريف ومتطلبات تقييمه وواقعه عند تشغيل النظام كله
- السماح باجتيازه جزئيًا أو في حالات مختارة أو ظروف معينة فقط، بحيث لا يصمد الاجتياز في الظروف التي يتطلبها التعريف فعلًا.
