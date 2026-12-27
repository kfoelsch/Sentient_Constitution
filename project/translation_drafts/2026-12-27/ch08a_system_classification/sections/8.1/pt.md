<!-- locale: pt -->
<!-- source-file-sha256: 793dfaff056a615cfa29887cc99f091b61a61d9cceb31a209616769c519a5359 -->
<!-- canonical-section-sha256: 53ad4937dc6a45ec942f2378b0661389b58bbd4dbf94503b711d7d68e1340464 -->
<!-- source-title: 8.1 When to Reassess a System's Class -->
<!-- source-anchor: #81-when-to-reassess-a-systems-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="81-when-to-reassess-a-systems-class"></a>
#### 8.1 Quando reavaliar a classe de um sistema

*Em termos simples: quando algo importante no sistema muda, examine novamente sua classe. Não espere pela próxima certificação.*

**A classificação do sistema** deve ser **reavaliada** sempre que mudanças materiais alterarem risco, impacto ou dependência. A reclassificação deve refletir a classificação **mais alta aplicável** nas condições atualizadas, incluindo as seguintes:

- **Mantenha-a atualizada:**
  - **Não** **mantenha** uma classificação anterior quando as condições já não a sustentarem
- **Reavalie diante de novo risco:**
  - **Reavalie** quando dinâmicas **adversariais**, potencial de uso indevido ou exposição a ameaças mudarem materialmente
  - **Reavalie** quando **resiliência, redundância ou alternativa** forem degradados ou removidos
  - **Reavalie** quando **modos de falha** (incluindo efeitos tardios ou em cascata) forem identificados ou substancialmente revistos
- **Reavalie diante do crescimento:**
  - **Reavalie** quando **escala, alcance ou adoção** aumentarem materialmente
  - **Reavalie** quando **dependência** se fortalecer, expandir ou tornar menos substituível
  - **Reavalie** quando **novos acoplamentos, interações ou agregação** introduzirem efeitos emergentes ou entre domínios

[CS-8.305 §7.5 Atualizar o registro de classificação do sistema](corpus_systems/cs_08.305_system_classification_machinery.md#75-update-the-system-classification-record) define os prazos para agir diante desses gatilhos, incluindo:

- **Prazo:** reclassificação dentro do prazo de entrada do nível correspondente
- **Antes da implantação:** reavaliação antes da implantação do sistema, quando viável
- **A cada intervalo:** a verificação da classificação a cada intervalo de certificação
- **Se for omitido:** quando não reclassificar constitui descumprimento
