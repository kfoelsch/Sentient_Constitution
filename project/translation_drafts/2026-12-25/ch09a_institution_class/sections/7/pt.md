<!-- locale: pt -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 40a08abc7c6f90329c7ad134a33f6651e4ffdc1edaaac0f14178ff4b97a813d0 -->
<!-- source-title: 7. Stewardship Criticality Levels -->
<!-- source-anchor: #7-stewardship-criticality-levels -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-stewardship-criticality-levels"></a>
### 7. Níveis de criticidade da custódia

<details>
<summary><strong><span style="color: #2563eb;">Rastreamento</span></strong></summary>

- A montante: [§6 Classificação como guardião](#6-classification-as-steward).
- Ler em conjunto com: [CS-19.305](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship) (*Custódia de sistemas críticos*).

</details>

<br>

*Em termos simples: três níveis, CSS-A a CSS-C, são determinados pela dependência em relação ao guardião e pela gravidade de sua falha. O nível define a exigência dos deveres de CS-19.305 (*Custódia de sistemas críticos*).*

A custódia deve refletir o risco, o impacto do sistema e a dependência. O nível define a escala e intensidade das obrigações de [CS-19.305 — Custódia de sistemas críticos](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship).

- **CSS-A (Crítico para o sistema):** O guardião satisfaz uma destas condições:
  - É uma dependência insubstituível ou quase insubstituível para operação, recuperação ou governança de Classe A.
  - Sua falha produziria condições relevantes para a sobrevivência ou de colapso do sistema no prazo exigido.
- **CSS-B (Alta criticidade):** O guardião satisfaz uma destas condições:
  - É um componente material de alta dependência para operação, recuperação ou governança de Classe B.
  - Sua falha causaria perturbação ampla, sistêmica ou entre domínios, sem perda imediata das condições de sobrevivência.
- **CSS-C (Criticidade moderada):** O guardião opera um sistema ou dependência de Classe C incluído segundo [§6 Classificação como guardião](#6-classification-as-steward) (o caso de Classe C condicionada), com efeitos significativos de coordenação ou dependência.
  - **Tempo de recuperação:** neste nível, substituição ou recuperação permanece possível em **14 dias**, o limite externo do nível B em [Capítulo Dezesseis §5 Resolução oportuna, níveis de materialidade e disciplina contra atrasos](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Classificação de urgência e escala temporal*).

Se a mesma organização também afeta a Classe A ou B, rege a classe mais alta afetada segundo [CS-19.305 §13 Escalonamento de obrigações](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-4-scaling-obligations). Uma organização não pode ser mantida em CSS-C para evitar nível superior.
