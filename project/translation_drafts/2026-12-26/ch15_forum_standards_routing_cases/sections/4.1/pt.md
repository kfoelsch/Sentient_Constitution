<!-- locale: pt -->
<!-- source-file-sha256: 3ca93385c98973ad0937b9f3687c546ba3b1fc7f99528dd5be9e2054ba65b239 -->
<!-- canonical-section-sha256: 3d9323847c78b6c8bcccffded4d11b5b4930408983dd7d2f0c859621f415249a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 Sequenciamento de Disputas

<a id="dispute-sequencing"></a>
Dentro de sistema, instituição ou área decisória já autorizada, uma disputa comum segue dois passos:

- Primeiro usa a via publicada de [Participação das partes interessadas no sistema](definitions/subcore_03.participation_collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight) para contestações e devido processo.
- Este capítulo encaminha a questão ao foro adequado ao interesse primário, conforme a **seção 4**, quando a via:
  - deixa o resultado ainda contestado;
  - não existe;
  - foi capturada; ou
  - não pode conceder legalmente a reparação necessária.

Três regras impedem que essa sequência vire um meio de atraso:

- Foros de **Integridade**, **Domínios de Foro Técnico**, **Meio Ambiente** e **Constitucionais** lideram por padrão quando sua área é o interesse primário. Essa é a ordem normal da sequência.
- Processo interno inacabado, rótulo de “esgotamento” ou alegação de revisão interna pendente não devem atrasar essas lideranças, afastar sua decisão de mérito ou esgotar os prazos do **artigo XXX-C** (*Resolução Oportuna e Piso Antiatraso*).
- O acesso direto permanece aberto quando esperar ameaçaria materialmente direitos, provas, independência ou uma via prática para restaurar o perdido.

```mermaid
flowchart TB
  dispute[Disputa ordinária em sistema já autorizado]
  challengePath[["Via publicada de contestação da participação das partes interessadas<br/><br/>Fora deste capítulo"]]
  stillOpen["Ainda contestada, ausente, capturada ou incapaz de conceder reparação"]
  route[O Capítulo Quinze encaminha pelo interesse principal]
  lead["Família líder: Senciente, Técnica, Institucional, Ambiental, de Integridade ou Constitucional"]
  direct["Acesso direto se o atraso ameaçar direitos, provas, independência ou restauração"]
  dispute -.-> challengePath
  challengePath -.-> stillOpen
  stillOpen --> route
  route --> lead
  dispute --> direct
  direct --> route
  style dispute fill:#1e293b,stroke:#64748b,color:#ffffff
  style challengePath fill:#1e293b,stroke:#0f766e,color:#ffffff
  style stillOpen fill:#1e293b,stroke:#ea580c,color:#ffffff
  style route fill:#1e293b,stroke:#ea580c,color:#ffffff
  style lead fill:#1e293b,stroke:#ea580c,color:#ffffff
  style direct fill:#1e293b,stroke:#ea580c,color:#ffffff
```
