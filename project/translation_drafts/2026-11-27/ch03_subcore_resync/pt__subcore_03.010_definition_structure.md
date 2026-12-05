<!--
Draft provenance
- Locale/variety: pt (see translations/pt/README.md)
- Snapshot date: 2026-11-27
- Edition: SC-Corpus-2026.11.25
- Source snapshot: base commit da1576d8d; working-tree snapshot 2026-11-27
- Current source: subcore_03.010_definition_structure.md
- Current source SHA-256 values:
- core_03.000_definitions_home.md: c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418
- subcore_03.010_definition_structure.md: 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0
- subcore_03.020_definition_integrity.md: 16668b35e47635750f5f97dd804a1a54d1af59511dfe45509f8c0e4495d83cd3
- subcore_03.030_burden_traceability_verification.md: 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a
- Raw material: translations/pt/core_02_definition_structure.md (old Chapter Two definition structure); legacy structure retained for mapping
- Method: AI-assisted resynchronization started from existing localized translation; not yet source-reconciled
- Review status: in progress; unreviewed by fluent reader; do not synchronize
-->

> **Chapter 3 resync draft (2026-11-27):** Subcore 3-A definition structure. This is a carried-forward legacy translation awaiting current-source section/heading/body/link reconciliation. Keep in `project/translation_drafts/`; not ready for synchronization.

<a id="chapter-two-definition-structure-and-component-requirements"></a>
# CAPÍTULO DOIS: ESTRUTURA DAS DEFINIÇÕES E REQUISITOS DOS COMPONENTES

<details>
<summary><strong><span style="color: #2563eb;">Lugar no corpus (não operativo): estrutura do arquivo e regras de leitura</span></strong></summary>

> Este arquivo é um **piloto de idioma de leitura** do [Capítulo Dois em inglês](../../core_02.000_definition_structure.md). **Não** é parte vinculante da Constituição Senciente. **Não** é uma segunda constituição. **Não** é uma edição de envio. Está **fixado** a `SC-Corpus-2026.08.09`. Se esta tradução e o original em inglês parecerem discordar, ganha o arquivo numerado [`core_02_definition_structure.md`](../../core_02.000_definition_structure.md). A ordem de leitura e os metadados de edição ficam em [README.md](../../README.md). Método e glossário: [translations/pt/README.md](README.md).
>
> **Anterior (este idioma):** [core_01_c_stewardship_capacity_principles.md](core_01_c_stewardship_capacity_principles.md)
>
> **Próximo (este idioma):** [core_03_definition_integrity.md](core_03_definition_integrity.md)
> **Arco de leitura:** §1 propósito e papel (O/M/A/C) → §2 integridade da definição → **§3 consistência ao longo da pilha de definições**.

</details>

<details>
<summary><strong><span style="color: #2563eb;">Orientação para quem lê (não operativa): pilha de definições e onde vive o Capítulo Dois</span></strong></summary>

