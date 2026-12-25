<!-- locale: ur -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 4bc16aac5810869ea96b5121958120257b41f790a476d7e9f06ae9b4c271f7a1 -->
<!-- source-title: 7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed -->
<!-- source-anchor: #77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed"></a>

#### 7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed

Where a Standing Record goes when the ordinary named route is unavailable depends on three questions, which the chart below takes in order. This section covers a System Charter or Institutional Charter that leaves a seat unnamed; [§7.8 Fallback When No System Charter or Institutional Charter Reaches the Standing Record](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record) covers the case where none reaches the Standing Record.

<details>
<summary><strong><span style="color: #2563eb;">Reader guidance (non-operative): how to read the chart</span></strong></summary>

> In plain terms: a Standing Record is handled by the offices the System Charter or Institutional Charter names. If the System Charter or Institutional Charter leaves a seat unnamed, it is invalid until the gap is fixed, and the Standing Record goes to the Backup Record Authority and Backup Record Custodian, or to a forum. If no System Charter or Institutional Charter reaches the Standing Record at all, the institution's published seat placement decides, and where there is none the Standing Record goes to independent verification or, for informal and small-scope work, to the body that relies on it.
>
> Every path ends at the same box: one office verifies the facts and a separate one enters and holds the Standing Record, and [§8 Handling a Standing Record](#8-handling-a-standing-record) then governs what the holders do with it. Solid arrows are the main path. Dotted arrows are hand-offs, labeled with the section that makes them. The boxes with double side bars belong to another chapter, and the last one is where effects on standing are drawn, from the Standing Record, without rewriting it. The chart adds no duty, seat, or field.

</details>

<br>

```mermaid
flowchart TB
    S(["§7.2, §7.3 A Standing Record needs<br/>a record-opening authority<br/>and a record custodian"])
    Q1{"§7.7, §7.8<br/>Does a System Charter or<br/>Institutional Charter<br/>reach the Standing Record?"}
    Q2{"§7.7<br/>Is every required<br/>seat named and filled?"}
    Q3{"§7.8<br/>Is there a published<br/>seat placement?"}
    G["§7.7 A seat is unnamed or vacant<br/><br/>The Charter is invalid until it is fixed.<br/>The Backup Record Authority verifies and the<br/>Backup Record Custodian holds, or a forum<br/>under §4.7 takes it, and the standing<br/>record stays whole with one custodian"]
    N["§7.2, §7.3 The named holders act<br/><br/>The Charter Role Map names them.<br/>§7.4 to §7.6 exclusions still apply"]
    L["§7.8 Published seat placement decides<br/><br/>Verify-or-Authorize seat: verifies<br/>Record seat: holds<br/>The Initiating seat does neither"]
    I["§7.8 No published seat placement either<br/><br/>Independent verification under §7.4,<br/>or the relying body under §7.9<br/>for informal and small-scope records"]
    X[["Chapter Five §6.7<br/><br/>Outside this file<br/><br/>Gap log, response windows,<br/>and return of custody"]]
    E["§8 Standing Record entered and held<br/><br/>One office verified it; another enters and holds it.<br/>Every entry is attributed:<br/>it names who made it and<br/>under what authority.<br/>§8 governs what the holders do next:<br/>entries, challenges, and corrections"]
    T[["Subcore 10-F — Question 3<br/><br/>Outside this file<br/><br/>Effects on standing are drawn from the<br/>Standing Record and never rewrite it"]]
    S --> Q1
    Q1 -->|"Yes"| Q2
    Q1 -->|"No"| Q3
    Q2 -->|"No"| G
    Q2 -->|"Yes"| N
    Q3 -->|"Yes"| L
    Q3 -->|"No"| I
    G -.->|"§7.7 gap process"| X
    G --> E
    N --> E
    L --> E
    I --> E
    E -.->|"§8 Every effect must<br/>trace to an attributed entry"| T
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

The rules for Standing Records under such a System Charter or Institutional Charter are set out in full in [Subcore 10-A §5 Unnamed Seats in a System Charter or Institutional Charter](subcore_10.010_standing_record_event_types_fields_custody.md#5-unnamed-seats-in-a-system-charter-or-institutional-charter). Their guarantees are:

- **Invalid until fixed:** a System Charter or Institutional Charter that leaves a required record seat or the independent route unnamed is invalid, and a change that would do so is not allowed; [Chapter Five §6.7 Gaps in the Map for Operator Standing Records](core_05.000_charters.md#67-gaps-in-the-map-for-operator-standing-records) owns the gap process.
- **No one fills the seat on the side:** while a required seat is vacant with no valid replacement, no one performs its function. The Standing Record goes to the Backup Record Authority and the Backup Record Custodian, or to a forum under [§4.7 Forum Boundary](#47-forum-boundary), and each Standing Record stays whole with one custodian.
- **Held inside the line, it moves out:** once notice of the gap reaches a forum, a registrar, or the Backup Record Authority, a Standing Record held by an office inside the Chartered Party's Material Control Line moves to the Backup Record Custodian with its full trail.
- **Access is not authority:** a steward asked to fill a seat not given to them declines it, logs the request and the gap, sends the Standing Record on, and keeps their duties to halt, log, preserve, notify, and escalate.

