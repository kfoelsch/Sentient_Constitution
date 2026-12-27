<!-- locale: es -->
<!-- source-file-sha256: 4e4f44bb10867d2365be39eac00bac5f999bd6797cc44a0121fd038e829fd7f3 -->
<!-- canonical-section-sha256: a7d3b602291f580c68f450d8723b86fd5eeaff83d81933201d283b0e3f4e56ab -->
<!-- source-title: 5.3 Checking the Result -->
<!-- source-anchor: #53-checking-the-result -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="53-checking-the-result"></a>
#### 5.3 Comprobación del resultado

Antes de certificar cualquier resultado, la oficina verifica el recuento mediante auditorías estadísticas manuales, datos abiertos del recuento y equipos de votación reforzados:

- **Auditoría tras cada votación:** antes de certificar un resultado, la oficina compara una muestra aleatoria de papeletas con el recuento mediante un método publicado de limitación del riesgo y amplía la muestra hasta alcanzar la confianza del método. Se publican la muestra, el método y los hallazgos.
- **Datos verificables por cualquiera:** la oficina publica los datos de las papeletas y del escrutinio en un formato que permita repetirlo sin revelar el voto de ningún ser sintiente, como exige el Capítulo Diecinueve §6.2 *Registros, requisitos y neutralidad del método*, en *Resultados verificables*.
- **Máquinas:** todo programa o dispositivo utilizado para registrar o contar votos debe cumplir estrictas garantías de hardware y verificación:
  - **Abierto, duradero y probado independientemente:** su diseño y código se publican para inspección, deja un rastro en papel u otro soporte duradero que cualquier ser sintiente puede inspeccionar y un revisor externo lo prueba antes de cada uso;
  - **Sin red y verificado antes y después de cada votación:** las máquinas de votación y recuento deben estar desconectadas de redes, físicamente aisladas y sin hardware inalámbrico o de red externa. Deben ejecutar instalaciones verificadas cuyo resumen criptográfico se comprueba antes de abrir las urnas y después de cerrarlas, y
  - **Arquitectura a largo plazo solo ROM:** los adoptantes deben avanzar hacia equipos de marcado y recuento de solo lectura, cuya imagen ROM, código fuente y diseño sean públicos y plenamente auditables como **Tipo O** (*Datos básicos de divulgación abierta para la supervisión pública*) conforme al [Subnúcleo 4-A §7 Clasificaciones de datos](subcore_04.010_data_types.md#7-data-classifications). Solo tendrán memoria volátil suficiente para una papeleta hasta imprimirla, sin almacenamiento persistente escribible.
