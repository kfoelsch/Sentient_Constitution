<!-- Extracted historical staging; unreviewed, not ready for synchronization.
Input: project/translation_drafts/2026-11-27/ch03_subcore_resync/pt__core_03.000_definitions_home.md
Input SHA-256: c8b9bd324b15d891a37dcbc7a6cd8253094038be6adcfd53f61c18fa132ba075
Source: core_03.000_definitions_home.md; commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418
-->

<!-- Staging addition: translation of pinned current source §1. Source: core_03.000_definitions_home.md#1-purpose-role-and-scope; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="1-purpose-role-and-scope"></a>
### Adição de staging — §1 Finalidade, papel e escopo

*Em termos simples: este capítulo é o dicionário. Cada termo definido tem um único lugar oficial; os capítulos seguintes aplicam esses termos, não os redefinem às escondidas.*

**Finalidade:** O Capítulo Três responde o que significa cada termo fundamental — inclusive a Pilha de Autoridade e Hierarquia Interna e o Corpus — e onde fica seu único lugar oficial (**seção 2**).

**Papel:** O capítulo é a camada de nomenclatura da pilha de definições e contém os termos sobre os quais as demais camadas trabalham:

- O subcore do capítulo fornece a mecânica, que este capítulo toma como fixa:
  - [Subcore 3-A](../../subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements) diz como cada definição é estruturada;
  - [Subcore 3-B](../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance) diz o que significa não cumprir uma definição aplicável; e
  - [Subcore 3-C](../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification) diz quem deve provar a conformidade e como.
