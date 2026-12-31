<!-- locale: pt -->
<!-- source-file-sha256: 4a8b781052139268744320ec52e14c581b1bd7b5beac53d49d53df1ebf83d2c9 -->
<!-- canonical-section-sha256: 2c9668b1b0b91a53ea557eb4dcea39ca0160a2fc8aba59178b764c9d71e1b108 -->
<!-- source-title: 4. Retention Classes and Physical Backup -->
<!-- source-anchor: #4-retention-classes-and-physical-backup -->
<!-- translation-status: AI-assisted, unreviewed -->

### 4. Classes de retenção e cópia física


*Em termos simples: cada entrada é marcada rotineira ou não ao ser criada. Ao fechar o assunto, cada entrada não rotineira recebe cópia física offline e separada dos sistemas do foro, e as mais críticas ficam em várias regiões.*

O sistema marca cada entrada do Registro de Caso de Foro com classe de retenção na criação, conforme exige o campo de **classe de retenção** de **CF-15.465 §4** (*Campos obrigatórios*). A regra fixa a classe, sem escolha do agente, conforme [Capítulo Dois §15.5 Automação](core_02.040_stewardship_capacity_principles.md#155-automation). Pode ser elevada, nunca reduzida, e cada mudança é registrada.

**Rotineira.** Uma entrada só é rotineira se sua perda não mudar direitos, reparação ou capacidade de contestar ou auditar de ninguém, e o foro puder reconstruí-la integralmente de outras entradas preservadas. Exemplos são confirmações, avisos de agendamento e lembretes, alertas de status e registros duplicados de encaminhamento.

**Não rotineira.** Toda outra entrada é não rotineira e a dúvida é resolvida assim. Seja qual for o nível, são não rotineiros:

- decisão, ordem ou registro fundamentado que encerre ou molde o mérito de um assunto;
- assunto que abra ou corrija um [Registro de trajetória](definitions/subcore_03.accountability_standing.md#defa312-standing-record), ou confirme, corrija ou revogue Registro de Certificação de Sistema ou Institucional;
- entrada vinculante ou com alcance de precedente além das partes, como questão para decisão, decisão constitucional, de alinhamento ou reparação de classe ou estrutural;
- ordem de emergência, provisória, de retenção ou restritiva, e assunto que toque liberdade, segurança ou perda irreversível, incluindo Risco Existencial e Capacidade de Recuperação Ecológica;
- assuntos de provas restritas e entradas sobre sentientes protegidos;
- assuntos de integridade: captura, falha de impedimento, reserva, captura de família, ativação de continuidade e falha de capacidade;
- registros de adjudicação do status de senciência;
- registros em papel ou offline durante operação degradada conforme **CF-15.465 §7** (*Publicação, retenção e conciliação*); e
- entrada que registre disposição ou encerramento anterior enquanto contestação, apelação ou revisão secundária estiver pendente; para cópia física o assunto fecha só na decisão final sem revisão pendente.

**Cópia física.** É cópia durável offline e separada dos sistemas do foro, em papel ou mídia offline de gravação única, fora do alcance de captura, interrupção ou ransomware.
- **Quando:** no encerramento, decisão final sem revisão pendente, o sistema faz cópia física de cada entrada não rotineira. Não há pedido separado. Se reaberto, novas entradas são copiadas no próximo encerramento.
- **Cópia antecipada:** se os sistemas digitais falham ou a continuidade é ativada sob **CF-15.450** (*Continuidade dos foros*) antes do encerramento, as entradas não rotineiras existentes são copiadas imediatamente.
- **Vínculo digital:** cada cópia física traz hash que a liga à entrada digital, e a restauração é testada nos exercícios de **CF-15.450 §10** (*Exercícios e Testes*).
- **Custódia:** a parte pública vai à [Biblioteca Constitucional](definitions/subcore_03.accountability_forums_and_routing.md#defa22-constitutional-library) e a restrita ao [Arquivo Constitucional](definitions/subcore_03.accountability_forums_and_routing.md#defa21-constitutional-archive), conforme [§5 Biblioteca Constitucional e Arquivo Constitucional](#5-constitutional-library-and-constitutional-archive).
- **Na transferência:** a classe acompanha o Registro de Caso de Foro conforme **CF-15.415 §12** (*Procedimento de Transferência*), e o assunto se encerra uma vez no último foro principal.

**Registros Essenciais.** Os seguintes são [Registros essenciais](definitions/subcore_03.accountability_forums_and_routing.md#defa24-essential-record) porque a ordem constitucional não poderia ser reconstruída sem eles:

- decisões constitucionais e doutrina geral, incluindo decisões de alinhamento que fixam doutrina e questões decididas por foros **Constitucionais**;
- decisões de foro que confirmem, corrijam ou revoguem Registro de Certificação de Sistema ou Institucional;
- registros de adjudicação do status de senciência e decisões sobre Risco Existencial;
- registros de captura, ativação de continuidade, restauração e conciliação;
- registros e índices da Biblioteca e Arquivo Constitucionais, inclusive hashes que ligam cada cópia física à entrada digital;
- cada [Registro de colisão constitucional](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i3-constitutional-collision-record), inclusive elementos e vínculos obrigatórios, preservados limites de acesso;
- registros de adoção na cadeia e custódia exigidos por [Capítulo Vinte e três §3.2 Cadeia de custódia](core_22.000_incorporation.md#32-custody-chain);
- cada [Registro de trajetória](definitions/subcore_03.accountability_standing.md#defa312-standing-record) na posição 5 ou superior do Eixo de Contribuição ou Violação, cuja cópia segue [Subnúcleo 10-B §8.5 Backup físico e cópias certificadas](subcore_10.020_standing_assessment.md#85-physical-backup-and-certified-copies); e
- cada registro de grande influência do Escritório de Divulgação Pública conforme [Subnúcleo 7-I §7.2 Registro da pessoa de grande influência](subcore_07.090_public_disclosure_office.md#72-the-major-influencer-record); e
- cada registro de ato de poderes excepcionais exigido por [Artigo XXVI-D](core_04.040_rights_part_e.md#article-xxvi-d-act-records-for-exceptional-powers) (*Registros de Atos para Poderes Excepcionais*), preservando limites de sigilo e acesso.

A cópia física de Registro Essencial é mantida em pelo menos três locais separados em regiões distintas, com custodiantes diferentes, para que desastre, apreensão, ordem legal ou captura não alcance todas as cópias. Havendo mais de um adotante, incentiva-se a troca de cópias lacradas, preservando os limites de acesso do original.
