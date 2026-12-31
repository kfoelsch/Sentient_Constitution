<!-- locale: ja -->
<!-- source-file-sha256: 9afd6b9242c04da1b47bbc495a89a8182bc279127cc66e6f36f213d09c10ed8d -->
<!-- canonical-section-sha256: 31b3468f3fa56cec21f13e994d92081a4f5168789915cb1355e7eaedbb5c5be2 -->
<!-- source-title: 5.1 Capacity Figures and Thresholds -->
<!-- source-anchor: #51-capacity-figures-and-thresholds -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 5.1 能力数値と閾値

*平たく言えば、各機関は処理できる業務量を毎回同じ方法で測って公表します。過負荷になれば、職員の貸出し、急増対応資金、引継ぎが誰かの判断を待たず規則に従って始まります。*

各独立機関は次の条件で業務能力を公表する。

- **公表するもの：**
  - **能力数値：** 受入業務、処理中の業務、職員数、期限に対して要した時間は、業務記録の変化に伴い自動公表される。公表のための判断は不要であり、統計的工程管理にもそのまま用いる。
  - **能力閾値：** [能力閾値](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-i44-capacity-threshold) は、それを超えると機関が期限と基準を守って業務を遂行できなくなる数値水準である。
  - **下位警戒閾値：** 小さな変動で急増対応や引継ぎが開始と終了を繰り返さないよう、能力閾値より十分に低い水準を設定する。
- **設定方法：**
  - **公表方法：** [下位基本法2-A — 工程監視と統計的工程管理](subcore_02.010_process_monitoring_statistical_process_control.md#subcore-2-a-process-monitoring-and-statistical-process-control) の方法を用い、機関自身の数値から公表手法により両閾値を設定する。
  - **確認：** 公共監査局が数値と方法を確認する。閾値の変更は公表と確認の後にのみ適用され、その変更が開始または終了させる急増対応や引継ぎの途中には適用されない。
  - **暫定閾値：** 新設機関や方法を変更した機関など、確認済み閾値がまだない場合、公共監査局は公表済み能力数値から暫定閾値を設定する。機関自身の閾値が確認されるまで適用し、その間も規則に従い急増対応や引継ぎを開始し終了できる。
- **開始されるもの：**
  - **職員の貸出し：** 数値が能力閾値に近づくと、公共支援局は [下位基本法7-M §6.2 人員配置の監視](subcore_07.130_public_backup_office.md#62-watching-staffing) に従い予備職員を貸し出す。
  - **急増対応：** [§5 緊急対応能力と業務急増](#5-emergency-capacity-and-surge) に基づき、数値が能力閾値を超えると開始し、下位警戒閾値を下回ると終了する。
  - **引継ぎ：** 貸出職員も急増対応も機関を能力閾値内に保てない場合、[下位基本法19-G §4 引継ぎの開始](subcore_19.070_public_function_handover.md#4-starting-a-handover) の *能力超過* に従い引継ぎを開始する。

能力数値の虚偽表示は、[§5.2 急増対応の開始と終了](#52-starting-and-ending-a-surge) の *異議申立てと操作防止* に従って扱う。
