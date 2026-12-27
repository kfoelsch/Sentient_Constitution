<!-- locale: es -->
<!-- source-file-sha256: 15a7e92382b88b6159715d30894d454a258aa980001d7db48cad7407bbd0a5e0 -->
<!-- canonical-section-sha256: 7eb9960c01c63723d0ae3d87f9ca6f3207a986b2f485b1651cfdd238d65a3cb6 -->
<!-- source-title: 4.3 Cross-System Interaction Integrity Constraint -->
<!-- source-anchor: #43-cross-system-interaction-integrity-constraint -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="43-cross-system-interaction-integrity-constraint"></a>
#### 4.3 Restricción de integridad de interacción entre sistemas

*En términos sencillos: un sistema se juzga junto con aquellos de los que depende y a los que afecta. Trasladar un daño a otro sistema no lo elimina.*

Los sistemas deben evaluarse como parte del sistema funcional más amplio en que operan. La evaluación incluye dependencias anteriores, efectos posteriores y vías de interacción cuando sean materialmente pertinentes. Las definiciones se aplican a los sistemas que interactúan cuando esas interacciones afectan materialmente los resultados que regulan.

Un sistema incumple cuando
- su conducta, combinada con otros sistemas, produce resultados que violan una definición aplicable;
- externaliza efectos a otros sistemas, poblaciones o entornos para preservar el cumplimiento local;
- usa límites del sistema para excluir efectos de interacción materialmente pertinentes.
