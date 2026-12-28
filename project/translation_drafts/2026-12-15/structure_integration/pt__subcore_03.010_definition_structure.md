<!-- Current-source integration draft; AI-assisted, unreviewed, not ready for synchronization.
Source: subcore_03.010_definition_structure.md SHA-256: 82b22b97f8ea0c20b7be38249887a3ef2328c9f313fd7c13705f9028f918fc89
Historical input: project/translation_drafts/2026-12-15/group_b_extracted/pt__subcore_03.010_definition_structure.md
Sections 1–4.1 carried forward pending comparison; §§4.2–4.4 and §5 prose updated. Navigation and trace require review.
-->

<!-- Extracted staging only; AI-assisted, unreviewed, not ready for synchronization.
Input: project/translation_drafts/2026-11-27/ch03_subcore_resync/pt__subcore_03.010_definition_structure.md
Input SHA-256: 3f276980845dc9a8522d52133e626225cb49ef57630994d39e77a8412baa82de
Source: subcore_03.010_definition_structure.md; commit da1576d8d; SHA-256 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0
-->

<!-- Staging addition: translation of pinned current source §§1–5. Source: subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements; base commit da1576d8d; SHA-256 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Markdown link destinations are retained from the pinned source for later destination-aware reconciliation. -->
<a id="subcore-3-a-definition-structure-and-component-requirements"></a>
# SUBCORE 3-A: ESTRUTURA DAS DEFINIÇÕES E REQUISITOS DOS COMPONENTES

<details>
<summary><strong><span style="color: #2563eb;">Posição no corpus (não operativa): estrutura de arquivos e regras de leitura</span></strong></summary>

