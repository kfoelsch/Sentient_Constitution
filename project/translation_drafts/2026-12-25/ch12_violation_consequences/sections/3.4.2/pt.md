<!-- locale: pt -->
<!-- source-file-sha256: ee46420acf59bb3b3cabdd5f7f8c5c766ad45b2df302cd9464f498b907bdc70a -->
<!-- canonical-section-sha256: 0ee63d4902799b08dccd3ef43eebfee275b96f2810ce479dd3c6c5fc53d1c261 -->
<!-- source-title: 3.4.2 Remedy-Parity Tripwire -->
<!-- source-anchor: #342-remedy-parity-tripwire -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="342-remedy-parity-tripwire"></a>
##### 3.4.2 Gatilho de paridade de reparação

*Em termos simples: quando a reparação ou restauração se atrasa para uma classe de bloqueios, os novos dessa classe assumem por padrão a forma mais leve e os existentes passam por revisão.*

Os adotantes devem publicar, para cada período e cada classe de bloqueios que administram, o número de:

- bloqueios gerais emitidos;
- reparações iniciadas;
- reparações concluídas;
- restaurações decididas; e
- reavaliações pendentes.

Quando o início da reparação ou a revisão de restauração de uma classe de bloqueios excede o limite externo do nível em [Capítulo Dezessete §5 Resolução oportuna, níveis de materialidade e disciplina ant atraso](core_17.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline):

- novos bloqueios gerais dessa classe assumem por padrão **aberto com salvaguardas** sob [§3 Efeito Final sobre o Estado](core_13.000_final_effect_restoration_enforcement.md#3-final-standing-effect), salvo se o registro de integração documentar risco específico de dano irreversível ou de segurança que exija **bloqueado**;
- os bloqueios gerais existentes dessa classe entram em reavaliação obrigatória sob [§4 Restauração e Reavaliação](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment) na mesma janela de nível; e
- a falha de capacidade é registrada como falha de durabilidade sob [§5.2 Durabilidade do sistema de reparação](core_13.000_final_effect_restoration_enforcement.md#52-remedy-system-durability) e encaminhada segundo a regra de falha de capacidade de [Capítulo Dezesseis §6 Transferência, consolidação e vedação de autojulgamento — continuidade e prevenção de captura](core_16.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture), fora da família ou sistema cuja capacidade está em questão.
