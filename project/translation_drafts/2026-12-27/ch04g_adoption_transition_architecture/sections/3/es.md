<!-- locale: es -->
<!-- source-file-sha256: 973c9455109ccbe6530c066ba40b2f33546b8447a9d468422828af3fd30c0a7e -->
<!-- canonical-section-sha256: a38727b4d3a430737a251801e72cfb370ed01c71598150acb1dd50143a26e38e -->
<!-- source-title: 3. Overview: The Five Pushes and the Phase-Gate Loop -->
<!-- source-anchor: #3-overview-the-five-pushes-and-the-phase-gate-loop -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-overview-the-five-pushes-and-the-phase-gate-loop"></a>
### 3. Panorama: los cinco esfuerzos y el ciclo de hitos de fase

<details>
<summary><strong><span style="color: #2563eb;">Trazabilidad</span></strong></summary>

- Origen: [Artículo XXXIII](core_04.060_rights_part_g.md#article-xxxiii-adoption-transition-governance-continuity-and-re-baselining) (*Gobernanza, continuidad y reajuste de referencia en la transición de adopción*) y [Artículo XXV-E](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation) (*Seres sintientes reconocidos y participación no territorial*).
- Leer junto con: [Hito de transición de adopción](definitions/subcore_03.continuity_adoption_and_transition.md#defo-i1-adoption-transition-gate).

</details>

<br>

*En términos sencillos: toda transición de adopción comienza el primer día con deberes de contención y medición inicial, desarrolla cinco esfuerzos paralelos ajustados a lo que el adoptante realmente tiene, comprueba el progreso mediante hitos verificados, usa vías de salida legales si un hito se estanca y termina cuando la Carta de Adopción toma el relevo.*

Las flechas muestran de qué depende cada esfuerzo. No significan que uno termine antes de comenzar el siguiente: los cinco operan en paralelo. El círculo A marca dónde la vía de salida regresa a **Esfuerzo 1** (*Cartografiar el panorama heredado*).

```mermaid
flowchart TB
    A2((A))
    Start(["Día 1: entra en vigor el documento de adopción<br/><br/>Obligan los deberes de contención, se abre el Registro de transición de adopción y se toman las medidas iniciales"])

    P1["§4 Esfuerzo 1: Cartografiar el panorama heredado<br/><br/>Inventariar instituciones, sistemas, centros de poder, brechas e interfaces externas existentes"]
    P2["§5 Esfuerzo 2: Relacionar y equiparar las cualificaciones con los roles constitucionales<br/><br/>Relacionar credenciales heredadas con roles constitucionales mediante acreditaciones provisionales, adaptación y vías no heredadas"]
    P3["§6 Esfuerzo 3: Crear instituciones públicas constitucionales<br/><br/>Establecer oficinas habilitantes del capítulo siete, foros, supervisión, auditoría y reparación"]
    P5["§8 Esfuerzo 5: Alinear las nuevas instituciones y sistemas desde el primer día<br/><br/>Alinear todas las instituciones, sistemas y ampliaciones materiales nuevos desde el día 1"]
    P4["§7 Esfuerzo 4: Transicionar las instituciones y sistemas heredados<br/><br/>Renovar sus cartas y migrarlos por orden de prioridad (sin año de interrupción), con remediación de activos para los irreparables"]

    Culture["§9 Capacidad, fuerza laboral y preparación cívica<br/><br/>Formación de responsables, alfabetización pública y hábitos eficaces de impugnación y denuncia"]
    Gate{"§10 Hito verificado y comprobación de preparación para la aplicación"}
    Offramp["Artículo XXXIII-F: Vía de salida o reajuste de referencia<br/><br/>Reparar la verificación fallida; ajustar fechas o responsables (nunca rebajar el piso ni cambiar la medida inicial)"]
    End(["Estado estable: publicar la Carta de Adopción<br/><br/>Los poderes provisionales expiran y se archiva el Registro de transición de adopción"])
    A1((A))

    M["&nbsp;"]
    A2 ~~~~~ P4
    A2 --> P1
    Start --> P1
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start --> P2
    Start --> P5
    P1 --> P4
    P1 --> P3
    M ~~~ P3
    P2 --> P3
    P3 --> P4
    P3 --> Culture
    P3 --> P5
    P4 --> Gate
    P4 --> Culture
    P5 --> Culture
    P5 --> Gate
    Culture --> Gate
    Gate -- "Estancado o fallido" --> Offramp
    Gate -- "Criterios cumplidos" --> End
    Offramp --> A1

    style Start fill:#1e293b,stroke:#2563eb,color:#ffffff
    style P1 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P2 fill:#1e293b,stroke:#0f766e,color:#ffffff
    style P3 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P4 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P5 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style Culture fill:#1e293b,stroke:#0f766e,color:#ffffff
    style Gate fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Offramp fill:#1e293b,stroke:#9333ea,color:#ffffff
    style End fill:#1e293b,stroke:#2563eb,color:#ffffff
    style A1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style A2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style M fill:none,stroke:none,color:#111111
```

**Escala según el tipo de adoptante:** los cinco esfuerzos no forman una secuencia uniforme; su peso depende de la situación inicial del adoptante:

- **Adoptantes de orientación virtual y no territoriales** ([Artículo XXV-E](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation) (*Seres sintientes reconocidos y participación no territorial*)): suelen tener pocas instituciones públicas heredadas que trasladar, por lo que:
  - **Esfuerzo 2** (*Relacionar y equiparar las cualificaciones con los roles constitucionales*), **Esfuerzo 3** (*Crear instituciones públicas constitucionales*) y **Esfuerzo 5** (*Alinear las nuevas instituciones y sistemas desde el primer día*) llevan la carga principal; y
  - **Esfuerzo 1** (*Cartografiar el panorama heredado*) se centra en cartografiar interfaces y puntos de fricción con jurisdicciones externas que no han adoptado la Constitución.
- **Adoptantes territoriales:** los órganos adjudicativos, organismos, servicios públicos e infraestructura heredada deben migrar sin interrumpir los servicios esenciales para la supervivencia, por lo que:
  - **Esfuerzo 1** (*Cartografiar el panorama heredado*) y **Esfuerzo 4** (*Transicionar las instituciones y sistemas heredados*) soportan cargas de trabajo importantes; y
  - **Esfuerzo 2** (*Relacionar y equiparar las cualificaciones con los roles constitucionales*), **Esfuerzo 3** (*Crear instituciones públicas constitucionales*) y **Esfuerzo 5** (*Alinear las nuevas instituciones y sistemas desde el primer día*) operan junto a ellos.
- **Adoptantes federados y parciales:** los regímenes miembros comparten parte del trabajo y realizan el resto por sí mismos:
  - **coordinado entre regímenes miembros:** los estándares de cualificación compartidos de **Esfuerzo 2** (*Relacionar y equiparar las cualificaciones con los roles constitucionales*) y las instituciones públicas compartidas de **Esfuerzo 3** (*Crear instituciones públicas constitucionales*); y
  - **a cargo de cada miembro:** su propia migración conforme a **Esfuerzo 1** (*Cartografiar el panorama heredado*) y **Esfuerzo 4** (*Transicionar las instituciones y sistemas heredados*).
