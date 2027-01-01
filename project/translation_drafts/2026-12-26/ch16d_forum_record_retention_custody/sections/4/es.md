<!-- locale: es -->
<!-- source-file-sha256: 4a8b781052139268744320ec52e14c581b1bd7b5beac53d49d53df1ebf83d2c9 -->
<!-- canonical-section-sha256: 2c9668b1b0b91a53ea557eb4dcea39ca0160a2fc8aba59178b764c9d71e1b108 -->
<!-- source-title: 4. Retention Classes and Physical Backup -->
<!-- source-anchor: #4-retention-classes-and-physical-backup -->
<!-- translation-status: AI-assisted, unreviewed -->

### 4. Clases de retención y respaldo físico


*En términos sencillos: cada entrada se etiqueta rutinaria o no rutinaria al crearse. Al cerrar el asunto, cada entrada no rutinaria recibe respaldo físico desconectado y separado de los sistemas del foro; las más críticas se guardan en varias regiones.*

El sistema etiqueta cada entrada del Registro de Caso de Foro con una clase de retención al crearla, según exige el campo de **clase de retención** de **CF-15.465 §4** (*Campos obligatorios*). La clase se fija por regla, sin elección del funcionario, conforme a [Capítulo Dos §15.5 Automatización](core_02.040_stewardship_capacity_principles.md#155-automation). Puede elevarse y nunca reducirse, y cada cambio se registra.

**Rutinaria.** Una entrada es rutinaria solo si perderla no cambiaría derechos, reparación ni capacidad de impugnar o auditar de nadie, y el foro puede reconstruirla íntegramente desde otras entradas preservadas. Ejemplos son acuses, avisos de programación y recordatorios, alertas de estado y registros duplicados de encaminamiento.

**No rutinaria.** Toda otra entrada es no rutinaria y la duda se resuelve como no rutinaria. Sea cual sea el nivel, son no rutinarias:

- una decisión, orden o registro motivado que termine o configure el fondo de un asunto;
- un asunto que abra o corrija un [Registro de trayectoria](definitions/subcore_03.accountability_standing.md#defa312-standing-record), o confirme, corrija o revoque un Registro de Certificación de Sistema o Institucional;
- una entrada del Registro de Caso de Foro con alcance vinculante o de precedente más allá de las partes, como una pregunta para decisión, fallo constitucional, decisión de alineación o reparación de clase o estructural;
- una orden urgente, provisional, de retención o restrictiva, y todo asunto que afecte libertad, seguridad o pérdida irreversible, incluidos Riesgo Existencial y Capacidad de Recuperación Ecológica;
- asuntos de pruebas restringidas y entradas sobre sentientes protegidos;
- asuntos de integridad: captura, falla de recusación, respaldo, captura de familia, activación de continuidad y falla de capacidad;
- registros de adjudicación del estatus de sentiencia;
- registros hechos en papel o fuera de línea durante operación degradada conforme a **CF-15.465 §7** (*Publicación, retención y conciliación*); y
- una entrada que registre una resolución o cierre anterior mientras siga pendiente impugnación, apelación o revisión secundaria; el asunto solo cierra para respaldo físico con resolución final sin revisión pendiente.

**Respaldo físico.** Es una copia duradera fuera de línea y separada de los sistemas del foro, en papel o medio de escritura única desconectado, fuera del alcance de captura, interrupción o ransomware.
- **Cuándo:** al cierre, resolución final sin revisión pendiente, el sistema hace un respaldo físico de cada entrada no rutinaria. Nadie lo solicita por separado. Si se reabre el asunto, las nuevas entradas se respaldan al cierre siguiente.
- **Copia anticipada:** si los sistemas digitales fallan o se activa continuidad bajo **CF-15.450** (*Continuidad de foros*) antes del cierre, las entradas no rutinarias existentes se respaldan de inmediato.
- **Vínculo digital:** cada respaldo físico lleva un hash que lo vincula a la entrada digital y su restauración se prueba en los ejercicios de **CF-15.450 §10** (*Ejercicios y pruebas*).
- **Custodia:** la parte pública va a [Biblioteca Constitucional](definitions/subcore_03.accountability_forums_and_routing.md#defa22-constitutional-library) y la restringida a [Archivo Constitucional](definitions/subcore_03.accountability_forums_and_routing.md#defa21-constitutional-archive), según [§5 Biblioteca Constitucional y Archivo Constitucional](#5-constitutional-library-and-constitutional-archive).
- **Al trasladarse:** la clase de retención acompaña al Registro de Caso de Foro en una transferencia conforme a **CF-15.415 §12** (*Procedimiento de transferencia*), y el asunto cierra una vez en su último foro principal.

**Registros Esenciales.** Los siguientes son [Registros esenciales](definitions/subcore_03.accountability_forums_and_routing.md#defa24-essential-record) porque el orden constitucional no podría reconstruirse sin ellos:

- fallos constitucionales y doctrina general, incluidas decisiones de alineación que fijan doctrina y preguntas para decisión resueltas por foros **Constitucionales**;
- decisiones de foro que confirmen, corrijan o revoquen un Registro de Certificación de Sistema o Institucional;
- registros de adjudicación del estatus de sentiencia y decisiones sobre Riesgo Existencial;
- registros de captura, activación de continuidad, restauración y conciliación;
- registros e índices de la Biblioteca y el Archivo Constitucionales, incluidos los hashes que vinculan cada respaldo físico a su entrada digital;
- cada [Registro de colisión constitucional](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i3-constitutional-collision-record), incluidos sus elementos y enlaces obligatorios, conservando los límites de acceso aplicables;
- registros de adopción en su cadena y registros de custodia exigidos por [Capítulo Veintitrés §3.2 Cadena de custodia](core_22.000_incorporation.md#32-custody-chain);
- cada [Registro de trayectoria](definitions/subcore_03.accountability_standing.md#defa312-standing-record) en posición 5 o superior del Eje de Contribución o de Violación, cuyo respaldo físico sigue [Subnúcleo 10-B §8.5 Respaldo físico y copias certificadas](subcore_10.020_standing_assessment.md#85-physical-backup-and-certified-copies); y
- cada registro de influencia mayor de la Oficina de Divulgación Pública conforme a [Subnúcleo 7-I §7.2 Registro de la persona de gran influencia](subcore_07.090_public_disclosure_office.md#72-the-major-influencer-record); y
- cada registro de acto de poderes excepcionales exigido por [Artículo XXVI-D](core_04.040_rights_part_e.md#article-xxvi-d-act-records-for-exceptional-powers) (*Registros de actos para poderes excepcionales*), conservando límites aplicables de secreto y acceso.

El respaldo físico de un Registro Esencial se guarda en al menos tres lugares separados en distintas regiones con distintos custodios, de modo que ningún desastre, incautación, orden legal o captura alcance todas las copias. Si hay varios adoptantes, se les anima a guardar más copias mediante intercambio de copias selladas, conservando cada intercambio los límites de acceso del original.
