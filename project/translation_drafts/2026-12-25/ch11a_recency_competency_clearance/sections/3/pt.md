<!-- locale: pt -->
<!-- source-file-sha256: 9ffb8721f5749e24001a2a2d6a1cfe664ff0c7f0f5e081d97b2040032968904e -->
<!-- canonical-section-sha256: 7263c7be0738b15f0c576235b210f619ab7e9819d3a97882884f61903cf7e1d8 -->
<!-- source-title: 3. Currentness Calculation -->
<!-- source-anchor: #3-currentness-calculation -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-currentness-calculation"></a>
### 3. Cálculo de atualidade

<details>
<summary><strong><span style="color: #2563eb;">Rastreabilidade</span></strong></summary>

- A montante: [Capítulo Onze §3.1 Recência e Atualidade](core_11.000_contribution_consequences.md#31-recency-and-currentness).
- Leia com: [Subnúcleo 10-E §3 Conteúdo dos Registros de Estado Usados](subcore_10.050_integration_record_processing_order.md#3-contents-of-the-standing-records-used).

</details>

<br>

*Em termos simples: contribuição antiga conta menos, seu peso cai pela metade a cada dez anos e deixa de contar para autorização após cinquenta. O registro de integração mostra como se obteve cada peso.*

Salvo regra publicada mais específica do papel, mais estrita e constitucionalmente válida, o peso atual do estado usa meia-vida de 10 anos, calculada por dias inteiros:

`currentness weight = 2^(-days / 3652.5)`

Pesos ilustrativos por idades em anos inteiros (a contagem exata de dias pode variar ligeiramente):

| Idade (anos) | Peso de atualidade |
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
| 50+ | nenhum (apenas histórico) |

O sistema aplica o peso a cada contribuição separadamente. Após 50 anos, a contribuição permanece no registro histórico sem fornecer peso de autorização atual. Registros de Estado atuais podem demonstrar contribuição contínua ou mantida, em vez de tratá-la como um único evento antigo. Nenhuma regra de recência se aplica a violação não resolvida: o tempo sozinho não a corrige, repara, substitui ou resolve.

Quando uma contribuição ou suas entradas de atualidade são contestadas, o sistema ainda deve montar e preservar o cálculo automático, encaminhar a contestação à revisão autorizada e manter o resultado inspecionável. A contestação não apaga o registro histórico de contribuição.

O registro de integração calculado automaticamente mostra, para cada contribuição usada como entrada de atualidade:

- **Fonte e idade:**
  - qual registro de contribuição e versão;
  - a base de idade ou continuidade usada;
  - o peso de atualidade resultante;
- **Como foi produzido:**
  - se o peso foi produzido automaticamente ou após revisão da contestação;
  - se a contribuição é apenas histórica para fins de autorização; e
  - se regra publicada mais estrita específica do papel substituiu a meia-vida padrão de 10 anos para esta contribuição e, em caso afirmativo, qual regra e versão.
