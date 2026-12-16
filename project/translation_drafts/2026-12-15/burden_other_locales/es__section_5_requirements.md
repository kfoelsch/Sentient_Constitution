<!-- Current §5 requirements. Historical formal conditions adapted to current structure; compare evaluation terminology with this Subcore. Charter scope is in the separate §5 charter draft. AI-assisted, unreviewed. -->

**Los sistemas deben:**
- Dar acceso suficiente para comprobar el mapa
  - proveer **observabilidad, instrumentación y acceso** suficientes a componentes, datos e interacciones para satisfacer por completo la **sección 4** — para partes autorizadas o afectadas de forma apropiada, con métodos, recursos y condiciones de acceso proporcionados
  - proveer acceso dentro de plazos que preserven la capacidad de detectar, impugnar y responder al incumplimiento
  - estructurar la información de modo que sea completa y usable para la verificación — no oscurecida mediante fragmentación, agregación o ruido
- Tratar las lagunas de acceso como fallas
  - tratar como incumplimiento el fallo de observar, medir o verificar cualquier parte O/M/A/C materialmente pertinente bajo las condiciones de evaluación de este Subcore
  - tratar las limitaciones provenientes del diseño del sistema, la opacidad arquitectónica, las dependencias externas o los componentes de terceros como **fallas de diseño** que deben abordarse mediante modificación, restricción o exclusión; sin exención de este requisito
  - tratar las partes afectadas de la definición y cualquier pretensión de cumplimiento dependiente como **incumplidoras** donde no pueda lograrse el trazado completo

**Los sistemas no deben:**
- Construir o excusar obstáculos a la comprobación
- Dificultar la comprobación independiente en la práctica
  - apoyarse en componentes o dependencias que impidan satisfacer este requisito bajo condiciones **razonablemente previsibles**
  - imponer costo, complejidad, demora, restricciones de acceso o condiciones informativas que menoscaben de forma material la verificación independiente
  - apoyarse en verificabilidad **teórica** donde la verificación **práctica** no sea alcanzable bajo condiciones razonablemente previsibles; si la verificación es técnicamente posible pero no prácticamente alcanzable, las pretensiones de cumplimiento son incumplidoras
  - exigir dependencia del sistema o del actor que afirma el cumplimiento más allá de lo estrictamente necesario
