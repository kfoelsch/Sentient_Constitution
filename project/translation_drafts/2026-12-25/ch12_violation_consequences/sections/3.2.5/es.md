<!-- locale: es -->
<!-- source-file-sha256: ac0333416e0971a8d6812d5ba9ec9299d4040b00f428aa20630649970c246b95 -->
<!-- canonical-section-sha256: 9f64b9fe3559ef55702c4a99188b4d92e1ba41effeadf1f0ade9e0562e410025 -->
<!-- source-title: 3.2.5 What Every Lock Must Meet -->
<!-- source-anchor: #325-what-every-lock-must-meet -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="325-what-every-lock-must-meet"></a>
##### 3.2.5 Qué debe cumplir todo bloqueo

*En términos sencillos: todo bloqueo debe ser necesario, proporcionado, auditable, impugnable, no más amplio de lo requerido y limitado en el tiempo cuando sea posible. Se vincula a un hallazgo de infracción verificado, no a identidad, condición, acusación o reputación.*

Todo bloqueo debe cumplir los requisitos de [§4 Diseño y Aplicación de Bloqueos](#4-lock-design-and-enforcement):

- [§4.1 Definición y vinculación](#41-definition-and-attachment) (*el requisito de hallazgo verificado, lo que el carácter puede y no puede hacer y los campos de vinculación*);
- [§4.2 Proporcionalidad y calibración](#42-proportionality-and-calibration) (*necesario, proporcionado, no más amplio de lo requerido y limitado en el tiempo*);
- [§4.3 Visibilidad del registro y escalamiento](#43-record-visibility-and-escalation) (*auditable e impugnable*); y
- [§4.4 Reglas especiales de infracción](#44-special-violation-rules) y [§4.5 Bloqueos especiales](#45-special-locks), expresados en los mismos campos de vinculación.

La prohibición de compensación y la visibilidad de la contribución siguen regidas por [Subnúcleo 10-B §4.4 Registros de posición vinculados y puente sin compensación](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge); este capítulo aplica esa regla al diseñar y aplicar bloqueos.
