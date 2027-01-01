<!-- locale: pt -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: b527f769d2dd92470028e69b4febce9dbc6a6e5e63adc6953a281ae7e81157e9 -->
<!-- source-title: 9. Act Records and Attributable Handoffs -->
<!-- source-anchor: #9-act-records-and-attributable-handoffs -->
<!-- translation-status: AI-assisted, unreviewed -->

### 9. Registros de Ato e Transferências Atribuíveis

<a id="9-act-records-and-attributable-handoffs"></a>

<details>
<summary><strong><span style="color: #2563eb;">Rastreio</span></strong></summary>

- Antecedentes:
  - [§3](#3-four-seat-constitutional-requirement) – [§8](#8-emergency-and-urgent-action);
  - [Registro de Ato Materialmente Vinculante](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record);
  - [Ação Atribuível](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s12-attributable-action);
  - [Integridade da Atribuição](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
  - [Integridade do Registro](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s118-record-integrity).
- Aplicações posteriores: [CS-19.305 §10 ação atribuível inspecionável](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action); [S6-A §6 — regras compartilhadas de postos](subcore_06.010_constitutional_lanes.md#ci-46-shared-seat-rules); §9; [`materially_binding_act_record.schema.json`](implementation/schemas/materially_binding_act_record.schema.json) (*formato básico verificável por máquina, apoio ao processo e não segunda definição*).
- Ler com: [§5 Encaminhamento ao Assento Errado](#5-wrong-seat-routing); [S3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard).
</details>

*Em termos simples: todo ato materialmente vinculante tem um Registro do Ato que mostra o que aconteceu, quem ocupou cada assento, o que foi decidido e para onde vai uma contestação.*

Todo ato materialmente vinculante deve ter um [Registro de Ato Materialmente Vinculante](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) identificável (**Registro do Ato**). O Registro do Ato pode estar incorporado a um único registro oficial aplicável e específico do processo ou a um conjunto vinculado de registros oficiais, atribuível e preservador da integridade. Não é exigido um documento duplicado separado se o registro oficial existente ou o conjunto vinculado identificar claramente todos os elementos exigidos, preservar seus vínculos e o histórico de versões e permanecer acessível pela via oficial autorizada.

O Registro do Ato deve identificar, no mínimo:

- uma identidade estável do registro, a versão atual e os carimbos de data e hora materiais de criação e alteração;
- o ato, seu escopo material, estado e autoridade aplicável;
- o assento iniciador, seu titular e sua autoridade;
- o assento de verificar ou autorizar, seu titular, padrão aplicável, determinação, condições ou motivos materiais e momento da determinação;
- o assento de registro, seu titular, autoridade de custódia e versão inserida;
- o assento de contestação ou a via publicada para contestar, e o estado atual da contestação ou correção;
- toda delegação, recusa, substituição, combinação permitida ou desvio emergencial; e
- as evidências materiais e os vínculos entre registros, transferências, recusas, condições, objeções não resolvidas, prazos, versões substituídas e correções necessários para reconstruir o ato.

Um processo pode exigir mais do que este mínimo, como campos adicionais ou mais rigorosos para seu tipo de trabalho. Não pode omitir nem contradizer nenhum item acima, nem manter o registro em uma forma que deixe de permitir a reconstrução do ato.

As regras legítimas de privacidade, confidencialidade e segurança determinam quem pode ver o material protegido e como ele é compartilhado. Elas nunca justificam apagar o registro oficial nem torná-lo inutilizável quando uma pessoa revisora autorizada precisa dele para verificar o ato, contestá-lo, corrigi-lo ou buscar reparação.

Os logs mostram quem fez o quê, mas, por si sós, não provam que a ação foi válida. Um log, assinatura, rastreamento de modelo, lista de verificação ou atestação criada pelo ser senciente ou sistema que executa a ação tem função limitada:

- Esses materiais podem fornecer evidências ou ser vinculados ao Registro do Ato.
- Esses materiais não podem substituir uma revisão e decisão independente nem o próprio Registro do Ato oficial.
