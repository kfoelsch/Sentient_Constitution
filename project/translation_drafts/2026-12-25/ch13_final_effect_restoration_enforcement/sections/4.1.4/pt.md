<!-- locale: pt -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 Âmbito da restauração e bloqueios por recorrência persistente

A restauração não é perdão automático, apagamento de registros nem compensação por contribuições. O cumprimento parcial pode justificar um bloqueio mais estreito somente se a proteção restante for suficiente. A reparação concluída não elimina a necessidade de prevenção. Se o mesmo dano ou padrão se repetir de modo verificado após a reparação, ou se persistir risco verificado de recorrência, um bloqueio geral pode ser estabelecido ou mantido sob [§3.2 Prevenção — Bloqueios Gerais de Estado](core_12.000_violation_consequences.md#32-prevention--general-standing-locks) (bloqueio por persistência de recorrência). Não é um tipo separado e ainda deve cumprir [§4 Projeto e Aplicação de Bloqueios](core_12.000_violation_consequences.md#4-lock-design-and-enforcement). As regras especiais de restauração dos bloqueios de Serviço de Foro, Participação de Partes Interessadas, Autoridade Institucional e Confiança Anticonstitucional prevalecem sobre esta regra geral. O Bloqueio de Reforma por Dissolução segue a regra de permanência em [§4.2 Bloqueios permanentes](#42-permanent-locks).
