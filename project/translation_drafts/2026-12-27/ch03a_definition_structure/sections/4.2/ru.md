<!-- locale: ru -->
<!-- source-file-sha256: a166ae6e7dc53ff1dc159432f5a65da9ffcf1532b9b29862f5c47e1f49f6811f -->
<!-- canonical-section-sha256: 04d338aee393204ba1d843c74aab944e4821bc6879f6d7dd653411596bc2eec0 -->
<!-- source-title: 4.2 Weakening Defeats a Definition -->
<!-- source-anchor: #42-weakening-defeats-a-definition -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 Ослабление нарушает определение

Раздел устанавливает, как строить и читать определения. Выполнила ли система определение на практике и какие способы обхода учитываются, устанавливают [подъядро 3-B §3 Целостность определений и ограничения против обхода](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) и [§4 Несоответствие по наблюдаемому поведению системы](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior).

Определение не выполнено, если его построение, чтение или применение позволяет выполнить одну часть, одновременно
- подрывая, обходя или опровергая другую;
- получая результаты, которые не отвечали бы полному смыслу, оценке и реальным требованиям определения при работе всей системы;
- допуская прохождение лишь частично, на выбранных случаях или при условиях, не выдерживающих требований самого определения.
