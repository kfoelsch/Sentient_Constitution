<!-- locale: ja -->
<!-- source-file-sha256: dfa46f4b26fe27ebe63d0d38e6cc56560a0ed7f7d8c49cdafa02d1c212c4f11b -->
<!-- canonical-section-sha256: d9586b80d3a99e83e751f58194ac9aad075c63f315060271ec6c5235009115b2 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->
#### 第XIX-A条：ライフサイクル統治と環境の分離
<details><summary><strong><span style="color: #2563eb;">トレース</span></strong></summary>
- 上位原則：第二章 [§4 安全](core_02.000_values_principles.md#4-safety-harm-constraint)、[サブコア8-B §4 全システム認証評価](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)（S8-B §4）から[サブコア8-B §6 権利最低基準および領域評価](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)、および[第二章 §20 統合適用](core_02.050_governance_incentive_application.md#20-integrated-application)（2.050 §20）。
</details>
<details><summary><strong><span style="color: #2563eb;">定義（O · M · A · C）</span></strong></summary>
- [分類に応じた統治](definitions/materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/materiality_and_scrutiny.md#classification-scaled-governance-c)
- [リスク](definitions/safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/safety_resilience_emergency.md#risk-a) · [A](definitions/safety_resilience_emergency.md#risk-a) · [C](definitions/safety_resilience_emergency.md#risk-c)
- [説明責任](definitions/apex_accountability_leg.md#accountability) · [O](definitions/apex_accountability_leg.md#accountability) · [M](definitions/apex_accountability_leg.md#accountability-m) · [A](definitions/apex_accountability_leg.md#accountability-a) · [C](definitions/apex_accountability_leg.md#accountability-c)
</details>
<br>
*平たく言えば、システムの重要性が高いほど、構築、試験、実運用に使う各バージョンを厳格に分離しなければならない。最重要システムでは、環境を完全に分けた一連の構成が必要となる。小規模なローカルシステムでは、悪い変更が参加者のシステム内のものを損なわない程度の分離を確保する。いずれの場合も、稼働中のバージョン以外で実行するものを使って、その安全措置を回避してはならない。*

本条は、環境の完全性に関する最低基準を定める。
- **クラスA、B、Cのシステム — 完全な分離：** **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery)（*システム分類の仕組み*）および[サブコア8-A — システム分類](subcore_08.010_system_classification.md#subcore-8-a-system-classification)**に基づき分類されるこれらのシステムは、例えば次のように別々の環境で稼働しなければならない。
  - 開発
  - 試験
  - ステージング
  - 実運用（「本番」）
  - 必要に応じた試験導入

  各環境には、変更を次の環境へ移す方法を定めた文書化規則、環境間の実効的な隔離、および実運用環境の外で稼働するものが実運用環境の安全措置を回避できないようにする管理策が必要である。
- **クラスLのシステム — 比例的な分離：** クラスLのシステムに、完全に分離した環境一式は不要である。運用者は規則、内容、設定、コードを頻繁に変更しながら、同じ場所で構築、試験、変更できる。ただし、参加者への合理的に予見可能な害を見つけられるよう各変更を十分に確認し、悪い変更や実験的変更による損傷から参加者のデータ、身元、システム内の価値あるものを守り（復元可能なバックアップなど）、試験版や実験版を使って実運用システムの安全措置を回避してはならない。
- **クラスPのシステム：** 有効なクラスPのシステムは、封じ込められている間、**第XXIII条**（*イノベーション、実験、創造の自由*）に従う。
