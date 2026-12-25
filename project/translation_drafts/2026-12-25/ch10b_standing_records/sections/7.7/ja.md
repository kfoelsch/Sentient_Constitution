<!-- locale: ja -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 4bc16aac5810869ea96b5121958120257b41f790a476d7e9f06ae9b4c271f7a1 -->
<!-- source-title: 7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed -->
<!-- source-anchor: #77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed"></a>

#### 7.7 システム・制度憲章が席を指定しない場合

通常の指定経路が使えない場合の行先は、図が順に扱う三問による。本節は席を未指定にするシステム・制度憲章を扱い、いずれも記録に及ばない場合は[§7.8 Fallback When No System Charter or Institutional Charter Reaches the Standing Record](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)が扱う。

<details>
<summary><strong><span style="color: #2563eb;">読者向け案内（非規範的）：図の読み方</span></strong></summary>

> 平易に言えば、憲章が指定した部局が地位記録を扱う。憲章が席を指定しなければ修正まで無効で、記録は予備権限者と保管者、またはフォーラムに送る。憲章が及ばなければ制度の公表席配置に従い、それもなければ独立検証へ、非公式小規模作業では依拠機関へ送る。
>
> 全経路は同じ箱に至る。一部局が事実を検証し別部局が記入保管し、以後[§8 Handling a Standing Record](#8-handling-a-standing-record)が扱いを規定する。実線は主経路、点線は節を示す引継ぎである。二重側線の箱は他章に属し、最後は記録を書き換えずに地位効果を導く。図は義務、席、項目を加えない。

</details>

<br>

```mermaid
flowchart TB
    S(["§7.2、§7.3 記録に必要<br/>開設権限者と<br/>記録保管者"])
    Q1{"§7.7、§7.8<br/>システム・制度憲章は<br/>記録に及ぶか？"}
    Q2{"§7.7<br/>必須席はすべて<br/>指定され充足しているか？"}
    Q3{"§7.8<br/>公表された席配置が<br/>あるか？"}
    G["§7.7 席が未指定または空席<br/><br/>修正まで憲章は無効。<br/>予備権限者が検証し予備保管者が保管、<br/>または§4.7のフォーラムが扱う。<br/>記録は一保管者の下で完全に保つ"]
    N["§7.2、§7.3 指定者が行動<br/><br/>憲章役割図が指定する。<br/>§7.4～§7.6の除外は適用される"]
    L["§7.8 公表席配置に従う<br/><br/>検証・許可席：検証<br/>記録席：保管<br/>開始席はいずれもしない"]
    I["§7.8 公表席配置もない<br/><br/>§7.4に基づく独立検証、<br/>または非公式小規模記録では§7.9の依拠機関"]
    X[["第5章§6.7<br/><br/>本ファイルの外部<br/>欠落ログ、応答期間、<br/>保管の返還"]]
    E["§8 地位記録の記入と保管<br/><br/>一部局が検証し、別部局が記入保管。<br/>各記入は誰が何の権限で行ったかを示す。<br/>§8が後の取扱いを規定する。"]
    T[["副編10-F — 問い3<br/><br/>本ファイルの外部<br/>地位効果は記録から導き<br/>記録を書き換えない"]]
    S --> Q1
    Q1 -->|"はい"| Q2
    Q1 -->|"いいえ"| Q3
    Q2 -->|"いいえ"| G
    Q2 -->|"はい"| N
    Q3 -->|"はい"| L
    Q3 -->|"いいえ"| I
    G -.->|"§7.7 欠落手続"| X
    G --> E
    N --> E
    L --> E
    I --> E
    E -.->|"§8 全効果は<br/>帰属付き記入に追跡可能"| T
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style Q1 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q2 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q3 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style G fill:#1e293b,stroke:#db2777,color:#ffffff
    style N fill:#1e293b,stroke:#2563eb,color:#ffffff
    style L fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style T fill:#1e293b,stroke:#9333ea,color:#ffffff
```

その憲章下の地位記録規則は[Subcore 10-A §5 Unnamed Seats in a System Charter or Institutional Charter](subcore_10.010_standing_record_event_types_fields_custody.md#5-unnamed-seats-in-a-system-charter-or-institutional-charter)に詳しい。保障は次のとおり。

- **修正まで無効：** 必須記録席や独立経路を指定しない憲章は無効で、そのような変更も許されない。欠落手続は[Chapter Five §6.7 Gaps in the Map for Operator Standing Records](core_05.000_charters.md#67-gaps-in-the-map-for-operator-standing-records)が所管する。
- **横から席を埋めない：** 有効な代替者がなく必須席が空いている間、その機能を誰も行わない。記録は予備権限者と保管者、または[§4.7 Forum Boundary](#47-forum-boundary)のフォーラムへ送り、各記録は一保管者の下で完全に保つ。
- **統制線内から外へ：** 欠落通知がフォーラム、登録官、予備権限者に届けば、憲章当事者の統制線内で保管される記録は全経路とともに予備保管者へ移る。
- **アクセスは権限でない：** 与えられていない席を求められた管理者は拒否し、要求と欠落を記録し、記録を送付し、停止、記録、保存、通知、上申の義務を保つ。

