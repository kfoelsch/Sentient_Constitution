<!-- locale: pt -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Artigo XVII-F: Piso de resiliência e autorrecuperação

<details>
<summary><strong><span style="color: #2563eb;">Rastreio</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Definições (O · M · A · C)</span></strong></summary>

- [Self-Healing](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Implementação não normativa</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*Em termos simples: quando algo dá errado, um sistema precisa perceber, impedir que o dano se espalhe e se recuperar. Mas a “autorrecuperação” nunca pode ser usada para ocultar o que aconteceu, retirar direitos de alguém silenciosamente ou deixar de descobrir por que o sistema falhou. Se não tiver certeza de que o reparo funcionará, o sistema deve parar com segurança em vez de adivinhar.*

Este Artigo estabelece o piso de recuperação, da detecção até o encerramento da análise da causa-raiz:

- **O que se exige:** todo sistema abrangido por este Artigo deve ser capaz de se recuperar de falhas. Quanto maior o impacto do sistema, a dependência de terceiros e o risco, mais robusta deve ser sua recuperação. Isso decorre do [**§10 Projeto para resiliência e autorrecuperação**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) do **II** e de [**Autorrecuperação**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) no **III**.
- **Perceber problemas a tempo:** o sistema deve detectar falhas, lentidão, interrupções parciais e violações de limites constitucionais com rapidez e visibilidade suficientes para cumprir o padrão de registro do **Artigo XVIII-A** (*Auditabilidade e evidências observáveis*) ([Auditabilidade](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)). Isso se aplica ao próprio processo de recuperação, não apenas à operação normal.
- **Conter o dano:** a recuperação deve limitar a propagação de uma falha. Durante a recuperação, o sistema não pode:
  - propagar a falha para outras partes ou sistemas (ver [Falha em cascata](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure));
  - alterar dados armazenados, credenciais, obrigações ou configurações pertencentes a sencientes, operadores ou outros sistemas **fora** da área declarada como defeituosa e em reparo;
    - A única exceção é uma alteração registrada e rastreável a quem a realizou nos termos do **Artigo XVIII-A** (*Auditabilidade e evidências observáveis*) ([Auditabilidade](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) e que, quando afetar materialmente terceiros, seja acompanhada de aviso, autorização ou transferência proporcional que eles possam contestar, em conformidade com o **IV**);
  - ampliar sua própria autoridade — permissões, acesso ou conjunto de ações disponíveis — além do que tinha antes da falha.
- **Falhar com segurança em caso de dúvida:** se não estiver claro que um reparo automático funcionará, o sistema deve parar com segurança, isolar o problema (quarentena) ou transferir o controle de maneira ordenada, em vez de tentar um reparo baseado apenas em suposição. Se as opções forem equivalentes, prevalece a mais fácil de desfazer, conforme a preferência por [Reversibilidade](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) no **Artigo XXI-B** (*Auditabilidade, contestação e preferência por reversibilidade*).
- **Proibição de encobrimento:** a recuperação automática não pode ocultar, apagar ou atrasar as evidências necessárias para descobrir a causa da falha nos termos do **Artigo XXI** (*Análise da causa-raiz e resposta adaptativa*).
  - Toda ação de recuperação, tentativa de recuperação e tentativa suspensa ou bloqueada deve ser registrada nos termos do **Artigo XVIII-A** (*Auditabilidade e evidências observáveis*), e cada uma pode ser contestada (ver [Possibilidade de contestação](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)).
- **Direitos continuam protegidos em modo reduzido:** quando operar em modo reduzido ou de reserva, o sistema ainda deve proteger o Piso de Direitos do **IV**. Se não puder fazê-lo, deve encaminhar o problema abertamente, em vez de reduzir essas proteções em silêncio.
  - Enfraquecer silenciosamente as proteções do Piso de Direitos em nome da “autorrecuperação” viola esta Constituição. Esses casos se enquadram no **Artigo XVII-C** (*Proibição de confiança falsa e dependência enganosa*) e no **Artigo XXXIII** (*Governança da transição, continuidade e redefinição de parâmetros de base*).
- **Limites para sistemas que agem por conta própria:** quando um sistema de alta autonomia se autorrepara, aplica-se o **Artigo XVII-E** (*Integridade de processos em sistemas de alta autonomia e mediados por ferramentas*).
  - O poder de recuperação nunca pode ser usado para contornar o direito de alguém à contestação (ver [Possibilidade de contestação](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)), as contestações nos termos do **Artigo XVII-A** (*Piso de confiabilidade e fidedignidade*) ou a verificação independente nos termos do **Artigo XVIII** (*Auditoria, transparência e verificação independente*).
- **Uma solução provisória não é uma correção:** se a recuperação automática reativar o sistema, mas um defeito conhecido persistir, o status do sistema será provisório, não definitivo. Devem permanecer:
  - o dever em aberto de encontrar a causa-raiz nos termos do **Artigo XXI** (*Análise da causa-raiz e resposta adaptativa*);
  - um cronograma divulgado para a correção esperada do defeito, nos termos do **Artigo XVIII-A** (*Auditabilidade e evidências observáveis*).
- **Proibição de atrasos indefinidos:** reduzir a carga de trabalho dos operadores (ver [Ônus evitável](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) e [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)) não pode justificar o adiamento indefinido da correção de defeitos que afetem materialmente a segurança ou o Piso de Direitos.
