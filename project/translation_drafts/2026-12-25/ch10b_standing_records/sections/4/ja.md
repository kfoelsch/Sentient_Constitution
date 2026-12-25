<!-- locale: ja -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 14abcb15ce8da25128f620065bdebe3966e29b77d1ecb052c353cff0e67e7ac7 -->
<!-- source-title: 4. Question 1 — What Happened? -->
<!-- source-anchor: #4-question-1--what-happened -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-question-1--what-happened"></a>


### 4. 問い1 — 何が起きたか

<details>
<summary><strong><span style="color: #2563eb;">参照経路</span></strong></summary>

- 上流: [§3](#3-the-three-questions) (*三つの問いの枠組み*); [Subcores 3-A to 3-C](subcore_03.010_definition_structure.md) (*記録、検証、定義から結果への追跡可能性*).
- 四柱のうち**参加**と**監督**（異議申立て可能性とその経路）。主目的は**繁栄**と**継続性**（追跡可能な記録が後の測定のため貢献と違反を分離する）。
- **下流：**
  - [§4.2](#42-silence-is-the-default) through [§4.7](#47-forum-boundary) (*問い1の規則*);
  - [§5](#5-question-1-event-type-guide--what-kind-of-help-or-harm-occurred) through [§8](#8-handling-a-standing-record) (*出来事の種類、記録要件、保管、取扱い*);
  - [Subcore 10-D §3](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) through [Subcore 10-D §8 Question 2 measurement](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes); and
  - [Subcore 10-F Standing Integration](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*問い3*).

</details>

<br>

*平易に言えば、問い1は起きたことの範囲を限定し、異議申立て可能な記述を確立する。評価や結果の前に対象、出来事やパターン、期間、検証済み事実、記録状態を特定する。検証済みの助けと違反は別記録とし、互いを消さない。地位記録は人気点数や曖昧なラベルではない。*

**地位記録**は特定の対象、機能範囲、記録期間、審査状態、決定文脈について本ファイルが使う限定記録である。測定前に次を確立しなければならない。

- **対象と時間：**
  - 地位記録が誰または何に関するか。
  - 限定された出来事か定義されたパターンか。
  - 関連する行為と影響がいつどこで起きたか。
- **事実と状態：**
  - どの事実が検証され、どれが係争中か。
  - どの証拠、帰属、異議申立て経路が認定を支えるか。そして
  - 地位記録の現在の審査、訂正、差替え状態。

図は出来事をたどり、地位記録の開始条件を満たすか、記録が何を含むかを示す。後続の小節が各規則を示す。「いいえ」の枝は主経路から右に出る。

```mermaid
flowchart TB
    SP1["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SP2["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    E(["出来事<br/><br/>限定された出来事または反復行為の定義されたパターン"])
    D{"§4.3、§4.5、§6<br/><br/>検証済み開始条件か？"}
    O["§7 記録を開く<br/><br/>指定開設権限者が承認。<br/>別の保管者が記入。<br/>§4.2 対象に通知"]
    C["§4 各記録の事項<br/><br/>対象、範囲、期間<br/>限定された出来事または定義されたパターン<br/>検証済み・係争中の事実<br/>証拠、帰属、異議経路<br/>審査、訂正、差替え状態"]
    subgraph K["§4.1 二種類の記録、純点数に合算しない"]
        Con["§4.1 貢献地位記録<br/><br/>検証済みの助け<br/>10-D §4.2 貢献軸で測定"]
        Vio["§4.1 違反地位記録<br/><br/>説明責任の失敗を含む検証済みの害<br/>10-D §4.2 違反軸で測定"]
        Con ~~~ Vio
    end
    L["§4.4 関連記録<br/><br/>同じ対象が複数の記録を持ち得る。<br/>関連記録は相互参照し相殺しない"]
    X[["副編10-F — 問い3<br/><br/>本ファイルの外部<br/>結果は記録から導き<br/>記録を書き換えない"]]
    N["§4.3 開始条件でないもの<br/><br/>申立て、人気<br/>保護された異議"]
    S(["§4.2 記録なしが原則<br/><br/>記録がないのが通常の状態で<br/>誰についても何も示さない"])
    E --> D
    D ~~~ SP1
    SP1 ~~~ SP2
    D -->|はい| O
    D -->|いいえ| N
    N --> S
    O --> C
    C --> K
    K --> L
    L -.->|"§4.1 — 各結果は<br/>記録まで追跡可能"| X
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#ea580c,color:#ffffff
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#ea580c,color:#ffffff
    style O fill:#1e293b,stroke:#ea580c,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style Con fill:#1e293b,stroke:#db2777,color:#ffffff
    style Vio fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style L fill:#1e293b,stroke:#db2777,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style SP1 fill:none,stroke:none,color:#111111
    style SP2 fill:none,stroke:none,color:#111111
```

