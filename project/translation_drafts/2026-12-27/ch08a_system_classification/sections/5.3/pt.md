<!-- locale: pt -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 2ad433535906111067a006578018cf317e8c9f8a0e26f66d108c7139cfcacd7f -->
<!-- source-title: 5.3 Class C: Wide-Impact, Non-Critical Systems -->
<!-- source-anchor: #53-class-c-wide-impact-non-critical-systems -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="53-class-c-wide-impact-non-critical-systems"></a>
#### 5.3 Classe C: sistemas de amplo impacto não críticos

*Em termos simples: o sistema alcança muitas comunidades pelo que produz ou faz ou por como coordena outros, mas sistemas de Classe A e B podem funcionar sem ele. Seus deveres continuam plenamente exigíveis, em proporção ao risco, impacto e dependência.*

Sistemas de Classe C têm efeitos amplos, mas funções críticas podem continuar sem eles. Há dois padrões típicos e um sistema pode se enquadrar em ambos:

- **Fabricantes, construtores e vendedores:** afetam muitas comunidades pelo que produzem, constroem ou vendem e por seus locais de trabalho, materiais e resíduos. Exemplos são um fabricante nacional de móveis e uma empresa que constrói projetos não essenciais numa região. Compradores normalmente podem procurar outros fornecedores.
- **Sistemas de coordenação:** atuam por fluxos de informação, interação econômica ou comportamento coletivo. Exemplos são um grande mercado e uma plataforma de agendamento usada por muitas instituições. Deixá-los pode ser difícil, mas quem depende deles pode substituí-los com tempo e esforço.

Em ambos os padrões, a sociedade se recupera de uma falha sem perda irreversível de função crítica, e a falha normalmente fica contível localmente ou limitada a um setor.

**Classe C — limiar** (ao menos Classe C por qualquer via)
- **Vias de risco** (qualquer uma basta):
  - **Risco anual:** o LEQU anual em risco alcança a faixa de Classe C de [§4.1 Linha de risco](#41-risk-line)
  - **Risco sistêmico:** seu uso distribuído ou coordenado produz [Risco](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) sistêmico conforme a postura de [§4 «sistêmico» local](#cs-local-systemic-classification-language)
- **Via de coordenação:** **molda materialmente os resultados de coordenação** entre populações ou instituições (em qualquer região)
- **Via de dependência:** populações, organizações ou sistemas maiores dependem dele de modo **amplo, duradouro e difícil de substituir**
- **Via de efeitos amplos** (ambas devem valer):
  - **Materiais:** seus efeitos externos são materiais conforme a via de efeitos externos de [§5.4 Classe L](#54-class-l-local-limited-impact-and-non-critical-systems)
  - **Generalizados:** esses efeitos materiais alcançam muitas comunidades e não são locais nem limitados. Vender ou enviar poucas coisas para longe não basta

Como aplicar cada via:

- **Vias de risco:**
  - **Risco anual:** a cifra decide sozinha, independentemente do que o sistema produza ou faça
  - **Risco sistêmico:** um sistema cujo uso distribuído ou coordenado lhe dá capacidade de [Falha em cascata](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) entre domínios é **ao menos Classe C**, mesmo quando suas falhas não ficariam contidas. Aplique o teste de [§5.2 Classe B](#52-class-b-critical-high-dependency-systemically-significant-systems) antes de decidir pela Classe C
- **Via de coordenação:** o sistema organiza, medeia ou molda como outros se coordenam, trocam ou veem informações, além de um contexto **limitado e substituível**. Qualquer destes casos conta:
  - afetar a tomada de decisões, a visibilidade ou os padrões de interação **em escala**
  - criar normas, expectativas ou dependências compartilhadas de coordenação **além** de um contexto local limitado
  - funcionar como **camada de mediação persistente** para interação ou troca entre várias partes
- **Via de dependência:** avalie como participantes e organizações dependem do sistema e quão difícil seria substituí-lo. Ele não precisa ser um pré-requisito operacional. Se não pudessem manter a função central sem ele, aplique o teste de [§5.2 Classe B](#52-class-b-critical-high-dependency-systemically-significant-systems)
- **Via de efeitos amplos:** julgue onde os efeitos ocorrem, não onde se situa a Parte Operadora:
  - **O que observar:** produtos, edifícios ou serviços em uso e os locais de trabalho, materiais e resíduos por trás deles
  - **O que conta como generalizado:** efeitos materiais em muitas comunidades, de um grande local ou de muitos pequenos sob controle comum
  - **O que não importa:** o sistema não precisa coordenar ninguém, e compradores podem procurar outros fornecedores

**Não é Classe C quando:**

- o sistema é pré-requisito operacional para a função de Classe A/B → **B** (ou **A**)
- o risco está abaixo da Classe C e os efeitos ficam limitados ou locais, sem influência material na coordenação ou dependência ampla, duradoura e difícil de substituir, como numa oficina de móveis de bairro ou com um construtor local → **L** ou abaixo
