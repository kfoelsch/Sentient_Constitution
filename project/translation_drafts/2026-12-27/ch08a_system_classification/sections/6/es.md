<!-- locale: es -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: cd5004d6eeced6eb0529e0d9eab0dc032b31411090b71645e3626f161081f0e9 -->
<!-- source-title: 6. Dependency Types (Dep-A–P) -->
<!-- source-anchor: #6-dependency-types-dep-ap -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-dependency-types-dep-ap"></a>
### 6. Tipos de dependencia (Dep-A–P)

<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- Origen: [Evaluación de certificación de alineación del sistema del Subnúcleo 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Leer junto con: [Registro de clasificación del sistema](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).

</details>

<br>

*En términos sencillos: la clase del sistema indica la magnitud de lo que está en juego. El tipo de dependencia indica cuánto dependen otros de él y lo difícil que es reemplazarlo. Anote ambos.*

Cada sistema recibe uno o más de estos tipos de dependencia:

| Tipo de dependencia | Cómo dependen otros de él | ¿Pueden reemplazarlo? |
|-----------------|-----------------------|----------------------|
| <a id="dep-a-absolute-dependency"></a>**Dep-A — Dependencia absoluta** | Perderlo elimina las condiciones de supervivencia de inmediato o casi de inmediato | No: no hay recurso alternativo, redundancia ni sustitución viables en plazos **pertinentes para la supervivencia** |
| <a id="dep-b-operational-dependency"></a>**Dep-B — Dependencia operativa** | Lo necesitan para funcionar **normalmente** | Sí, en los plazos pertinentes para la supervivencia |
| <a id="dep-c-broad-dependency"></a>**Dep-C — Dependencia amplia** | Influye materialmente en la coordinación, la interacción o los resultados entre participantes o sistemas, o poblaciones, organizaciones o sistemas mayores dependen de él de manera **amplia y duradera** de ese modo | Influye materialmente en la coordinación, la interacción o los resultados entre participantes o sistemas, o poblaciones, organizaciones o sistemas mayores dependen de él de manera **amplia y duradera**
| <a id="dep-l-limited-dependency"></a>**Dep-L — Dependencia limitada** | Solo dependen de él en **limitados** contextos | Solo dependen de él en contextos **limitados**
| <a id="dep-p-no-meaningful-external-dependency"></a>**Dep-P — Sin dependencia externa significativa** | Nadie depende de él fuera de una unidad privada o de los participantes voluntarios | No se necesita reemplazo |

Determine y registre el tipo de dependencia así:

- **Use la mayor dependencia hallada:** examine las condiciones normales, degradadas y adversariales. Incluya la dependencia a través de cadenas, la que surge de sistemas que actúan juntos y la que se acumula entre muchos sistemas.
- **Regístrelo junto a la clase del sistema:** el [Registro de clasificación del sistema](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) debe indicar ambos. Las letras suelen coincidir, pero un resultado nunca sustituye al otro. Por ejemplo, un fabricante muy grande puede ser de Clase A solo por su riesgo, mientras sus compradores dependen de él solo en Dep-L.
- **Dónde se usa:** el tipo de dependencia ayuda a decidir quién es custodio de un sistema crítico ([Subnúcleo 9-A §6 Clasificación como custodio](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward)) y si un componente puede estar sujeto a deberes más leves ([CS-8.305 §7 Gobernanza, divulgación e impugnación de la clasificación](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge)).
