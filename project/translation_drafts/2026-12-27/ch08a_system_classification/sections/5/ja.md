<!-- locale: ja -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. システムクラスの試験

<details>
<summary><strong><span style="color: #2563eb;">出典</span></strong></summary>

- **主題の参照先:**
  - [§3](#3-how-to-classify-a-system) (*システムの分類方法*).
  - [§6](#6-dependency-types-dep-ap) (*依存の種類* — システムクラスとしばしば一致する).
  - [§3.3 生存時間枠](#33-survival-timeframes), [サブコア8-G §9.1 故障と強靱性](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), および [サブコア8-G §9.2 継続性](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Classification Governance, Disclosure, および Challenge*).
- **併読:**
  - **実装用語:**
    - **理解可能性と開示：**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*理解可能性と複雑性の管理責任*); **Article XX** (*理解可能性と複雑性の管理責任*);
      - **CJS-3.120 §8** (*参加：理解可能性と認知的アクセシビリティの用語*)–
      - **CJS-3.120 §10** (*参加：開示十分性と観察可能性の用語*),
    - **検証（クラスC）：** **CJS-3.110 §5** (*監督：独立検証と主張の完全性の用語*);
    - **継続性：**
      - **CJS-3.130 §16** (*継続性：依存の完全性と開示の用語*),
      - **CJS-3.130 §19** (*継続性：段階的劣化と故障形態の完全性の用語*),
      - **CJS-3.130 §21** (*継続性：対抗的堅牢性と濫用耐性の用語*).
  - [CS-19.305 §11 統合リスク統治（クラスA/B）](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*重大な分類記録の誠実性*).
  - [存亡リスク](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk); [連鎖故障](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 本節の「システム的」](#cs-local-systemic-classification-language).

</details>

<br>

*簡単に言えば、クラスAからPまでの完全な試験である。前節の比較表は要約版である。*

本節は該当クラスだけを判定する。次の表はAからPまでの各クラスの次の事項を示す：

- [§6 依存の種類（Dep-A–P）](#6-dependency-types-dep-ap): クラスと併せて記録する第二の所見
- [サブコア8-G システムクラス別義務](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): 各クラスのシステムについて運用当事者が満たす義務とその厳しさ
- [§8 再分類](#8-reclassification): 再試験の時期と上位クラスへの移行方法
