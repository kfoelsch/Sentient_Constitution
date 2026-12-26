<!-- locale: ja -->
<!-- source-file-sha256: b63d3fc34ba0e3ddd4a70d5641b1508867792ffecb3c22da21b863d4f8f04824 -->
<!-- canonical-section-sha256: cec26b6c8041ba366d3d17af96262c3a4cf70213b04d9fd3fa96587c7b9f0d0a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 争いの手順

<a id="dispute-sequencing"></a>
既に認可された制度、機関または判断領域内の通常の争いは二段階で進む。

- まず異議と適正手続のための公表済み[システムへの利害関係者の参加](definitions/collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight)経路を使う。
- 次の場合、本章は**第4節**により主要事項に合う審理の場へ送る。
  - 結果に依然争いがある。
  - 経路がない。
  - 支配されている。あるいは
  - 必要な救済を適法に与えられない。

三つの規則が、この順序の遅延手段化を防ぐ。

- **廉潔性**、**技術的審理領域**、**環境**、**憲法**の場は、その領域が主要事項なら原則として主導する。これが通常の順序である。
- 未完の内部手続、「尽くした」との表示、内部審査未了との主張で、これらの主導を遅らせ、実質判断を排除し、**第XXX-C条**（*適時の解決と遅延防止の最低基準*）の期限を消費してはならない。
- 待機が権利、証拠、独立性、回復の実際的手段を重大に危険にさらす場合、直接アクセスを維持する。

```mermaid
flowchart TB
  dispute[既に認可されたシステム内の通常の紛争]
  challengePath[["公表された利害関係者のシステム参加異議経路<br/><br/>本章の範囲外"]]
  stillOpen["なお争われている、欠如、支配下、または救済不能"]
  route[第16章が主要利害で振り分ける]
  lead["主担当類型：感覚主体、技術、機関、環境、公正性、または憲法"]
  direct["遅延が権利、証拠、独立性、回復を危険にさらす場合の直接アクセス"]
  dispute -.-> challengePath
  challengePath -.-> stillOpen
  stillOpen --> route
  route --> lead
  dispute --> direct
  direct --> route
  style dispute fill:#1e293b,stroke:#64748b,color:#ffffff
  style challengePath fill:#1e293b,stroke:#0f766e,color:#ffffff
  style stillOpen fill:#1e293b,stroke:#ea580c,color:#ffffff
  style route fill:#1e293b,stroke:#ea580c,color:#ffffff
  style lead fill:#1e293b,stroke:#ea580c,color:#ffffff
  style direct fill:#1e293b,stroke:#ea580c,color:#ffffff
```
