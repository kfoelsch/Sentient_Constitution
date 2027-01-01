<!-- locale: pt -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 35960ab8baf977553ff6fb60be30e637056030028680c102325f5cf394efaf9f -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Artigo XIX-B: Implantação Progressiva e Reversibilidade
<details>
<summary><strong><span style="color: #2563eb;">Rastreabilidade</span></strong></summary>

- Origem: Princípios: Capítulo Dois
  - [§4 Segurança](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 Princípios Fundamentais de Compensação](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), e
  - [Subcore 8-B §4 Avaliação de Certificação do Sistema Completo](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) por meio de
  - [Subcore 8-B §6 Avaliações do Piso de Direitos e dos Domínios](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definições (O · M · A · C)</span></strong></summary>

- [Reversibilidade](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Risco](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Proporcionalidade](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)

</details>

<br>

*Em termos simples: sistemas importantes devem liberar mudanças em etapas, registrar cada passo e manter uma forma de desfazê-las. Sistemas locais pequenos podem mudar com frequência e de uma só vez, desde que os participantes sejam informados, mudanças prejudiciais possam ser revertidas rapidamente e ninguém perca sem aviso aquilo que acumulou. Quando não for possível desfazer tudo, deve haver um plano para conter o dano ou compensá-lo.*

Para sistemas de **Classe A, Classe B e Classe C**, uma mudança que amplie o impacto do sistema ou aumente a dependência em relação a ele deve avançar em etapas registradas. Cada etapa deve ser justificada e documentada, seguir **[CS-4.345 — Ciclo de vida do sistema](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)** e incluir meios de reversão e contenção sempre que viável.

- **Mudanças frequentes (Classe L):** Um sistema de Classe L pode lançar mudanças com frequência — até diariamente — sem implantá-las em etapas, desde que:
  - os participantes sejam informados sobre mudanças que os afetem materialmente — no que podem fazer, no que possuem ou nas regras sob as quais jogam ou trabalham — até o momento em que a mudança entrar em vigor (um registro público de mudanças geralmente basta);
  - uma mudança prejudicial possa ser revertida ou corrigida rapidamente;
  - uma mudança não retire algo que os participantes conquistaram ou acumularam — como progresso, posição, itens de valor ou reputação — sem aviso e uma forma de contestá-la; e
  - uma mudança que amplie os efeitos do sistema para além de seu escopo limitado, ou torne os participantes dependentes dele de modo difícil de abandonar, provoque nova avaliação de sua classe segundo **CS-8.305** (*Mecanismos de classificação de sistemas*) e **Subcore 8-A** (*Classificação de Sistemas*). Até a conclusão da revisão, aplicam-se à mudança as regras da classe superior.
- **Meios de desfazer (todas as classes):** Os sistemas devem dispor de meios de desfazer danos proporcionais ao dano que podem causar. Isso inclui:
  - reverter;
  - conter; e
  - restaurar ou compensar o que foi perdido, quando a reversão completa não for viável.

  Para um sistema de Classe L, muitas vezes basta manter a versão anterior ou uma cópia de segurança restaurável.
- **Quando uma versão puder tornar o reparo impossível (todas as classes):** Se uma versão puder causar [Dano Irreversível](definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm) ou impedir permanentemente a restauração de um Piso de Direitos ou de outro requisito constitucional, ela não poderá ser lançada sem precauções prévias reforçadas — demonstrando a necessidade, por que nenhuma opção reversível funciona e quais salvaguardas contêm o risco — e sem divulgar os motivos documentados às partes interessadas afetadas antes do lançamento, conforme [Capítulo Dois §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) (*Princípios Fundamentais de Compensação*) e [Reversibilidade](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) no Capítulo Três.
