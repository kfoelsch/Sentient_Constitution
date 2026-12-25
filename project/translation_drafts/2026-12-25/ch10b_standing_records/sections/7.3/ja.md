<!-- locale: ja -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: cc4f4a4ecfa942f4dee38c90e3549ed6945daa0da65ec9625a35f2ed57e50854 -->
<!-- source-title: 7.3 Record Custodian -->
<!-- source-anchor: #73-record-custodian -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="73-record-custodian"></a>

#### 7.3 記録保管者

各記録には指定された[**record custodian**](definitions/governance_architecture.md#defa-s36-record-custodian)があり、記録を保管し、**第6.4節**の版管理、**第6.1節**の異議経路公表、継続性への責任を担う。開設権限者とは別席である（[§7.1 Separation of Duties](#71-separation-of-duties)）。

- **保管を途切れさせない：** 保管者の解散、利益相反、交代時、[Evidence Preservation](definitions/transparency_and_audit.md#defo13-evidence-preservation)に基づき全監査経路とともに憲章または予備指定の後継者へ、指定がなければ予備記録保管者（[§9.4 Backup Record Custodian](#94-backup-record-custodian)）へ移管する。
- **予備保管者が行動できない場合：** **第4.7節**の監督フォーラムが保管するか、[§7.10 Who May Hold a Standing-Record Seat](#710-who-may-hold-a-standing-record-seat)の試験に合格する保管者を指定する。対象、請求者、異議申立人は直ちに同フォーラムへ持ち込める。保管または指定したフォーラムはその異議を審理しない。
- **一記録か全保管分か：** 一記録のみ相反があればそれだけを移す（下記*単一記録の相反保管者*）。保管者が終了または継続不能なら全記録を経路とともに移す。

