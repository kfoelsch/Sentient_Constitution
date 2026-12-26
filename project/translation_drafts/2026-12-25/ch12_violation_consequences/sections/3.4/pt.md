<!-- locale: pt -->
<!-- source-file-sha256: ac0333416e0971a8d6812d5ba9ec9299d4040b00f428aa20630649970c246b95 -->
<!-- canonical-section-sha256: 74a80791545a0d4dd39f8c1314fb2b2c2fa97f9106b5a631571ddc287069c63d -->
<!-- source-title: 3.4 Remedy Parity and Lock Preconditions -->
<!-- source-anchor: #34-remedy-parity-and-lock-preconditions -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="34-remedy-parity-and-lock-preconditions"></a>
#### 3.4 Paridade de reparação e condições prévias aos bloqueios

*Em termos simples: emitir bloqueios é barato, mas reparar, restaurar e revisar custa caro. Sem intervenção, a metade barata deste capítulo continua funcionando enquanto a cara fica sem recursos. Esta subseção as vincula: um bloqueio comum não pode ser aplicado até que o processo de reparação da mesma constatação de violação esteja aberto e, quando a reparação ou restauração de um adotante para uma classe de bloqueios se atrasa em relação ao prazo, novos bloqueios comuns dessa classe assumem por padrão a forma mais leve e os existentes são reavaliados. Os bloqueios mais graves são isentos para que inundar a fila de reparação não possa removê-los.*

Esta subseção tem quatro partes:

- [§3.4.1 Condição prévia de processo de reparação aberto](#341-opened-remedy-precondition);
- [§3.4.2 Gatilho de paridade de reparação](#342-remedy-parity-tripwire);
- [§3.4.3 Isenções do gatilho](#343-exemptions-from-the-tripwire); e
- [§3.4.4 Medição da paridade de reparação](#344-measuring-remedy-parity).
