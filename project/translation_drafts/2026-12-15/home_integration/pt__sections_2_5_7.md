<!-- Partial AI-assisted draft. Source core_03.000_definitions_home.md SHA-256 2ce440d3c5f85c4d9f1a0ab67517b52891894fe9812224d2bc79c26c68b2d9bc. Historical input ../home_recovery/pt__core_03.000_definitions_home.md. Unreviewed; examples remain English pending localization. -->

<a id="2-why-definitions-have-one-home"></a>
### Adição de staging — §2 Por que as definições têm um único lugar oficial

*Em termos simples: cada termo definido tem um único lugar oficial. Esse lugar determina o significado do termo. Outros arquivos podem aplicar o termo, mas não podem redefini-lo às escondidas.*

Uma constituição é tão firme quanto o significado de suas palavras. Se o mesmo termo pudesse ser definido em dois lugares, uma regra poderia ser estreitada sem qualquer emenda, simplesmente aplicando-se a definição mais fraca. Dar a cada termo um único lugar permite que cada leitor, fórum e adotante encontre o significado controlador; qualquer mudança fica visível e passa pelo processo de emenda aplicável àquele lugar.

Três regras mantêm cada termo definido em um só lugar:

- Cada definição constitucional, descrição de definição e conceito de rastreabilidade agrupado deve ter um **lugar canônico** neste corpus — um único lugar oficial que controla o significado do termo, seu alcance e o que conta como satisfazê-lo.
  - Nenhum texto incorporado ou de implementação pode criar uma segunda definição, uma explicação concorrente ou uma reformulação mais estreita de um termo cujo lugar canônico já tenha sido atribuído por esta Constituição ou pelo mapa de arquitetura do corpus adotado sob ela.
- O texto de implementação incorporado só pode aplicar um termo canônico apontando de volta para esse lugar e declarando critérios, procedimentos, classificações, controles ou condições próprios da camada dentro do escopo que lhe foi atribuído.
  - Se esse texto usar um rótulo local ou uma abreviação, deve dizê-lo claramente. Essa formulação local não é uma nova definição. Só se torna oficial quando o lugar canônico do termo é emendado para incluí-la.
- Se uma formulação fora do lugar canônico parecer ampliar, estreitar, substituir ou concorrer com a definição canônica, prevalece a definição canônica. Quando possível, leia a formulação externa como detalhe de implementação. Se isso não for possível, a formulação concorrente não se aplica na medida do conflito.

**Fundamentado em:** <!-- Draft reference labels and explanations; terminology review pending. -->

