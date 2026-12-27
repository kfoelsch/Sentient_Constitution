<!-- locale: pt -->
<!-- source-file-sha256: b5166b1289bd69d91101d500cb22be6ee31cdc7f3e65b222304233414d40f4a1 -->
<!-- canonical-section-sha256: e2334b840932aaa43af226a0f3f4faf8268ffd67d138c8bb678a2e6f8200e52e -->
<!-- source-title: 4. Lock Design and Enforcement -->
<!-- source-anchor: #4-lock-design-and-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-lock-design-and-enforcement"></a>
### 4. Desenho e aplicação de bloqueios

*Em termos simples: quando um bloqueio é necessário sob [§3.2 Prevenção — Bloqueios Gerais de Estado](#32-prevention--general-standing-locks), esta seção explica como desenhá-lo e aplicá-lo: especificá-lo, calibrá-lo, mantê-lo visível e revisável, identificar bloqueios especiais obrigatórios e regras especiais de violação que alteram escopo ou processo. Não reabre a medição do Capítulo Dez (Avaliação do Status) nem permite que contribuição compense bloqueio.*

Desenhe um bloqueio nesta ordem:

- **Especifique o bloqueio:**
  - Indique a que se vincula ([§4.1 Definição e vinculação](#41-definition-and-attachment)).
  - Não o faça mais amplo que o risco exige ([§4.2 Proporcionalidade e calibração](#42-proportionality-and-calibration)).
  - Deixe os termos à vista e mantenha uma via de revisão ([§4.3 Visibilidade do registro e escalonamento](#43-record-visibility-and-escalation)).
- **Aplique as regras especiais:**
  - Aplique regras especiais de violação que moldem essa vinculação ([§4.4 Regras especiais de violação](#44-special-violation-rules)).
  - Aplique bloqueios especiais obrigatórios com os mesmos campos de vinculação ([§4.5 Bloqueios especiais](#45-special-locks)).
- **Mantenha separado um impedimento provisório:**
  - Um impedimento provisório não é um bloqueio e deve ficar separado de tudo isso ([§4.6 Impedimentos provisórios e bloqueios](#46-interim-holds-and-locks)).

**A contribuição não compensa um bloqueio:**

- **Ajuda anterior:**
  - Ajuda passada não cancela dano verificado, dispensa reparação ou abre via controlada bloqueada.
  - Essa regra de não compensação consta de [Subnúcleo 10-B §4.4 Registros de posição vinculados e ponte sem compensação](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge) e se aplica aqui.
  - Ajuda após a violação pode contar como restituição sob [§3.1.2 Reparação](#312-remedy), e somente ali.
- **Onde se trata a contribuição:**
  - [§3 Violação, Correção e Prevenção](#3-violation-correction-and-prevention) já diz que a contribuição não decide bloqueios.
  - O que a contribuição pode fazer está em [§3 Consequências da contribuição](core_11.000_contribution_consequences.md#3-contribution-consequences) e [§4 Restauração e Reavaliação](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment).
