<!-- locale: es -->
<!-- source-file-sha256: 15a7e92382b88b6159715d30894d454a258aa980001d7db48cad7407bbd0a5e0 -->
<!-- canonical-section-sha256: f47733d72db11017543471df41b00a02ff7531e2811640daa0d5b9e9b2a39e63 -->
<!-- source-title: 4.4 Temporal Integrity and Continuity Constraint -->
<!-- source-anchor: #44-temporal-integrity-and-continuity-constraint -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="44-temporal-integrity-and-continuity-constraint"></a>
#### 4.4 Restricción de integridad temporal y continuidad

*En términos sencillos: el cumplimiento debe durar. Aprobar una vez o en una etapa de la vida del sistema no basta.*

Todos los componentes deben cumplirse continuamente bajo las condiciones funcionales plenas durante el ciclo de vida del sistema.

El cumplimiento debe mantenerse a lo largo del tiempo, incluidos actualizaciones, cambios de versión, reentrenamiento, reconfiguración y cambios de contexto de despliegue.

Un sistema incumple cuando
- demuestra cumplimiento solo en un momento o bajo observación limitada;
- los cambios degradan o invalidan componentes antes satisfechos;
- el cumplimiento se fragmenta entre etapas del ciclo de vida de modo que ninguna satisface todos los componentes en condiciones plenas.
