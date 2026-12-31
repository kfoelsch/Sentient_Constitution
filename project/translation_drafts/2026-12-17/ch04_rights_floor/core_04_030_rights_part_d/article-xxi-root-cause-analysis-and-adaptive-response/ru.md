<!-- locale: ru -->
<!-- source-file-sha256: a21ef7070b1a46eb48e5e93895cafbffe813b077914593b6b1a5cb8d10877cb5 -->
<!-- canonical-section-sha256: 309c811a755c5ec4dc26a4ba3e04c40417e4612ef675a91a025ef14b3e7664c8 -->
<!-- source-title: Article XXI: Root Cause Analysis and Adaptive Response -->
<!-- source-anchor: #article-xxi-root-cause-analysis-and-adaptive-response -->
<!-- translation-status: AI-assisted, unreviewed -->

### Статья XXI: Анализ коренных причин и адаптивное реагирование

<details>
<summary><strong><span style="color: #2563eb;">Связи и основания</span></strong></summary>

- **Доказательства и оспаривание:** **Статья XVIII** (*Аудит, прозрачность и независимая проверка*) и **Статья XVII-A** (*Минимум надёжности и заслуживающего доверия*) — записи об анализе коренных причин должны оставаться открытыми аудиту и оспариванию без сужения этих гарантий.
- **Жизненный цикл и восстановление:** **Статья XIX** (*Жизненный цикл системы, среды и обратимость*) — автоматическое восстановление не должно подавлять доказательства, необходимые для анализа коренных причин, в соответствии с предусмотренным этой Статьёй предпочтением обратимости.
- **CS-4.325 / CS-4.345** — CS-4.325 (*Адаптивная устойчивость и сопротивляемость экосистем*) и CS-4.345 (*Жизненный цикл системы, среды и обратимость*) — они реализуют адаптивное реагирование, но не заменяют изложенные здесь Правовые минимумы.
</details>

<details>
<summary><strong><span style="color: #2563eb;">Связи и основания</span></strong></summary>

- [Глава первая §4 Безопасность](core_02.000_values_principles.md#4-safety-harm-constraint) · [§5 Истина](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) · [§12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) · [S8-B §4](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) · [S8-B §6](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations) · [Конституционной тетрадой](core_00.000_preamble.md#constitutional-tetrad) · [Двумя конституционными целями](core_00.000_preamble.md#two-constitutional-aims) · [XVII-A](#article-xvii-a-reliability-and-trustworthiness-baseline) · [XVIII](#article-xviii-audit-transparency-and-independent-verification) · [XIX](#article-xix-system-lifecycle-environments-and-reversibility) · [Обратимостью](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [Риском](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [Захватом системы](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture)
</details>

<details>
<summary><strong><span style="color: #2563eb;">Определения · оценка · соблюдение</span></strong></summary>

- [Существенность](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Захват системы](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-c)
- [Защита от захвата](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-c)
- [Поддаваемость аудиту](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Оспоримость](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
</details>

<details>
<summary><strong><span style="color: #2563eb;">Определения · оценка · соблюдение</span></strong></summary>

- [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
</details>

<br>

*Проще говоря: **Статья XXI** (*Анализ коренных причин и адаптивное реагирование*) устанавливает минимум для выявления и надлежащего устранения реальной проблемы. Если что-либо ломается, ухудшается или продолжает давать сбои, вы вправе ожидать большего, чем пресс-релиз или временная заплата. Системы должны установить фактическую причину вреда, включая причины, проявляющиеся позднее или накапливающиеся со временем, по возможности устранить эти причины и сохранить записи, доступные для проверки и оспаривания. Быстрое сдерживание вреда допускается; постоянные меры без добросовестной диагностики — нет.*

При обнаружении ухудшения, нестабильности или системного риска разумные существа и системы вправе рассчитывать на **строгую диагностику на практике**, а не символическое реагирование. Она требует своевременно выявлять и документировать основные и сопутствующие причины, включая прямые, косвенные, отложенные или накопительные причины, если они существенны; проводить плюралистическую или независимую оценку, соответствующую ставкам и риску захвата; и направлять исправления на причины, а не только симптомы, при необходимости применяя временное сдерживание и мониторинг.

Настоящая Статья устанавливает **конституционные минимумы** для анализа коренных причин и адаптивного реагирования согласно [Двум конституционным целям](core_00.000_preamble.md#two-constitutional-aims):

- **Благополучие:** разумные существа, затронутые сбоем, могут узнать, что произошло, участвовать в диагностике соразмерно воздействию и получить корректирующие меры, направленные на реальные причины, а не символическое реагирование, перекладывание вины или устранение одних симптомов при сохранении основной проблемы.
- **Преемственность:** системы адаптируются к ухудшению и риску так, чтобы предотвращать повторение по мере роста масштаба и зависимости, сохраняя устойчивость, доказательства и обратимость при проверке и уточнении исправлений.

Законное достижение этих целей осуществляется посредством [Конституционной тетрады](core_00.000_preamble.md#constitutional-tetrad), соразмерной [материальному интересу](core_00.000_preamble.md#material-stake):

- **Участие:** в сообщении о сбоях, предоставлении доказательств и оспаривании поверхностной, захваченной или неполной диагностики соразмерно воздействию и зависимости.
- **Надзор:** посредством документированного причинного анализа, плюралистической или независимой оценки при соответствующем риске захвата или значимости ставок, а также сохранённых следов доказательств, которые автоматическое восстановление не должно стирать.
- **Подотчётность:** ответственные за реагирование обязаны отвечать за устранение только симптомов, подавление анализа коренных причин, завышение уверенности или неприменение соразмерных исправлений после установления причин.
- **Своевременность:** при начале диагностики, временном сдерживании вреда, мониторинге и исправлении до того, как задержка позволит вреду распространиться, доказательствам ухудшиться или сбою повториться.

Строгость диагностики должна допускать аудит и оспаривание. Она должна соответствовать [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience) (*Адаптивная устойчивость и сопротивляемость экосистем*) и средам испытаний и проверки по [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle) (*Жизненный цикл системы, среды и обратимость*) и **Статье XVIII-A** (*Поддаваемость аудиту и наблюдаемые доказательства*).
