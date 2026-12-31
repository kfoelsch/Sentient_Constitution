<!-- locale: es -->
<!-- source-file-sha256: 8a9072b4a60a89a97fbfbb08a97025a600be51c9273e86d13aacab56d6529d08 -->
<!-- canonical-section-sha256: 3060b5215212e52ef17bbdc612c1f8552e8a2e97c88561c8d26efe67a91d9dba -->
<!-- source-title: 5. Type I: Personal Data -->
<!-- source-anchor: #5-type-i-personal-data -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-type-i-personal-data"></a>
### 5. Tipo I Datos personales

*En términos sencillos: el tipo I es información sobre usted, incluida su salud, identidad, actividad e historia personal. Sigue protegida aunque se quite su nombre si todavía es razonable averiguar quién es.*

**Acceso:** restringido por defecto ([Subcore 4-A §4 Bandas de acceso](subcore_04.010_data_types.md#4-access-posture-bands); [Subcore 4-A §7 Clasificaciones de datos](subcore_04.010_data_types.md#7-data-classifications)).

**Ámbitos de privacidad:**
- [Privacidad (informativa)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) — información personal y de imagen
- [Protección de datos de identidad](definitions/subcore_03.continuity_privacy_and_information.md#defc21-identity-data-protection) — inferencias vinculadas a la identidad
- [Interfaz de imagen y representación documental](definitions/subcore_03.continuity_labor_and_economic_floor.md#defc15-likeness-and-documentary-depiction-interface) y [Artículo IX-A](core_04.010_rights_part_b.md#article-ix-a-self-ownership-of-likeness-and-reputation) (*Propiedad de la propia imagen y reputación*) — imagen y voz
- [Artículo VII-A](core_04.010_rights_part_b.md#article-vii-a-self-ownership-of-body) (*Propiedad del propio cuerpo*) — registros de salud, biométricos y vinculados al sustrato
- [Artículo IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*Derechos sobre datos experienciales y derivados*) — datos propios derivados de interacciones
- [Límite de vigilancia](definitions/subcore_03.continuity_privacy_and_information.md#defc24-surveillance-boundary) — registro, monitoreo y seguimiento de actividad de sintientes

**Definición:** información sobre un sintiente identificado o razonablemente identificable, incluso fallecido, e información que pueda vincularse razonablemente a él sola o junto con otra información razonablemente disponible. Incluye información personal, relacional, conductual, sanitaria, financiera, de identidad, atribución y participación, e inferencias sobre un sintiente. Un seudónimo, la eliminación del nombre, la publicación previa o el cambio de titular no ponen fin al tratamiento de tipo I mientras sea razonablemente posible reidentificarlo. El material de identidad y verificación de los ejemplos, como credenciales, claves, firmas e identificadores, es **también tipo K** cuando cumple una función de identificación o autenticación ([§6 Tipo K](#6-type-k-key--identity-and-verification-data)). Incluye

- **Credenciales e identificadores**
  - **credenciales de identidad, claves, firmas** o mecanismos equivalentes de verificación
  - **identificadores** persistentes o contextuales, incluidos **identificadores persistentes de dispositivos y publicidad** que distinguen a un sintiente entre contextos
- **Contacto e identidad de sistema**
  - **datos de contacto y ubicación:** residencia y otras direcciones físicas, teléfonos, correos personales y, para un sintiente sin dirección física, los nombres de usuario y direcciones de red que permiten contactarlo
  - **identificadores de sistema** que vinculan acciones a un sintiente identificado o razonablemente identificable
  - **seudónimos persistentes** cuando funcionan como identidad en un contexto de salud o bienestar
- **Autoría y participación**
  - registros de **autoría, propiedad y atribución de acciones**, incluidos la autoría y la cadena de titularidad de registros de concesión para obras de **tipo U** y **tipo T** ([Subcore 4-E §8.4 El registro de concesión](subcore_04.050_data_types_creative_works_and_grants.md#84-the-grant-record))
  - registros de **participación y consentimiento sensibles a la identidad**, cuando el propio registro oficial establece, verifica o vincula una identidad
- **Información sanitaria y financiera**
  - registros **personales de salud, clínicos, de bienestar y genómicos** cuando identifican a un sintiente, incluidos perfiles de alergias, dieta y medicación
  - **mediciones biométricas o de salud vinculadas al sustrato** bajo la misma prueba de identificación
  - las mismas categorías **vinculadas a la salud** cuando los datos son atribuibles a una identidad verificable
  - registros **financieros sensibles o privados similares** cuando identifican a un sintiente

**Las historias personales incluyen registros de sucesos e historias individuales sobre un sintiente identificado o razonablemente identificable, entre ellos**

- transacciones y transferencias, compras y pagos, actividad de navegación, búsqueda, lectura, visualización y escucha
- ubicación, movimiento, listas de contactos, grafos sociales, metadatos de comunicación e interacción, acceso a sistemas y uso de dispositivos y aplicaciones
- participación y consentimiento, incluidos recibos de consentimiento y revocaciones, e inferencias, puntuaciones, clasificaciones y segmentos de audiencia

**Un mínimo común de datos personales.** Todo dato de tipo I sigue la regla de transferencia posterior del [Subcore 4-A §4.6 Transferencia posterior de datos personales de tipo I](subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data). Su mínimo contra venta e intermediación se aplica a identidad, salud, finanzas, participación, actividad u otro asunto personal. La disponibilidad pública no elimina la privacidad ni autoriza la intermediación. La atribución exigida, la supervisión pública, la divulgación para coordinar la supervivencia, la auditoría y los sustitutos lícitos siguen sujetos a sus propias reglas constitucionales y al proceso de resolución de conflictos aplicable.

**Salvaguardias de historias personales.** Los sistemas que las guardan deben
- **Finalidad y acceso**
  - recogerlas y usarlas solo en el mínimo necesario para una finalidad específica, definida y legítima, sin exceder la original. Ampliar el uso requiere reclasificación y el consentimiento exigido o una excepción justificada, salvo cuando lo autorice [Subcore 4-A §4.6.4 Biografía y uso histórico](subcore_04.010_data_types.md#464-biography-and-historical-use)
  - exigir consentimiento conforme al [estándar común de integridad del consentimiento](subcore_04.010_data_types.md#44-shared-consent-integrity), o excepción justificada bajo **CJS-3.125 §12** (*términos de carga de justificación y restricciones*), para usos ajenos a la necesidad operativa esencial, salvo las vías biográficas e históricas del [Subcore 4-A §4.6.4 Biografía y uso histórico](subcore_04.010_data_types.md#464-biography-and-historical-use)
  - dar a los sintientes acceso, cuando sea viable, a sus datos de participación, intercambio y actividad, sus fines y las inferencias o clasificaciones materiales que afecten sus derechos, posición u oportunidades
- **Retención y protección**
  - conservar la información solo mientras sea necesaria para el fin justificado. No guardar historiales conductuales detallados más allá de lo justificado por finalidad, seguridad, auditoría o necesidad de interesados. Revisarlos periódicamente para borrado, agregación o desidentificación y ajustar la retención al impacto, disputas, auditoría, reversibilidad y riesgo de vigilancia
  - no usarlos para crear perfiles conductuales ocultos o coercitivos, incluidas puntuaciones sociales opacas, manipulación predictiva o trato diferencial que no sea transparente, impugnable y conforme a la Constitución. Tampoco para ventajas informativas materiales que impidan comprender, impugnar o responder, ni para inferir, aproximar o reconstruir datos tipo N sin cumplir sus requisitos
  - no exponer, combinar ni retener historias de forma que permita reconstruir latentemente datos tipo N o datos tipo I adicionales. Aplicar las obligaciones más protectoras cuando agregación, análisis o vinculación permita reconstruir o aproximar más allá del alcance original
  - no usar flujos externos, de contratistas, socios extranjeros o paralelos para eludir límites aplicables a la recopilación, vinculación o análisis directos

**Solapamiento con tipo N:** cuando los datos vinculados a la salud permiten materialmente reconstruir o inferir estados cognitivos o emocionales internos, deben cumplir también los requisitos del **tipo N**, aplicando las obligaciones más protectoras.

**Seudonimia e identidad contextual:** siempre se permiten la participación seudónima, las identidades específicas de contexto y la separación de identidades entre sistemas o contextos cuando sean compatibles con la rendición de cuentas y la prevención de daños materiales.

**Puntos de contacto públicos y privados:** un sintiente puede mantener uno o más puntos de contacto públicos y otros privados separados. El sistema debe permitirlo. No puede exigir revelar un contacto privado ni vincularlo a uno público más allá de lo estrictamente necesario para el servicio. No puede usar un contacto dado para un fin para localizar, asociar o identificar al sintiente en otro contexto. Un contacto público no autoriza compilarlo con otros datos sobre él. Esta práctica protege al sintiente frente a actores que la regla de transferencia posterior no alcanza (véanse los límites en [Subcore 4-A §4.6 Transferencia posterior de datos personales de tipo I](subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data)).

**Divulgación:** **alta restricción** bajo la banda **restringido por defecto** ([Subcore 4-A §4 Bandas de acceso](subcore_04.010_data_types.md#4-access-posture-bands)).
- Ningún sistema puede exigir identidad **global, persistente o unificada** en todos los contextos sin **necesidad justificada** conforme a **CJS-3.125 §12** (*términos de carga de justificación y restricciones*).
