<!-- locale: es -->
<!-- source-file-sha256: ee46420acf59bb3b3cabdd5f7f8c5c766ad45b2df302cd9464f498b907bdc70a -->
<!-- canonical-section-sha256: 74a80791545a0d4dd39f8c1314fb2b2c2fa97f9106b5a631571ddc287069c63d -->
<!-- source-title: 3.4 Remedy Parity and Lock Preconditions -->
<!-- source-anchor: #34-remedy-parity-and-lock-preconditions -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="34-remedy-parity-and-lock-preconditions"></a>
#### 3.4 Paridad de reparación y condiciones previas al bloqueo

*En términos sencillos: emitir bloqueos es barato, mientras que reparar, restaurar y revisar cuesta mucho. Sin intervención, la mitad barata de este capítulo sigue funcionando y la costosa queda desatendida. Esta subsección las vincula: un bloqueo ordinario no puede aplicarse hasta que esté abierto el expediente de reparación del mismo hallazgo de infracción, y cuando la reparación o restauración de un adoptante para una clase de bloqueos se retrasa respecto de su plazo, los nuevos bloqueos ordinarios de esa clase adoptan por defecto la forma más leve y los existentes se revisan. Los bloqueos más graves están exentos para que saturar la cola de reparación no permita levantarlos.*

Esta subsección tiene cuatro partes:

- [§3.4.1 Condición previa de expediente de reparación abierto](#341-opened-remedy-precondition);
- [§3.4.2 Umbral de paridad de reparación](#342-remedy-parity-tripwire);
- [§3.4.3 Exenciones del umbral](#343-exemptions-from-the-tripwire); y
- [§3.4.4 Medición de la paridad de reparación](#344-measuring-remedy-parity).
