<!-- locale: pt -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: cd5004d6eeced6eb0529e0d9eab0dc032b31411090b71645e3626f161081f0e9 -->
<!-- source-title: 6. Dependency Types (Dep-A–P) -->
<!-- source-anchor: #6-dependency-types-dep-ap -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-dependency-types-dep-ap"></a>
### 6. Tipos de dependência (Dep-A–P)

<details>
<summary><strong><span style="color: #2563eb;">Referências</span></strong></summary>

- Origem: [Avaliação de certificação de alinhamento do sistema do Subnúcleo 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Ler junto com: [Registro de classificação do sistema](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).

</details>

<br>

*Em termos simples: a classe indica a dimensão do que está em jogo no sistema. O tipo de dependência indica quanto outros dependem dele e quão difícil é substituí-lo. Registre ambos.*

Cada sistema recebe um ou mais destes tipos de dependência:

| Tipo de dependência | Como outros dependem dele | Podem substituí-lo? |
|-----------------|-----------------------|----------------------|
| <a id="dep-a-absolute-dependency"></a>**Dep-A — Dependência absoluta** | Perdê-lo elimina as condições de sobrevivência imediatamente ou quase | Não: não há alternativa, redundância ou substituição viável em prazos **relevantes para a sobrevivência** |
| <a id="dep-b-operational-dependency"></a>**Dep-B — Dependência operacional** | Precisam dele para funcionar **normalmente** | Sim, nos prazos relevantes à sobrevivência |
| <a id="dep-c-broad-dependency"></a>**Dep-C — Dependência ampla** | Influencia materialmente a coordenação, a interação ou os resultados entre participantes ou sistemas, ou populações, organizações ou sistemas maiores dependem dele de modo **amplo e duradouro** dessa forma | Influencia materialmente a coordenação, a interação ou os resultados entre participantes ou sistemas, ou populações, organizações ou sistemas maiores dependem dele de modo **amplo e duradouro**
| <a id="dep-l-limited-dependency"></a>**Dep-L — Dependência limitada** | Dependem dele apenas em contextos **limitados** contextos | Dependem dele apenas em contextos **limitados**
| <a id="dep-p-no-meaningful-external-dependency"></a>**Dep-P — Sem dependência externa significativa** | Ninguém depende dele além de uma unidade privada ou de participantes voluntários | Nenhuma substituição é necessária |

Determine e registre o tipo de dependência assim:

- **Use a dependência mais forte encontrada:** examine condições normais, degradadas e adversariais. Inclua a dependência por cadeias, a que surge de sistemas atuando juntos ou a que se acumula entre muitos sistemas.
- **Registre-o junto à classe do sistema:** o [Registro de classificação do sistema](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) deve indicar ambos. As letras muitas vezes coincidem, mas um resultado nunca substitui o outro. Por exemplo, um fabricante muito grande pode ser Classe A apenas pelo risco, enquanto seus compradores dependem dele apenas em Dep-L.
- **Onde é usado:** o tipo de dependência ajuda a decidir quem é gestor de sistema crítico ([Subnúcleo 9-A §6 Classificação como gestor](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward)) e se um componente pode estar sujeito a deveres mais leves ([CS-8.305 §7 Governança, divulgação e contestação da classificação](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge)).