> Este arquivo é **parte da Sentient Constitution**: um arquivo [subcore](../../../../subcore_03.080_band_integrative.md#subcore) ligado ao [Chapter Three](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions), com a mesma força desse capítulo, vinculante apenas quando lido junto com os arquivos numerados `core_*` e o restante do subcore como um único texto. Até 2026-11-20 era um capítulo independente. Contém o **Subcore 3-A**: estrutura das definições e alinhamento dos componentes (O/M/A/C). O **Subcore 3-B** — integridade das definições, evasão e não conformidade — está em [`subcore_03.020_definition_integrity.md`](../../../../subcore_03.020_definition_integrity.md). A numeração dos capítulos e as referências cruzadas correspondem ao texto integrado. A ordem de leitura, a divisão entre textos vinculantes e de apoio e os metadados da edição do corpus são mantidos no [README.md](../../../../README.md).
>
> **Acima:** [Chapter Three](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions), capítulo ao qual este arquivo está ligado.
> **Abaixo:** [Subcore 3-B](../../../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance); [Subcore 3-C](../../../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification).

</details>

<details>
<summary><strong><span style="color: #2563eb;">Orientação ao leitor (não operativa): pilha de definições e localização do Subcore 3-A</span></strong></summary>

> **Chapter Three, incluindo seus subcores,** forma a pilha constitucional de definições; **[CJS](../../../../corpus_joint_structure.md)** contém as definições operacionais que a aplicam:
> - **Subcore 3-A (este arquivo)** — estrutura das definições O/M/A/C e alinhamento de componentes: toda definição conecta o componente **Ontológico (O)** (o que é), o registro de **Medição (M)** entrelaçado ao dever de **Avaliação (A)** (como deve ser medida e avaliada) e a **Conformidade (C)** (o que deve ser verdadeiro) ([§3 Componentes da Definição e Satisfação Conjunta](../../../../subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction); [§4 Requisito de Integridade da Definição](../../../../subcore_03.010_definition_structure.md#4-definition-integrity-requirement)).
> - **Subcore 3-B** — integridade das definições, evasão e não conformidade ([Subcore 3-B](../../../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance)).
> - **Subcore 3-C** — ônus da prova, rastreabilidade das definições, observabilidade, verificação sob limites de segurança e acessibilidade da verificação ([Ônus da Prova, Rastreabilidade e Verificação](../../../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification)).
> - **Capítulo Três e Subnúcleos 3-D a 3-O** — vocabulário comum para medição, avaliação e conformidade: um arquivo de ápice para cada objetivo e perna ([Subnúcleo 3-D](../../../../subcore_03.040_apex_accountability_leg.md#subcore-3-d-accountability-tetrad-leg) a 3-I) e um arquivo de faixa para cada faixa ([Subnúcleo 3-K](../../../../subcore_03.070_band_accountability.md#subcore-3-k-accountability-definitions) a 3-J); a ordem de leitura e o mapa estão no [Chapter Three compass](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map).
> - **CJS** — definições operacionais para termos que atravessam implementações ([CJS-3.105](../../../../z_corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-operational-cluster-library-odef), biblioteca de agrupamentos operacionais); aplicam os locais canônicos de Chapter Three — não os redefinem. Taxonomias e protocolos de domínio em **CS**, **CI** e **CF** seguem a mesma regra.
>
> Navegação adicional:
> - **Regra antirrealocação:** fluxos procedimentais, mecanismos de execução e esquemas de classificação além do escopo definicional não devem ser incorporados a este capítulo.

</details>

<br>

O Subcore 3-A é o local constitucional que detém a **estrutura das definições e o alinhamento dos componentes**.

<a id="1-purpose-role-and-scope"></a>
### 1. Finalidade, Papel e Escopo
<!-- Provisional navigation; independent semantic and fluent review pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Rastreabilidade</span></strong></summary>

- Origem:
  - [Preâmbulo §1 O Modelo](../../../../core_00.000_preamble.md#the-model);
  - [Capítulo Dois §1 Propósito, Papel e Escopo](../../../../core_02.000_values_principles.md#1-purpose-role-and-scope) (2.000 §1) (*valores e restrições a que esta estrutura de definições serve*);
  - [Capítulo Dois §14.2 Camada de Definição e Disciplinas Exigidas](../../../../core_02.030_constitutional_interpretation.md#142-definitional-layer-and-required-disciplines) (2.030 §14.2) (*o Capítulo Três e seu subnúcleo regem o significado, a avaliação e as condições de satisfação de cada termo*).
- Pernas da tétrade: **supervisão**, **responsabilização** (as definições devem ser avaliáveis e exigíveis com base no comportamento observável). Objetivos principais: **Florescimento** · **Continuidade**. [interesse material](../../../../core_00.000_preamble.md#material-stake) o ajuste proporcional aplica-se a todo o capítulo.
- Destino:
  - neste Subnúcleo:
    - [§3.2 Componentes de Medição](#32-measurement-components-m--how-it-must-be-measured)
    - [§3.3 Componentes de Avaliação](#33-assessment-components-a--how-it-must-be-assessed) (*o registro de Medição (M) é entrelaçado ao dever de avaliação; as definições do Capítulo Três usam o formato O/M/A/C*);
    - [§4 Requisito de Integridade da Definição](#4-definition-integrity-requirement);
  - no restante da estrutura de definições:
    - [Subnúcleo 3-B §3 Integridade da Definição e Restrições Antievasão](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
    - [Subnúcleo 3-C §3 Execução Exclusiva e Alocação do Ônus](../../../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C);
    - [Bússola e Mapa de Definições do Capítulo Três](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map) (3.000).
- Leia com:
  - [Capítulo Um — registro de titularidade constitucional](../../../../core_01.000_constitutional_map.md#6-principles-definitions-and-rights) and
  - [Pilha de Autoridade e Hierarquia Interna](../../../../subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy);
  - [Restrição Constitucional](../../../../subcore_03.080_band_integrative.md#constitutional-constraint) — os mecanismos posteriores de execução, governança, implementação, medição, auditoria e classificação devem cumprir esta restrição.

</details>

**Finalidade:** O Subcore 3-A estabelece como construir cada definição constitucional. A definição deve dizer o que o termo é (O), como deve ser medido (M) e avaliado (A), e o que deve valer na prática (C). As quatro partes devem concordar e ser satisfeitas para o sistema inteiro como realmente funciona.

**Papel:** O 3-A é a primeira camada da estrutura de definições. Os mecanismos posteriores de execução, governança, implementação, medição, auditoria e classificação devem cumprir a [Restrição Constitucional](../../../../subcore_03.080_band_integrative.md#constitutional-constraint) aqui estabelecida. O Capítulo Dois estabelece valores e restrições, o 3-B explica a falha de uma definição aplicável e o 3-C determina quem prova a conformidade e como. O [Capítulo Três](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions) resume as definições canônicas, completas nos Subcores 3-D a 3-O, com um arquivo de ápice por objetivo e perna e um arquivo por banda, listados na [bússola do Capítulo Três](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map).

**Escopo:** Este Subcore cobre os quatro componentes, suas funções e a satisfação conjunta (seção 3, inclusive 3.1–3.4), o requisito de integridade da definição (seção 4) e a consistência da estrutura de definições (seção 5). A determinação da falha cabe ao 3-B, o ônus da prova, rastreabilidade e verificação ao 3-C, e as definições canônicas ao Capítulo Três.

### 2. Por que as Definições Precisam de uma Estrutura Fixa

*Em termos simples: uma palavra que pode significar qualquer coisa conveniente não protege ninguém. Este arquivo garante que todo termo da Constituição possa ser verificado em relação ao que realmente acontece.*

Uma regra só é tão forte quanto as palavras que usa. Se um termo como *segurança* ou *tratamento justo* declara um objetivo, mas não diz como medi-lo nem o que deve ser verdadeiro na prática, qualquer pessoa pode afirmar que o cumpriu. Este arquivo dá a cada definição as mesmas quatro partes (o que o termo é, como é medido, como é avaliado e o que deve ser verdadeiro) e exige que todas as quatro sejam satisfeitas pelo sistema como realmente opera. Isso permite que um sentient cobre do sistema as palavras que ele assumiu.

**Fundamentado em:**

- Preamble:
  - [Constitutional Tetrad](../../../../core_00.000_preamble.md#constitutional-tetrad): as pernas sustentadas por este arquivo:
    - [Accountability](../../../../subcore_03.040_apex_accountability_leg.md#accountability): uma decisão pode ser cobrada por cada parte dos termos que usa;
    - [Oversight](../../../../subcore_03.055_apex_oversight_leg.md#oversight): cada termo pode ser verificado diante do que realmente acontece;
  - [Two Constitutional Aims](../../../../core_00.000_preamble.md#two-constitutional-aims): os dois objetivos servidos por este arquivo:
    - [Flourishing](../../../../core_00.000_preamble.md#flourishing): termos que não podem ser alterados por conveniência protegem sentients;
    - [Continuity](../../../../core_00.000_preamble.md#continuity): uma estrutura fixa mantém as definições sólidas à medida que o texto cresce;
- Princípios de Chapter Two:
  - [§5 Truth (Epistemic Integrity Constraint)](../../../../core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint);
  - [§14.1 Constitutional No-Bypass Principle](../../../../core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle);
  - [§14.2 Camada de Definição e Disciplinas Exigidas](../../../../core_02.030_constitutional_interpretation.md#142-definitional-layer-and-required-disciplines);
- Artigos de Chapter Four:
  - [Article XVIII](../../../../core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification) (*Audit, Transparency, and Independent Verification*);
  - [Article XX-A](../../../../core_04.030_rights_part_d.md#article-xx-a-proportional-comprehensibility-right) (*Proportional Comprehensibility Right*).

<a id="3-definition-components-and-joint-satisfaction"></a>
### 3. Componentes da Definição e Satisfação Conjunta

*Em termos simples: toda definição constitucional é formada por partes conectadas — o que um termo é (O), como deve ser medido e avaliado (registro de Medição entrelaçado à avaliação, M/A) e o que deve acontecer na prática (C) — e essas partes precisam permanecer alinhadas. Satisfazer uma e contornar outra não basta. A execução, a governança e as operações de medição ficam em capítulos posteriores e devem cumprir o que este capítulo estabelece.*

Toda definição constitucional DEVE ser formada por partes conectadas, cada uma com exatamente uma função:

- **Ontológico (O)** — a que o termo se refere.
- **Medição (M)** — qual medida se aplica em cada camada. O direcionamento da medição orienta a avaliação para a evidência adequada; não determina resultados de aprovação ou reprovação.
- **Avaliação (A)** — como o termo deve ser avaliado. Em cada entrada de definição dos Subcores 3-D a 3-O, o registro de **Medição (M)** é integrado ao componente **Avaliação (A)**. Consulte [§3.3 Assessment Components](#33-assessment-components-a--how-it-must-be-assessed).
- **Conformidade (C)** — o que deve ser verdadeiro na prática.

Essas partes DEVEM permanecer consistentes em cada definição. Mecanismos de execução, governança, implementação, operações de medição, auditoria e classificação fora do escopo definicional pertencem a capítulos posteriores; DEVEM cumprir as [Constitutional Constraints](../../../../subcore_03.080_band_integrative.md#constitutional-constraint) estabelecidas aqui.

Toda definição aplicável DEVE ser satisfeita para o sistema inteiro tal como realmente opera — inclusive sistemas distribuídos entre sentients, máquinas e locais. As partes O, M, A e C DEVEM passar juntas, no mesmo escopo de avaliação e sob as mesmas condições de teste. Passar uma parte isolando elementos do sistema, estreitando o que conta ou enfraquecendo outra parte não é suficiente.

<a id="31-ontological-components-o--what-it-is"></a>
#### 3.1 Componentes Ontológicos (O) — O que É

*Em termos simples: a parte O responde a uma pergunta simples — **a que este termo se refere?** Ela nomeia a coisa e traça seus limites. Não diz como medir ou julgar o termo, nem o que conta como aprovação ou reprovação; isso vem depois.*

A parte Ontológica (O) descreve a que o termo se refere. Não deve dizer como medi-lo ou avaliá-lo, nem o que conta como aprovação ou reprovação — isso pertence às partes Medição (M), Avaliação (A) e Conformidade (C). Também deve corresponder ao funcionamento real do sistema: nome, categoria oficial, jurisdição ou finalidade declarada não determinam a abrangência do termo quando o comportamento ou os efeitos reais mostram outra coisa.

Em uma definição, a parte O é escrita como uma lista curta de campos identificados. Cada campo responde a uma pergunta simples:

- **Dentro do escopo:** o que o termo realmente abrange. Lista as partes reais do sistema, como interagem, de que dependem e os efeitos que importam para esse termo.
- **Fora do escopo:** o que o termo não abrange. Nomeia conceitos adjacentes, locais irmãos ou casos comuns fora da matéria — não rótulos vazios, substitutos em papel ou outras formulações não conformes. Essas pertencem a C (**Primary failure**).
- **Depende de:** *(somente quando aplicável)* outra coisa já definida sobre a qual este termo se apoia — por exemplo, um limite, um piso mínimo ou uma meta que presume já estar estabelecida. Se o termo só fizer sentido quando essa outra coisa existir, ela é nomeada aqui.

Algumas coisas deliberadamente **não** pertencem à parte O:

- em que o termo repercute ou o grupo maior em que se insere — isso pertence às referências cruzadas da definição;
- como medir ou avaliar o termo — isso pertence a M e A;
- o que conta como cumprimento ou violação do termo — isso pertence a C, inclusive rótulos ou documentos que afirmam satisfação sem efeito real.

Cada entrada de definição nos Subnúcleos 3-D a 3-O deve incluir os requisitos de O na forma do componente de Ontologia indicada nesta seção.

<a id="32-measurement-components-m--how-it-must-be-measured"></a>

#### 3.2 Componentes de Medição (M) — Como Deve Ser Medido

*Em termos simples: a parte M responde a uma pergunta simples — **o que devemos observar para julgar este termo?** Ela nomeia as medidas aplicáveis. Não diz se o termo passa ou falha; isso vem depois.*

A parte de Medição (M) indica qual medida se aplica ao termo em cada camada. Direciona a avaliação para a evidência adequada. Não deve indicar o que conta como aprovação ou reprovação — isso pertence somente à parte de Conformidade (C).

Em cada entrada de definição nos Subnúcleos 3-D a 3-O, M é integrado à Avaliação (A) sob o título **Como medir e avaliar**. Cada camada nomeia primeiro a medida e, na linha imediatamente abaixo, a avaliação correspondente. Os campos funcionam assim:

- **Primary measure:** a principal coisa a observar primeiro — a primeira trilha de evidências que avaliadores devem seguir para o termo neste contexto.
- **Secondary measure:** *(quando aplicável)* medidas adicionais que devem ser incluídas junto com a principal — não são extras opcionais. Ampliam a avaliação para que um problema não se esconda atrás de um recorte estreito de evidências.
- **Tertiary measure:** *(quando aplicável)* verificações da integridade das próprias medidas — especialmente quando números, rótulos, autorrelatos ou categorias formais podem substituir resultados reais.

Nem toda definição precisa das três camadas. Alguns termos declaram apenas uma medida primária; outros acrescentam medidas secundárias ou terciárias quando o termo exige uma verificação mais ampla ou profunda.

Algumas coisas deliberadamente **não** pertencem à parte M:

- o que conta como cumprir ou violar o termo — isso pertence a C;
- a que o termo se refere — isso pertence a O;
- o dever completo de avaliação por si só — isso pertence a A (embora cada medida esteja pareada com sua avaliação na linha logo abaixo).

Cada entrada de definição nos Subnúcleos 3-D a 3-O deve incluir os requisitos de M na forma do componente de Medição indicada nesta seção.

<a id="33-assessment-components-a--how-it-must-be-assessed"></a>

#### 3.3 Componentes de Avaliação (A) — Como Deve Ser Avaliado
<!-- Provisional navigation; independent semantic and fluent review pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Rastreabilidade</span></strong></summary>

- Origem:
  - Princípios:
    - [Abertura do Subnúcleo 3-A](#subcore-3-a-definition-structure-and-component-requirements)
    - [§3 Componentes da Definição e Satisfação Conjunta](#3-definition-components-and-joint-satisfaction) — papel do componente A na decomposição O/M/A/C.
- Destino: [Subnúcleo 3-B §3 Integridade da Definição e Restrições Antievasão](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B); [Subnúcleo 3-C §3 Execução Exclusiva e Alocação do Ônus](../../../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C) — via exclusiva de execução dos requisitos de avaliação definidos nos Subnúcleos 3-A e 3-B; [Subnúcleo 3-C §7 Padrão de Evidência de Conformidade](../../../../subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C) — suficiência da evidência para essa execução.
- Leia com: [Capítulo Três §3 Definições Independentes](../../../../core_03.000_definitions_home.md#3-independent-definitions) (3.000) — as definições aplicáveis regem o escopo e as condições de avaliação; os requisitos de avaliação devem ser consistentes com cada definição aplicável do Capítulo Três dentro de seu escopo de admissão.

</details>

<br>

*Em termos simples: a parte A responde a uma pergunta simples — **como este termo deve ser julgado?** Ela diz o que avaliadores devem observar, sob quais condições e como lidar com a incerteza. Não diz se o termo passa ou falha; isso vem depois.*

A parte de Avaliação (A) diz como uma definição deve ser avaliada. Não deve dizer o que conta como aprovação ou reprovação — isso pertence apenas à parte de Conformidade (C).

Em cada entrada de definição nos Subnúcleos 3-D a 3-O, medição (M) e avaliação (A) aparecem juntas em uma seção intitulada **Como medir e avaliar**.

Nessa seção, cada camada é um par: primeiro vem a medida e, na linha diretamente abaixo, a avaliação correspondente. Os campos de avaliação são:

- **Primary assessment:** como julgar a medida primária — o que os avaliadores devem avaliar primeiro e a que essa avaliação deve chegar de fato (substância, não apenas rótulos ou documentos).
- **Secondary assessment:** *(quando aplicável)* como julgar as medidas secundárias — o que deve ser incluído quando a medida primária parece adequada, mas evidências mais amplas ainda importam.
- **Tertiary assessment:** *(quando aplicável)* como julgar as medidas terciárias — verificações para saber se proxies, métricas ou categorias formais continuam acompanhando os resultados reais.

Em todas as camadas, a parte A deve:

- dizer o que precisa ser avaliado;
- dizer sob quais condições a avaliação deve ocorrer;
- dizer como tratar a incerteza quando ela importar.

Algumas coisas deliberadamente **não** pertencem à parte A:

- o que conta como cumprir ou violar o termo — isso pertence a C;
- a que o termo se refere — isso pertence a O;
- qual medida se aplica em cada camada, isoladamente — isso pertence a M (embora cada medida seja pareada com a avaliação na linha logo abaixo).

Cada entrada de definição nos Subnúcleos 3-D a 3-O deve incluir os requisitos de A na forma do componente de Avaliação indicada nesta seção.

Quando essas regras de avaliação forem postas à prova, o julgamento deve se basear em evidências reais suficientes — não apenas em afirmações ou documentos — e as mesmas regras devem valer onde quer que o termo se aplique.

<a id="34-compliance-components-c--what-must-be-true-in-practice"></a>
#### 3.4 Componentes de Conformidade (C) — O que Deve Ser Verdade na Prática

*Em termos simples: a parte C responde a uma pergunta simples — **o que deve realmente ser verdadeiro e quando este termo terá sido violado?** Ela declara as condições do mundo real que precisam ser atendidas e as falhas que contam, com base no que pode ser observado em comportamentos e efeitos, não no que o sistema afirma sobre si mesmo.*

A parte de Conformidade (C) declara as condições do mundo real que devem ser verdadeiras para que um termo seja cumprido. Deve se basear em comportamentos e efeitos observáveis — não nas afirmações, documentos ou intenções declaradas pelo próprio sistema.

Em cada entrada de definição dos Subcores 3-D a 3-O, a parte de Conformidade (C) aparece sob o título **O que deve se manter**. Os campos funcionam assim:

- **Primary failure:** quando o termo é violado na camada primária — por exemplo, quando a medida principal é vazia, não rastreável ou contradita pelo funcionamento real do sistema.
- **Secondary failure:** *(quando aplicável)* quando o termo é violado na camada secundária — por exemplo, quando a verificação primária parece estável, mas algo mais amplo ainda frustra o termo, como falha de um sistema do qual depende ou de um sistema conectado com o qual interage.
- **Tertiary failure:** *(quando aplicável)* quando o termo é violado na camada terciária — por exemplo, quando um proxy ou métrica é tratado como suficiente por si só, ou quando uma divergência conhecida é ignorada ou não corrigida.

Nem toda definição enumera as três camadas de falha. Alguns termos declaram apenas uma falha primária; outros acrescentam falhas secundárias ou terciárias quando precisam de condições de violação alinhadas às camadas.

As camadas de falha não precisam corresponder uma a uma às camadas de medida. Uma definição pode declarar uma falha secundária ou terciária sem declarar uma medida nessa camada. A falha é então avaliada pelas medidas declaradas, e a ausência dessa camada de medida nunca restringe o alcance da falha.

Em todas as camadas, a parte C deve:

- declarar resultados observáveis e passíveis de execução;
- declarar quando a definição é satisfeita ou violada;
- permanecer ligada a comportamentos e efeitos reais, não apenas a rótulos, categorias formais ou finalidades declaradas.

Algumas coisas deliberadamente **não** pertencem à parte C:

- a que o termo se refere — isso pertence a O;
- quais medidas se aplicam ou como a avaliação deve ocorrer — isso pertence a M e A.

Cada entrada de definição nos Subnúcleos 3-D a 3-O deve incluir os requisitos de C na forma do componente de Conformidade indicada nesta seção.

<a id="4-definition-integrity-requirement"></a>
### 4. Requisito de Integridade da Definição
<!-- Provisional navigation; independent semantic and fluent review pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Rastreabilidade</span></strong></summary>

- Origem: [§3 Componentes da Definição e Satisfação Conjunta](#3-definition-components-and-joint-satisfaction) — estrutura dos componentes O/M/A/C e regra de satisfação conjunta do sistema inteiro.
- Destino:
  - neste Subnúcleo:
    - [§4.4 Regra de Interpretação na Ambiguidade](#44-interpretation-rule-under-ambiguity);
    - [§5 Consistência na Estrutura de Definições](#5-consistency-across-the-definition-stack);
  - nos Subnúcleos 3-B e 3-C:
    - [Subnúcleo 3-B §3 Integridade da Definição e Restrições Antievasão](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
    - [Subnúcleo 3-C §3 Execução Exclusiva e Alocação do Ônus](../../../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C);
    - [Subnúcleo 3-C §7 Padrão de Evidência de Conformidade](../../../../subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C).
- Leia com: [Subnúcleo 3-N — Previsibilidade e Razoavelmente Previsível](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) (S3-N) — sentido aplicável a cada “razoavelmente previsível” nos Subnúcleos 3-A a 3-C.

</details>

<br>

*Em termos simples: construir corretamente uma definição não basta — ela também precisa permanecer íntegra ao ser aplicada. Definições não podem ser satisfeitas por partes, enfraquecidas por interpretação ou manipuladas por recortes de escopo — inclusive otimizando uma medida enquanto o resultado que ela representa piora. Quando a linguagem admitir mais de uma leitura, escolha a que preserva todo o escopo protetivo.*

<a id="41-core-integrity-conditions"></a>
#### 4.1 Condições centrais de integridade
Cada definição deve permanecer coesa ao ser aplicada. As partes conectadas exigidas por [§3 Componentes da Definição e Satisfação Conjunta](#3-definition-components-and-joint-satisfaction) devem:

- continuar concordando entre si;
- ser todas satisfeitas juntas; satisfazer apenas uma ou duas não basta;
- ser satisfeitas no mesmo sistema e sob as mesmas condições — não se pode aprovar uma parte com base em um recorte estreito e outra parte com base em um recorte diferente.

Falhar em qualquer parte significa que a definição não foi satisfeita.

<a id="42-non-compliance-by-structural-or-applied-weakening"></a>
<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 Enfraquecer uma definição impede seu cumprimento

Esta seção estabelece uma regra sobre como as definições são construídas e lidas. Se um sistema deixou de cumprir uma definição na prática e quais padrões de evasão contam são questões regidas pelo [Subnúcleo 3-B §3 Integridade da Definição e Restrições à Evasão](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) e pelo [§4 Não Conformidade a Partir do Comportamento Observável do Sistema](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior).

Uma definição não é cumprida se a forma como é construída, lida ou aplicada permite satisfazer uma parte enquanto:
- enfraquece, contorna ou entra em conflito com outra parte
- produz resultados que não atenderiam ao significado completo, à avaliação e aos requisitos no mundo real da definição quando todo o sistema está em funcionamento
- permite aprovação apenas parcial, em casos selecionados ou sob certas condições — aprovações que não se sustentariam nas condições efetivamente exigidas pela definição

<a id="43-construction-constraints"></a>
#### 4.3 Restrições de Construção
As definições devem ser redigidas de modo que:

- todas as partes (O, M, A, C) só possam ser satisfeitas juntas em condições que reflitam como o sistema realmente se comporta e o que realmente produz;
- nenhuma parte possa ser satisfeita por generalização, fragmentação, estreitamento do escopo de avaliação ou descrição que exclua elementos, interações ou efeitos relevantes do sistema;
- Nenhuma medida substitui o resultado que pretende captar:
  - uma medida que diverge do resultado real que representa não pode satisfazer a definição (ver [Divergência de Proxy](../../../../subcore_03.085_band_oversight.md#proxy-divergence))
  - a escolha de medidas não pode reduzir o que deve ser avaliado ou cumprido na prática
- pressupostos não declarados, dependências ocultas ou condições omitidas não alterem nem enfraqueçam o que deve ser avaliado ou o que deve acontecer na prática.


<a id="44-interpretation-rule-under-ambiguity"></a>
#### 4.4 Regra de interpretação em caso de ambiguidade
Quando uma definição admitir mais de uma leitura razoável, use a que preserve seu sentido integral, conforme exige o [Capítulo Dois §14.3](../../../../core_02.030_constitutional_interpretation.md#143-ambiguity-resolution): a leitura com o [Efeito Protetivo Mais Pleno](../../../../subcore_03.080_band_integrative.md#fullest-protective-effect), nunca a obtida por [Rigor Abstrato](../../../../subcore_03.080_band_integrative.md#abstract-strictness). Essa leitura rege a aplicação e deve preservar o rigor da avaliação e os requisitos no mundo real.
Uma definição tem defeito se sua aplicação produzir qualquer destes problemas:
- a definição contradiz a si mesma;
- seu alcance declarado fica aquém do que precisa ser abrangido; ou
- o sistema satisfaz uma parte enquanto outra parte obrigatória é ignorada.
Uma definição defeituosa por si só não está em conformidade com este Subcore, mesmo que o sistema pareça funcionar bem e nada tenha dado errado ainda.
Uma definição defeituosa nunca sustenta uma conclusão de conformidade, e seu defeito nunca justifica evitar ou adiar a avaliação. Até a correção na sede canônica, avalie o sistema pela leitura com o Efeito Protetivo Mais Pleno que a redação e o propósito permitirem, junto com todas as demais definições aplicáveis.
Uma leitura razoável que enfraqueça salvaguardas, estreite a verificação ou reduza os resultados reais exigidos em comparação com outra leitura permitida pela redação e estrutura não é admitida.

<a id="5-consistency-across-the-definition-stack"></a>
### 5. Consistência em Toda a Pilha de Definições
<!-- Trace and definition labels are provisional; terminology review remains pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Rastreabilidade</span></strong></summary>

- Origem:
  - Princípios:
    - [§4 Requisito de Integridade da Definição](#4-definition-integrity-requirement)
    - [§3 Componentes da Definição e Satisfação Conjunta](#3-definition-components-and-joint-satisfaction).
- Destino: [Subnúcleo 3-B §4 Não Conformidade por Comportamento Observável do Sistema](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) (S3-B); [Subnúcleo 3-C §4 Requisito de Rastreabilidade da Definição](../../../../subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement) (S3-C); As seções **4**, **3**, **5** e **6** do Subnúcleo 3-C usam “razoavelmente previsível” sem referência direta ao Capítulo Três.
- Leia com: [Subnúcleo 3-N — Previsibilidade e Razoavelmente Previsível](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) (S3-N) — a regra para cada “razoavelmente previsível” nos Subnúcleos 3-A a 3-C. O próprio termo é definido em [Razoavelmente Previsível](../../../../subcore_03.085_band_oversight.md#reasonably-foreseeable) no Subnúcleo 3-N.

</details>


<strong><span style="color: #2563eb;">Definição:</span></strong> [Previsibilidade](../../../../subcore_03.085_band_oversight.md#foreseeability) · [O](../../../../subcore_03.085_band_oversight.md#foreseeability) · [M](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [A](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [C](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-c)

*Em termos simples, uma definição precisa manter sua coerência em toda a estrutura de definições no mundo real. Suas partes devem se alinhar da mesma forma na operação normal, degradada e sob pressão adversarial, ao longo do tempo, nas interações com outros sistemas, em toda situação razoavelmente previsível e sob toda leitura razoável de suas palavras.*

Onde quer que “razoavelmente previsível” apareça nos Subcores 3-A a 3-C, significa exatamente o que dizem as definições de [Previsibilidade e Razoavelmente Previsível](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) no Subcore 3-N (parte de Def.O2 Verdade e Integridade Epistêmica), sem afrouxamento. Cada uso deve apontar claramente para essas definições.
As partes de uma definição devem permanecer consistentes em todos os seguintes casos.
- toda a gama de condições relevantes de operação, incluindo operação normal, degradada, pressão adversarial, mudanças ao longo do tempo e interações com outros sistemas;
- toda condição [razoavelmente previsível](../../../../subcore_03.085_band_oversight.md#reasonably-foreseeable) ;
- toda leitura razoável permitida pela redação e estrutura da definição.

---

**Arquivo anterior:** [core_03.000_definitions_home.md](../../../../core_03.000_definitions_home.md)

**Próximo arquivo:** [subcore_03.020_definition_integrity.md](../../../../subcore_03.020_definition_integrity.md)
