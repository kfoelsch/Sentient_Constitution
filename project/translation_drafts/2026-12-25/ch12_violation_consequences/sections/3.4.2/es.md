<!-- locale: es -->
<!-- source-file-sha256: ee46420acf59bb3b3cabdd5f7f8c5c766ad45b2df302cd9464f498b907bdc70a -->
<!-- canonical-section-sha256: 0ee63d4902799b08dccd3ef43eebfee275b96f2810ce479dd3c6c5fc53d1c261 -->
<!-- source-title: 3.4.2 Remedy-Parity Tripwire -->
<!-- source-anchor: #342-remedy-parity-tripwire -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="342-remedy-parity-tripwire"></a>
##### 3.4.2 Umbral de paridad de reparación

*En términos sencillos: cuando la reparación o restauración se retrasa para una clase de bloqueos, los nuevos de esa clase adoptan por defecto la forma más leve y los existentes pasan a revisión.*

Los adoptantes deben publicar, para cada período y cada clase de bloqueo que administren, el número de:

- bloqueos generales emitidos;
- reparaciones iniciadas;
- reparaciones completadas;
- restauraciones decididas; y
- reevaluaciones pendientes.

Cuando el inicio de reparación o la revisión de restauración para una clase de bloqueos supera el límite máximo del tramo de [Capítulo Diecisiete §5 Resolución oportuna, tramos de materialidad y disciplina contra demoras](core_17.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline):

- los nuevos bloqueos generales de esa clase adoptan por defecto **abierto con salvaguardias** según [§3 Efecto Final sobre el Estado](core_13.000_final_effect_restoration_enforcement.md#3-final-standing-effect), salvo que el registro de integración documente un riesgo específico de daño irreversible o de seguridad que exija **bloqueado**;
- los bloqueos generales existentes de esa clase entran en reevaluación obligatoria según [§4 Restauración y Reevaluación](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment) dentro del mismo plazo del tramo; y
- el fallo de capacidad se registra como fallo de durabilidad según [§5.2 Durabilidad del sistema de reparación](core_13.000_final_effect_restoration_enforcement.md#52-remedy-system-durability) y se deriva conforme a la regla de fallo de capacidad de [Capítulo Dieciséis §6 Transferencia, consolidación y contra el autojuzgamiento — continuidad y contra la captura](core_16.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture), fuera de la familia o sistema cuya capacidad se cuestiona.
