<!-- locale: pt -->
<!-- source-file-sha256: ac0333416e0971a8d6812d5ba9ec9299d4040b00f428aa20630649970c246b95 -->
<!-- canonical-section-sha256: 9f64b9fe3559ef55702c4a99188b4d92e1ba41effeadf1f0ade9e0562e410025 -->
<!-- source-title: 3.2.5 What Every Lock Must Meet -->
<!-- source-anchor: #325-what-every-lock-must-meet -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="325-what-every-lock-must-meet"></a>
##### 3.2.5 O que todo bloqueio deve cumprir

*Em termos simples: todo bloqueio deve ser necessário, proporcional, auditável, contestável, não mais amplo que o exigido e limitado no tempo quando possível. Vincula-se a uma constatação de violação verificada, não à identidade, condição, acusação ou reputação.*

Todo bloqueio deve cumprir os requisitos de [§4 Projeto e Aplicação de Bloqueios](#4-lock-design-and-enforcement):

- [§4.1 Definição e vinculação](#41-definition-and-attachment) (*a condição de constatação verificada, o que o caráter pode ou não fazer e os campos de vinculação*);
- [§4.2 Proporcionalidade e calibração](#42-proportionality-and-calibration) (*necessário, proporcional, não mais amplo que o exigido e limitado no tempo*);
- [§4.3 Visibilidade do registro e escalonamento](#43-record-visibility-and-escalation) (*auditável e contestável*); e
- [§4.4 Regras especiais de violação](#44-special-violation-rules) e [§4.5 Bloqueios especiais](#45-special-locks), declarados nos mesmos campos de vinculação.

A proibição de compensação e a visibilidade da contribuição continuam regidas por [Subnúcleo 10-B §4.4 Registros de posição vinculados e ponte sem compensação](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge); este capítulo aplica essa regra ao desenho e à aplicação de bloqueios.
