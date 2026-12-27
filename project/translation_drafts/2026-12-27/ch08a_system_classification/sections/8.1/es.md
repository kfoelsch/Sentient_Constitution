<!-- locale: es -->
<!-- source-file-sha256: 793dfaff056a615cfa29887cc99f091b61a61d9cceb31a209616769c519a5359 -->
<!-- canonical-section-sha256: 53ad4937dc6a45ec942f2378b0661389b58bbd4dbf94503b711d7d68e1340464 -->
<!-- source-title: 8.1 When to Reassess a System's Class -->
<!-- source-anchor: #81-when-to-reassess-a-systems-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="81-when-to-reassess-a-systems-class"></a>
#### 8.1 Cuándo reevaluar la clase de un sistema

*En términos sencillos: cuando cambia algo importante del sistema, revise de nuevo su clase. No espere a la siguiente certificación.*

**La clasificación del sistema** debe **reevaluarse** cuando cambios materiales alteren el riesgo, el impacto o la dependencia. La reclasificación debe reflejar la clasificación **más alta aplicable** en las condiciones actualizadas, incluidas las siguientes:

- **Manténgala actualizada:**
  - **No** **conserve** una clasificación anterior si las condiciones ya no la sustentan
- **Reevalúe ante nuevos riesgos:**
  - **Reevalúe** cuando las dinámicas **adversariales**, el potencial de uso indebido o la exposición a amenazas cambien materialmente
  - **Reevalúe** cuando **resiliencia, redundancia o recurso alternativo** se deterioren o eliminen
  - **Reevalúe** cuando **modos de fallo** (incluidos los efectos tardíos o en cascada) se identifiquen por primera vez o se revisen sustancialmente
- **Reevalúe ante el crecimiento:**
  - **Reevalúe** cuando **escala, alcance o adopción** aumenten materialmente
  - **Reevalúe** cuando **dependencia** se fortalezca, amplíe o sea menos sustituible
  - **Reevalúe** cuando **nuevos acoplamientos, interacciones o agregación** introduzcan efectos emergentes o entre dominios

[CS-8.305 §7.5 Actualizar el registro de clasificación del sistema](corpus_systems/cs_08.305_system_classification_machinery.md#75-update-the-system-classification-record) fija los plazos para actuar ante estos desencadenantes, incluidos:

- **Plazo:** reclasificación dentro del plazo de recepción del nivel correspondiente
- **Antes del despliegue:** reevaluación antes del despliegue del sistema, cuando sea viable
- **En cada intervalo:** la comprobación de clasificación en cada intervalo de certificación
- **Si se omite:** cuándo no reclasificar constituye incumplimiento
