<!-- locale: es -->
<!-- source-file-sha256: bde5db681920aaca21d226d9d9b315135c86362917f340e4e5f65be33d66c127 -->
<!-- canonical-section-sha256: 176a1d2f97a6817b851e4f14cf068daa3151f3bcff4a6cc8aa91add6be9164a7 -->
<!-- source-title: 3. Trade-Offs Between Classes -->
<!-- source-anchor: #3-trade-offs-between-classes -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-trade-offs-between-classes"></a>
### 3. Compensaciones entre clases
<details>
<summary><strong><span style="color: #2563eb;">Trazabilidad</span></strong></summary>

- Referencia anterior: [Capítulo Veintiuno §3 Piso de no regresión](core_21.000_non_regression.md#3-non-regression-floor).
- Leer con: [Minoría](definitions/community_and_fairness.md#defp-i7-minority).

</details>

<br>

*En términos sencillos: si un cambio ayuda a un grupo y perjudica a otro, se favorece por defecto a la minoría y ningún grupo puede quedar bajo el mínimo.*

Un cambio que fortalece una protección para una clase cubierta y la debilita para otra se juzga clase por clase:

- **Primero los mínimos:** ningún cambio puede llevar a clase alguna bajo el mínimo que una protección en [Capítulo Veintiuno §3 Piso de no regresión](core_21.000_non_regression.md#3-non-regression-floor) garantiza a cada ser sintiente. Eso es un debilitamiento material para esa clase, sea cual sea el efecto en otra.
- **Preferencia por defecto a la minoría:** sobre esos mínimos, el cambio falla si debilita la protección de la clase minoritaria para fortalecer la de otra. Esta regla no lo invalida si debilita a una clase no minoritaria para fortalecer a la minoría.
- **Quién es la minoría:** [Minoría](definitions/community_and_fairness.md#defp-i7-minority) la define como la clase con menos poder de mercado o institucional. Se presume que incluye grupos afectados por dependencia, de alto riesgo y definidos por una Característica Protegida que sufran desventaja en el asunto. En otro caso es la clase menor, según efectos reales y no etiquetas.
- **Superar la regla por defecto:** solo cabe si la decisión publicada muestra que la minoría conserva el núcleo de la protección y no queda materialmente peor. El proponente debe nombrar las clases de cada lado en la justificación exigida por [Capítulo Veintidós §5 Carga de justificación y trazabilidad pública](core_22.000_amendment_ratification.md#5-burden-of-justification-and-public-traceability), y el **Foro Constitucional** decide según §4 (*Quién decide*).

<a id="4-who-decides"></a>
