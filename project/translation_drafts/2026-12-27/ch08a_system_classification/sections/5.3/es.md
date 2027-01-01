<!-- locale: es -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 2ad433535906111067a006578018cf317e8c9f8a0e26f66d108c7139cfcacd7f -->
<!-- source-title: 5.3 Class C: Wide-Impact, Non-Critical Systems -->
<!-- source-anchor: #53-class-c-wide-impact-non-critical-systems -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="53-class-c-wide-impact-non-critical-systems"></a>
#### 5.3 Clase C: Sistemas de impacto amplio no críticos

*En términos sencillos: el sistema llega a muchas comunidades por lo que produce o hace o por cómo coordina a otros, pero los sistemas de Clase A y B pueden funcionar sin él. Sus deberes siguen siendo plenamente exigibles, en proporción a su riesgo, impacto y dependencia.*

Los sistemas de Clase C tienen efectos amplios, pero las funciones críticas pueden continuar sin ellos. Siguen dos patrones típicos y un sistema puede encajar en ambos:

- **Fabricantes, constructores y vendedores:** afectan a muchas comunidades por lo que producen, construyen o venden y por sus obras, materiales y residuos. Son ejemplos un fabricante nacional de muebles y una empresa que construye proyectos no esenciales en una región. Los compradores normalmente pueden acudir a otro proveedor.
- **Sistemas de coordinación:** actúan mediante flujos de información, interacción económica o conducta colectiva. Son ejemplos un gran mercado y una plataforma de programación usada por muchas instituciones. Dejarlos puede ser difícil, pero quienes dependen de ellos pueden sustituirlos con tiempo y esfuerzo.

En ambos patrones, la sociedad se recupera de un fallo sin pérdida irreversible de función crítica, y el fallo suele poder contenerse localmente o quedar limitado a un sector.

**Clase C — umbral** (al menos Clase C por cualquiera de las vías)
- **Vías de riesgo** (basta cualquiera):
  - **Riesgo anual:** el LEQU anual en riesgo alcanza la banda de Clase C de [§4.1 Línea de riesgo](#41-risk-line)
  - **Riesgo sistémico:** su uso distribuido o coordinado produce [Riesgo](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) sistémico según el criterio de [§4 «sistémico» local](#cs-local-systemic-classification-language)
- **Vía de coordinación:** **influye materialmente en los resultados de coordinación** entre poblaciones o instituciones (en cualquier geografía)
- **Vía de dependencia:** poblaciones, organizaciones o sistemas mayores dependen de él de forma **amplia, duradera y difícil de reemplazar**
- **Vía de efectos amplios** (deben cumplirse ambas):
  - **Materiales:** sus efectos externos son materiales según la vía de efectos externos de [§5.4 Clase L](#54-class-l-local-limited-impact-and-non-critical-systems)
  - **Generalizados:** esos efectos materiales llegan a muchas comunidades y no son locales ni limitados. Vender o enviar unas pocas cosas lejos no basta

Cómo aplicar cada vía:

- **Vías de riesgo:**
  - **Riesgo anual:** la cifra decide por sí sola, independientemente de lo que el sistema produzca o haga
  - **Riesgo sistémico:** un sistema cuyo uso distribuido o coordinado le da capacidad de [Fallo en cascada](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) entre dominios es **al menos Clase C**, incluso si sus fallos no pudieran contenerse. Aplique la prueba de [§5.2 Clase B](#52-class-b-critical-high-dependency-systemically-significant-systems) antes de decidir Clase C
- **Vía de coordinación:** el sistema organiza, media o moldea cómo otros se coordinan, intercambian o ven información, más allá de un contexto **limitado y reemplazable**. Cuenta cualquiera de estos casos:
  - afecta la toma de decisiones, la visibilidad o los patrones de interacción **a gran escala**
  - crea normas, expectativas o dependencias compartidas de coordinación **más allá** de un contexto local limitado
  - funciona como **capa de mediación persistente** para la interacción o el intercambio entre varias partes
- **Vía de dependencia:** juzgue cómo dependen del sistema los participantes y las organizaciones y lo difícil que sería sustituirlo. No tiene que ser un requisito operativo para ellos. Si no pudieran mantener su función esencial sin él, aplique la prueba de [§5.2 Clase B](#52-class-b-critical-high-dependency-systemically-significant-systems)
- **Vía de efectos amplios:** juzgue dónde recaen los efectos, no dónde se ubica la Parte Operadora:
  - **Qué observar:** los productos, edificios o servicios en uso y las obras, materiales y residuos que los sustentan
  - **Qué cuenta como generalizado:** efectos materiales en muchas comunidades, ya sea de un sitio grande o de muchos pequeños bajo control común
  - **Qué no importa:** el sistema no necesita coordinar a nadie y los compradores pueden ser libres de acudir a otro lugar

**No es Clase C cuando:**

- el sistema es un requisito operativo para la función de Clase A/B → **B** (o **A**)
- el riesgo está por debajo de Clase C y los efectos quedan limitados o locales, sin influir materialmente en la coordinación ni crear dependencia amplia, duradera y difícil de reemplazar, como en un taller de muebles de barrio o un constructor local → **L** o inferior
