<!-- locale: ja -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 6812435768539f5a2fa3b25c6ad29f81afad88c73a460acf4440f77099fdf46e -->
<!-- source-title: 4.2 The System Classes Compared -->
<!-- source-anchor: #42-the-system-classes-compared -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-the-system-classes-compared"></a>
#### 4.2 システムクラスの比較

*簡単に言えば、クラスAから順に読み、いずれかの試験を満たす最初のクラスで止まる。該当がなければクラスPである。その完全な試験を読む。*

本表は次元別に試験を要約する。次の完全な試験が適用される： [§5 システムクラスの試験](#5-the-system-class-tests) が適用される：

| システムクラス | リスク | 影響 | 依存 |
|--------------|------|--------|------------|
| **クラスA** | 年間25 LEQU以上、または信頼できる [存亡リスク](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) システム単独で生じさせ得る、または独立した何ものも間に合って止められないもの | 故障が直接生存条件の喪失を引き起こす（依存試験と併せてのみ算入） | 生存に関わる時間内に実用的代替がない（影響試験と併せてのみ算入） |
| **クラスB** | 年間5 LEQU以上、または信頼できるものへの重大な寄与 [存亡リスク](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) 別の独立故障も必要とし、独立した保障が間に合って止められるもの | 故障は依存者の中核機能を止めるが、単独で直ちに生存条件を失わせない（依存試験と併せてのみ算入） | 依存者の通常機能に必要だが、生存関連時間内の代替は可能（影響試験と併せてのみ算入） |
| **クラスC** | 年間1 LEQU以上、または領域横断的な能力 [連鎖故障](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) | 集団や機関間の調整を実質的に左右するか、多くの地域社会に重大な影響が及ぶ | 大きな集団、組織、システムにわたる広範で持続的かつ代替困難な依存 |
| **クラスL** | 年間1/5 LEQU以上 | 私的単位を超える重大な影響だが局所的で封じ込め可能 | 実質的な外部依存だが限定的で代替可能 |
| **クラスP**（三条件すべて必要） | 年間1/5 LEQU未満 | 影響は私的範囲に留まるか、すべての基準未満 [領域固有の重大性](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) | 実質的な外部依存なし |

<a id="cs-local-systemic-classification-language"></a>
**本節の「システム的」（分類上の用法）：** 本影響クラス一覧で**「システム的」**とは領域横断的な能力を指し、 [連鎖故障](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) 依存者間に及ぶものを指し、単なる大規模・広範な影響ではない。この用法は次の二つと**異なる**：

- 継続性 [システム的](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic) および [システム的重大性](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality), は相互作用と増幅の意味を持つ；
- **段階A/B/C/L/P**の紛争期間は次にある： [第十六章 §5 適時解決、重大性区分、遅延防止規律](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline), 文字だけが対応する。