- Preâmbulo:
  - [Tétrade Constitucional](../../../../core_00.000_preamble.md#constitutional-tetrad): as pernas que este capítulo sustenta:
    - [Participação](../../../../subcore_03.060_apex_participation_leg.md#participation): todo sentiente pode ler o mesmo significado em um termo;
    - [Responsabilização](../../../../subcore_03.040_apex_accountability_leg.md#accountability): uma decisão pode responder pelo significado real de seus termos;
    - [Supervisão](../../../../subcore_03.055_apex_oversight_leg.md#oversight): um significado oficial dá a toda revisão o mesmo critério;
    - [Oportunidade](../../../../subcore_03.065_apex_timeliness_leg.md#timeliness): disputas sobre significado são resolvidas na sede do termo, sem reabertura em cada caso;
  - [Dois Objetivos Constitucionais](../../../../core_00.000_preamble.md#two-constitutional-aims): ambos os objetivos atendidos por este capítulo:
    - [Florescimento](../../../../core_00.000_preamble.md#flourishing): termos que não podem ser distendidos protegem o que sentientes precisam para viver bem;
    - [Continuidade](../../../../core_00.000_preamble.md#continuity): significados fixos mantêm todo o texto estável ao longo do tempo;
- Princípios do Capítulo Dois:
  - [§5 Truth (Epistemic Integrity Constraint)](../../../../core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint);
  - [§14.2 Definitional Layer and Required Disciplines](../../../../core_02.030_constitutional_interpretation.md#142-definitional-layer-and-required-disciplines);
  - [§14.1.1 Anti-Segmentation Principle](../../../../core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle);
- Artigos do Capítulo Quatro:
  - [Article XVIII](../../../../core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification) (*Audit, Transparency, and Independent Verification*);
  - [Article XX-A](../../../../core_04.030_rights_part_d.md#article-xx-a-proportional-comprehensibility-right) (*Proportional Comprehensibility Right*).

<a id="3-independent-definitions"></a>
### Adição de staging — §3 Definições independentes

*Em termos simples: as definições independentes são blocos reutilizáveis. Elas se sustentam por si, a menos que um agrupamento exija que sejam cumpridas em conjunto.*

As Definições independentes são blocos semânticos reutilizáveis que podem ser invocados em várias definições. Elas definem construtos compartilhados de ontologia, medição, avaliação e conformidade. Aplique-as sempre que forem materialmente relevantes para a conduta do sistema, os resultados, o escopo da avaliação ou a determinação de conformidade.

Definições independentes e semindependentes não exigem cumprimento conjunto com outras definições, a menos que uma definição de agrupamento dependente o exija explicitamente ([seção 4 — Regras de agrupamentos dependentes](#4-dependent-cluster-rules)). [§3.1 Invocação, cumprimento e conformidade](#31-invocation-satisfaction-and-compliance) aplica-se sempre que uma Definição independente for invocada.

<a id="31-invocation-satisfaction-and-compliance"></a>
#### 3.1 Invocação, cumprimento e conformidade

*Em termos simples: quando uma definição independente se aplica, ela deve ser invocada, rastreada e cumprida por inteiro — sem escolher apenas as partes convenientes.*

Esta subseção tem cinco partes:

- [§3.1.1 Invocação obrigatória](#311-required-invocation);
- [§3.1.2 Rastreabilidade das definições invocadas](#312-traceability-of-invoked-definitions);
- [§3.1.3 Cumprimento integral](#313-full-satisfaction);
- [§3.1.4 Consistência com outras definições](#314-consistency-with-other-definitions); e
- [§3.1.5 Invocação seletiva e fragmentação são evasão](#315-selective-invocation-and-fragmentation-are-evasion).

<a id="311-required-invocation"></a>
##### 3.1.1 Invocação obrigatória

*Em termos simples: se uma definição for relevante para o caso, ela precisa ser usada.*

Quando uma Definição independente tiver relevância material para uma decisão de conformidade, essa decisão deve usar a definição e aplicá-la corretamente. Uma decisão de conformidade que deixe de fora tal definição, ou a aplique incorretamente, não é válida.

<a id="312-traceability-of-invoked-definitions"></a>
##### 3.1.2 Rastreabilidade das definições invocadas

*Em termos simples: cada definição usada em uma avaliação deve ser rastreável, parte por parte, ao que o sistema realmente faz.*

Todas as Definições independentes invocadas na avaliação do sistema devem aparecer explicitamente nos mapeamentos de Rastreabilidade de Definições ([Subcore 3-C §4 — Requisito de rastreabilidade de definições](../../../../subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement)). Esses mapeamentos devem incluir cada componente da definição:

- Ontológico (O);
- Medição (M);
- Avaliação (A); e
- Conformidade (C).

Para cada Definição independente invocada, o mapeamento de rastreabilidade deve mostrar como ela se conecta ao que se pode observar o sistema fazer e à conformidade do sistema. Deve fazê-lo para o sistema como ele realmente opera, com todas as suas funções, e não para uma versão reduzida ou apenas de teste.

<a id="313-full-satisfaction"></a>
##### 3.1.3 Cumprimento integral

*Em termos simples: cumprir parte de uma definição não significa cumpri-la.*

Uma vez invocada uma Definição independente, o sistema deve cumprir todas as quatro partes: o que o termo é (O), como é medido (M), como é avaliado (A) e o que deve ser verdadeiro na prática (C). As partes são cumpridas em conjunto, conforme exige [Subcore 3-A §3 — Componentes da definição e satisfação conjunta](../../../../subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction). Cumprir apenas algumas partes, ou aplicar apenas as que convêm, é não conformidade.

<a id="314-consistency-with-other-definitions"></a>
##### 3.1.4 Consistência com outras definições

*Em termos simples: uma definição é lida em conjunto com as demais que se aplicam ao mesmo sistema, ao mesmo tempo e nas mesmas condições.*

Uma Definição independente se sustenta por si, mas não é aplicada isoladamente. Ela deve ser consistente com todas as outras definições aplicáveis ao mesmo sistema, avaliadas sobre as mesmas funções, nas mesmas condições de avaliação e no mesmo momento. [Subcore 3-B §3 — Integridade das definições e restrições contra evasão](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) e [§4 — Não conformidade decorrente do comportamento observável do sistema](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) exigem isso.

<a id="315-selective-invocation-and-fragmentation-are-evasion"></a>
##### 3.1.5 Invocação seletiva e fragmentação são evasão

*Em termos simples: escolher quais definições usar para obter uma resposta mais favorável é evasão. Dividir um sistema em partes para que cada uma passe enquanto o todo falha também é evasão.*

A invocação seletiva, a omissão de definições materialmente relevantes e a aplicação que altere, enfraqueça ou contorne a determinação de conformidade constituem evasão. Também constitui evasão usar Definições independentes para fragmentar, isolar ou redistribuir a conformidade de modo a impedir a avaliação do sistema completo nas condições de avaliação exigidas. [Subcore 3-B §3 — Integridade das definições e restrições contra evasão](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) e [§4 — Não conformidade decorrente do comportamento observável do sistema](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) regem essa conduta.

<a id="4-dependent-cluster-rules"></a>
### Adição de staging — §4 Regras para agrupamentos dependentes

*Em termos simples: os membros de um agrupamento devem ser lidos e cumpridos em conjunto — nenhum deles é um atalho individual para evitar requisitos conjuntos.*

Um **agrupamento dependente** é um grupo de definições que devem ser cumpridas em conjunto, dentro do escopo declarado por cada agrupamento. [§4.1 Invocação e cumprimento conjuntos](#41-joint-invocation-and-satisfaction) e [§4.2 Interação com definições independentes e contexto integral](#42-standalone-definitions-interaction-and-full-context) aplicam-se a todos os agrupamentos. Os agrupamentos dependentes **Def.O1–Def.I1** ficam nos arquivos das faixas constitucionais — consulte [Agrupamentos A–Z](../../../../core_03.000_definitions_home.md#clusters-a-z) e a [bússola](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map).

<a id="41-joint-invocation-and-satisfaction"></a>
#### 4.1 Invocação e cumprimento conjuntos

Se uma definição — ou qualquer parte dela — pertencer a um agrupamento dependente, não poderá ser aplicada, cumprida ou avaliada isoladamente. Quando os membros do agrupamento forem partes de um único requisito, todos deverão ser cumpridos. Cumprir apenas alguns deles não é conformidade.

Esta é a versão para agrupamentos do [Princípio Antissegmentação](../../../../core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle): um requisito não pode ser dividido em partes para que apenas as partes convenientes sejam cumpridas.

Cada agrupamento mostra como isso se aplica a ele em uma nota breve chamada **Anticontorno**. Essa nota:
- identifica as partes do agrupamento, chamadas de *compartimentos*;
- identifica os deveres que essas partes protegem; e
- termina com um link para o Princípio Antissegmentação.

A nota não repete esta regra, pois ela já se aplica a todos os agrupamentos.

<a id="42-standalone-definitions-interaction-and-full-context"></a>
#### 4.2 Interação com definições independentes e contexto integral

Uma definição que pertença a um agrupamento dependente continua vinculada a ele, mesmo que seja rotulada como Independente ou Semindependente. Quando o agrupamento se aplicar, todos os seus membros deverão ser cumpridos em conjunto, no contexto integral do mundo real do sistema. Nenhum membro poderá ser separado, rotulado de novo ou aplicado isoladamente de modo a alterar a conformidade do sistema.

<a id="5-how-definitions-and-proof-work"></a>
### Adição de staging — §5 Como as definições e a prova funcionam

*Em termos simples: uma palavra nesta Constituição deve ter um significado que possa ser verificado; ninguém pode vencer mantendo a palavra e frustrando seu propósito; e quem afirma estar em conformidade deve prová-la. As regras completas estão nos três arquivos de subcore deste capítulo.*

Estas garantias valem para toda definição e toda afirmação de conformidade nos termos desta Constituição:

- **Toda definição pode ser verificada:** cada definição diz o que o termo significa, como é medido, como é avaliado e o que deve ocorrer na prática; os quatro componentes devem ser cumpridos no funcionamento real do sistema ([Subcore 3-A](../../../../subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements), *Estrutura das Definições*).
- **Não se vence por evasão:** conservar as palavras de uma definição enquanto se frustra seu propósito — restringindo onde ela se aplica, dividindo um dano em partes pequenas demais para contar ou testando apenas onde o problema não existe — é descumpri-la ([Subcore 3-B](../../../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance), *Integridade das Definições*).
- **Quem afirma conformidade deve prová-la:** o ônus da prova recai sobre quem afirma estar em conformidade, não sobre o sentiente afetado; a prova deve ser rastreável, aberta à inspeção e verificável por outras pessoas, mesmo quando a segurança limita como ou quando ela é mostrada ([Subcore 3-C](../../../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification), *Ônus da Prova, Rastreabilidade e Verificação*).

Cada arquivo de subcore contém a regra completa. Nenhum deles pode restringir uma regra desta seção.


<!-- Adição de staging: tradução de §7 da fonte atual fixada. Origem: core_03.000_definitions_home.md#7-two-complete-definitions; commit-base da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. Assistida por IA; parcial; não integrada; não revisada; não pronta para sincronização. Os dois exemplos completos foram preservados literalmente em inglês para manter sua identidade com os textos canônicos, conforme determina a fonte. -->
<a id="7-two-complete-definitions"></a>
### 7. Duas definições completas

*Em termos simples: duas definições reais, reproduzidas integralmente, para mostrar como são todas as definições desta Constituição. Não existe versão abreviada de uma definição: ela só se aplica como texto completo.*

Esta seção apresenta duas definições exatamente como aparecem em seus lares canônicos: uma definição independente e um agrupamento dependente. São exemplos de leitura, não texto separado. Cada reprodução permanece idêntica ao respectivo lar canônico, que prevalece.

**Não há forma abreviada de uma definição.** O nome de uma definição, sua linha em termos simples ou um resumo em outro lugar nunca a substitui. Uma definição só é invocada, satisfeita e julgada em seu texto integral, com todas as suas partes ([seção 3](#3-independent-definitions) e [seção 4](#4-dependent-cluster-rules)).

Todas as definições têm as mesmas partes:

- um **Rastreio**, que informa de onde vem a definição e com que textos deve ser lida;
- uma linha ***Em termos simples***, que ajuda a pessoa leitora, mas nunca restringe a definição;
- **O que é**, a parte Ontológica (O), que delimita o que está dentro e fora do escopo;
- **Como medir e avaliar**, as partes de Medição (M) e Avaliação (A), que dizem como verificar a definição; e
- **O que deve valer**, a parte de Conformidade (C), que diz o que caracteriza seu descumprimento.

Um agrupamento dependente acrescenta um cabeçalho antes de seus membros. Esse cabeçalho diz quando o agrupamento se aplica, enumera seus membros e identifica, sob **Antidesvio**, as partes que não podem ser cumpridas uma por vez.

<a id="71-an-independent-definition-no-bypass"></a>
#### 7.1 Uma definição independente: No-Bypass

[No-Bypass](../../../../subcore_03.080_band_integrative.md#no-bypass) é uma das definições independentes mais curtas. Seu lar canônico é [Subcore 3-M](../../../../subcore_03.080_band_integrative.md#subcore-3-m-integrative-definitions).

<!-- ch3-example:start subcore_03.080_band_integrative.md#no-bypass #### No-Bypass -->
<!-- Partial localization. Remaining English sentences and link labels require translation and fidelity review. -->

---

##### No-Bypass

<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- A jusante:
  - Princípios:
    - [Chapter Two §14.1 Constitutional No-Bypass Principle](../../../../core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle) (2.030 §14.1)
    - [Article XXXII-B](../../../../core_04.060_rights_part_g.md#article-xxxii-b-periodic-revalidation-and-transparent-change) (*Periodic Revalidation and Transparent Change*) (anti-bypass floor on constitutional change).
- Leia com:
  - [Authority Stack and Internal Hierarchy](../../../../subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy),
  - [Accountability](../../../../subcore_03.040_apex_accountability_leg.md#accountability),
  - [Auditability](../../../../subcore_03.085_band_oversight.md#auditability), and
  - [Contestabilidade](../../../../subcore_03.070_band_accountability.md#contestability). Cluster-local **Antievasão** rules apply this definition inside their own cluster.

</details>

<br>

*Em termos simples, a exigência constitucional acompanha o ato em sua substância. Mudar o rótulo, a rota, o titular, o foro, o documento ou o momento do mesmo ato não elimina a exigência. Enquadramentos como emergência, contrato ou certificação só são permitidos se a própria etapa seguir esta Constituição. O cumprimento é julgado por evidências verificáveis dos efeitos do ato.*

- **O que é**
  - **No escopo:**
    - **Abrange:** toda exigência constitucional ligada a um ato substantivo.
    - **Regra:**
      - **the requirement stays with the act:** uma exigência constitucional acompanha o ato substantivo;
      - **judged on substance:** o cumprimento é julgado pelo que o ato é e faz em substância, com evidências verificáveis, sem depender do rótulo, autorrelato ou documentos do agente;
      - **some requirements no framing may bypass:**
        - **floors:** os mínimos do Piso de Direitos e as regras para mudar legalmente a Constituição;
        - **checks:**
          - [Contestabilidade](../../../../subcore_03.070_band_accountability.md#contestability)
          - [Auditability](../../../../subcore_03.085_band_oversight.md#auditability)
          - [Accountability](../../../../subcore_03.040_apex_accountability_leg.md#accountability)
        - **independence:** independência funcional e separação de deveres.
    - **Não constitui defesa:**
      - **repackaging:** mudar o rótulo, a rota, o titular (inclusive fornecedor, parceiro ou outro sistema que execute ou suporte o ato), o foro, documento ou momento do mesmo ato, ou apresentá-lo como processo especial; ou
      - **chamar o ato de algo especial:** Descrever o ato de uma das maneiras abaixo, ou de modo semelhante, não o isenta. O passo só é permitido se ele próprio seguir esta Constituição.
        - **emergência ou transição:** declarar uma emergência ou planejar uma Transição de Adoção;
        - **rótulo jurídico ou administrativo:** chamar o ato de detalhe de implementação, transferência de custódia, certificação, contrato, consequência de condição ou reestruturação institucional; ou
        - **justificativa prática:** dizer que o ato é necessário para poupar tempo ou dinheiro, inovar, operar em escala ou facilitar a administração.
  - **Fora do escopo:** escolhas cotidianas de como, por qual canal ou quando agir, desde que todas as exigências constitucionais do ato continuem aplicáveis.
- **Como medir e avaliar**
  - **Medida primária:** [Accountability measurement family](../../../../subcore_03.040_apex_accountability_leg.md#measuring-accountability) — *Do reward structures, market power, and answerability keep duties real?* Use para perguntar se o mesmo ato substantivo ainda carrega cada requisito constitucional após mudar o rótulo, a rota, o titular, o foro, o documento ou o momento.

    **Avaliação primária:** Compare o ato enquadrado com sua natureza substantiva. Uma exigência é contornada se se aplicaria no enquadramento comum e não se aplica no escolhido, sem mudança no que o ato faz.
- **O que deve valer**
  - **Falha primária:** Qualquer um destes casos é não conforme:
    - evitar uma exigência constitucional mudando o rótulo, a rota, o titular, o foro, o documento ou o momento do mesmo ato;
    - descrever o ato como emergência, contrato ou uma das outras descrições em **Não constitui defesa**, quando a etapa sob essa descrição não seguir esta Constituição;
    - uma revisão ou declaração de cumprimento de todas as exigências que seja apenas aparente, pois o ato ainda ignora a exigência a verificar; ou
    - aceitar o rótulo, autorrelato ou documentos do agente como prova de cumprimento.
<!-- ch3-example:end -->



<a id="72-a-dependent-cluster-binding-stakeholder-choice"></a>
#### 7.2 Um agrupamento dependente: Escolha vinculante das partes interessadas

[Binding Stakeholder Choice](../../../../subcore_03.090_band_participation_2.md#defp2-binding-stakeholder-choice) é o menor agrupamento dependente, com três membros. Seu lar canônico é a [faixa Participação](../../../../subcore_03.090_band_participation.md).

<!-- ch3-example:start subcore_03.090_band_participation_2.md#binding-stakeholder-choice-cluster #### Def.P2 Binding Stakeholder Choice -->
<!-- Partial localization. Remaining English sentences and link labels require translation and fidelity review. -->

---

##### Def.P2 Binding Stakeholder Choice

<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- Piso do titular: [Chapter Nineteen §6.3](../../../../core_18.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice) (19.000 §6.3) (*Decision-Resolution Requirements for Binding Stakeholder Choice*).
- Leia com:
  - [Preâmbulo §3.2 disciplina das camadas de governança](../../../../core_00.000_preamble.md#32-governance-layers);
  - [System Charter](../../../../subcore_03.075_band_continuity_3.md#system-charter),
  - [Institutional Charter](../../../../subcore_03.075_band_continuity_3.md#institutional-charter);
  - [Stakeholder Status and Weight](../../../../subcore_03.090_band_participation.md#stakeholder-status-and-weight),
  - [Governança](../../../../subcore_03.070_band_accountability_2.md#governance),
  - [Constitutional Contract Layer](../../../../subcore_03.080_band_integrative.md#constitutional-contract-layer),
  - [Escolha Constitucional Fundamental](../../../../subcore_03.080_band_integrative.md#foundational-constitutional-choice),
  - [Peso da Parte Interessada](../../../../subcore_03.090_band_participation.md#stakeholder-weight),
  - [Article XIV](../../../../core_04.020_rights_part_c.md#article-xiv-stakeholder-system-participation-representation-and-due-process) (*Stakeholder System Participation, Representation, and Due Process*),
  - [Article XXX-B: Rights-Collision Procedure and Restorative Alignment](../../../../core_04.050_rights_part_f.md#article-xxx-b-rights-collision-procedure-and-restorative-alignment), and
  - [Chapter Two §12.1.5](../../../../core_02.020_interaction_interpretation.md#1215-rights-collision-decision-test) (2.020 §12.1.5).
- Camada: **Stakeholder System Participation (SSP)** — voice inside already-authorized systems. Distinct from **Constitutional Contract Layer (CCL)** authorization.
- Estrutura constitucional: **Participation** leg; **Flourishing** aim (primary); scales with [material stake](../../../../core_00.000_preamble.md#material-stake) via [Materiality](../../../../subcore_03.085_band_oversight.md#materiality).
- Nota entre pernas: integrative with **Accountability** procedural integrity.
- Base do Capítulo Dois: Chapter Two §14.1, §5.2, §17.4, §14, §16 (see [Chapter Three compass](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map) (3.000) map).
- Publicação de implementação: institutional
  - **CI-4.205 §1** (*Stakeholder Oversight, Notification, and Binding-Governance Pathway Integrity*) /
  - **CI-4.205 §2** (*Anti-Concentration and Participation-Legitimacy Safeguards*) files carry local process and weighting substance;
  - [System Charter](../../../../subcore_03.075_band_continuity_3.md#system-charter) or
  - [Institutional Charter](../../../../subcore_03.075_band_continuity_3.md#institutional-charter) /
  - **CI-6.205 §6** (*System and Institutional Charter Contents, Review, and Formation Template*) field 10 points to those files without absorbing them.

</details>

<br>

*Em termos simples, quando sentientes afetados por um sistema discordam sobre uma decisão vinculante, deve haver um processo justo e publicado. Ele indica quem pode falar, quanto peso pode ter, como se decide e contesta e como se registram conflitos entre direitos.*

**Admission scope.** Este agrupamento se aplica quando uma discordância real exige uma escolha vinculante de partes interessadas em sistema, instituição ou domínio de decisão já autorizado, sobretudo quando está em questão:

- quem pode participar;
- como é representado;
- quanto de influência recebe;
- resultados que afetam direitos; or
- registros de colisão de direitos.

Fora do escopo do agrupamento, as partes individuais ainda podem orientar o procedimento sem acionar toda a exigência composta.

Quando o escopo de admissão é atendido, este agrupamento reúne as regras dentro da **Stakeholder System Participation** layer. It covers:

- **como a decisão é tomada** — uma sequência publicada, transparente e auditável para participação, representação, contestação e influência proporcional;
- **quem tem quanto poder de voz** — ponderação publicada e limitada por impacto, dependência, condição ou fatores semelhantes, sujeita a contestação e revalidação; e
- **o que o Registro de Colisão de Direitos das Partes Interessadas deve mostrar quando direitos colidem** — a tensão, alternativas, razão da opção menos restritiva, compensações, tratamento da incerteza e gatilhos de revisão ou reversão.

Não substitui:

- [Escolha Constitucional Fundamental](../../../../subcore_03.080_band_integrative.md#foundational-constitutional-choice);
- equal-weight authorization rules under **[Capítulo Dezenove §6.1 Direito e Elegibilidade](../../../../core_18.000_governance.md#61-entitlement-and-eligibility)**; or
- emergency exception controls under [Emergency Pre-Deliberation Action (Binding Collective Choice)](../../../../subcore_03.075_band_continuity_3.md#emergency-pre-deliberation-action-binding-collective-choice).

When any of those stakeholder-choice questions is in play, read the cluster members together rather than treating one as enough on its own.

**System Charter and Institutional Charter relationship:**

- **The System Charter or Institutional Charter points to the rules:** A governing [System Charter](../../../../subcore_03.075_band_continuity_3.md#system-charter) or [Institutional Charter](../../../../subcore_03.075_band_continuity_3.md#institutional-charter) states operated scope and, where this cluster's admission scope applies, **points to** the published process rules that satisfy this cluster. The System Charter or Institutional Charter does not itself carry:
  - the decision sequence;
  - the weighting model; or
  - the rights-collision record.
- **Where the pointers lead for institutions:** Those [Charter Pointers](../../../../subcore_03.075_band_continuity_3.md#charter-pointer) ordinarily resolve to:
  - the **CI-4.205 §1** (*Stakeholder Oversight, Notification, and Binding-Governance Pathway Integrity*) participation-window / decision-path materials; and
  - the **CI-4.205 §2** (*Anti-Concentration and Participation-Legitimacy Safeguards*) weighting publication file (**CI-6.205 §6** (*System and Institutional Charter Contents, Review, and Formation Template*) field 9).
- **Failure:** Either of these fails both the System Charter or Institutional Charter duty and this cluster:
  - dead Charter Pointers; or
  - System Charter or Institutional Charter text offered as a substitute for those rules.

**Cluster members.** This cluster comprises:

- [Binding Stakeholder Choice — Decision-Resolution Requirements](../../../../subcore_03.090_band_participation_2.md#binding-collective-choice-decision-resolution-process);
- [Stakeholder Representation and Weight Limits (Binding Stakeholder Choice)](../../../../subcore_03.090_band_participation_2.md#stakeholder-representation-and-weight-limits-binding-stakeholder-choice);
- [Stakeholder Rights-Collision Record (Binding Stakeholder Choice)](../../../../subcore_03.090_band_participation_2.md#rights-collision-record-binding-stakeholder-choice);
- [Capítulo Dezenove §6.3 Requisitos de Resolução de Decisão para Escolha Vinculante](../../../../core_18.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice), as the governance owner floor for the compound requirement.

**Prevenção de evasão. As partes são deliberação, representação, ponderação, registro e conflito de direitos. Verificar uma enquanto as demais falham constitui descumprimento. Nenhum dos casos seguintes basta por si só para cumprir a regra**

- sequência publicada sem representação significativa das partes interessadas.
- modelo de ponderação que não pode ser contestado nem revalidado.
- resultado vinculante que afeta direitos sem o registro exigido do conflito de direitos.

Veja o **Princípio Antissegmentação**.

*Measurements (family routing):* Measured under the Participation measurement family. Find the concrete measures on the member definitions below.

###### Binding Stakeholder Choice — Decision-Resolution Requirements

*Em termos simples, quando divergência material exige escolha vinculante de partes interessadas dentro de domínio já autorizado, deve haver sequência publicada, transparente e auditável de participação, representação, contestação e influência proporcional. Poder ad hoc não basta.*

- **O que é**
  - **No escopo:**
    - **Abrange:** A **Stakeholder System Participation** layer requirement: when material disagreement requires a binding stakeholder choice within an already-authorized:
      - system;
      - institution; or
      - bounded decision domain,
      the process must provide a published, transparent, and auditable sequence for:
        - affected-party participation;
        - representation;
        - contestability; and
        - any proportional influence.
        The sequence must not substitute ad hoc power for recorded process.
    - **Regra:** Aplique as exigências de resolução de decisões quando uma discordância material exigir uma escolha vinculante na governança autorizada.
    - **Não constitui defesa:** Uma sondagem informal de preferências não estabelece uma escolha vinculante.
  - **Fora do escopo:**
    - informal straw polls;
    - unilateral operator decrees; or
    - Foundational Constitutional Choice equal-weight voting rules used inside already-authorized Stakeholder System Participation decisions.
- **Como medir e avaliar**
  - **Medida primária:** [Família de Medição da Participação](../../../../subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether the full published sequence is real — deliberation, plural evaluation where stakes rise, and lawful reopening — not a rubber stamp.

    **Avaliação primária:**
    - **Sequência estruturada:** Verifique se a sequência completa é:
      - publicada previamente e
      - dotada de meios de auditoria.
    - **Deliberação local primeiro:** Verifique se a sequência começa com oportunidade significativa para os participantes afetados:
      - deliberarem,
      - apresentarem razões e
      - preservarem opiniões materialmente diferentes.
    - **Avaliação plural quando aumenta a importância:** when any of the following rises:
      - impact;
      - irreversibility;
      - [Dependência](../../../../subcore_03.075_band_continuity_3.md#dependency); or
      - uncertainty,
      Verifique a avaliação plural e adequadamente independente, evitando:
      - fixação em uma única autoridade ou
      - interpretação inquestionável.
    - **Revisão e reabertura por divergência:** Verifique se resultados materialmente vinculantes continuam contestáveis. Verifique a reabertura por vias lícitas aplicáveis de contestação e revisão, consistentes com [Contestabilidade](../../../../subcore_03.070_band_accountability.md#contestability) quando ocorrer qualquer dos seguintes fatos:
      - os resultados diferirem significativamente do esperado;
      - surgirem novas evidências importantes; ou
      - ficar demonstrado que o processo foi defeituoso.
- **O que deve valer**
  - **Falha primária:**
    - pular a sequência publicada;
    - deliberação simulada;
    - revisão plural meramente formal; ou
    - impedir contestação ou reabertura legal quando exigida.
  - Piso do titular: [Capítulo Dezenove §6.3 Requisitos de Resolução de Decisão para Escolha Vinculante](../../../../core_18.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).

---

###### Stakeholder Representation and Weight Limits (Binding Stakeholder Choice)

*Em termos simples, na governança já autorizada, a ponderação por impacto, dependência, standing ou fatores semelhantes deve ser publicada, limitada contra domínio de um único fator e aberta a contestação e revalidação. Não pode substituir as regras fundamentais de autorização com peso igual.*

- **O que é**
  - **No escopo:**
    - **Abrange:** Limites de quanto poder de voz os sentientes afetados podem ter — **weighting** — nas escolhas vinculantes dentro da governança já autorizada [Governança](../../../../subcore_03.070_band_accountability_2.md#governance). O peso de uma parte interessada pode acompanhar:
      - [Impacto Material](../../../../subcore_03.085_band_oversight.md#material-impact);
      - [Dependência](../../../../subcore_03.075_band_continuity_3.md#dependency);
      - **standing**; or
      - fatores semelhantes.
      Estes limites **não** substituem as regras de uma pessoa, um voto [Escolha Constitucional Fundamental](../../../../subcore_03.080_band_integrative.md#foundational-constitutional-choice) regras. Leia [Preâmbulo §3.2 disciplina das camadas de governança](../../../../core_00.000_preamble.md#32-governance-layers) para determinar quais regras se aplicam (**[Capítulo Dezenove §6.1 Direito e Elegibilidade](../../../../core_18.000_governance.md#61-entitlement-and-eligibility)**).
    - **Regra:** Limite a representação e a ponderação na governança já autorizada segundo os fatores aqui listados.
    - **Não constitui defesa:** O peso de partes interessadas não cria autoridade fora do domínio autorizado.
  - **Fora do escopo:**
    - regras de peso igual da escolha constitucional fundamental; or
    - sondagens informais que não fixam pesos vinculantes.
- **Como medir e avaliar**
  - **Medida primária:** [Família de Medição da Participação](../../../../subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use isto para verificar se as regras de peso são publicadas, limitadas contra domínio de um único fator e sujeitas a contestação e revalidação periódica.

    **Avaliação primária:** As regras de peso devem ser
    - publicadas;
    - limitadas contra domínio de um único fator; and
    - sujeitas a contestação e revalidação periódica.
    Confira com
    - [Peso da Parte Interessada](../../../../subcore_03.090_band_participation.md#stakeholder-weight); and
    - **Article XIV** (*Stakeholder System Participation, Representation, and Due Process*)
    quando aplicável.
- **O que deve valer**
  - **Falha primária:**
    - pesos não publicados;
    - domínio não controlado de um único fator; or
    - ausência de contestação ou revalidação quando a classe do mecanismo exige revisão periódica.
  - Piso do titular: [Capítulo Dezenove §6.3 Requisitos de Resolução de Decisão para Escolha Vinculante](../../../../core_18.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).

---

###### Stakeholder Rights-Collision Record (Binding Stakeholder Choice)

*Em termos simples, quando uma escolha vinculante de partes interessadas depende de conflito material entre direitos ou deveres estruturais, o Registro de Colisão de Direitos deve mostrar tensão, alternativas, razão da opção menos restritiva, trocas, tratamento da incerteza e gatilhos de revisão ou reversão.*

- **O que é**
  - **No escopo:**
    - **Abrange:** Os elementos do Registro de Colisão de Direitos das Partes Interessadas são exigidos quando uma escolha vinculante depende de conflito material entre **turns on material conflict** among:
      - pisos constitucionais de direitos;
      - proteções; ou
      - deveres estruturais —
      the **Stakeholder System Participation** record discipline read together with:
      - [Capítulo Dois §12.1.5 Procedimento de Colisão de Direitos](../../../../core_02.020_interaction_interpretation.md#1215-rights-collision-decision-test); and
      - **Article XXX-B** (*Rights-Collision Procedure and Restorative Alignment*).
    - **Regra:** Exija os elementos do Registro de Colisão de Direitos das Partes Interessadas quando a escolha vinculante depender de conflito material entre direitos.
    - **Não constitui defesa:** Um resultado isolado não estabelece o Registro de Colisão de Direitos das Partes Interessadas exigido.
  - This Stakeholder Rights-Collision Record is the Stakeholder System Participation instance of the [Registro de Colisão Constitucional](../../../../subcore_03.080_band_integrative.md#constitutional-collision-record). Seus elementos correspondem aos elementos exigidos do registro de colisão e não os restringem
    - direitos em tensão → regra aplicável e fatos desencadeadores;
    - alternativas viáveis → alternativas consideradas;
    - justificativa da opção menos restritiva and compensações aceitas → base da seleção;
    - tratamento da incerteza → evidência e incerteza; and
    - gatilhos de revisão ou reversão → gatilhos de revisão.
  - **Fora do escopo:**
    - atas comuns de reunião; or
    - o próprio procedimento de colisão de direitos do Capítulo Dois quando nenhuma escolha vinculante depende do conflito.
- **Como medir e avaliar**
  - **Medida primária:** [Família de Medição da Participação](../../../../subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use isto para verificar se escolhas vinculantes que afetam direitos têm registro utilizável da colisão, evitando trocas silenciosas ou opacas.

    **Avaliação primária:** O registro deve identificar
    - direitos em tensão;
    - alternativas viáveis;
    - justificativa da opção menos restritiva;
    - compensações aceitas;
    - tratamento da incerteza; and
    - gatilhos de revisão ou reversão —
    Conforme o **Artigo XXX-B** (Procedimento de Colisão de Direitos e Alinhamento Restaurativo) e o Capítulo Dois §12.3 (Minimização da Carga Evitável). Não interprete esta lista como restrição ao Artigo XXX-B quando ele impuser deveres adicionais.
- **O que deve valer**
  - **Falha primária:**
    - uma escolha vinculante é finalizada sem relato escrito claro de como os direitos em conflito foram resolvidos, quando seus efeitos importam; or
    - faltam partes exigidas do registro quando há conflito real de direitos.
  - Piso do titular: [Capítulo Dezenove §6.3 Requisitos de Resolução de Decisão para Escolha Vinculante](../../../../core_18.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).
<!-- ch3-example:end -->
