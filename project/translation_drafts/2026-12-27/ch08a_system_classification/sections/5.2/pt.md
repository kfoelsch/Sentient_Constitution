<!-- locale: pt -->
<!-- source-file-sha256: 793dfaff056a615cfa29887cc99f091b61a61d9cceb31a209616769c519a5359 -->
<!-- canonical-section-sha256: 6a4328fcc3cf4480f6006d74a796281ddd7c9678a7fb0d3cd8a72152541692af -->
<!-- source-title: 5.2 Class B: Critical, High-Dependency, Systemically Significant Systems -->
<!-- source-anchor: #52-class-b-critical-high-dependency-systemically-significant-systems -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="52-class-b-critical-high-dependency-systemically-significant-systems"></a>
#### 5.2 Classe B: sistemas críticos, de alta dependência e importância sistêmica

*Em termos simples: os dependentes não podem manter a função central sem este sistema, mas a falha não elimina de imediato as condições de sobrevivência e a substituição ainda é possível no prazo relevante. Os deveres continuam rigorosos e são validados continuamente. Um sistema que contribui para um perigo existencial também se enquadra aqui se o desastre exigir outra falha separada e uma salvaguarda independente puder impedi-lo a tempo.*

Sistemas de Classe B geralmente são infraestrutura, camadas de controle ou roteamento, ou pontos de acesso dos quais outros dependem numa sociedade, nação ou vários domínios. Podem regular o acesso a infraestrutura crítica ou serviços essenciais sem determinar sozinhos a disponibilidade de recursos vitais. Suas falhas podem se propagar e ainda ser contidas ou recuperadas nos prazos relevantes à sobrevivência, embora falhas combinadas ou não mitigadas possam gerar impactos críticos. Um sistema também pode ser Classe B só pelo risco, mesmo sem dependentes.

**Classe B — limiar** (ao menos Classe B por qualquer via)
- **Via do risco:** o LEQU anual em risco alcança a faixa de Classe B de [§4.1 Linha de risco](#41-risk-line)
- **Via do risco existencial:** o sistema contribui materialmente para [Risco existencial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) **plausível**, por mais improvável que seja o resultado (para estresse ambiental, veja [§4.1 Linha de risco](#41-risk-line)). Permanece na Classe B, fora da Classe A, apenas enquanto todas estas condições valerem para cada via causal:
  - **Outra falha é necessária:** o resultado também exige ao menos uma falha independente do sistema que não decorreria de sua própria falha
  - **Uma salvaguarda independente pode impedi-lo:** demonstrou-se que uma salvaguarda fora do controle da Parte Operadora pode impedir o resultado antes do dano irreversível. Se ela for perdida ou sua eficácia já não puder ser demonstrada, o sistema é Classe A
  - **Avaliação conjunta:** ambos os pontos continuam válidos quando sistemas sob controle comum, ou que poderiam falhar pela mesma causa, são avaliados como um só
  - **A Parte Operadora deve demonstrar:** cabe-lhe demonstrar tudo isso e, em caso de dúvida, o sistema é Classe A
- **Via da dependência** (todas devem valer):
  - É operacionalmente necessário ao funcionamento **normal** dos dependentes
  - A falha **não** causa sozinha perda **imediata** de condições de sobrevivência
  - Pode ser mitigado, contornado, recuperado ou substituído nos prazos relevantes à sobrevivência sob contingência, mesmo com grande perturbação, degradação ou custo
  - Os dependentes **não podem** manter a **função central** (mesmo degradada) sem ele

Padrões típicos de sistemas de Classe B:

- **Seu papel:**
  - viabilizam, medeiam ou apoiam sistemas críticos à sobrevivência ou de infraestrutura sem constituir um caminho de urgência crítica cuja falha cause sozinha perda imediata de vidas sencientes
  - são **operacionalmente necessários** em condições normais à operação, coordenação ou acessibilidade eficaz de sistemas críticos
- **Sua falha:**
  - as falhas **se propagam indiretamente** por cadeias de dependência
  - os dependentes **não podem** manter a função central, mesmo em modos degradados ou menos eficientes; isso inclui a degradação operacional geral que prejudica a coordenação, funcionalidade ou confiabilidade de vários sistemas ou domínios

**Não é Classe B quando:**

- o risco está abaixo da Classe B, os dependentes podem continuar em configurações degradadas ou alternativas e o sistema não contribui materialmente para [Risco existencial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) plausível → **C**
- caminho crítico à sobrevivência sem substituto, ou [Risco existencial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) plausível que satisfaz a via do risco existencial de [§5.1 Classe A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems) → **A**
