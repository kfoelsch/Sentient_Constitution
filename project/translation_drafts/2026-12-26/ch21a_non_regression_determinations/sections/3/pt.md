<!-- locale: pt -->
<!-- source-file-sha256: bde5db681920aaca21d226d9d9b315135c86362917f340e4e5f65be33d66c127 -->
<!-- canonical-section-sha256: 176a1d2f97a6817b851e4f14cf068daa3151f3bcff4a6cc8aa91add6be9164a7 -->
<!-- source-title: 3. Trade-Offs Between Classes -->
<!-- source-anchor: #3-trade-offs-between-classes -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-trade-offs-between-classes"></a>
### 3. Compensações entre classes
<details>
<summary><strong><span style="color: #2563eb;">Rastreio</span></strong></summary>

- A montante: [Capítulo Vinte e Um §3 Piso de Não Regressão](core_21.000_non_regression.md#3-non-regression-floor).
- Ler com: [Minoria](definitions/community_and_fairness.md#defp-i7-minority).

</details>

<br>

*Em termos simples: se uma mudança ajuda um grupo e custa a outro, a minoria é favorecida por padrão e nenhum grupo pode ficar abaixo do mínimo.*

Uma mudança que fortalece a proteção de uma classe abrangida e enfraquece a de outra é julgada classe por classe:

- **Mínimos primeiro:** uma mudança nunca pode levar qualquer classe abaixo do mínimo garantido a cada ser senciente por uma proteção em [Capítulo Vinte e Um §3 Piso de Não Regressão](core_21.000_non_regression.md#3-non-regression-floor). Isso é enfraquecimento material para essa classe, independentemente do efeito sobre outra.
- **Minoria favorecida por padrão:** acima desses mínimos, a mudança falha se enfraquece a proteção da minoria para fortalecer a de outra classe. Não falha por esta regra se enfraquece uma classe que não é a minoria para fortalecer a minoria.
- **Quem é a minoria:** [Minoria](definitions/community_and_fairness.md#defp-i7-minority) a define como a classe com menor poder de mercado ou institucional, presumindo incluídos grupos afetados por dependência e de alto risco e grupos definidos por Característica Protegida e sujeitos a desvantagem na questão. Nos demais casos, é a classe menor, julgada pelos efeitos reais e não pelos rótulos.
- **Superação da regra:** só se pode afastar a regra quando a decisão publicada mostra que a classe minoritária mantém o núcleo da proteção e não fica materialmente pior. O proponente deve nomear as classes de cada lado na justificação exigida por [Capítulo Vinte e Dois §5 Ônus da Justificação e Rastreabilidade Pública](core_22.000_amendment_ratification.md#5-burden-of-justification-and-public-traceability), e o **Fórum Constitucional** decide segundo §4 (*Quem Decide*).

<a id="4-who-decides"></a>