- Os Subcores 3-D a 3-O contêm integralmente todas as definições: um arquivo de ápice para cada objetivo e perna (3-D a 3-I), e um arquivo de faixa para cada faixa (3-J a 3-O), relacionados na [bússola](../../core_03.000_definitions_home.md#6-compass-and-definition-map). Este capítulo é a visão geral.
- Os capítulos posteriores e os textos de implementação aplicam os termos do Capítulo Três conforme a regra da **seção 2**.
- O [Capítulo Quatro](../../core_04.000_rights_part_a.md#chapter-four-foundational-rights) contém o Piso de Direitos. Leia-o para conhecer os direitos e depois volte a este capítulo para a precisão dos termos na interpretação, auditoria e adjudicação.

Duas regras determinam como outro capítulo satisfaz uma definição do Capítulo Três depois de invocá-la:

- uma definição independente, uma vez invocada, é satisfeita por inteiro em suas partes Ontológica, de Mensuração, de Avaliação e de Conformidade (**seção 3**); e
- os membros de um agrupamento dependente são satisfeitos em conjunto, e nenhum membro serve de atalho para os demais (**seção 4**).

**Escopo do capítulo:** O capítulo abrange:

- o lugar canônico e a regra contra duplicação (**seção 2**);
- as regras para definições independentes (**seção 3**) e para agrupamentos dependentes (**seção 4**);
- como definições e prova se articulam, resumido em uma linha para cada garantia, com as regras completas nos arquivos de subcore do capítulo (**seção 5**);
- a bússola e o mapa de definições, com seu diretório alfabético que indica onde cada definição se encontra (**seção 6**); e
- duas definições completas — uma independente e um agrupamento dependente — apresentadas como exemplos integrais da estrutura de cada definição (**seção 7**, que encerra o capítulo).

<!-- Staging addition: translation of current source §2 only. Source: core_03.000_definitions_home.md#2-why-definitions-have-one-home; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; unreviewed. Other sections remain unreconciled; retain this addition separately from the legacy body. -->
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

<!-- Staging addition: translation of pinned current source §3. Source: core_03.000_definitions_home.md#3-independent-definitions; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="3-independent-definitions"></a>
### Adição de staging — §3 Definições independentes

*Em termos simples: as definições independentes são blocos reutilizáveis. Elas se sustentam por si, a menos que um agrupamento exija que sejam cumpridas em conjunto.*

As Definições independentes são blocos semânticos reutilizáveis que podem ser invocados em várias definições. Elas definem construtos compartilhados de ontologia, medição, avaliação e conformidade. Aplique-as sempre que forem materialmente relevantes para a conduta do sistema, os resultados, o escopo da avaliação ou a determinação de conformidade.

Definições independentes e semindependentes não exigem cumprimento conjunto com outras definições, a menos que uma definição de agrupamento dependente o exija explicitamente ([seção 4 — Regras de agrupamentos dependentes](#4-dependent-cluster-rules)). [§3.1 Invocação, cumprimento e conformidade](#31-invocation-satisfaction-and-compliance) aplica-se sempre que uma Definição independente for invocada.

<a id="31-invocation-satisfaction-and-compliance"></a>
#### 3.1 Invocação, cumprimento e conformidade

*Em termos simples: quando uma definição independente se aplica, ela deve ser invocada, rastreada e cumprida por inteiro — sem escolher apenas as partes convenientes.*

Esta subseção tem seis partes:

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

Todas as Definições independentes invocadas na avaliação do sistema devem aparecer explicitamente nos mapeamentos de Rastreabilidade de Definições ([Subcore 3-C §4 — Requisito de rastreabilidade de definições](subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement)). Esses mapeamentos devem incluir cada componente da definição:

- Ontológico (O);
- Medição (M);
- Avaliação (A); e
- Conformidade (C).

Para cada Definição independente invocada, o mapeamento de rastreabilidade deve mostrar como ela se conecta ao que se pode observar o sistema fazer e à conformidade do sistema. Deve fazê-lo para o sistema como ele realmente opera, com todas as suas funções, e não para uma versão reduzida ou apenas de teste.

<a id="313-full-satisfaction"></a>
##### 3.1.3 Cumprimento integral

*Em termos simples: cumprir parte de uma definição não significa cumpri-la.*

Uma vez invocada uma Definição independente, o sistema deve cumprir todas as quatro partes: o que o termo é (O), como é medido (M), como é avaliado (A) e o que deve ser verdadeiro na prática (C). As partes são cumpridas em conjunto, conforme exige [Subcore 3-A §3 — Componentes da definição e satisfação conjunta](subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction). Cumprir apenas algumas partes, ou aplicar apenas as que convêm, é não conformidade.

<a id="314-consistency-with-other-definitions"></a>
##### 3.1.4 Consistência com outras definições

*Em termos simples: uma definição é lida em conjunto com as demais que se aplicam ao mesmo sistema, ao mesmo tempo e nas mesmas condições.*

Uma Definição independente se sustenta por si, mas não é aplicada isoladamente. Ela deve ser consistente com todas as outras definições aplicáveis ao mesmo sistema, avaliadas sobre as mesmas funções, nas mesmas condições de avaliação e no mesmo momento. [Subcore 3-B §3 — Integridade das definições e restrições contra evasão](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) e [§4 — Não conformidade decorrente do comportamento observável do sistema](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) exigem isso.

<a id="315-selective-invocation-and-fragmentation-are-evasion"></a>
##### 3.1.5 Invocação seletiva e fragmentação são evasão

*Em termos simples: escolher quais definições usar para obter uma resposta mais favorável é evasão. Dividir um sistema em partes para que cada uma passe enquanto o todo falha também é evasão.*

A invocação seletiva, a omissão de definições materialmente relevantes e a aplicação que altere, enfraqueça ou contorne a determinação de conformidade constituem evasão. Também constitui evasão usar Definições independentes para fragmentar, isolar ou redistribuir a conformidade de modo a impedir a avaliação do sistema completo nas condições de avaliação exigidas. [Subcore 3-B §3 — Integridade das definições e restrições contra evasão](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) e [§4 — Não conformidade decorrente do comportamento observável do sistema](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) regem essa conduta.

<!-- Staging addition: translation of pinned current source §4. Source: core_03.000_definitions_home.md#4-dependent-cluster-rules; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="4-dependent-cluster-rules"></a>
### Adição de staging — §4 Regras para agrupamentos dependentes

*Em termos simples: os membros de um agrupamento devem ser lidos e cumpridos em conjunto — nenhum deles é um atalho individual para evitar requisitos conjuntos.*

Um **agrupamento dependente** é um grupo de definições que devem ser cumpridas em conjunto, dentro do escopo declarado por cada agrupamento. [§4.1 Invocação e cumprimento conjuntos](#41-joint-invocation-and-satisfaction) e [§4.2 Interação com definições independentes e contexto integral](#42-standalone-definitions-interaction-and-full-context) aplicam-se a todos os agrupamentos. Os agrupamentos dependentes **Def.O1–Def.I1** ficam nos arquivos das faixas constitucionais — consulte [Agrupamentos A–Z](#clusters-a-z) e a [bússola](#6-compass-and-definition-map).

<a id="41-joint-invocation-and-satisfaction"></a>
#### 4.1 Invocação e cumprimento conjuntos

Se uma definição — ou qualquer parte dela — pertencer a um agrupamento dependente, não poderá ser aplicada, cumprida ou avaliada isoladamente. Quando os membros do agrupamento forem partes de um único requisito, todos deverão ser cumpridos. Cumprir apenas alguns deles não é conformidade.

Esta é a versão para agrupamentos do [Princípio Antissegmentação](core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle): um requisito não pode ser dividido em partes para que apenas as partes convenientes sejam cumpridas.

Cada agrupamento mostra como isso se aplica a ele em uma nota breve chamada **Anticontorno**. Essa nota:
- identifica as partes do agrupamento, chamadas de *compartimentos*;
- identifica os deveres que essas partes protegem; e
- termina com um link para o Princípio Antissegmentação.

A nota não repete esta regra, pois ela já se aplica a todos os agrupamentos.

<a id="42-standalone-definitions-interaction-and-full-context"></a>
#### 4.2 Interação com definições independentes e contexto integral

Uma definição que pertença a um agrupamento dependente continua vinculada a ele, mesmo que seja rotulada como Independente ou Semindependente. Quando o agrupamento se aplicar, todos os seus membros deverão ser cumpridos em conjunto, no contexto integral do mundo real do sistema. Nenhum membro poderá ser separado, rotulado de novo ou aplicado isoladamente de modo a alterar a conformidade do sistema.

<!-- Staging addition: translation of pinned current source §5. Source: core_03.000_definitions_home.md#5-how-definitions-and-proof-work; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="5-how-definitions-and-proof-work"></a>
### Adição de staging — §5 Como as definições e a prova funcionam

*Em termos simples: uma palavra nesta Constituição deve ter um significado que possa ser verificado; ninguém pode vencer mantendo a palavra e frustrando seu propósito; e quem afirma estar em conformidade deve prová-la. As regras completas estão nos três arquivos de subcore deste capítulo.*

Estas garantias valem para toda definição e toda afirmação de conformidade nos termos desta Constituição:

- **Toda definição pode ser verificada:** cada definição diz o que o termo significa, como é medido, como é avaliado e o que deve ocorrer na prática; os quatro componentes devem ser cumpridos no funcionamento real do sistema ([Subcore 3-A](../../subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements), *Estrutura das Definições*).
- **Não se vence por evasão:** conservar as palavras de uma definição enquanto se frustra seu propósito — restringindo onde ela se aplica, dividindo um dano em partes pequenas demais para contar ou testando apenas onde o problema não existe — é descumpri-la ([Subcore 3-B](../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance), *Integridade das Definições*).
- **Quem afirma conformidade deve prová-la:** o ônus da prova recai sobre quem afirma estar em conformidade, não sobre o sentiente afetado; a prova deve ser rastreável, aberta à inspeção e verificável por outras pessoas, mesmo quando a segurança limita como ou quando ela é mostrada ([Subcore 3-C](../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification), *Ônus da Prova, Rastreabilidade e Verificação*).

Cada arquivo de subcore contém a regra completa. Nenhum deles pode restringir uma regra desta seção.

<!-- Staging addition: translation of pinned current source §6, both complete directory subsections. Source: core_03.000_definitions_home.md#6-compass-and-definition-map; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve the legacy body separately. -->
<a id="6-compass-and-definition-map"></a>
### Adição de staging — §6 Bússola e mapa de definições

<details>
<summary><strong><span style="color: #2563eb;">Rastreio</span></strong></summary>

- Origem:
  - [Tétrade Constitucional](../../../../core_00.000_preamble.md#constitutional-tetrad);
  - [Dois Objetivos Constitucionais](../../../../core_00.000_preamble.md#two-constitutional-aims);
  - [interesse material](../../../../core_00.000_preamble.md#material-stake);
  - [Panorama das Medições do Preâmbulo §2](../../../../core_00.000_preamble.md#2-measurements-overview).
- Destino: orientação constitucional para todas as definições de faixa do Capítulo Três e os agrupamentos dependentes **Def.**
- Leia junto com:
  - [Definições independentes](#3-independent-definitions),
  - [§3.1 Invocação, cumprimento e conformidade](#31-invocation-satisfaction-and-compliance),
  - [§4.1 Invocação conjunta e cumprimento](#41-joint-invocation-and-satisfaction), e
  - as metarregras de [§4.2 Interação com definições independentes e contexto integral](#42-standalone-definitions-interaction-and-full-context) antes de aplicar qualquer agrupamento dependente.
</details>

<br>

*Em termos simples: o Capítulo Três é organizado pelos dois objetivos e pelas quatro pernas da Tétrade. A primeira tabela relaciona os arquivos de ápice, um para cada objetivo e perna; a segunda relaciona os arquivos de faixa, onde ficam as definições; e o diretório alfabético relaciona cada definição pelo nome.*

As definições do Capítulo Três são organizadas pelos [Dois Objetivos Constitucionais](../../../../core_00.000_preamble.md#two-constitutional-aims) e pela [Tétrade Constitucional](../../../../core_00.000_preamble.md#constitutional-tetrad).

**Arquivos de ápice.** Cada arquivo de ápice contém a definição principal de um objetivo ou perna, o mapa de sua divisão em definições de faixa e sua família de medição.

| Objetivo ou perna | Tipo | Subcore | Arquivo |
|---|---|---|---|
| **Prestação de contas** | Perna da Tétrade | [3-D](../../../../subcore_03.040_apex_accountability_leg.md#subcore-3-d-accountability-tetrad-leg) | [subcore_03.040_apex_accountability_leg.md](../../../../subcore_03.040_apex_accountability_leg.md) |
| **Continuidade** | Objetivo constitucional | [3-E](../../../../subcore_03.045_apex_continuity_aim.md#subcore-3-e-continuity-constitutional-aim) | [subcore_03.045_apex_continuity_aim.md](../../../../subcore_03.045_apex_continuity_aim.md) |
| **Florescimento** | Objetivo constitucional | [3-F](../../../../subcore_03.050_apex_flourishing_aim.md#subcore-3-f-flourishing-constitutional-aim) | [subcore_03.050_apex_flourishing_aim.md](../../../../subcore_03.050_apex_flourishing_aim.md) |
| **Supervisão** | Perna da Tétrade | [3-G](../../../../subcore_03.055_apex_oversight_leg.md#subcore-3-g-oversight-tetrad-leg) | [subcore_03.055_apex_oversight_leg.md](../../../../subcore_03.055_apex_oversight_leg.md) |
| **Participação** | Perna da Tétrade | [3-H](../../../../subcore_03.060_apex_participation_leg.md#subcore-3-h-participation-tetrad-leg) | [subcore_03.060_apex_participation_leg.md](../../../../subcore_03.060_apex_participation_leg.md) |
| **Tempestividade** | Perna da Tétrade | [3-I](../../../../subcore_03.065_apex_timeliness_leg.md#subcore-3-i-timeliness-tetrad-leg) | [subcore_03.065_apex_timeliness_leg.md](../../../../subcore_03.065_apex_timeliness_leg.md) |

**Arquivos de faixa.** Cada arquivo de faixa contém definições completas: termos independentes, semindependentes e agrupamentos dependentes.

| Faixa | Subcore | Arquivo | Intervalo de agrupamentos **Def.** |
|---|---|---|---|
| **Prestação de contas** | [3-J](../../../../subcore_03.070_band_accountability.md#subcore-3-j-accountability-definitions) | [subcore_03.070_band_accountability.md](../../../../subcore_03.070_band_accountability.md) | **Def.A1–Def.A4** |
| **Continuidade** | [3-K](../../../../subcore_03.075_band_continuity.md#subcore-3-k-continuity-definitions) | [subcore_03.075_band_continuity.md](../../../../subcore_03.075_band_continuity.md) | **Def.C1–Def.C4** |
| **Integrativa** (transversal às pernas) | [3-L](../../../../subcore_03.080_band_integrative.md#subcore-3-l-integrative-definitions) | [subcore_03.080_band_integrative.md](../../../../subcore_03.080_band_integrative.md) | **Def.I1** |
| **Supervisão** | [3-M](../../../../subcore_03.085_band_oversight.md#subcore-3-m-oversight-definitions) | [subcore_03.085_band_oversight.md](../../../../subcore_03.085_band_oversight.md) | **Def.O1–Def.O2** |
| **Participação** | [3-N](../../../../subcore_03.090_band_participation.md#subcore-3-n-participation-definitions) | [subcore_03.090_band_participation.md](../../../../subcore_03.090_band_participation.md) | **Def.P1–Def.P4** |
| **Desempenho constitucional** | [3-O](../../../../subcore_03.095_band_performance.md#subcore-3-o-constitutional-performance-definitions) | [subcore_03.095_band_performance.md](../../../../subcore_03.095_band_performance.md) | nenhum; contém apenas a família de medição, e seus termos estão na faixa de Continuidade |

Todos os doze arquivos são subcores vinculados a este capítulo, com a mesma força. Os dois objetivos e a perna de Tempestividade não têm arquivo de faixa próprio. Seus termos ficam nas faixas acima, e o arquivo de ápice correspondente indica onde.

---

O diretório alfabético abaixo é uma lista pesquisável de todos os nomes de definições e agrupamentos. Ele aponta; não altera o significado desses nomes.

<details>
<summary><strong><span style="color: #2563eb;">Diretório alfabético: definições e agrupamentos</span></strong></summary>

> Este diretório é **apenas orientação para quem lê**. Não acrescenta, remove, reordena nem restringe obrigações vinculantes deste capítulo. O significado operativo permanece nas entradas de definição abaixo.

Este diretório relaciona separadamente **Definições A-Z** e **Agrupamentos A-Z**. Cada rótulo visível de definição do Capítulo Três aparece uma vez, e cada título numerado de agrupamento aparece uma vez. Os links usam âncoras estáveis apenas para navegação; não criam regras de roteamento, entradas de ponteiro, lares alternativos nem definições provisórias. As regras de cumprimento conjunto dos agrupamentos dependentes estão na [seção 4 — Regras de agrupamentos dependentes](#4-dependent-cluster-rules) acima.


### 6. Compass and Definition Map

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad);
  - [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims);
  - [material stake](core_00.000_preamble.md#material-stake);
  - [Preamble §2 Measurements Overview](core_00.000_preamble.md#2-measurements-overview).
- Downstream: constitutional orientation for all Chapter Three band definitions and **Def.** dependent clusters.
- Read with:
  - [Independent Definitions](core_03.000_definitions_home.md#3-independent-definitions),
  - [§3.1 Invocation, Satisfaction, and Compliance](core_03.000_definitions_home.md#31-invocation-satisfaction-and-compliance),
  - [§4.1 Joint Invocation and Satisfaction](core_03.000_definitions_home.md#41-joint-invocation-and-satisfaction), and
  - [§4.2 Standalone Definitions Interaction and Full Context](core_03.000_definitions_home.md#42-standalone-definitions-interaction-and-full-context) meta rules before applying any dependent cluster.
</details>

<br>

*In plain terms: Chapter Three is sorted by the two aims and the four Tetrad legs. The first table lists the apex files, one for each aim and leg; the second lists the band files, where the definitions themselves live; and the alphabetical directory lists every definition by name.*

Chapter Three definitions are sorted by the [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims) and the [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad).

**Apex files.** Each apex file holds the head definition of one aim or leg, the map of how it breaks down into band definitions, and its measurement family.

| Aim or leg | Kind | Subcore | File |
|---|---|---|---|
| **Accountability** | Tetrad leg | [3-D](subcore_03.040_apex_accountability_leg.md#subcore-3-d-accountability-tetrad-leg) | [subcore_03.040_apex_accountability_leg.md](subcore_03.040_apex_accountability_leg.md) |
| **Continuity** | Constitutional aim | [3-E](subcore_03.045_apex_continuity_aim.md#subcore-3-e-continuity-constitutional-aim) | [subcore_03.045_apex_continuity_aim.md](subcore_03.045_apex_continuity_aim.md) |
| **Flourishing** | Constitutional aim | [3-F](subcore_03.050_apex_flourishing_aim.md#subcore-3-f-flourishing-constitutional-aim) | [subcore_03.050_apex_flourishing_aim.md](subcore_03.050_apex_flourishing_aim.md) |
| **Oversight** | Tetrad leg | [3-G](subcore_03.055_apex_oversight_leg.md#subcore-3-g-oversight-tetrad-leg) | [subcore_03.055_apex_oversight_leg.md](subcore_03.055_apex_oversight_leg.md) |
| **Participation** | Tetrad leg | [3-H](subcore_03.060_apex_participation_leg.md#subcore-3-h-participation-tetrad-leg) | [subcore_03.060_apex_participation_leg.md](subcore_03.060_apex_participation_leg.md) |
| **Timeliness** | Tetrad leg | [3-I](subcore_03.065_apex_timeliness_leg.md#subcore-3-i-timeliness-tetrad-leg) | [subcore_03.065_apex_timeliness_leg.md](subcore_03.065_apex_timeliness_leg.md) |

**Band files.** Each band file holds full definitions: independent terms, semi-independent terms, and dependent clusters.

| Band | Subcore | File | **Def.** cluster range |
|---|---|---|---|
| **Accountability** | [3-J](subcore_03.070_band_accountability.md#subcore-3-j-accountability-definitions) | [subcore_03.070_band_accountability.md](subcore_03.070_band_accountability.md) | **Def.A1–Def.A4** |
| **Continuity** | [3-K](subcore_03.075_band_continuity.md#subcore-3-k-continuity-definitions) | [subcore_03.075_band_continuity.md](subcore_03.075_band_continuity.md) | **Def.C1–Def.C4** |
| **Integrative** (cross-leg) | [3-L](subcore_03.080_band_integrative.md#subcore-3-l-integrative-definitions) | [subcore_03.080_band_integrative.md](subcore_03.080_band_integrative.md) | **Def.I1** |
| **Oversight** | [3-M](subcore_03.085_band_oversight.md#subcore-3-m-oversight-definitions) | [subcore_03.085_band_oversight.md](subcore_03.085_band_oversight.md) | **Def.O1–Def.O2** |
| **Participation** | [3-N](subcore_03.090_band_participation.md#subcore-3-n-participation-definitions) | [subcore_03.090_band_participation.md](subcore_03.090_band_participation.md) | **Def.P1–Def.P4** |
| **Constitutional Performance** | [3-O](subcore_03.095_band_performance.md#subcore-3-o-constitutional-performance-definitions) | [subcore_03.095_band_performance.md](subcore_03.095_band_performance.md) | none; holds only the measurement family, and its terms are in the Continuity band |

All twelve files are subcore files attached to this chapter, with its force. The two aims and the Timeliness leg have no band file of their own. Their terms sit in the band files above, and each one's apex file maps where.

---

The alphabetical directory below is a searchable list of every definition and cluster name. It points; it does not change what those names mean.

<details>
<summary><strong><span style="color: #2563eb;">Alphabetical directory: definitions and clusters</span></strong></summary>

> This directory is **reader guidance only**. It does not add, remove, reorder, or narrow binding obligations in this chapter. Operative meaning remains in the definition entries below.

This directory lists **Definitions A-Z** and **Clusters A-Z** separately. Each visible Chapter Three definition label appears once, and each numbered cluster heading appears once. Links use stable anchors only for navigation; they do not create routing rules, pointer entries, alternate homes, or stub definitions. Joint-satisfaction rules for dependent clusters are stated under [section 4 — Dependent-Cluster Rules](#4-dependent-cluster-rules) above.

<a id="independent-definitions-a-z"></a>
<a id="semi-independent-definitions-a-z"></a>
<a id="dependent-clusters-a-z"></a>
<a id="definitions-a-z-unified"></a>
<a id="all-definitions-and-clusters-a-z"></a>
<a id="definitions-a-z"></a>

#### Definições A-Z

- [Rigor Abstrato](../../../../subcore_03.080_band_integrative.md#abstract-strictness)
- [Acessibilidade](../../../../subcore_03.090_band_participation.md#accessibility)
- [Prestação de contas](../../../../subcore_03.040_apex_accountability_leg.md#accountability)
- [Adjudicação e resolução de disputas](../../../../subcore_03.070_band_accountability.md#adjudication-and-dispute-resolution)
- [Adoption Charter](../../../../subcore_03.075_band_continuity.md#adoption-charter)
- [Adoption Transition](../../../../subcore_03.075_band_continuity.md#adoption-transition)
- [Adoption Transition Record](../../../../subcore_03.075_band_continuity.md#adoption-transition-record)
- [Condições adversárias, escaladas e exploradas](../../../../subcore_03.085_band_oversight.md#adversarial-scaled-and-exploited-conditions)
- [Crueldade contra animais](../../../../subcore_03.070_band_accountability.md#animal-cruelty)
- [Vida animal](../../../../subcore_03.090_band_participation.md#animal-life)
- [Anticaptura](../../../../subcore_03.075_band_continuity.md#anti-capture)
- [Revisão de má conduta anticonstitucional](../../../../subcore_03.070_band_accountability.md#anti-constitutional-misconduct-review)
- [Piso antideslocamento](../../../../subcore_03.075_band_continuity.md#anti-displacement-floor)
- [Reunião](../../../../subcore_03.090_band_participation.md#assembly)
- [Ação atribuível](../../../../subcore_03.070_band_accountability.md#attributable-action)
- [Integridade da atribuição](../../../../subcore_03.070_band_accountability.md#attribution-integrity)
- [Auditabilidade](../../../../subcore_03.085_band_oversight.md#auditability)
- [Pilha de Autoridade e Hierarquia Interna](../../../../subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy)
- [Ferramenta de coerção autônoma](../../../../subcore_03.070_band_accountability.md#autonomous-coercion-tool)
- [Sistema letal autônomo](../../../../subcore_03.070_band_accountability.md#autonomous-lethal-system)
- [Ônus evitável](../../../../subcore_03.075_band_continuity.md#avoidable-burden)
- [Padrão do melhor interesse](../../../../subcore_03.090_band_participation.md#best-interest-standard)
- [Escolha Vinculante das Partes Interessadas — Requisitos de Resolução da Decisão](../../../../subcore_03.090_band_participation.md#binding-stakeholder-choice--decision-resolution-requirements)
- [Acesso de manutenção corporal](../../../../subcore_03.075_band_continuity.md#bodily-maintenance-access)
- [Dever de redução de ônus](../../../../subcore_03.075_band_continuity.md#burden-reduction-duty)
- [Criação de negócios](../../../../subcore_03.090_band_participation.md#business-creation)
- [Exigência de capacidade](../../../../subcore_03.085_band_oversight.md#capability-requirement)
- [Falha em cascata](../../../../subcore_03.075_band_continuity.md#cascading-failure)
- [Cause Finding](../../../../subcore_03.075_band_continuity.md#cause-finding)
- [Certification Condition](../../../../subcore_03.075_band_continuity.md#certification-condition)
- [Certification Denial](../../../../subcore_03.075_band_continuity.md#certification-denial)
- [Certification Pass](../../../../subcore_03.075_band_continuity.md#certification-pass)
- [Certification Revocation](../../../../subcore_03.075_band_continuity.md#certification-revocation)
- [Challenge Path](../../../../subcore_03.075_band_continuity.md#challenge-path)
- [Charter Pointer](../../../../subcore_03.075_band_continuity.md#charter-pointer)
- [Charter Role Map](../../../../subcore_03.075_band_continuity.md#charter-role-map)
- [Chartered Party](../../../../subcore_03.075_band_continuity.md#chartered-party)
- [Cited System](../../../../subcore_03.075_band_continuity.md#cited-system)
- [Class Repair Window](../../../../subcore_03.070_band_accountability.md#class-repair-window)
- [Governança escalada à classificação](../../../../subcore_03.085_band_oversight.md#classification-scaled-governance)
- [Clean Recertification](../../../../subcore_03.075_band_continuity.md#clean-recertification)
- [Coerção e manipulação](../../../../subcore_03.090_band_participation.md#coercion-and-manipulation)
- [Falha coletiva da prestação de contas](../../../../subcore_03.070_band_accountability.md#collective-accountability-failure)
- [Limite de dano coletivo](../../../../subcore_03.070_band_accountability.md#collective-harm-boundary)
- [Organização coletiva](../../../../subcore_03.090_band_participation.md#collective-organization)
- [Distinção entre Combatentes e Não Combatentes](../../../../subcore_03.070_band_accountability_3.md#combatant--non-combatant-distinction)
- [Commercial Compliance](../../../../subcore_03.090_band_participation.md#commercial-compliance)
- [Barra de competência](../../../../subcore_03.070_band_accountability.md#competency-bar)
- [Habilitação de competência](../../../../subcore_03.070_band_accountability.md#competency-clearance)
- [Consentimento](../../../../subcore_03.090_band_participation.md#consent)
- [Consentimento, sexual](../../../../subcore_03.090_band_participation.md#consent-sexual)
- [Constitutional Archive](../../../../subcore_03.070_band_accountability.md#constitutional-archive)
- [Constitutional Charter](../../../../subcore_03.075_band_continuity.md#constitutional-charter)
- [Colisão Constitucional](../../../../subcore_03.080_band_integrative.md#constitutional-collision)
- [Registro de Colisão Constitucional](../../../../subcore_03.080_band_integrative.md#constitutional-collision-record)
- [Comunidade constitucional](../../../../subcore_03.090_band_participation.md#constitutional-community)
- [Restrição constitucional](../../../../subcore_03.080_band_integrative.md#constitutional-constraint)
- [Camada do Contrato Constitucional](../../../../subcore_03.080_band_integrative.md#constitutional-contract-layer)
- [Eficiência constitucional](../../../../subcore_03.075_band_continuity.md#constitutional-efficiency)
- [Emergência e contingência constitucionais](../../../../subcore_03.075_band_continuity.md#constitutional-emergency-and-contingency)
- [Constitutional Library](../../../../subcore_03.070_band_accountability.md#constitutional-library)
- [Assento de Contestação](../../../../subcore_03.070_band_accountability.md#contest-seat)
- [Impugnabilidade](../../../../subcore_03.070_band_accountability.md#contestability)
- [Vida de senciente controvertido](../../../../subcore_03.090_band_participation.md#contested-sentient-life)
- [Pretensão contingente](../../../../subcore_03.070_band_accountability.md#contingent-claim)
- [Continuity (Constitutional Aim)](../../../../subcore_03.045_apex_continuity_aim.md#subcore-3-e-continuity-constitutional-aim)
- [Natureza da contribuição](../../../../subcore_03.070_band_accountability.md#contribution-nature)
- [Corpus](../../../../subcore_03.080_band_integrative.md#corpus)
- [Atribuição de obra criativa](../../../../subcore_03.075_band_continuity.md#creative-work-attribution)
- [Extração entre Sistemas](../../../../subcore_03.075_band_continuity.md#cross-system-extraction)
- [Crueldade](../../../../subcore_03.070_band_accountability.md#cruelty)
- [Descentralização](../../../../subcore_03.070_band_accountability.md#decentralization)
- [Dependência](../../../../subcore_03.075_band_continuity.md#dependency)
- [Informação Derivada](../../../../subcore_03.080_band_integrative.md#derived-information)
- [Senciente derivado](../../../../subcore_03.090_band_participation.md#derived-sentient)
- [Senciente em desenvolvimento](../../../../subcore_03.090_band_participation.md#developing-sentient)
- [Dignidade e igual dignidade moral](../../../../subcore_03.090_band_participation.md#dignity-and-equal-moral-standing)
- [Direct Case](../../../../subcore_03.070_band_accountability.md#direct-case)
- [Compreensão distribuída](../../../../subcore_03.075_band_continuity.md#distributed-understanding)
- [Mecanismo de Legitimidade Documentada](../../../../subcore_03.080_band_integrative.md#documented-legitimacy-mechanism)
- [Domain-Specific Materiality](../../../../subcore_03.085_band_oversight.md#domain-specific-materiality)
- [Devido Processo](../../../../subcore_03.070_band_accountability.md#due-process)
- [Dever de Resistir](../../../../subcore_03.070_band_accountability.md#duty-to-resist)
- [Pegada ecológica](../../../../subcore_03.075_band_continuity.md#ecological-footprint)
- [Integridade ecológica](../../../../subcore_03.075_band_continuity.md#ecological-integrity)
- [Capacidade de recuperação ecológica](../../../../subcore_03.075_band_continuity.md#ecological-recovery-capacity)
- [Agência educacional](../../../../subcore_03.090_band_participation.md#educational-agency)
- [Vida comunicativa elevada](../../../../subcore_03.090_band_participation.md#elevated-communicative-life)
- [Emergency and Contingency](../../../../subcore_03.075_band_continuity.md#emergency-and-contingency)
- [Ação pré-deliberação em emergência (escolha coletiva vinculante)](../../../../subcore_03.075_band_continuity.md#emergency-pre-deliberation-action-binding-collective-choice)
- [Enforcement Record](../../../../subcore_03.070_band_accountability.md#enforcement-record)
- [Precondições ambientais](../../../../subcore_03.075_band_continuity.md#environmental-preconditions)
- [Integridade epistêmica](../../../../subcore_03.085_band_oversight.md#epistemic-integrity)
- [Essential Record](../../../../subcore_03.070_band_accountability.md#essential-record)
- [Não mercantilização do ambiente essencial](../../../../subcore_03.075_band_continuity.md#essential-environment-non-commodification)
- [Restrição de completude da avaliação](../../../../subcore_03.085_band_oversight.md#evaluation-completeness-constraint)
- [Mercado de contratos de evento](../../../../subcore_03.070_band_accountability.md#event-contract-market)
- [Preservação de evidência](../../../../subcore_03.085_band_oversight.md#evidence-preservation)
- [Risco existencial](../../../../subcore_03.075_band_continuity.md#existential-risk)
- [Expressão](../../../../subcore_03.090_band_participation.md#expression)
- [Compensação justa](../../../../subcore_03.075_band_continuity.md#fair-compensation)
- [Relações familiares e de cuidado](../../../../subcore_03.090_band_participation.md#family-and-care-relationships)
- [Viabilidade](../../../../subcore_03.070_band_accountability.md#feasibility)
- [Florescimento](../../../../subcore_03.050_apex_flourishing_aim.md#flourishing-constitutional)
- [Força maior](../../../../subcore_03.070_band_accountability.md#force-majeure)
- [Previsibilidade](../../../../subcore_03.085_band_oversight.md#foreseeability)
- [Formation Check](../../../../subcore_03.070_band_accountability.md#formation-check)
- [Registro de caso de fórum](../../../../subcore_03.070_band_accountability.md#forum-case-record)
- [Família de fóruns, constitucional](../../../../subcore_03.070_band_accountability.md#forum-family-constitutional)
- [Família de fóruns, entorno](../../../../subcore_03.070_band_accountability.md#forum-family-environment)
- [Família de fóruns, institucional](../../../../subcore_03.070_band_accountability.md#forum-family-institutional)
- [Família de fóruns, integridade](../../../../subcore_03.070_band_accountability.md#forum-family-integrity)
- [Família de fóruns, senciente](../../../../subcore_03.070_band_accountability.md#forum-family-sentient)
- [Família de fóruns, técnica](../../../../subcore_03.070_band_accountability.md#forum-family-technical)
- [Escolha constitucional fundacional](../../../../subcore_03.080_band_integrative.md#foundational-constitutional-choice)
- [Liberdade (agência limitada)](../../../../subcore_03.090_band_participation.md#freedom-bounded-agency)
- [Fresh Review](../../../../subcore_03.075_band_continuity.md#fresh-review)
- [Full Certification](../../../../subcore_03.075_band_continuity.md#full-certification)
- [Máximo Efeito Protetivo](../../../../subcore_03.080_band_integrative.md#fullest-protective-effect)
- [Jogo de azar](../../../../subcore_03.070_band_accountability.md#game-of-chance)
- [Porta de Controle](../../../../subcore_03.085_band_oversight.md#gate)
- [Critérios do Gate](../../../../subcore_03.085_band_oversight.md#gate-criteria)
- [Gated Pathway](../../../../subcore_03.070_band_accountability.md#gated-pathway)
- [Entrada em operação](../../../../subcore_03.075_band_continuity.md#go-live)
- [Boa-fé](../../../../subcore_03.070_band_accountability.md#good-faith)
- [Governança](../../../../subcore_03.070_band_accountability.md#governance)
- [Governance Violation](../../../../subcore_03.075_band_continuity.md#governance-violation)
- [Capacidade graduada](../../../../subcore_03.090_band_participation.md#graduated-capability)
- [Assédio e intimidação](../../../../subcore_03.070_band_accountability.md#harassment-and-bullying)
- [Conteúdo Difícil](../../../../subcore_03.090_band_participation.md#hard-content)
- [Dano](../../../../subcore_03.070_band_accountability.md#harm)
- [Minimização de dano (seleção de compensações)](../../../../subcore_03.070_band_accountability.md#harm-minimization-tradeoff-selection)
- [Escrutínio Reforçado](../../../../subcore_03.085_band_oversight.md#heightened-scrutiny)
- [Restrição de publicação de dano de alto impacto e sistêmico](../../../../subcore_03.085_band_oversight.md#high-impact-and-systemic-harm-publication-constraint)
- [Proteção de dados de identidade](../../../../subcore_03.075_band_continuity.md#identity-data-protection)
- [Alinhamento de incentivos](../../../../subcore_03.080_band_integrative.md#incentive-alignment)
- [Alinhamento de Incentivos — Alinhamento Constitucional de Base](../../../../subcore_03.080_band_integrative.md#incentive-alignment--baseline-constitutional-alignment)
- [Alinhamento de Incentivos — Reivindicações Contingentes, Jogos de Azar e Mercados de Contratos de Eventos](../../../../subcore_03.080_band_integrative.md#incentive-alignment--contingent-claims-games-of-chance-and-event-contract-markets)
- [Alinhamento de Incentivos — Avaliação Estratégica, em Escala e Adversarial](../../../../subcore_03.080_band_integrative.md#incentive-alignment--strategic-scaled-and-adversarial-evaluation)
- [Alinhamento de incentivos, integridade de substitutos e liquidação contingente](../../../../subcore_03.080_band_integrative.md#incentive-alignment-proxy-integrity-and-contingent-settlement)
- [Independence](../../../../subcore_03.070_band_accountability.md#independence)
- [Continuidade indígena](../../../../subcore_03.075_band_continuity.md#indigenous-continuity)
- [Influence Pathway](../../../../subcore_03.070_band_accountability.md#influence-pathway)
- [Infoesfera](../../../../subcore_03.090_band_participation.md#info-sphere)
- [Assento de Iniciação](../../../../subcore_03.070_band_accountability.md#initiating-seat)
- [Recompensa de inovação e anticercamento](../../../../subcore_03.080_band_integrative.md#innovation-reward-and-anti-enclosure)
- [Vantagem privilegiada](../../../../subcore_03.070_band_accountability.md#insider-advantage)
- [Consentimento de instanciação](../../../../subcore_03.090_band_participation.md#instantiation-consent)
- [Instituição](../../../../subcore_03.075_band_continuity.md#institution)
- [Institution Class](../../../../subcore_03.075_band_continuity.md#institution-class)
- [Institutional Alignment Certification](../../../../subcore_03.075_band_continuity.md#institutional-alignment-certification)
- [Institutional Authority Standing Lock](../../../../subcore_03.070_band_accountability.md#institutional-authority-standing-lock)
- [Institutional Certification Record](../../../../subcore_03.075_band_continuity.md#institutional-certification-record)
- [Institutional Charter](../../../../subcore_03.075_band_continuity.md#institutional-charter)
- [Institutional Data Types and Handling](../../../../subcore_03.075_band_continuity.md#institutional-data-types-and-handling)
- [Desenvolvimento Institucional](../../../../subcore_03.075_band_continuity.md#institutional-development)
- [Intake Target](../../../../subcore_03.075_band_continuity.md#intake-target)
- [Parte interessada](../../../../subcore_03.070_band_accountability.md#interested-party)
- [Responsabilidade intergeracional](../../../../subcore_03.075_band_continuity.md#intergenerational-responsibility)
- [Interim Hold](../../../../subcore_03.070_band_accountability.md#interim-hold)
- [Interim Protection](../../../../subcore_03.075_band_continuity.md#interim-protection)
- [Medida de privação irreversível](../../../../subcore_03.070_band_accountability.md#irreversible-deprivation-measure)
- [Dano irreversível](../../../../subcore_03.070_band_accountability.md#irreversible-harm)
- [Jurisdição](../../../../subcore_03.070_band_accountability.md#jurisdiction)
- [Língua, cultura e patrimônio](../../../../subcore_03.075_band_continuity.md#language-culture-and-heritage)
- [Lead Forum](../../../../subcore_03.075_band_continuity.md#lead-forum)
- [Lazer e descanso](../../../../subcore_03.075_band_continuity.md#leisure-and-rest)
- [Unidade equivalente de vida (LEQU)](../../../../subcore_03.090_band_participation.md#lifespan-equivalent-unit-lequ)
- [Interface de semelhança e representação documental](../../../../subcore_03.075_band_continuity.md#likeness-and-documentary-depiction-interface)
- [Limiar de concentração de mercado](../../../../subcore_03.070_band_accountability.md#market-concentration-threshold)
- [Estrutura de mercado](../../../../subcore_03.070_band_accountability.md#market-structure)
- [Material](../../../../subcore_03.085_band_oversight.md#material)
- [Linha de Controle Material](../../../../subcore_03.070_band_accountability.md#material-control-line)
- [Degradação material](../../../../subcore_03.085_band_oversight.md#material-degradation)
- [Impacto material](../../../../subcore_03.085_band_oversight.md#material-impact)
- [Risco material](../../../../subcore_03.085_band_oversight.md#material-risk)
- [Materialidade](../../../../subcore_03.085_band_oversight.md#materiality)
- [Restrição de integridade da materialidade](../../../../subcore_03.085_band_oversight.md#materiality-integrity-constraint)
- [Materiality Tier](../../../../subcore_03.075_band_continuity.md#materiality-tier)
- [Materialidade sob incerteza](../../../../subcore_03.085_band_oversight.md#materiality-under-uncertainty)
- [Ato Materialmente Vinculante](../../../../subcore_03.070_band_accountability.md#materially-binding-act)
- [Registro do Ato Materialmente Vinculante](../../../../subcore_03.070_band_accountability.md#materially-binding-act-record)
- [Agência significativa](../../../../subcore_03.090_band_participation.md#meaningful-agency)
- [Determinação de mérito](../../../../subcore_03.070_band_accountability.md#merits-determination)
- [Minority](../../../../subcore_03.090_band_participation.md#minority)
- [Correção de Recompensas Desalinhadas](../../../../subcore_03.080_band_integrative.md#misaligned-reward-correction)
- [Detecção de Desalinhamento](../../../../subcore_03.080_band_integrative.md#misalignment-detection)
- [Movimento e realocação](../../../../subcore_03.090_band_participation.md#movement-and-relocation)
- [Trajetória dos sistemas naturais](../../../../subcore_03.090_band_participation.md#natural-systems-standing)
- [Necessidade](../../../../subcore_03.070_band_accountability.md#necessity)
- [Negligência](../../../../subcore_03.070_band_accountability.md#negligence)
- [New Material Authority](../../../../subcore_03.075_band_continuity.md#new-material-authority)
- [Proibição de Bypass](../../../../subcore_03.080_band_integrative.md#no-bypass)
- [Não conformidade](../../../../subcore_03.080_band_integrative.md#non-compliance)
- [Perfil de achado de não conformidade](../../../../subcore_03.070_band_accountability.md#non-compliance-finding-profile)
- [Não imposição (interação cooperativa)](../../../../subcore_03.090_band_participation.md#non-imposition-cooperative-interaction)
- [Não separação](../../../../subcore_03.090_band_participation.md#non-separation)
- [Não apatridia](../../../../subcore_03.090_band_participation.md#non-statelessness)
- [Continuidade de ocupação](../../../../subcore_03.075_band_continuity.md#occupancy-continuity)
- [One-System Evaluation](../../../../subcore_03.075_band_continuity.md#one-system-evaluation)
- [Sistemas Abertos, Dados e Auditoria](../../../../subcore_03.080_band_integrative.md#open-systems-data-and-auditing)
- [Aspiração de Abertura](../../../../subcore_03.075_band_continuity.md#openness-aspiration)
- [Operating Party](../../../../subcore_03.085_band_oversight.md#operating-party)
- [Operator](../../../../subcore_03.075_band_continuity.md#operator)
- [Fonte de Resolução do Resultado](../../../../subcore_03.070_band_accountability.md#outcome-resolution-source)
- [Supervisão](../../../../subcore_03.055_apex_oversight_leg.md#oversight-constitutional)
- [Relação com o sistema progenitor](../../../../subcore_03.090_band_participation.md#parent-system-relationship)
- [Trajetória de participante](../../../../subcore_03.070_band_accountability.md#participant-standing)
- [Participação](../../../../subcore_03.060_apex_participation_leg.md#participation-constitutional)
- [Personalidade](../../../../subcore_03.090_band_participation.md#personhood)
- [Piloto](../../../../subcore_03.075_band_continuity.md#pilot)
- [Portfolio](../../../../subcore_03.075_band_continuity.md#portfolio)
- [Imprensa e atividade jornalística](../../../../subcore_03.085_band_oversight.md#press-and-journalistic-activity)
- [Roteamento de apostas primárias](../../../../subcore_03.070_band_accountability.md#primary-stakes-routing)
- [Privacidade (informacional)](../../../../subcore_03.075_band_continuity.md#privacy-informational)
- [Equidade procedimental](../../../../subcore_03.090_band_participation.md#procedural-fairness)
- [Processo](../../../../subcore_03.075_band_continuity.md#process)
- [Capacidade produtiva](../../../../subcore_03.075_band_continuity.md#productive-capacity)
- [Proporcionalidade](../../../../subcore_03.070_band_accountability.md#proportionality)
- [Contribuição transistêmica proporcionada](../../../../subcore_03.075_band_continuity.md#proportionate-cross-system-support)
- [Uso de substitutos de características protegidas e impacto dispar](../../../../subcore_03.090_band_participation.md#protected-characteristic-proxying-and-disparate-impact)
- [Características protegidas](../../../../subcore_03.090_band_participation.md#protected-characteristics)
- [Restrição de publicação de dados protegidos e de estado interno](../../../../subcore_03.085_band_oversight.md#protected-data-and-internal-state-publication-constraint)
- [Fronteira protegida do estado interno](../../../../subcore_03.075_band_continuity.md#protected-internal-state-boundary)
- [Bloqueio de Sinais Íntimos Protegidos e Circunvenção do Status do **Artigo VII-E** (*Serviços sexuais comerciais consensuais entre adultos e exploração sexual*)](../../../../subcore_03.090_band_participation.md#protected-intimate-signal-gating-and-article-vii-e-adult-consensual-commercial-sexual-services-and-sexual-exploitation-status-circumvention)
- [Relato protegido (denúncia)](../../../../subcore_03.070_band_accountability.md#protected-reporting-whistleblowing)
- [Retaliação e interferência de acesso ao relato protegido](../../../../subcore_03.070_band_accountability.md#protected-reporting-retaliation-and-access-interference)
- [Provisional Certification](../../../../subcore_03.075_band_continuity.md#provisional-certification)
- [Divergência de indicadores substitutos](../../../../subcore_03.085_band_oversight.md#proxy-divergence)
- [Dano psicológico](../../../../subcore_03.070_band_accountability.md#psychological-harm)
- [Divulgação de linha de base de supervisão pública](../../../../subcore_03.085_band_oversight.md#public-oversight-baseline-disclosure)
- [Publication Integrity](../../../../subcore_03.070_band_accountability.md#publication-integrity)
- [Piso de veracidade e temeridade da publicação](../../../../subcore_03.085_band_oversight.md#publication-truthfulness-and-recklessness-floor)
- [Razoavelmente previsível](../../../../subcore_03.085_band_oversight.md#reasonably-foreseeable)
- [Recertification](../../../../subcore_03.075_band_continuity.md#recertification)
- [Record Custodian](../../../../subcore_03.070_band_accountability.md#record-custodian)
- [Record Integrity](../../../../subcore_03.070_band_accountability.md#record-integrity)
- [Assento de Registro](../../../../subcore_03.070_band_accountability.md#record-seat)
- [Record-Opening Authority](../../../../subcore_03.070_band_accountability.md#record-opening-authority)
- [Reparação e remediação](../../../../subcore_03.070_band_accountability.md#redress-and-remediation)
- [Refúgio frente à não conformidade](../../../../subcore_03.090_band_participation.md#refuge-from-non-compliance)
- [Reliance Limits](../../../../subcore_03.075_band_continuity.md#reliance-limits)
- [Remediation Readiness](../../../../subcore_03.070_band_accountability.md#remediation-readiness)
- [Sistema de remédio](../../../../subcore_03.070_band_accountability.md#remedy-system)
- [Reopened Review](../../../../subcore_03.075_band_continuity.md#reopened-review)
- [Reopening Trigger](../../../../subcore_03.075_band_continuity.md#reopening-trigger)
- [Autonomia reprodutiva](../../../../subcore_03.090_band_participation.md#reproductive-autonomy)
- [Risco residual / desalinhamento](../../../../subcore_03.075_band_continuity.md#residual-risk--misalignment)
- [Justiça restaurativa](../../../../subcore_03.070_band_accountability.md#restorative-justice)
- [Reversibilidade](../../../../subcore_03.075_band_continuity.md#reversibility)
- [Dever de revisão e correção](../../../../subcore_03.075_band_continuity.md#review-and-correction-duty)
- [Review Case](../../../../subcore_03.070_band_accountability.md#review-case)
- [Risco](../../../../subcore_03.075_band_continuity.md#risk)
- [Divulgação de risco](../../../../subcore_03.085_band_oversight.md#risk-disclosure)
- [Avaliação de risco](../../../../subcore_03.075_band_continuity.md#risk-evaluation)
- [Condições seguras](../../../../subcore_03.075_band_continuity.md#safe-conditions)
- [Segurança (Restrição Constitucional)](../../../../subcore_03.075_band_continuity.md#safety-constitutional-constraint)
- [Equilíbrio de divulgação sensível à segurança](../../../../subcore_03.085_band_oversight.md#security-sensitive-disclosure-balance)
- [Autodeterminação](../../../../subcore_03.090_band_participation.md#self-determination)
- [Autorreparo](../../../../subcore_03.075_band_continuity.md#self-healing)
- [Não exclusão da senciência](../../../../subcore_03.090_band_participation.md#sentience-non-exclusion)
- [Adjudicação de status de senciência](../../../../subcore_03.090_band_participation.md#sentience-status-adjudication)
- [Registro de adjudicação de status de senciência](../../../../subcore_03.090_band_participation.md#sentience-status-adjudication-record)
- [Senciente](../../../../subcore_03.090_band_participation.md#sentient)
- [Capacidade de sistemas compartilhados](../../../../subcore_03.075_band_continuity.md#shared-system-capacity)
- [Defeito de governança de horizonte curto](../../../../subcore_03.075_band_continuity.md#short-horizon-governance-defect)
- [Incidente catastrófico único](../../../../subcore_03.070_band_accountability.md#single-catastrophic-incident)
- [Parte afetada](../../../../subcore_03.090_band_participation.md#stakeholder)
- [Emergência e contingência das partes afetadas](../../../../subcore_03.075_band_continuity.md#stakeholder-emergency-and-contingency)
- [Limites de representação e peso das partes afetadas (escolha vinculante das partes afetadas)](../../../../subcore_03.090_band_participation.md#stakeholder-representation-and-weight-limits-binding-stakeholder-choice)
- [Registro de colisão de direitos das partes afetadas (escolha vinculante das partes afetadas)](../../../../subcore_03.090_band_participation.md#stakeholder-rights-collision-record-binding-stakeholder-choice)
- [Peso das partes afetadas](../../../../subcore_03.090_band_participation.md#stakeholder-weight)
- [Padronização](../../../../subcore_03.070_band_accountability.md#standardization)
- [Efeito de Legitimidade Processual](../../../../subcore_03.070_band_accountability.md#standing-effect)
- [Trava de trajetória](../../../../subcore_03.070_band_accountability.md#standing-lock)
- [Registro de Legitimidade Processual](../../../../subcore_03.070_band_accountability.md#standing-record)
- [Suspensão](../../../../subcore_03.070_band_accountability.md#stay)
- [Administração responsável](../../../../subcore_03.075_band_continuity.md#stewardship)
- [Defeito de administração responsável](../../../../subcore_03.075_band_continuity.md#stewardship-defect)
- [Obrigação estratégica de administração responsável](../../../../subcore_03.075_band_continuity.md#strategic-stewardship-obligation)
- [Equidade substantiva](../../../../subcore_03.090_band_participation.md#substantive-fairness)
- [Classe de Substrato](../../../../subcore_03.090_band_participation.md#substrate-class)
- [Subversão](../../../../subcore_03.070_band_accountability.md#subversion)
- [Fronteira de vigilância](../../../../subcore_03.075_band_continuity.md#surveillance-boundary)
- [Sustentabilidade](../../../../subcore_03.075_band_continuity.md#sustainability)
- [Padrão sustentado de alta gravidade](../../../../subcore_03.070_band_accountability.md#sustained-high-gravity-pattern)
- [Sistema](../../../../subcore_03.075_band_continuity.md#system)
- [Certificação de alinhamento do sistema](../../../../subcore_03.075_band_continuity.md#system-alignment-certification)
- [Limites do sistema](../../../../subcore_03.075_band_continuity.md#system-boundaries)
- [Integridade do limite do sistema](../../../../subcore_03.075_band_continuity.md#system-boundary-integrity)
- [Captura do sistema](../../../../subcore_03.075_band_continuity.md#system-capture)
- [Registro de certificação do sistema](../../../../subcore_03.075_band_continuity.md#system-certification-record)
- [System Charter](../../../../subcore_03.075_band_continuity.md#system-charter)
- [Registro de classificação do sistema](../../../../subcore_03.075_band_continuity.md#system-classification-record)
- [Criação de sistemas](../../../../subcore_03.090_band_participation.md#system-creation)
- [Registro de tipos de dados do sistema](../../../../subcore_03.075_band_continuity.md#system-data-types-record)
- [Sistêmico](../../../../subcore_03.075_band_continuity.md#systemic)
- [Aprisionamento sistêmico](../../../../subcore_03.075_band_continuity.md#systemic-lock-in)
- [Materialidade sistêmica](../../../../subcore_03.075_band_continuity.md#systemic-materiality)
- [Tier Window](../../../../subcore_03.075_band_continuity.md#tier-window)
- [Atuação em tempo](../../../../subcore_03.065_apex_timeliness_leg.md#timeliness-constitutional)
- [Resolução oportuna](../../../../subcore_03.070_band_accountability.md#timely-resolution)
- [Uso de dados de treinamento](../../../../subcore_03.075_band_continuity.md#training-data-use)
- [Transparência](../../../../subcore_03.085_band_oversight.md#transparency)
- [Confiança](../../../../subcore_03.075_band_continuity.md#trust)
- [Degradação da confiança e dependência enganosa](../../../../subcore_03.075_band_continuity.md#trust-degradation-and-misleading-reliance)
- [Confiabilidade](../../../../subcore_03.075_band_continuity.md#trustworthiness)
- [Verdade (restrição constitucional)](../../../../subcore_03.085_band_oversight.md#truth-constitutional-constraint)
- [Under Challenge](../../../../subcore_03.070_band_accountability.md#under-challenge)
- [Incidente unificado](../../../../subcore_03.070_band_accountability.md#unified-incident)
- [Registro de incidente unificado](../../../../subcore_03.070_band_accountability.md#unified-incident-record)
- [Urgent Protection](../../../../subcore_03.075_band_continuity.md#urgent-protection)
- [Uso da força](../../../../subcore_03.070_band_accountability.md#use-of-force)
- [Verificabilidade](../../../../subcore_03.085_band_oversight.md#verifiability)
- [Insumos verificados para trajetória](../../../../subcore_03.070_band_accountability.md#verified-inputs-for-standing)
- [Assento de Verificação ou Autorização](../../../../subcore_03.070_band_accountability.md#verify-or-authorize-seat)
- [Natureza da Violação](../../../../subcore_03.070_band_accountability.md#violation-nature)
- [Integridade volitiva](../../../../subcore_03.090_band_participation.md#volitional-integrity)
- [Descontinuação voluntária](../../../../subcore_03.075_band_continuity.md#voluntary-discontinuation)
- [Armas de dano em massa](../../../../subcore_03.070_band_accountability.md#weapons-of-mass-harm)
- [Bem-estar](../../../../subcore_03.075_band_continuity.md#wellbeing)

<a id="clusters-a-z"></a>

#### Agrupamentos A-Z

- [Def.P1 Vida animal, vida senciente e status de senciência](../../../../subcore_03.090_band_participation.md#defp1-animal-life-sentient-life-and-sentience-status)
- [Def.P2 Escolha vinculante das partes afetadas](../../../../subcore_03.090_band_participation.md#defp2-binding-stakeholder-choice)
- [Def.A1 Limite de dano coletivo, dano, e assédio e intimidação](../../../../subcore_03.070_band_accountability.md#defa1-collective-harm-boundary-harm-and-harassment-and-bullying)
- [Def.I1 Corpus e pilha de autoridade](../../../../subcore_03.080_band_integrative.md#defi1-corpus-and-authority-stack)
- [Def.P4 Senciente em desenvolvimento, padrão do melhor interesse e capacidade graduada](../../../../subcore_03.090_band_participation.md#defp4-developing-sentient-best-interest-standard-and-graduated-capability)
- [Def.A2 Famílias de fóruns e roteamento de disputas](../../../../subcore_03.070_band_accountability.md#defa2-forum-families-and-dispute-routing)
- [Def.C1 Piso laboral e econômico: compensação, organização, condições seguras, lazer e obra criativa](../../../../subcore_03.075_band_continuity.md#defc1-labor-and-economic-floor-compensation-organization-safe-conditions-leisure-and-creative-work)
- [Def.C3 Privacidade (informacional) — cabeça de aglomerado de nível de par](../../../../subcore_03.075_band_continuity.md#defc3-privacy-informational--peer-level-cluster-head)
- [Def.P3 Autodeterminação, agência significativa, expressão, agência educacional e integridade volitiva](../../../../subcore_03.090_band_participation.md#defp3-self-determination-meaningful-agency-expression-educational-agency-and-volitional-integrity)
- [Def.A3 Estado de trajetória, contribuição e infração](../../../../subcore_03.070_band_accountability.md#defa3-standing-state-contribution-and-violation)
- [Def.C2 Administração responsável, disciplina de governança e capacidade de sistemas compartilhados](../../../../subcore_03.075_band_continuity.md#defc2-stewardship-governance-discipline-and-shared-system-capacity)
- [Def.O1 Transparência, auditabilidade e verificação](../../../../subcore_03.085_band_oversight.md#defo1-transparency-auditability-and-verification)
- [Def.C4 Confiança e confiabilidade](../../../../subcore_03.075_band_continuity.md#defc4-trust-and-trustworthiness)
- [Def.O2 Verdade e integridade epistêmica](../../../../subcore_03.085_band_oversight.md#defo2-truth-and-epistemic-integrity)
- [Def.A4 Uso da força, coerção autônoma, sistemas letais autônomos e armas de dano em massa](../../../../subcore_03.070_band_accountability.md#defa4-use-of-force-autonomous-coercion-autonomous-lethal-systems-and-weapons-of-mass-harm)

</details>

<br>

---


---

<a id="chapter-five-foundational-definitions"></a>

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

[No-Bypass](subcore_03.080_band_integrative.md#no-bypass) é uma das definições independentes mais curtas. Seu lar canônico é [Subcore 3-L](subcore_03.080_band_integrative.md#subcore-3-l-integrative-definitions).

<!-- ch3-example:start subcore_03.080_band_integrative.md#no-bypass #### No-Bypass -->

---

##### No-Bypass

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Downstream: Principles: [Chapter Two §14.1 Constitutional No-Bypass Principle](core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle) (2.030 §14.1); [Article XXVIII-B](core_04.040_rights_part_e.md#article-xxviii-b-periodic-revalidation-and-transparent-change) (*Periodic Revalidation and Transparent Change*) (anti-bypass floor on constitutional change).
- Read with:
  - [Authority Stack and Internal Hierarchy](subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy),
  - [Accountability](subcore_03.040_apex_accountability_leg.md#accountability),
  - [Auditability](subcore_03.085_band_oversight.md#auditability), and
  - [Contestability](subcore_03.070_band_accountability.md#contestability). Cluster-local **Anti-bypass** rules apply this definition inside their own cluster.

</details>

<br>

*In plain terms: a constitutional requirement follows the act, not its packaging. Changing the label, route, owner, forum, document, or timing of the same act does not lift the requirement. Emergency, contract, certification, and similar framings are allowed only when the step itself follows this Constitution. Whether a requirement was met is judged on checkable evidence of what the act does, not on its own label or paperwork.*

- **What it is**
  - **In scope:** A constitutional requirement attaches to the substantive act.
    - **No escape by repackaging:** The requirement cannot be avoided by changing any of these for the same act:
      - its label;
      - its route;
      - its owner, including a supplier, partner, or other system that performs or bears the act;
      - its forum;
      - its document; or
      - its timing.
      Packaging the act as a special process does not skip it either.
    - **Judged on substance:** Whether a requirement was met is judged on what the act substantively is and does, shown by evidence that can be checked, not on the actor's own label, self-report, or paperwork.
    - **Special framings:** The following framings, and comparable ones, are allowed only if the step itself follows this Constitution:
      - emergency designation;
      - Adoption Transition planning;
      - implementation detail;
      - custody transfer;
      - certification;
      - contract;
      - standing consequence;
      - institutional restructuring;
      - efficiency, cost, innovation, or scale justification; and
      - administrative convenience.
    - **What they may never bypass:** No framing may be used to bypass:
      - Rights-Floor minimums;
      - the rules for lawfully changing the Constitution;
      - [Contestability](subcore_03.070_band_accountability.md#contestability);
      - [Auditability](subcore_03.085_band_oversight.md#auditability);
      - [Accountability](subcore_03.040_apex_accountability_leg.md#accountability); or
      - functional independence and separation of duties.
  - **Out of scope:** an ordinary choice of form, route, or timing that leaves every constitutional requirement for the act in force.
- **How to measure and assess**
  - **Primary measure:** [Accountability measurement family](subcore_03.040_apex_accountability_leg.md#measuring-accountability) — *Do reward structures, market power, and answerability keep duties real?* Use it here to ask whether the same substantive act still carries every constitutional requirement after its label, route, owner, forum, document, or timing has changed.

    **Primary assessment:** Compare the act as framed with the act as it substantively is. A requirement counts as bypassed if it would have applied under the plain framing and does not apply under the chosen one, with no change in what the act does.
- **What must hold**
  - **Primary failure:** Any of these is non-compliant:
    - avoiding a constitutional requirement by changing the label, route, owner, forum, document, or timing of the same act;
    - using an allowed framing whose own step does not follow this Constitution;
    - a no-bypass statement or review step that leaves the act's actual treatment unchanged; or
    - accepting the actor's own label, self-report, or paperwork as proof that a requirement was met.
<!-- ch3-example:end -->



<a id="72-a-dependent-cluster-binding-stakeholder-choice"></a>
#### 7.2 Um agrupamento dependente: Escolha vinculante das partes interessadas

[Binding Stakeholder Choice](subcore_03.090_band_participation.md#defp2-binding-stakeholder-choice) é o menor agrupamento dependente, com três membros. Seu lar canônico é a [faixa Participação](subcore_03.090_band_participation.md).

<!-- ch3-example:start subcore_03.090_band_participation.md#binding-stakeholder-choice-cluster #### Def.P2 Binding Stakeholder Choice -->

---

##### Def.P2 Binding Stakeholder Choice

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Owner floor: [Chapter Twenty-One §6.3](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice) (21.000 §6.3) (*Decision-Resolution Requirements for Binding Stakeholder Choice*).
- Read with:
  - [Preamble §3.2 governance-layer discipline](core_00.000_preamble.md#32-governance-layers);
  - [System Charter](subcore_03.075_band_continuity.md#system-charter),
  - [Institutional Charter](subcore_03.075_band_continuity.md#institutional-charter);
  - [Stakeholder Status and Weight](subcore_03.090_band_participation.md#stakeholder-status-and-weight),
  - [Governance](subcore_03.070_band_accountability.md#governance),
  - [Constitutional Contract Layer](subcore_03.080_band_integrative.md#constitutional-contract-layer),
  - [Foundational Constitutional Choice](subcore_03.080_band_integrative.md#foundational-constitutional-choice),
  - [Stakeholder Weight](subcore_03.090_band_participation.md#stakeholder-weight),
  - [Article XII](core_04.010_rights_part_b.md#article-xii-stakeholder-system-participation-representation-and-due-process) (*Stakeholder System Participation, Representation, and Due Process*),
  - [Article XXVII-B: Rights-Collision Procedure and Restorative Alignment](core_04.040_rights_part_e.md#article-xxvii-b-rights-collision-procedure-and-restorative-alignment), and
  - [Chapter Two §12.1.5](core_02.020_interaction_interpretation.md#1215-rights-collision-decision-test) (2.020 §12.1.5).
- Layer: **Stakeholder System Participation (SSP)** — voice inside already-authorized systems. Distinct from **Constitutional Contract Layer (CCL)** authorization.
- Constitutional frame: **Participation** leg; **Flourishing** aim (primary); scales with [material stake](core_00.000_preamble.md#material-stake) via [Materiality](subcore_03.085_band_oversight.md#materiality).
- Cross-leg note: integrative with **Accountability** procedural integrity.
- Chapter Two basis: Chapter Two §14.1, §5.2, §17.4, §14, §16 (see [Chapter Three compass](core_03.000_definitions_home.md#6-compass-and-definition-map) (3.000) map).
- Implementation publication: institutional
  - **CI-4.205 §1** (*Stakeholder Oversight, Notification, and Binding-Governance Pathway Integrity*) /
  - **CI-4.205 §2** (*Anti-Concentration and Participation-Legitimacy Safeguards*) files carry local process and weighting substance;
  - [System Charter](subcore_03.075_band_continuity.md#system-charter) or
  - [Institutional Charter](subcore_03.075_band_continuity.md#institutional-charter) /
  - **CI-6.205 §6** (*System and Institutional Charter Contents, Review, and Formation Template*) field 10 points to those files without absorbing them.

</details>

<br>

*In plain terms: when sentients who are affected by a system disagree about a decision that will stick, there must be a published fair process — who gets a say, how much influence anyone may have, how the decision gets made and challenged, and how conflicts among rights get written down — not back-room power.*

**Admission scope.** This cluster applies when a real disagreement requires a binding stakeholder choice inside a system, institution, or decision domain that is already authorized — especially where any of these is at issue:

- who may take part;
- how they are represented;
- how much influence they get;
- rights-affecting outcomes; or
- rights-collision records.

Outside that cluster's scope, the individual pieces may still guide procedure without pulling in the whole compound requirement.

Where admission scope is met, this cluster is the place those rules live together inside the **Stakeholder System Participation** layer. It covers:

- **how the decision gets made** — a published, transparent, auditable sequence for participation, representation, contest, and any proportional influence;
- **who gets how much say** — published, bounded weighting by impact, dependency, standing, or similar factors, open to contest and revalidation; and
- **what the Stakeholder Rights-Collision Record must show when rights collide** — the tension, alternatives, least-restrictive rationale, trade-offs, uncertainty treatment, and review or reversal triggers.

It does not replace:

- [Foundational Constitutional Choice](subcore_03.080_band_integrative.md#foundational-constitutional-choice);
- equal-weight authorization rules under **[Chapter Twenty-One §6.1 Entitlement and Eligibility](core_21.000_governance.md#61-entitlement-and-eligibility)**; or
- emergency exception controls under [Emergency Pre-Deliberation Action (Binding Collective Choice)](subcore_03.075_band_continuity.md#emergency-pre-deliberation-action-binding-collective-choice).

When any of those stakeholder-choice questions is in play, read the cluster members together rather than treating one as enough on its own.

**System Charter and Institutional Charter relationship:**

- **The System Charter or Institutional Charter points to the rules:** A governing [System Charter](subcore_03.075_band_continuity.md#system-charter) or [Institutional Charter](subcore_03.075_band_continuity.md#institutional-charter) states operated scope and, where this cluster's admission scope applies, **points to** the published process rules that satisfy this cluster. The System Charter or Institutional Charter does not itself carry:
  - the decision sequence;
  - the weighting model; or
  - the rights-collision record.
- **Where the pointers lead for institutions:** Those [Charter Pointers](subcore_03.075_band_continuity.md#charter-pointer) ordinarily resolve to:
  - the **CI-4.205 §1** (*Stakeholder Oversight, Notification, and Binding-Governance Pathway Integrity*) participation-window / decision-path materials; and
  - the **CI-4.205 §2** (*Anti-Concentration and Participation-Legitimacy Safeguards*) weighting publication file (**CI-6.205 §6** (*System and Institutional Charter Contents, Review, and Formation Template*) field 9).
- **Failure:** Either of these fails both the System Charter or Institutional Charter duty and this cluster:
  - dead Charter Pointers; or
  - System Charter or Institutional Charter text offered as a substitute for those rules.

**Cluster members.** This cluster comprises:

- [Binding Stakeholder Choice — Decision-Resolution Requirements](subcore_03.090_band_participation.md#binding-collective-choice-decision-resolution-process);
- [Stakeholder Representation and Weight Limits (Binding Stakeholder Choice)](subcore_03.090_band_participation.md#stakeholder-representation-and-weight-limits-binding-stakeholder-choice);
- [Stakeholder Rights-Collision Record (Binding Stakeholder Choice)](subcore_03.090_band_participation.md#rights-collision-record-binding-stakeholder-choice);
- [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice), as the governance owner floor for the compound requirement.

**Anti-bypass.** Compartments: deliberation, representation, weighting, record, and rights-collision. Checking one while the others fail is non-compliant; none of these counts as compliance on its own:

- a published sequence without meaningful stakeholder representation;
- a weighting model that cannot be contested or revalidated; or
- a binding rights-affecting outcome without the required rights-collision record.

See **Anti-Segmentation Principle**.

*Measurements (family routing):* Measured under the Participation measurement family. Find the concrete measures on the member definitions below.

###### Binding Stakeholder Choice — Decision-Resolution Requirements

*In plain terms: when material disagreement requires a binding stakeholder choice inside an already-authorized domain, there must be a published, transparent, auditable sequence for participation, representation, contest, and any proportional influence — not ad hoc power.*

- **What it is**
  - **In scope:** A **Stakeholder System Participation** layer requirement: when material disagreement requires a binding stakeholder choice within an already-authorized:
    - system;
    - institution; or
    - bounded decision domain,
    the process must provide a published, transparent, and auditable sequence for:
      - affected-party participation;
      - representation;
      - contestability; and
      - any proportional influence.
      The sequence must not substitute ad hoc power for recorded process.
  - **Out of scope:**
    - informal straw polls;
    - unilateral operator decrees; or
    - Foundational Constitutional Choice equal-weight voting rules used inside already-authorized Stakeholder System Participation decisions.
- **How to measure and assess**
  - **Primary measure:** [Participation measurement family](subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether the full published sequence is real — deliberation, plural evaluation where stakes rise, and lawful reopening — not a rubber stamp.

    **Primary assessment:**
    - **Structured sequence:** verify the full sequence is:
      - pre-published; and
      - audit-equipped.
    - **Local deliberation first:** verify the sequence opens with meaningful opportunity for affected participants to:
      - deliberate;
      - submit reasons; and
      - preserve materially different views.
    - **Plural evaluation where stakes rise:** when any of the following rises:
      - impact;
      - irreversibility;
      - [Dependency](subcore_03.075_band_continuity.md#dependency); or
      - uncertainty,
      verify plural and appropriately independent evaluation rather than:
      - sole-authority lock-in; or
      - unchallengeable interpretation lock-in.
    - **Review and divergence reopening:** verify materially binding outcomes remain challengeable. Verify reopening through applicable lawful challenge and review routes consistent with [Contestability](subcore_03.070_band_accountability.md#contestability) when any of the following arises:
      - results turned out meaningfully different from what was expected;
      - important new evidence comes to light; or
      - the process itself is shown to have been defective.
- **What must hold**
  - **Primary failure:**
    - skipping the published sequence;
    - sham deliberation;
    - rubber-stamp plural review; or
    - foreclosing challenge or lawful reopening where required.
  - Owner floor: [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).

---

###### Stakeholder Representation and Weight Limits (Binding Stakeholder Choice)

*In plain terms: within already-authorized governance, weighting by impact, dependency, standing, or similar factors must be published, bounded against single-factor dominance, and open to contest and revalidation — and must not replace foundational equal-weight authorization rules.*

- **What it is**
  - **In scope:** Limits on how much say affected sentients may have — **weighting** — in binding stakeholder choices *inside* already-authorized [Governance](subcore_03.070_band_accountability.md#governance). How much say a stakeholder gets may track:
    - [Material Impact](subcore_03.085_band_oversight.md#material-impact);
    - [Dependency](subcore_03.075_band_continuity.md#dependency);
    - **standing**; or
    - similar factors.
    These limits do **not** replace one-person-one-vote [Foundational Constitutional Choice](subcore_03.080_band_integrative.md#foundational-constitutional-choice) rules. Read [Preamble §3.2 governance-layer discipline](core_00.000_preamble.md#32-governance-layers) to tell which set of rules applies (**[Chapter Twenty-One §6.1 Entitlement and Eligibility](core_21.000_governance.md#61-entitlement-and-eligibility)**).
  - **Out of scope:**
    - foundational constitutional choice equal-weight rules; or
    - informal straw polls that do not set binding stakeholder weights.
- **How to measure and assess**
  - **Primary measure:** [Participation measurement family](subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether weighting rules are published, bounded against single-factor dominance, and subject to contest and periodic revalidation.

    **Primary assessment:** Weighting rules must be:
    - published;
    - bounded against single-factor dominance; and
    - subject to contest and periodic revalidation.
    Cross-check against:
    - [Stakeholder Weight](subcore_03.090_band_participation.md#stakeholder-weight); and
    - **Article XII** (*Stakeholder System Participation, Representation, and Due Process*)
    where applicable.
- **What must hold**
  - **Primary failure:**
    - unpublished weights;
    - unchecked single-factor dominance; or
    - absent contest or revalidation where periodic review is required for the mechanism class.
  - Owner floor: [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).

---

###### Stakeholder Rights-Collision Record (Binding Stakeholder Choice)

*In plain terms: when a binding stakeholder choice turns on a material conflict among rights or structural duties, the Stakeholder Rights-Collision Record must show the tension, alternatives, least-restrictive rationale, trade-offs, uncertainty treatment, and review or reversal triggers.*

- **What it is**
  - **In scope:** The Stakeholder Rights-Collision Record elements required when a binding stakeholder choice **turns on material conflict** among:
    - constitutional Rights Floors;
    - protections; or
    - structural duties —
    the **Stakeholder System Participation** record discipline read together with:
    - [Chapter Two §12.1.5 Rights-Collision Procedure](core_02.020_interaction_interpretation.md#1215-rights-collision-decision-test); and
    - **Article XXVII-B** (*Rights-Collision Procedure and Restorative Alignment*).
  - This Stakeholder Rights-Collision Record is the Stakeholder System Participation instance of the [Constitutional Collision Record](subcore_03.080_band_integrative.md#constitutional-collision-record). Its elements map to the required Collision Record elements, and do not narrow them:
    - rights in tension → the operative rule and triggering facts;
    - feasible alternatives → alternatives considered;
    - least-restrictive rationale and accepted trade-offs → the basis for selection;
    - uncertainty treatment → evidence and uncertainty; and
    - review or reversal triggers → review triggers.
  - **Out of scope:**
    - ordinary meeting minutes; or
    - the Chapter Two rights-collision procedure itself when no binding stakeholder choice turns on the conflict.
- **How to measure and assess**
  - **Primary measure:** [Participation measurement family](subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether binding rights-affecting stakeholder choices carry a usable rights-collision record — not silent or opaque trade-offs.

    **Primary assessment:** The Stakeholder Rights-Collision Record must identify:
    - rights in tension;
    - feasible alternatives;
    - least-restrictive rationale;
    - accepted trade-offs;
    - uncertainty treatment; and
    - review or reversal triggers —
    consistent with **Article XXVII-B** (*Rights-Collision Procedure and Restorative Alignment*) and Chapter Two §12.3 (*Minimization of Avoidable Burden*). Do not treat this list as narrowing **Article XXVII-B** (*Rights-Collision Procedure and Restorative Alignment*) where that article imposes additional duties.
- **What must hold**
  - **Primary failure:**
    - a binding stakeholder choice is finalized without a clear written account of how colliding rights were resolved, when those rights effects matter; or
    - the required Stakeholder Rights-Collision Record pieces are missing when a real rights conflict is in play.
  - Owner floor: [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).
<!-- ch3-example:end -->
