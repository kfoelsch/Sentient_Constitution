<!-- locale: pt -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 6812435768539f5a2fa3b25c6ad29f81afad88c73a460acf4440f77099fdf46e -->
<!-- source-title: 4.2 The System Classes Compared -->
<!-- source-anchor: #42-the-system-classes-compared -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-the-system-classes-compared"></a>
#### 4.2 Comparação das classes de sistemas

*Em termos simples: leia de cima para baixo a partir da Classe A e pare na primeira classe em que algum teste seja atendido. Se nenhum for, o sistema é Classe P. Depois leia seu teste completo.*

Esta tabela resume os testes por dimensão. Prevalecem os testes completos de [§5 Testes das classes de sistema](#5-the-system-class-tests):

| Classe do sistema | Risco | Impacto | Dependência |
|--------------|------|--------|------------|
| **Classe A** | Pelo menos 25 LEQU por ano, ou [Risco existencial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) plausível que o sistema poderia causar sozinho ou que nada independente dele poderia impedir a tempo | A falha causa diretamente perda de condições de sobrevivência (conta apenas com o teste de dependência) | Nenhum substituto viável nos prazos relevantes à sobrevivência (conta apenas com o teste de impacto) |
| **Classe B** | Pelo menos 5 LEQU por ano, ou contribuição material para [Risco existencial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) plausível que também exige outra falha independente e que uma salvaguarda independente pode impedir a tempo | A falha interrompe a função central dos dependentes, mas sozinha não causa perda imediata de condições de sobrevivência (conta apenas com o teste de dependência) | Necessário para os dependentes funcionarem normalmente, embora a substituição seja possível em prazos relevantes à sobrevivência (conta apenas com o teste de impacto) |
| **Classe C** | Pelo menos 1 LEQU por ano, ou capacidade de [Falha em cascata](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) entre domínios | Molda materialmente a coordenação entre populações ou instituições, ou tem efeitos materiais que alcançam muitas comunidades | Dependência ampla, duradoura e difícil de substituir entre populações, organizações ou sistemas maiores |
| **Classe L** | Pelo menos 1/5 LEQU por ano | Efeitos materiais além de uma unidade privada, mas locais e contíveis | Dependência externa significativa, mas limitada e substituível |
| **Classe P** (os três devem valer) | Menos de 1/5 LEQU por ano | Os efeitos ficam privados ou abaixo de toda linha de [Materialidade específica do domínio](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) | Nenhuma dependência externa significativa |

<a id="cs-local-systemic-classification-language"></a>
**«Sistêmico» local (postura de classificação):** Neste catálogo, **«sistêmico»** denota capacidade de [Falha em cascata](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) entre domínios nos dependentes, além de mero impacto amplo ou generalizado. Essa linguagem é **distinta de** outras duas coisas:

- Continuidade [Sistêmico](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic) e [Materialidade sistêmica](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality), que expressam interação e amplificação;
- as janelas de disputa dos **níveis A/B/C/L/P** em [Capítulo Dezesseis §5 Resolução oportuna, níveis de materialidade e disciplina contra atrasos](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline), que apenas espelham o alfabeto.
