<!-- locale: ja -->
<!-- source-file-sha256: 3040c5f0ddd783ee134dfdb4412189759d9653276fd314579ca0ce9de5eb8b03 -->
<!-- canonical-section-sha256: e512a201c0d07ae3875495feecbb08a2d617b85c1941a07afb4f98d64c859d6d -->
<!-- source-title: 3. Gatekeeper Checks Across Adopters -->
<!-- source-anchor: #3-gatekeeper-checks-across-adopters -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-gatekeeper-checks-across-adopters"></a>
### 3. 採用者間のゲートキーパー確認

<details>
<summary><strong><span style="color: #2563eb;">参照追跡</span></strong></summary>

- 上流： [第13章§3.1 制限経路効果の合算防止](core_13.000_final_effect_restoration_enforcement.md#31-anti-aggregation-of-gated-pathway-effects).
- 併読： [第13章§5.3 管轄を越えた継続性](core_13.000_final_effect_restoration_enforcement.md#53-cross-jurisdiction-continuity).

</details>

<br>

*平たく言えば、誰が境界を越えて質問でき、各信頼水準でどんな回答を得るか、誰が水準を決め、どう下げるかを扱う。*

本節は、[ゲートキーパー確認](definitions/subcore_03.continuity_inter_adopter_relations.md#defc-s112-gatekeeper-check)が採用者間を渡る方法、採用者間の[信頼水準](definitions/subcore_03.continuity_inter_adopter_relations.md#defc-s114-level-of-trust)を誰が決めるか、それを定める採用者の[フォーラム権限配分](definitions/subcore_03.continuity_inter_adopter_relations.md#defc-s111-forum-authority-assignment)、信頼水準にできないことを示す。

**ゲートキーパー確認と信頼水準：**

- **管理者と信頼の確認：**
  - **管理者を探す：** 採用者のゲートキーパーは[第13章§3.1 制限経路効果の合算防止](core_13.000_final_effect_restoration_enforcement.md#31-anti-aggregation-of-gated-pathway-effects)に従い、効果を保有する採用者の記録管理者に確認を送る。その採用者の[採用憲章](definitions/subcore_03.continuity_adoption_and_transition.md#defc-i1-adoption-charter)、公表前は[採用移行記録](definitions/subcore_03.continuity_adoption_and_transition.md#defc-i3-adoption-transition-record)に記載された部署連絡先を使う（[第21章 §12.4 採用移行記録と採用憲章](core_20.000_amendment_ratification.md#124-adoption-transition-record-and-adoption-charter)）。
  - **信頼水準：** 各採用者は他の採用者それぞれに与える信頼水準を決める。既定は公開水準である。水準は次のとおり。
    - **公開水準：** 採用者は[第13章 §3.3 違反認定の公示](core_13.000_final_effect_restoration_enforcement.md#33-public-notice-of-violation-findings)の公示を読み、下記のロック最低基準に従ってロック確認に回答するだけである。他のゲートキーパー確認は送受信しない。
    - **公示水準：** 公開水準に加え、[CS-4.320 §9 管轄横断の執行と回避防止管理](corpus_systems/cs_04.320_justice_safeguards_restitution_rehabilitation.md#cs-4320-9-cross-jurisdiction-execution-and-anti-evasion-controls)に従って他の採用者の決定パッケージを認め、ロックや救済を認識して対応できる。
    - **照会水準：** 公示水準に加え、ゲートキーパー確認を含む。回答側は他の採用者の確認に自組織と同じ条件で答え、第13章§3.1の集約防止に従い、各請求を回答側の対象者の地位記録に記載する。
    - **共同水準：** 照会水準に加え、採用者間の地位記録移転または単一管理者の保管を含む。本人への通知、移転前の鍵計画合意、本人の可逆的な退出手段が必要である。
- **ロック最低基準と方向：**
  - <a id="lock-floor"></a>**ロック最低基準：** 信頼水準を問わず、採用憲章または移行記録を公表した任意の採用者のゲートキーパーによる**ロック確認**に各採用者は回答する。
    - ロック確認は、[第12章§4.5 特別制限](core_12.000_violation_consequences.md#45-special-locks)の特別ロックを含む地位ロックが、対象者について質問者自身の制限経路に適用されるかだけを問う。
    - 回答は第13章§3.1の集約防止における自組織での限定的回答と同じく、その制限経路にロックが適用されるかのみで、区分、貢献、元の出来事は答えない。
    - 回答側は質問者が公開文書を持つ採用者における当該制限経路のゲートキーパーであると確認し、第13章§3.1に従い請求を対象者の地位記録に記載し、回答を転送した質問者を拒否できる。
    - この最低基準により、確認済みロックは地位記録を移動させず本人に従って境界を越える。
  - **方向：** 双方が別途合意しない限り信頼は一方向である。AがBに何を答えるかはAのBに関する決定による。採用者は共通基準に合意でき、それに従う者間の水準はその基準に従い得る。
- **Limits:**
  - **信頼水準にできないこと：** どの水準も第13章§3.1に従う確認の回答範囲を広げず、私的データを公開せず、対象者に地位記録の提示を要求する権限を与えず、本人が指定した当事者に自己の記録を直接開示してもらう権利を終わらせない。全水準に適用する。

**信頼水準の設定方法：**

- **信頼水準を決めるもの：**
  - **誰が決めるか：**
    - 採用者の機関フォーラムは採用憲章または移行記録に指定された権限配分に従い決定する。その対象となる地位記録の管理者席とは分離しなければならない。暫定のものも含め権限配分がない採用者は公開水準のみを与える。記載がまだ暫定の採用者は公示水準を超えない。
    - 技術フォーラム領域は保管実務、鍵管理、監査を含むプライバシーと安全性について機関フォーラムに助言する。助言は決定とともに公表する。
    - 助言から逸脱する決定は[厳格な審査](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i6-heightened-scrutiny)を満たし、助言に答える書面理由、公表、決定した機関フォーラムから独立した採用者自身の[完全性フォーラム](core_15.000_forum_families_escalation_timeliness_support.md#35-integrity-forums)による審査を要する。そのフォーラムが独立して審理できない場合、[第15章§6 移送、統合、自己審判の禁止 — 継続性と乗っ取り防止](core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture)のフォーラム間自己審査防止規則を適用し、代替経路は同じ採用者のフォーラムを使う。
    - **審査は採用者内部にとどまる：** 信頼水準の決定も審査も、他の採用者や決定者の外部のフォーラムに付託しない。
  - **利益相反と公表：**
    - **共有フォーラム：** [第7章 §3 機関の独立性](core_07.000_independent_bodies.md#3-what-makes-a-body-independent)（*規模拡大*）に基づき他の採用者と共有するフォーラムは、公表された共有合意が定める場合にのみ自らのものとみなす。自らが奉仕する他の採用者への信頼水準は決めない。[第15章§6 移送、統合、自己審判の禁止 — 継続性と乗っ取り防止](core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture)の自己審査防止規則に従い、決定は相手に奉仕しない決定側のフォーラムに付託する。構成員には[CF-15.410 §7 忌避の契機](corpus_forum/cf_15.410_panel_formation_disclosure_recusal_bench_constitution.md#cf-15410-7-recusal-triggers)の忌避が適用される。
    - 決定、理由、助言は採用憲章に公表する。信頼水準の引上げ・引下げは日付付きの新版とする。
- **信頼水準の引下げ：** 採用者は、確認回答の転送、監査拒否、記録保管や鍵管理の不備など、公表した理由に基づき水準を下げ、相手に通知する。機関フォーラムは緊急性を決め、理由に示す。緊急の引下げは通知時に発効する。その他は通知から暦日14日の**引下げ通知期間**終了時に発効する。引下げは既存のロックを終了させず、[第13章§5.3 管轄を越えた継続性](core_13.000_final_effect_restoration_enforcement.md#53-cross-jurisdiction-continuity)はフォーラムと法を通じて引き続き適用される。
- **誰の決定か：** 信頼水準は決定する採用者自身の決定である。相手に異議申立権はなく、その申請を審理するフォーラムもない。二つの確認は決定側の内部に残る。その権限下の本人は自らのフォーラム手続で争え、技術的助言からの逸脱には前述の厳格な審査が及ぶ。決定フォーラム自体の偏見、捕捉、利益相反を主張する場合、[第15章§6 移送、統合、自己審判の禁止 — 継続性と乗っ取り防止](core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture)のフォーラム間自己審査防止規則が適用される。

**鍵と退出：**

- **鍵と統合：** 共同水準未満の各水準で採用者は自分のデータ基盤と暗号鍵を保持する（[副編4-A §4.2 保護された保存、送信、鍵管理](subcore_04.010_data_types.md#42-protective-storage-transmission-and-key-custody)、保護された保存と鍵管理）。共同水準への移行は意図的な移転であり、既定にはならない。
- **関係がなくても回避できない：** 公開水準だけの二者間でも、確認済みロック、救済、保護措置、審査義務は第13章§5.3の管轄横断継続性に従って境界を越えて拘束する。照会経路がないことは無視する理由にならない。
