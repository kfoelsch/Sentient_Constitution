<!-- locale: es -->
<!-- source-file-sha256: 3ca93385c98973ad0937b9f3687c546ba3b1fc7f99528dd5be9e2054ba65b239 -->
<!-- canonical-section-sha256: 3d9323847c78b6c8bcccffded4d11b5b4930408983dd7d2f0c859621f415249a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 Secuencia de controversias

<a id="dispute-sequencing"></a>
Dentro de un sistema, institución o ámbito de decisión ya autorizado, una controversia ordinaria sigue dos pasos:

- Primero usa la vía publicada de [Participación en el sistema por las partes interesadas](definitions/subcore_03.participation_collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight) para impugnaciones y debido proceso.
- Este capítulo remite el asunto al foro adecuado según su interés primario, conforme a la **sección 4**, cuando esa vía:
  - deja el resultado aún impugnado;
  - no existe;
  - ha sido capturada; o
  - no puede otorgar lícitamente la reparación necesaria.

Tres reglas impiden que esta secuencia se convierta en demora:

- Los foros de **Integridad**, **Dominios de Foro Técnico**, **Medio Ambiente** y **Constitucionales** dirigen por defecto cuando su ámbito es el interés primario. Es el orden normal y no una excepción a la secuencia.
- Un proceso interno inconcluso, la etiqueta de «agotamiento» o la afirmación de que falta revisión interna no deben demorar esas direcciones, desplazar su decisión de fondo ni agotar los plazos del **artículo XXX-C** (*Resolución oportuna y piso contra la demora*).
- El acceso directo permanece abierto cuando esperar pondría en peligro materialmente derechos, pruebas, independencia o una vía práctica para restaurar lo perdido.

```mermaid
flowchart TB
  dispute[Controversia ordinaria en un sistema ya autorizado]
  challengePath[["Vía publicada de impugnación de participación de las partes interesadas<br/><br/>Fuera de este capítulo"]]
  stillOpen["Sigue impugnada, ausente, capturada o no puede conceder reparación"]
  route[El Capítulo Quince encamina según el interés principal]
  lead["Familia principal: Sintiente, Técnica, Institucional, Ambiental, de Integridad o Constitucional"]
  direct["Acceso directo si la demora pone en peligro derechos, pruebas, independencia o restitución"]
  dispute -.-> challengePath
  challengePath -.-> stillOpen
  stillOpen --> route
  route --> lead
  dispute --> direct
  direct --> route
  style dispute fill:#1e293b,stroke:#64748b,color:#ffffff
  style challengePath fill:#1e293b,stroke:#0f766e,color:#ffffff
  style stillOpen fill:#1e293b,stroke:#ea580c,color:#ffffff
  style route fill:#1e293b,stroke:#ea580c,color:#ffffff
  style lead fill:#1e293b,stroke:#ea580c,color:#ffffff
  style direct fill:#1e293b,stroke:#ea580c,color:#ffffff
```
