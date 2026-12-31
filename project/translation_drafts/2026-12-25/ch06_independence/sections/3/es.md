<!-- locale: es -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 5c5bdf482880c3642b97f0cb7c99fb45a906f093f4f52214fec573c182b82634 -->
<!-- source-title: 3. Four-Seat Constitutional Requirement -->
<!-- source-anchor: #3-four-seat-constitutional-requirement -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Requisito constitucional de cuatro escaños

<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- Antecedentes: [§1](#1-purpose-role-and-scope); [2.050 §17.3](core_02.050_governance_incentive_application.md#173-separation-of-duties); [2.040 §16.1](core_02.040_stewardship_capacity_principles.md#161-shared-stewardship-standard).
- Consecuencias: desde [§4](#4-independence-conflict-and-control-lines) hasta [§10](#10-relationship-to-later-processes); [S6-A §6](subcore_06.010_constitutional_lanes.md#6-seat-catalog--process-role-archetypes-and-operational-boundaries) (*Catálogo de puestos: arquetipos de funciones de proceso y límites operativos*).
- Leer con: [§7](#7-proportional-scaling-and-merged-hosting) para la única vía permitida de alojamiento conjunto.

</details>

<br>

*En términos sencillos: cada acto materialmente vinculante tiene cuatro funciones: solicitar o actuar, comprobar, llevar el registro oficial y oír la impugnación. Las funciones siguen siendo distintas aunque se permita a una organización pequeña asignar un par permitido a un mismo cargo.*

<details>
<summary><strong><span style="color: #2563eb;">Orientación para quien lee (no operativa): mapa de cuatro puestos</span></strong></summary>

> **Mapa para quien lee (no operativo).** Este diagrama muestra los cuatro puestos y un ciclo habitual de registro. No añade un quinto puesto de implementación, no exige que la revisión concluya antes de toda acción ni modifica las reglas operativas de esta sección y de los §§3–6.

</details>

<br>

```mermaid
flowchart TB
    subgraph Scope["Alcance y materialidad"]
        direction LR
        A["Decisión importante<br/><br/>o registro oficial"]
        H["Mismas reglas de separación<br/><br/>para custodios sencientes y de IA"]
        M["Mayor daño potencial, dependencia,<br/><br/>o alcance exige mayor separación"]
        A --> M
        H --> M
    end
    X["El puesto iniciador no puede verificar su propio acto;<br/><br/>quien verifica tampoco puede llevar el registro<br/>ni oír la impugnación"]
    Map["Mapa de funciones de la Carta<br/><br/>asigna puestos para este acto"]
    subgraph Seats["Cuatro puestos centrales"]
        direction TB
        I["Puesto iniciador<br/><br/>Solicitar, proponer, operar,<br/>reclamar o iniciar el acto"]
        V["Puesto de verificación o autorización<br/><br/>Comprobar pruebas y autoridad;<br/>autorizar, condicionar o denegar"]
        E["Puesto de registro<br/><br/>Asentar, versionar, conservar<br/>y publicar el registro oficial"]
        C["Puesto de impugnación<br/><br/>Recibir y revisar una impugnación;<br/>corregir, limitar o remitir"]
        I -.->|ciclo habitual de registro| V
        V -.->|autorización| E
        E -.-> C
        Z["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    end
    Act["Implementar o aplicar<br/><br/>la decisión autorizada"]
    M --> X
    X --> Map
    Map --> I
    Map --> V
    Map --> E
    Map --> C
    E -.->|alcance registrado| Act
    C -.->|resultado confirmado o corregido| Act
    style A fill:#1e293b,stroke:#64748b,color:#ffffff
    style H fill:#1e293b,stroke:#0f766e,color:#ffffff
    style M fill:#1e293b,stroke:#64748b,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Map fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style E fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Act fill:#1e293b,stroke:#9333ea,color:#ffffff
    style Z fill:none,stroke:none
```

Las flechas punteadas dentro del recuadro de puestos muestran un ciclo habitual de registro. Las flechas hacia la implementación son enlaces de trazabilidad, no una secuencia obligatoria que exija esperar a la revisión.

Todo acto materialmente vinculante tiene cuatro puestos funcionalmente distintos. El Capítulo Tres aporta sus significados canónicos; esta sección establece las reglas transversales de asignación e incompatibilidad:

1. **[Puesto Iniciador](definitions/subcore_03.accountability_governance_architecture.md#defa-s32-initiating-seat)** — solicita, propone, opera, reclama o de otro modo inicia el acto.
2. **[Puesto de Verificación o Autorización](definitions/subcore_03.accountability_governance_architecture.md#defa-s39-verify-or-authorize-seat)** — contrasta las pruebas y la autoridad con la norma aplicable y verifica, autoriza, deniega o condiciona el acto.
3. **[Puesto de Registro](definitions/subcore_03.accountability_governance_architecture.md#defa-s37-record-seat)** — asienta, versiona, custodia, conserva y publica el [Registro de Acto](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) de lo que determinó el Puesto de Verificación o Autorización.
4. **[Puesto de Impugnación](definitions/subcore_03.accountability_governance_architecture.md#defa-s31-contest-seat)** — recibe y revisa una impugnación, ordena correcciones o límites cuando está autorizado y remite cualquier asunto fuera de su autoridad.

Estos puestos se aplican por igual a custodios humanos y de IA. Si un sistema realiza un acto, lo aprueba y luego usa su propio registro como prueba, ocupa a la vez los puestos iniciador, verificador y registrador. Automatizar el proceso no hace independiente la comprobación.

Se prohíben las siguientes combinaciones para un mismo acto:

- el puesto iniciador no debe verificar ni autorizar su propio acto;
- el puesto de verificación o autorización no debe ocupar el puesto de registro;
- el puesto de verificación o autorización no debe ocupar el puesto de impugnación; y
- El operador de un sistema no debe verificar ni autorizar un acto relativo a ese sistema, ni la autoridad de gobierno de una institución uno relativo a esa institución.

Los capítulos posteriores o el texto de implementación incorporado pueden prohibir combinaciones adicionales para un proceso particular. No pueden permitir una combinación prohibida aquí.

El piso funcional de cuatro puestos rige en todas las clases. La cuestión que escala por clase es si esos puestos pueden fusionarse o compartir titular: para una institución o sistema que opera dentro del alcance de Clase C, siempre se recomienda la separación plena de los cuatro puestos; para el alcance de Clase B, casi siempre debería exigirse; y para el alcance de Clase A, siempre es obligatoria. Cuando el alcance sea mixto o la clasificación incierta, aplíquese la postura más exigente que corresponda hasta que el registro sustente una menor.
