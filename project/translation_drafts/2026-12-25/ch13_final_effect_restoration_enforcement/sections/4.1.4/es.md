<!-- locale: es -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 Alcance de la restauración y bloqueos por persistencia de recurrencia

La restauración no es perdón automático, borrado de registros ni compensación por contribuciones. El cumplimiento parcial puede justificar un bloqueo más estrecho solo cuando la protección restante sea suficiente. La reparación completada no elimina la necesidad de prevención. Si se verifica que el mismo daño o patrón se repite tras completar la reparación, o si persiste un riesgo de repetición verificado, puede establecerse o mantenerse un bloqueo general según [§3.2 Prevención — Bloqueos Generales de Estado](core_12.000_violation_consequences.md#32-prevention--general-standing-locks) (bloqueo por persistencia de recurrencia). No es un tipo separado y debe cumplir [§4 Diseño y Aplicación de Bloqueos](core_12.000_violation_consequences.md#4-lock-design-and-enforcement). Las reglas especiales de restauración para bloqueos de Servicio de Foro, Participación de Partes Interesadas, Autoridad Institucional y Confianza Anticonstitucional prevalecen sobre esta regla general. El Bloqueo de Reforma por Disolución sigue la regla de permanencia de [§4.2 Bloqueos permanentes](#42-permanent-locks).
