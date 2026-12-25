<!-- locale: zh -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: cc4f4a4ecfa942f4dee38c90e3549ed6945daa0da65ec9625a35f2ed57e50854 -->
<!-- source-title: 7.3 Record Custodian -->
<!-- source-anchor: #73-record-custodian -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="73-record-custodian"></a>

#### 7.3 记录保管者

每份记录由指定的 [**record custodian**](definitions/governance_architecture.md#defa-s36-record-custodian) 保管，依**第 6.4 节**管理版本，依**第 6.1 节**公布质疑途径，并对记录连续性负责。该席与开启授权者分离（[§7.1 Separation of Duties](#71-separation-of-duties)）。

- **保管不得中断。** 保管者解散、冲突或被替换时，依 [Evidence Preservation](definitions/transparency_and_audit.md#defo13-evidence-preservation) 将完整审计轨迹随保管移交章程或备用指定的继任者，未指定则移交备用记录保管者（[§9.4 Backup Record Custodian](#94-backup-record-custodian)）。
- **备用保管者无法行动时。** 依**第 4.7 节**监督的论坛保管记录或指定符合 [§7.10 Who May Hold a Standing-Record Seat](#710-who-may-hold-a-standing-record-seat) 测试的持有者。对象、主张者或质疑者可立即将记录提交该论坛，保管或指定保管者的论坛不得审理该记录的质疑。
- **单份记录或全部库存。** 仅一份记录有冲突时仅转移该份（见下文*单份记录保管者冲突*）；保管者终止或无法继续时，转移其全部记录及轨迹。

