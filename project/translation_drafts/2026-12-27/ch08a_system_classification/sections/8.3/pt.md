<!-- locale: pt -->
<!-- source-file-sha256: 793dfaff056a615cfa29887cc99f091b61a61d9cceb31a209616769c519a5359 -->
<!-- canonical-section-sha256: b70dc8cb33d775b5a369c5cf30452413c8a1d89b112630d4efeffa1c90996c45 -->
<!-- source-title: 8.3 Moving to a Higher System Class -->
<!-- source-anchor: #83-moving-to-a-higher-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="83-moving-to-a-higher-system-class"></a>
#### 8.3 Passagem a uma classe de sistema superior

*Em termos simples: um sistema é testado da mesma forma toda vez. Quando os fatos mudam, repita os mesmos testes.*

Um sistema sobe quando passa a atender ao teste de uma classe superior. Nenhum teste separado se aplica à subida:

- **Primeiro o risco:** um sistema cujo LEQU anual em risco atingir uma faixa superior da [§4.1 Linha de risco](#41-risk-line) é pelo menos dessa classe.
- **Depois, todos os demais testes:** [§5 Testes de classe do sistema](#5-the-system-class-tests) também lista os sinais que exigem nova análise da classe. Um sistema pode subir mais de uma classe de uma vez.
- **O uso hostil conta:**
  - **O que abrange:** uso adversarial, exploração estratégica e uso indevido coordenado
  - **Quando conta:** quando aumenta materialmente risco, impacto ou dependência
  - **Como é avaliado:** segundo [§3.6 Dinâmicas adversariais e estratégicas](#36-adversarial-and-strategic-dynamics)
