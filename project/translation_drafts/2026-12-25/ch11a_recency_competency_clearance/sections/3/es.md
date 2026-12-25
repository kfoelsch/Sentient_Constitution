<!-- locale: es -->
<!-- source-file-sha256: a65cee7fa5f3886c663598e35f2f2561e5b6ab90cadc4ed5ee58dd8c35b1412f -->
<!-- canonical-section-sha256: 21430df235f14377e105dfac7d5fe3414b3a68a07d208e7a622a2bdf4b3e67fd -->
<!-- source-title: 3. Currentness Calculation -->
<!-- source-anchor: #3-currentness-calculation -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-currentness-calculation"></a>
### 3. Cálculo de vigencia

<details>
<summary><strong><span style="color: #2563eb;">Trazabilidad</span></strong></summary>

- Anterior: [Capítulo Once §3.1 Recencia y Vigencia](core_11.000_contribution_consequences.md#31-recency-and-currentness).
- Léase con: [Subnúcleo 10-E §3 Contenido de los Registros de Estado Utilizados](subcore_10.050_integration_record_processing_order.md#3-contents-of-the-standing-records-used).

</details>

<br>

*En términos sencillos: la contribución antigua cuenta menos, su peso se reduce a la mitad cada diez años y deja de contar para la autorización después de cincuenta. El registro de integración muestra cómo se obtuvo cada peso.*

Salvo que una regla publicada más específica del rol sea más estricta y constitucionalmente válida, el peso actual del estado usa una vida media de 10 años, calculada por días completos:

`currentness weight = 2^(-days / 3652.5)`

Pesos ilustrativos por edades en años completos (los días exactos pueden variar ligeramente):

| Edad (años) | Peso de vigencia |
|---:|---:|
| 0 | 1.000 |
| 5 | 0.707 |
| 10 | 0.500 |
| 15 | 0.354 |
| 20 | 0.250 |
| 25 | 0.177 |
| 30 | 0.125 |
| 35 | 0.088 |
| 40 | 0.063 |
| 45 | 0.044 |
| 50+ | ninguno (solo histórico) |

El sistema aplica el peso a cada contribución por separado. Tras 50 años, una contribución permanece en el registro histórico pero no aporta peso de autorización actual. Los Registros de Estado actuales pueden demostrar contribución continuada o mantenida en vez de tratarla como un único hecho antiguo. Ninguna regla de recencia se aplica a una infracción sin resolver: el paso del tiempo por sí solo no la corrige, repara, sustituye ni resuelve.

Cuando se impugna una contribución o sus entradas de vigencia, el sistema debe igualmente elaborar y conservar el cálculo automático, remitir la impugnación a revisión autorizada y mantener el resultado inspeccionable. La impugnación no borra el registro histórico de contribución.

El registro de integración calculado automáticamente muestra, para cada contribución usada como entrada de vigencia:

- **Fuente y edad:**
  - qué registro de contribución y versión;
  - la base de edad o continuidad utilizada;
  - el peso de vigencia resultante;
- **Cómo se produjo:**
  - si el peso se produjo automáticamente o tras revisar la impugnación;
  - si la contribución es solo histórica a efectos de autorización; y
  - si una regla publicada más estricta específica del rol sustituyó la vida media predeterminada de 10 años para esta contribución y, en tal caso, qué regla y versión.
