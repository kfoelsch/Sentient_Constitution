<!-- locale: es -->
<!-- source-file-sha256: 6cb8f8dddc6ac7e990564b14b443487af3d736dd69a61c1f05da45344415d567 -->
<!-- canonical-section-sha256: 529111712a0d4f2a17102e13468d5b4f411f91459ba86d977ca87571399945aa -->
<!-- source-title: 2. Why Institutional Alignment Certification Exists -->
<!-- source-anchor: #2-why-institutional-alignment-certification-exists -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="2-why-institutional-alignment-certification-exists"></a>

### 2. Por qué existe la certificación de alineación institucional

<details>
<summary><strong><span style="color: #2563eb;">Trazabilidad</span></strong></summary>

- Fuentes previas [Subnúcleo 8-B §2 Por qué existe la certificación de alineación del sistema](subcore_08.020_system_alignment_certification_evaluation.md#2-why-system-alignment-certification-exists); [Capítulo Cinco §3 Cuándo se requieren cartas de sistemas e instituciones](core_05.000_charters.md#3-when-system-and-institutional-charters-are-required).
- Leer junto con **Artículo XIII-B** (*Formación institucional y creación de empresas*); [Subnúcleo 9-D §4.1 Entrada en operación de una institución](subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md#41-go-live-for-an-institution).

</details>

<br>

La certificación de alineación institucional y la Certificación de Alineación del Sistema son dos certificaciones unidas por un enlace. La relación es una **composición mediante enlace**, no una relación de contención. En la figura, una flecha va desde un Registro de Certificación del Sistema hasta cada Registro de Certificación Institucional que lo cita. Un Sistema que no pertenezca a ninguna Institución no tiene flecha ni la necesita; una Institución que no opere ningún Sistema tiene un registro independiente.

```mermaid
%%{init: {"flowchart": {"rankSpacing": 50, "nodeSpacing": 40, "padding": 12}}}%%
flowchart TB
    S1["Subnúcleo 8-B (fuera de este archivo)<br/>Registro de Certificación del Sistema<br/>Sistema 1<br/><br/>Pertenece al sistema; se cita por enlace, nunca se copia"]
    S2["Subnúcleo 8-B (fuera de este archivo)<br/>Registro de Certificación del Sistema<br/>Sistema 2<br/><br/>Pertenece al sistema; se cita por enlace, nunca se copia"]
    I1["Subnúcleo 9-F §3<br/>&nbsp;&nbsp;Registro de Certificación Institucional&nbsp;&nbsp;<br/>Institución A<br/><br/>Cita los sistemas 1 y 2 por enlace y versión; añade solo aquello por lo que responde la institución"]
    I2["Subnúcleo 9-F §3<br/>&nbsp;&nbsp;Registro de Certificación Institucional&nbsp;&nbsp;<br/>Institución B<br/><br/>Cita el sistema 2 mediante el mismo enlace; nunca lo copia ni vuelve a decidirlo"]
    S1 -.-> I1
    S2 -.-> I1
    S2 -.-> I2
    style S1 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style S2 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style I1 fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I2 fill:#1e293b,stroke:#2563eb,color:#ffffff
```

La composición mediante enlace tiene dos lados; primero, el de la Institución.

Del lado de la Institución:

- **El Registro de Certificación Institucional cita el del Sistema y no lo repite:** cita mediante enlace el Registro de Certificación del Sistema e identifica su versión. Este capítulo nunca vuelve a ejecutar una evaluación de Sistema, nunca vuelve a decidir su clase ni modifica su resultado, condición o condiciones de certificación.
- **La certificación de la Institución no puede levantar la del Sistema:** un Sistema No Certificado sigue No Certificado, cualquiera que sea la condición de la Institución. La certificación de un Sistema no lo protege frente a una conclusión adversa sobre la Institución.
- **Los hechos institucionales se determinan una sola vez:** cuando [Subnúcleo 8-B §4.1 Governance, Incentive, and Contestability Discipline](subcore_08.020_system_alignment_certification_evaluation.md#41-governance-incentive-and-contestability-discipline) pregunta por la gobernanza e incentivos del operador, un Registro de Certificación Institucional vigente de este puede aportar esos hechos mediante enlace. Los foros del Sistema siguen decidiendo si esos hechos bastan para ese Sistema. No pueden llegar a conclusiones distintas sobre el mismo hecho institucional sin explicar el motivo en el Registro de Certificación del Sistema.

Del lado del Sistema:

- **El Registro de Certificación del Sistema pertenece al sistema:** es el registro propio del sistema conforme a [Subnúcleo 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- **Varias Instituciones pueden citar un mismo Registro de Certificación del Sistema:** un Sistema puede ser operado, administrado o controlado materialmente por más de una Institución conforme a [Capítulo Cinco §3 Cuándo se requieren cartas de sistemas e instituciones](core_05.000_charters.md#3-when-system-and-institutional-charters-are-required). Cada una cita el mismo registro.
- **Un Sistema no tiene que pertenecer a una Institución:** un ser sintiente individual no es una Institución, por lo que un Sistema puede no tener ninguna. Un Sistema sin Institución se certifica solo conforme al [Subnúcleo 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) y no necesita nada de este capítulo. Un Sistema que sí pertenezca a una Institución se certifica del mismo modo: este capítulo agrega un registro aparte para la Institución y no es una etapa de la propia certificación del Sistema.

Fundamentos

- Preámbulo
  - [Tétrada constitucional](core_00.000_preamble.md#constitutional-tetrad): las dimensiones que abarca este archivo:
    - [Participación](definitions/subcore_03.apex_participation_leg.md#participation): las personas afectadas por una institución pueden plantear inquietudes en su evaluación;
    - [Rendición de cuentas](definitions/subcore_03.apex_accountability_leg.md#accountability): una institución se juzga por lo que realmente decide y posee;
    - [Supervisión](definitions/subcore_03.apex_oversight_leg.md#oversight): cuanto más alta es la clase, más independiente es la revisión;
  - [Dos fines constitucionales](core_00.000_preamble.md#two-constitutional-aims): ambas metas, a las que sirve este archivo:
    - [Florecimiento](core_00.000_preamble.md#flourishing): la certificación solo se concede a instituciones cuyas decisiones sirven a los seres sintientes afectados;
    - [Continuidad](core_00.000_preamble.md#continuity): la evaluación detecta debilidades antes de que amenacen los sistemas compartidos;
- Principios del capítulo dos
  - [§7.2 Asamblea, organización colectiva y formación institucional](core_02.000_values_principles.md#72-assembly-collective-organization-and-institutional-formation);
  - [§17.1 Gobernanza como estructura autorizada](core_02.050_governance_incentive_application.md#171-governance-as-authorized-structure);
  - [§19.1.4 Vías de profundidad de funciones y responsabilidad material](core_02.050_governance_incentive_application.md#1914-role-depth-and-material-responsibility-pathways);
  - [§19.6 Mantener la responsabilidad cuando cambia la propiedad o la estructura](core_02.050_governance_incentive_application.md#196-keeping-responsibility-when-ownership-or-structure-changes);
- Artículos del capítulo cuatro
  - [Artículo XIII-B](core_04.020_rights_part_c.md#article-xiii-b-institutional-formation-and-business-creation) (*Formación institucional y creación de empresas*);
  - [Artículo XIII-C](core_04.020_rights_part_c.md#article-xiii-c-recertification-for-new-material-authority) (*Recertificación por nueva autoridad material*);
  - [Artículo XV-A](core_04.020_rights_part_c.md#article-xv-a-non-capture-structure) (*Estructura contra la captura*);
  - [Artículo XVIII](core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification) (*Auditoría, transparencia y verificación independiente*).