> Os capítulos **Dois a Cinco** formam a pilha constitucional de definições; o **[CJS](../../corpus_joint_structure.md)** carrega as definições operacionais que a aplicam:
> - **Capítulo Dois (este arquivo)** — estrutura das definições O/M/A/C e alinhamento de componentes: cada definição liga **Ontológico (O)** (o que é), o registro de **Medição (M)** entretecido com o dever de **Avaliação (A)** (como deve ser medido e avaliado), e **Conformidade (C)** (o que deve sustentar-se) ([§1 Propósito e papel](core_02_definition_structure.md#1-propósito-e-papel); [§2 Exigência de integridade da definição](core_02_definition_structure.md#2-exigência-de-integridade-da-definição)).
> - **Capítulo Três** — integridade da definição, evasão e não conformidade ([Capítulo Três](core_03_definition_integrity.md#capítulo-três-integridade-da-definição-evasão-e-não-conformidade)).
> - **Capítulo Quatro** — ônus da prova, rastreabilidade das definições, observabilidade, verificação sob limites de segurança e acessibilidade da verificação ([Capítulo Quatro — Ônus da prova, rastreabilidade e verificação](../../core_04.000_burden_traceability_verification.md#chapter-four-burden-of-proof-traceability-and-verification)).
> - **Capítulo Cinco** — vocabulário compartilhado para medição, avaliação e conformidade (definições independentes, agrupadas e em pacotes nas seções 1–3 dos cinco arquivos de faixas do Tetrad e dos arquivos de objetivos constitucionais: [Objetivo de Florescimento](core_05_apex_flourishing_aim.md), [Supervisão](core_05_band_oversight.md), [Participação](../../core_05.055_band_participation.md), [Responsabilização](../../core_05.035_band_accountability.md), [Continuidade](../../core_05.040_band_continuity.md), [Integrativo](core_05_band_integrative.md)); a ordem de leitura e o mapa estão na [Parte A do Capítulo Cinco](core_05__definitions_home.md#chapter-five-compass-and-definition-map).
> - **CJS** — definições operacionais para termos de transimplementação ([CJS-5.105](../../corpus_joint_structure/cjs_05.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map) biblioteca operacional de aglomerados); aplicar os lares canônicos do Capítulo Cinco — não redefini-los. As taxonomias de domínio e os protocolos em **CS**, **CI** e **CF** seguem a mesma regra.
>
> Navegação adicional:
> - **Regra antirrealocação:** os fluxos de trabalho procedimentais, a mecânica de execução e os esquemas de classificação além do âmbito definicional não devem ser absorvidos neste capítulo.

</details>

<br>

O Capítulo Dois é o titular constitucional da **estrutura das definições e do alinhamento de componentes**.

*Em termos simples: os capítulos Dois a Cinco são a pilha constitucional de definições — se constrói (Dois), se mantém honesta (Três), se verifica (Quatro), se nomeia (Cinco). O Capítulo Dois constrói cada definição a partir de partes ligadas — o que um termo é (O), como deve ser medido e avaliado (o registro de medição entretecido com a avaliação, M/A), e o que deve sustentar-se na prática (C). As definições operacionais de transimplementação vivem no [CJS](../../corpus_joint_structure.md) ([CJS-5.105 — Termos operacionais de transimplementação](../../corpus_joint_structure/cjs_05.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)); aplicam os termos do Capítulo Cinco e não os redefinem.*

<br>


<a id="1-purpose-and-role"></a>
### 1. Propósito e papel
<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- Origem: [Preâmbulo §1 O modelo](core_00_preamble.md#the-model) — a [Tétrade Constitucional](core_00_preamble.md#constitutional-tetrad), os [Dois Fins Constitucionais](core_00_preamble.md#two-constitutional-aims) e a escalada da [aposta material](core_00_preamble.md#material-stake) aplicam-se a todo o capítulo pelos rastros de seção; [Capítulo Um §1 Propósito e papel](core_01_a_values_principles.md#1-purpose-and-role) (*valores e restrições a que esta pilha de definições serve*).
- Origem: [Abertura do Capítulo Dois](#capítulo-dois-estrutura-das-definições-e-requisitos-dos-componentes) — decomposição O/M/A/C e exigência de alinhamento interno.
- Perna(s) da Tétrade: **supervisão**, **prestação de contas** (as definições devem ser avaliáveis e exigíveis sobre conduta observável). Fim(ns) primário(s): **Florescimento** e **Continuidade**. A escalada da [aposta material](core_00_preamble.md#material-stake) aplica-se a todo o capítulo.
- Destino: [§1.2 Componentes de medição](#12-measurement-components) e [§1.3 Componentes de avaliação](#13-assessment-components) (*registro de Medição (M) entretecido com o dever de avaliação; forma de entrada O/M/A/C neste capítulo*); [§2 Exigência de integridade da definição](#2-exigência-de-integridade-da-definição); [Capítulo Três, seção 1 — Integridade da definição e restrições antievasão](core_03_definition_integrity.md#1-integridade-da-definição-e-restrições-antievasão); [Capítulo Quatro, seção 1 — Execução exclusiva e alocação do ônus](../../core_04.000_burden_traceability_verification.md#1-exclusive-enforcement-and-burden-allocation); [bússola e mapa de definições do Capítulo Cinco](core_05__definitions_home.md#bússola-e-mapa-de-definições-do-capítulo-cinco).
- Ler com: [Preâmbulo — registro positivo de titulares constitucionais](core_00_preamble.md#4-princípios-definições-e-direitos) e [Pilha de autoridade e hierarquia interna](../../core_05.045_band_integrative.md#authority-stack-and-internal-hierarchy); [Restrição constitucional](../../core_05.045_band_integrative.md#constitutional-constraint) — a execução, a governança, a implementação, a medição, a auditoria e a mecânica de classificação posteriores devem cumprir; [CJS-5.105 §1 Bússola constitucional e mapa de aglomerados](../../corpus_joint_structure/cjs_05.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map) — as definições operacionais aplicam, e NÃO DEVEM redefinir, os lares canônicos do Capítulo Cinco.

</details>

<br>

*Em termos simples: esta seção é a descrição do trabalho do Capítulo Dois. É titular da primeira camada da pilha de definições: cada definição constitucional se constrói a partir de partes ligadas — o que um termo é (O), como deve ser medido e avaliado (o registro de Medição entretecido com a avaliação, M/A), e o que deve sustentar-se na prática (C) — e essas partes devem permanecer alinhadas. Satisfazer uma contornando outra não conta. As operações de execução, governança e medição vivem em capítulos posteriores e devem cumprir o que este capítulo estabelece.*

Toda definição constitucional DEVE ser construída a partir de partes ligadas, cada uma com exatamente um trabalho:
- **Ontológico (O)** — de que trata o termo.
- **Medição (M)** — que medida se aplica em cada nível. O roteamento da medição aponta a avaliação; não fixa resultados de aprovação/reprovação.
- **Avaliação (A)** — como o termo deve ser avaliado. Nas definições-folha do Capítulo Cinco, o registro de **Medição (M)** está entretecido no componente de **Avaliação (A)**. Veja [§1.3 Componentes de avaliação](#13-assessment-components).
- **Conformidade (C)** — o que deve ser verdade na prática.

Essas partes DEVEM permanecer consistentes dentro de cada definição. A execução, a governança, a implementação, as operações de medição, a auditoria e a mecânica de classificação além do âmbito definicional pertencem a capítulos posteriores; DEVEM cumprir as [Restrições constitucionais](../../core_05.045_band_integrative.md#constitutional-constraint) estabelecidas aqui.

Cada definição DEVE ser atendida pelo sistema inteiro tal como realmente opera — inclusive sistemas distribuídos entre seres sencientes, máquinas e locais. As partes O, M, A e C DEVEM ser aprovadas em conjunto, no mesmo escopo de avaliação e sob as mesmas condições de teste. Aprovar uma parte excluindo componentes do sistema, estreitando o que conta ou enfraquecendo outra parte não é suficiente.

<a id="11-ontological-components-o--what-it-is"></a>
<a id="11-ontological-components-o-what-it-is"></a>
#### 1.1 Componentes ontológicos (O) — O que é

*Em termos simples: a parte O responde uma pergunta simples — **de que trata este termo?** Nomeia a coisa e traça suas bordas. Não diz como medir ou julgar o termo, e não diz o que conta como aprovação ou reprovação; isso vem depois.*

A parte Ontológica (O) descreve de que trata o termo. Não deve dizer como medir ou avaliar o termo, e não deve dizer o que conta como aprovação ou reprovação — isso vive nas partes de Medição (M), Avaliação (A) e Conformidade (C). Também deve coincidir com como o sistema realmente funciona: um nome, uma categoria oficial, uma jurisdição ou um propósito declarado não decide o que um termo cobre quando a conduta real ou os efeitos reais dizem outra coisa.

Em uma definição, a parte O se escreve como uma lista curta de campos rotulados. Cada campo responde uma pergunta direta:

- **No âmbito:** o que o termo *de fato* cobre. Enumera as partes reais do sistema, como trabalham juntas, de que dependem e os efeitos que realmente importam para este termo.
- **Fora do âmbito:** o que o termo *não* cobre. Nomeie conceitos adjacentes, lares irmãos ou casos ordinários fora da matéria — não rótulos ocos, substitutos de papel ou outros enquadramentos em desconformidade. Isso pertence a C (**Falha primária**).
- **Depende de:** *(usa-se só quando se aplica)* qualquer *outra* coisa já definida sobre a qual este termo se constrói — por exemplo um limite, um piso mínimo ou um alvo que se assume já estar no lugar. Se o termo só faz sentido uma vez que essa outra coisa existe, ela é nomeada aqui.

Algumas coisas, de propósito, **não** entram na parte O:

- o que o termo *alimenta*, ou o grupo mais amplo em que *se situa* — isso pertence às referências cruzadas da definição, não aqui;
- como o termo é medido ou avaliado — isso pertence a M e A;
- o que conta como cumprir ou romper o termo — isso pertence a C, inclusive rótulos ou papelada que pretendem satisfação sem efeito real.

As definições-folha do Capítulo Cinco devem carregar esses requisitos O usando a forma do componente Ontológico enunciada nesta seção.

<a id="12-measurement-components"></a>
<a id="12-measurement-components-m--how-it-must-be-measured"></a>
<a id="12-measurement-components-m-how-it-must-be-measured"></a>
#### 1.2 Componentes de medição (M) — Como deve ser medido

*Em termos simples: a parte M responde uma pergunta simples — **o que devemos olhar para julgar este termo?** Nomeia as medidas que se aplicam. Não diz se o termo aprova ou reprova; isso vem depois.*

A parte de Medição (M) diz que medida se aplica a um termo em cada nível. Aponta a avaliação rumo à evidência correta. Não deve dizer o que conta como aprovação ou reprovação — isso pertence só à parte de Conformidade (C).

Nas definições-folha do Capítulo Cinco, M está entretecido na parte de Avaliação (A) sob o cabeçalho de leitura **Como medir e avaliar**. Cada nível nomeia primeiro sua medida, depois sua avaliação correspondente na linha imediatamente abaixo. Os campos funcionam assim:

- **Medida primária:** o principal a olhar primeiro — o primeiro rastro de evidência que quem avalia deve seguir para este termo neste contexto.
- **Medida secundária:** *(usada quando aplicável)* medidas adicionais que devem ser incluídas junto à medida principal — não são extras opcionais. Elas ampliam a avaliação para que um problema não possa se esconder atrás de uma fatia estreita de evidências.
- **Medida terciária:** *(usa-se quando se aplica)* verificações de integridade sobre as medidas mesmas — sobretudo onde números, rótulos, autorrelatos ou categorias formais poderiam substituir resultados reais.

Nem toda definição precisa dos três níveis. Alguns termos declaram só uma medida primária; outros acrescentam medidas secundárias ou terciárias quando o termo precisa de uma verificação mais ampla ou mais profunda.

Algumas coisas, de propósito, **não** entram na parte M:

- o que conta como cumprir ou romper o termo — isso pertence a C;
- de que trata o termo — isso pertence a O;
- o dever de avaliação completo por si só — isso pertence a A (embora cada medida se emparelhe com sua avaliação na linha de baixo).

As definições-folha do Capítulo Cinco devem carregar esses requisitos M usando a forma do componente de Medição enunciada nesta seção.

<a id="13-assessment-components"></a>
<a id="13-assessment-components-a--how-it-must-be-assessed"></a>
<a id="13-assessment-components-a-how-it-must-be-assessed"></a>
#### 1.3 Componentes de avaliação (A) — Como deve ser avaliado
<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- Origem: Princípios: [Abertura do Capítulo Dois](#capítulo-dois-estrutura-das-definições-e-requisitos-dos-componentes); [§1 Propósito e papel](#1-propósito-e-papel) — papel do componente A dentro da decomposição O/M/A/C.
- Destino: [Capítulo Três, seção 1 — Integridade da definição e restrições antievasão](core_03_definition_integrity.md#1-integridade-da-definição-e-restrições-antievasão); [Capítulo Quatro, seção 1 — Execução exclusiva e alocação do ônus](../../core_04.000_burden_traceability_verification.md#1-exclusive-enforcement-and-burden-allocation) — via nomeada de execução exclusiva para os requisitos de avaliação definidos nos capítulos Dois e Três; [Capítulo Quatro, seção 5 — Padrão de evidência de conformidade](../../core_04.000_burden_traceability_verification.md#5-compliance-evidence-standard) — suficiência de evidência para essa execução.
- Ler com: [Definições independentes do Capítulo Cinco](core_05__definitions_home.md#1-interdependent-definitions) — definições aplicáveis que governam o âmbito e as condições da avaliação; os requisitos de avaliação se aplicam de forma consistente com cada definição aplicável do Capítulo Cinco dentro do seu âmbito de admissão.

</details>

<br>

*Em termos simples: a parte A responde uma pergunta simples — **como este termo deve ser julgado?** Diz o que quem avalia deve olhar, sob quais condições e como lidar com a incerteza. Não diz se o termo aprova ou reprova; isso vem depois.*

A parte de Avaliação (A) diz como uma definição deve ser avaliada. Não deve dizer o que conta como aprovação ou reprovação — isso pertence só à parte de Conformidade (C).

Nas definições de termo individuais do Capítulo Cinco, a medição (M) e a avaliação (A) aparecem juntas numa seção intitulada **Como medir e avaliar**.

Dentro dessa seção, cada nível é um par: a medida vem primeiro, e a avaliação dessa medida se situa na linha imediatamente abaixo. Os campos de avaliação são:

- **Avaliação principal:** como julgar a medida principal — o que os avaliadores devem avaliar primeiro e até onde essa avaliação deve realmente chegar (à substância, não apenas a rótulos ou papelada).
- **Avaliação secundária:** *(usa-se quando se aplica)* como julgar as medidas secundárias — o que deve ser incluído quando a medida primária parece bem, mas a evidência mais ampla ainda importa.
- **Avaliação terciária:** *(usa-se quando se aplica)* como julgar as medidas terciárias — verificações de se os proxies, as métricas ou as categorias formais ainda rastreiam resultados reais.

Em todos os níveis, a parte A deve:

- dizer o que deve ser avaliado;
- dizer sob quais condições a avaliação deve ocorrer;
- dizer como lidar com a incerteza onde importar.

Algumas coisas, de propósito, **não** entram na parte A:

- o que conta como cumprir ou romper o termo — isso pertence a C;
- de que trata o termo — isso pertence a O;
- que medida se aplica em cada nível por si só — isso pertence a M (embora cada medida se emparelhe com sua avaliação na linha de baixo).

As definições-folha do Capítulo Cinco devem carregar esses requisitos A usando a forma do componente de Avaliação enunciada nesta seção.

Quando essas regras de avaliação são postas à prova, o juízo deve assentar-se em evidência real suficiente — não em pretensões ou papelada sozinhas — e as mesmas regras devem aplicar-se onde quer que o termo se aplique.

<a id="14-compliance-components-c--what-must-be-true-in-practice"></a>
<a id="14-compliance-components-c-what-must-be-true-in-practice"></a>
#### 1.4 Componentes de conformidade (C) — O que deve ser verdade na prática

*Em termos simples: a parte C responde uma pergunta simples — **o que deve de fato sustentar-se, e quando este termo foi rompido?** Enuncia as condições do mundo real que devem ser cumpridas e as falhas que contam — com base no que se pode ver na conduta e nos efeitos, não no que o sistema afirma de si mesmo.*

A parte de Conformidade (C) enuncia as condições do mundo real que devem sustentar-se para que um termo seja cumprido. Deve trabalhar a partir de conduta e efeitos observáveis — não a partir das próprias pretensões do sistema, da papelada ou da intenção declarada.

Nas definições de termo individuais do Capítulo Cinco, a parte de Conformidade (C) aparece sob o cabeçalho **O que deve sustentar-se**. Os campos funcionam assim:

- **Falha primária:** quando o termo se rompe no nível primário — por exemplo quando a medida principal é oca, não rastreável ou contradita por como o sistema realmente funciona.
- **Falha secundária:** *(usa-se quando se aplica)* quando o termo se rompe no nível secundário — por exemplo quando a verificação primária parece estável, mas algo mais amplo ainda derrota o termo, como uma ruptura num sistema do qual depende ou num sistema conectado com o qual interage.
- **Falha terciária:** *(usa-se quando se aplica)* quando o termo se rompe no nível terciário — por exemplo quando um proxy ou uma métrica é tratado como suficiente por si só, ou quando uma divergência conhecida é ignorada ou deixada sem correção.

Nem toda definição enumera as três camadas de falha. Alguns termos declaram apenas uma falha primária; outros acrescentam falhas secundárias ou terciárias quando o termo exige condições de violação alinhadas às camadas.

Em todos os níveis, a parte C deve:

- enunciar resultados que possam ser observados e exigidos;
- enunciar quando a definição é cumprida ou violada;
- permanecer atada a conduta e efeitos reais, não a rótulos, categorias formais ou propósito declarado sozinho.

Algumas coisas, de propósito, **não** entram na parte C:

- de que trata o termo — isso pertence a O;
- que medidas se aplicam ou como a avaliação deve correr — isso pertence a M e A.

As definições-folha do Capítulo Cinco devem carregar esses requisitos C usando a forma do componente de Conformidade enunciada nesta seção.

<a id="2-definition-integrity-requirement"></a>
### 2. Exigência de integridade da definição
<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- Origem: [§1 Propósito e papel](#1-propósito-e-papel) — estrutura de componentes O/M/A/C e regra de satisfação conjunta do sistema inteiro.
- Destino: [§2.4 Regra de interpretação sob ambiguidade](#24-regra-de-interpretação-sob-ambiguidade); [§3 Consistência ao longo da pilha de definições](#3-consistência-ao-longo-da-pilha-de-definições); [Capítulo Três, seção 1 — Integridade da definição e restrições antievasão](core_03_definition_integrity.md#1-integridade-da-definição-e-restrições-antievasão); [Capítulo Quatro, seção 1 — Execução exclusiva e alocação do ônus](../../core_04.000_burden_traceability_verification.md#1-exclusive-enforcement-and-burden-allocation); [Capítulo Quatro, seção 5 — Padrão de evidência de conformidade](../../core_04.000_burden_traceability_verification.md#5-compliance-evidence-standard).
- Ler com: [Definições agrupadas do Capítulo Cinco (Diligência de previsibilidade)](../../core_05.050_band_oversight.md#foreseeability) — significado operativo de todo «razoavelmente previsível» nos capítulos Dois a Quatro.

</details>

<br>

*Em termos simples: construir uma definição corretamente não basta — ela deve permanecer intacta ao ser aplicada. As definições não podem ser satisfeitas aos pedaços, enfraquecidas por interpretação nem jogadas recortando o âmbito — mesmo otimizando uma medida enquanto o resultado que ela representa se degrada. Onde a linguagem permite mais de uma leitura, escolha a que preserve o âmbito protetor completo.*

<a id="21-core-integrity-conditions"></a>
#### 2.1 Condições centrais de integridade
Toda definição deve sustentar-se junta ao ser aplicada. As partes ligadas exigidas por [§1 Propósito e papel](#1-propósito-e-papel) devem:
- continuar de acordo umas com as outras
- ser todas cumpridas juntas; satisfazer uma ou duas não basta
- ser cumpridas no mesmo sistema e sob as mesmas condições — não se pode aprovar uma parte num recorte estreito e outra parte noutro recorte

Falhar qualquer parte significa que a definição não é cumprida.

<a id="22-non-compliance-by-structural-or-applied-weakening"></a>
#### 2.2 Não conformidade por enfraquecimento estrutural ou aplicado
Uma definição não é cumprida se o modo como é construída, lida ou aplicada permite que uma parte seja satisfeita enquanto:
- solapa, contorna ou choca com outra parte
- produz resultados que não cumpririam o significado completo da definição, a avaliação e os requisitos do mundo real quando o sistema inteiro está operando
- permite aprová-la só em parte, só para casos selecionados ou só sob certas condições — aprovações que não se sustentariam sob as condições que a definição realmente exige

<a id="23-construction-constraints"></a>
#### 2.3 Restrições de construção
As definições devem ser escritas de modo que:
- todas as partes (O, M, A, C) só possam ser cumpridas juntas sob condições que reflitam como o sistema realmente se comporta e o que realmente produz
- nenhuma parte pode ser considerada atendida por generalização, divisão de elementos, redução do escopo de avaliação ou descrição que omita elementos, interações ou efeitos do sistema que realmente importam
- nenhuma medida substitua o resultado que está destinada a capturar; uma medida que se afasta do resultado do mundo real que representa (veja [Divergência de proxy](../../core_05.050_band_oversight.md#proxy-divergence)) não pode cumprir a definição, e a escolha de medidas não deve encolher o que tem de ser avaliado nem o que tem de sustentar-se na prática
- nenhum pressuposto não enunciado, dependência oculta ou condição omitida mude ou enfraqueça o que deve ser avaliado ou o que deve sustentar-se na prática

<a id="24-interpretation-rule-under-ambiguity"></a>
#### 2.4 Regra de interpretação sob ambiguidade
Quando uma definição puder ser lida de mais de um modo razoável, use a leitura que conserva seu significado completo. Essa leitura governa como a definição é aplicada. A leitura também deve manter rigorosa a avaliação, e deve manter intactos os requisitos do mundo real.

Uma definição não deve ser usada para avaliar ou decidir conformidade se sua aplicação impuser uma contradição dentro da definição, uma lacuna entre o escopo declarado e o que precisa ser coberto na prática, ou um resultado aprovado em uma parte enquanto outra parte obrigatória é contornada.

Uma definição rompida é não conforme por si só. Isso vale mesmo quando o sistema parece comportar-se bem e mesmo quando ainda não deu nada errado.

Se uma leitura razoável enfraqueceria as salvaguardas, estreitaria o que deve ser conferido ou baixaria os resultados do mundo real exigidos frente a outra leitura que a redação e a estrutura permitem, essa leitura mais fraca não é permitida.

<a id="3-consistency-across-the-definition-stack"></a>
### 3. Consistência ao longo da pilha de definições
<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- Origem: Princípios: [§2 Exigência de integridade da definição](#2-exigência-de-integridade-da-definição); [§1 Propósito e papel](#1-propósito-e-papel).
- Destino: [Capítulo Três, seção 2 — Não conformidade a partir de conduta observável do sistema](core_03_definition_integrity.md#2-não-conformidade-a-partir-de-conduta-observável-do-sistema); [Capítulo Quatro, seção 2 — Exigência de rastreabilidade da definição](../../core_04.000_burden_traceability_verification.md#2-definition-traceability-requirement); seções **4.1**, **3**, **5** e **6** do Capítulo Quatro onde aparece «razoavelmente previsível» sem um ponteiro em linha ao Capítulo Cinco.
- Ler com: [Definições agrupadas do Capítulo Cinco (Diligência de previsibilidade)](../../core_05.050_band_oversight.md#foreseeability) — regra que governa todo «razoavelmente previsível» nos capítulos Dois a Quatro; significado operativo em [Razoavelmente previsível](../../core_05.050_band_oversight.md#reasonably-foreseeable) (Capítulo Cinco, seção 3 — Aglomerados dependentes (aglomerado Verdade e integridade epistêmica; Diligência de previsibilidade)).

</details>

<strong><span style="color: #2563eb;">Definição:</span></strong> [Previsibilidade](../../core_05.050_band_oversight.md#foreseeability) · [O](../../core_05.050_band_oversight.md#foreseeability) · [M](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [A](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [C](../../core_05.050_band_oversight.md#foreseeability-diligence-c)

*Em termos simples: uma definição não só tem de se sustentar junta no papel — tem de se sustentar junta ao longo da pilha de definições no mundo real. Suas partes devem alinhar-se do mesmo modo na operação normal, degradada e adversária, ao longo do tempo, através de sistemas conectados, em cada situação que razoavelmente se poderia ver vir e sob cada leitura justa de suas palavras.*

Onde quer que apareça «razoavelmente previsível» nos **capítulos Dois a Quatro**, significa exatamente o que dizem as definições de Previsibilidade no Capítulo Cinco, seção 3 — Aglomerados dependentes (aglomerado Verdade e integridade epistêmica; Diligência de previsibilidade) — nada mais frouxo. Cada uso deve apontar com clareza de volta a essas definições.

As partes de uma definição devem permanecer consistentes ao longo de:
- a gama completa de condições sob as quais o sistema opera — inclusive a operação normal, a operação degradada, a pressão adversária, as mudanças ao longo do tempo e as interações com outros sistemas, onde isso importar.
- cada condição razoavelmente previsível, conforme enunciado no Capítulo Cinco, seção 3 — Aglomerados dependentes (aglomerado Verdade e integridade epistêmica; Diligência de previsibilidade) (Previsibilidade)
- cada leitura razoável que a redação e a estrutura da definição permitem

---

**Arquivo anterior:** [core_01_c_stewardship_capacity_principles.md](core_01_c_stewardship_capacity_principles.md)

**Próximo arquivo (este idioma):** [core_03_definition_integrity.md](core_03_definition_integrity.md)

**Original vinculante:** [core_02_definition_structure.md](../../core_02.000_definition_structure.md)

<!-- STAGING ADDITION — source: subcore_03.010_definition_structure.md#2-why-definitions-need-a-fixed-structure; SHA-256 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0. AI-assisted draft; unreviewed. The remaining legacy material is unreconciled. -->

## ACRÉSCIMO AO RASCUNHO — §2 DA FONTE ATUAL (POSICIONAMENTO FINAL PENDENTE)

### 2. Por que as definições precisam de uma estrutura fixa

*Em termos simples: uma palavra que pode significar o que for conveniente não protege ninguém. Este arquivo existe para que cada termo da Constituição possa ser verificado à luz do que realmente acontece.*

Uma regra só é tão forte quanto as palavras que usa. Se um termo como *segurança* ou *tratamento justo* nomeia um objetivo, mas não diz como medi-lo nem o que deve ser verdadeiro na prática, qualquer pessoa pode afirmar que o cumpriu. Este arquivo dá a cada definição as mesmas quatro partes (o que o termo é, como é medido, como é avaliado e o que deve ser verdadeiro) e exige que as quatro sejam satisfeitas conforme o sistema realmente funciona. Isso permite que um senciente cobre de um sistema o cumprimento das palavras às quais ele se comprometeu.

**Fundamentado em:**

- Preâmbulo:
  - [Tétrade Constitucional](../../../core_00.000_preamble.md#constitutional-tetrad): os eixos que este arquivo sustenta:
    - [Responsabilização](../../../subcore_03.040_apex_accountability_leg.md#accountability): uma decisão pode ser cobrada por cada parte dos termos que utiliza;
    - [Supervisão](../../../subcore_03.055_apex_oversight_leg.md#oversight): cada termo pode ser verificado à luz do que realmente acontece;
  - [Dois Objetivos Constitucionais](../../../core_00.000_preamble.md#two-constitutional-aims): ambos os objetivos atendidos por este arquivo:
    - [Florescimento](../../../core_00.000_preamble.md#flourishing): termos que não podem significar o que for conveniente protegem os sencientes;
    - [Continuidade](../../../core_00.000_preamble.md#continuity): uma estrutura fixa mantém as definições sólidas à medida que o texto cresce;
- Princípios do Capítulo Dois:
  - [§5 Verdade (Restrição de Integridade Epistêmica)](../../../core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint);
  - [§14.1 Princípio Constitucional de Não Contorno](../../../core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle);
- Artigos do Capítulo Quatro:
  - [Artigo XIX](../../../core_04.020_rights_part_d.md#article-xix-audit-transparency-and-independent-verification) (*Auditoria, Transparência e Verificação Independente*);
  - [Artigo XXVI-A](../../../core_04.030_rights_part_e.md#article-xxvi-a-proportional-comprehensibility-right) (*Direito à Compreensibilidade Proporcional*).
