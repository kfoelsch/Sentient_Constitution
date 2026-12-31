<!-- locale: ko -->
<!-- source-file-sha256: 973c9455109ccbe6530c066ba40b2f33546b8447a9d468422828af3fd30c0a7e -->
<!-- canonical-section-sha256: a38727b4d3a430737a251801e72cfb370ed01c71598150acb1dd50143a26e38e -->
<!-- source-title: 3. Overview: The Five Pushes and the Phase-Gate Loop -->
<!-- source-anchor: #3-overview-the-five-pushes-and-the-phase-gate-loop -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-overview-the-five-pushes-and-the-phase-gate-loop"></a>
### 3. 개요: 다섯 작업과 단계 관문 순환

<details>
<summary><strong><span style="color: #2563eb;">출처</span></strong></summary>

- 상위: [제XXXIII조](core_04.060_rights_part_g.md#article-xxxiii-adoption-transition-governance-continuity-and-re-baselining)(*채택 전환 거버넌스, 연속성 및 기준 재설정*)와 [제XXV-E조](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation)(*인정된 감각 주체와 비영토적 참여*).
- 함께 읽기: [채택 전환 관문](definitions/subcore_03.continuity_adoption_and_transition.md#defo-i1-adoption-transition-gate).

</details>

<br>

*쉽게 말해 모든 채택 전환은 첫날 자제 의무와 기준 측정으로 시작한다. 실제 여건에 맞춘 다섯 작업을 병행하고 검증된 단계 관문에서 진척을 점검하며 관문이 정체되면 적법한 이탈 경로를 사용하고 채택 헌장이 인계받으면 끝난다.*

화살표는 각 작업의 의존 관계를 보인다. 앞 작업이 끝나야 다음이 시작한다는 뜻은 아니며 다섯 작업은 병행된다. 원 A는 이탈 경로가 **작업 1**(*기존 현황 파악*)로 돌아가는 곳이다.

```mermaid
flowchart TB
    A2((A))
    Start(["1일: 채택 문서 발효<br/><br/>자제 의무가 구속력을 갖고 채택 전환 기록을 열며 시작값을 측정한다."])

    P1["§4 작업 1: 기존 현황 파악<br/><br/>기존 기관, 시스템, 권력 중심, 격차와 외부 접점을 목록화한다"]
    P2["§5 작업 2: 헌법적 역할에 자격 대응·보완<br/><br/>잠정 승인, 보완 및 비기존 경로로 기존 자격을 헌법적 역할에 대응한다"]
    P3["§6 작업 3: 헌법적 공공기관 구축<br/><br/>제칠장의 기반 사무소, 포럼, 감독, 감사 및 구제를 마련한다"]
    P5["§8 작업 5: 신규 기관과 시스템을 첫날부터 정합화<br/><br/>모든 신규 기관, 시스템 및 실질적 확장을 1일부터 정합화한다"]
    P4["§7 작업 4: 기존 기관과 시스템 전환<br/><br/>헌장을 재제정하고 공백 없이 우선순위대로 이전하며 시정 불가 자산은 자산 시정에 맡긴다"]

    Culture["§9 역량, 인력과 시민 준비<br/><br/>관리자 훈련, 공공 이해와 이의 및 보고 관행"]
    Gate{"§10 검증 관문과 집행 준비 점검"}
    Offramp["제XXXIII-F조: 이탈 경로 또는 기준 재설정<br/><br/>검증을 복구하고 날짜나 책임자를 조정한다(최저 기준이나 시작 측정값을 바꾸지 않음)"]
    End(["상시 운영: 채택 헌장 공개<br/><br/>임시 권한이 만료되고 채택 전환 기록을 보관한다"])
    A1((A))

    M["&nbsp;"]
    A2 ~~~~~ P4
    A2 --> P1
    Start --> P1
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start --> P2
    Start --> P5
    P1 --> P4
    P1 --> P3
    M ~~~ P3
    P2 --> P3
    P3 --> P4
    P3 --> Culture
    P3 --> P5
    P4 --> Gate
    P4 --> Culture
    P5 --> Culture
    P5 --> Gate
    Culture --> Gate
    Gate -- "정체 또는 실패" --> Offramp
    Gate -- "기준 충족" --> End
    Offramp --> A1

    style Start fill:#1e293b,stroke:#2563eb,color:#ffffff
    style P1 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P2 fill:#1e293b,stroke:#0f766e,color:#ffffff
    style P3 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P4 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P5 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style Culture fill:#1e293b,stroke:#0f766e,color:#ffffff
    style Gate fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Offramp fill:#1e293b,stroke:#9333ea,color:#ffffff
    style End fill:#1e293b,stroke:#2563eb,color:#ffffff
    style A1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style A2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style M fill:none,stroke:none,color:#111111
```

**도입 유형별 조정:** 다섯 작업은 획일적 순서가 아니며 비중은 도입 주체의 초기 현실에 맞춘다.

- **가상 우선 및 비영토적 도입 주체**([제XXV-E조](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation)(*인정된 감각 주체와 비영토적 참여*)): 이전할 기존 공공기관이 적은 경우가 많으므로 다음과 같다.
- **작업 2**(*헌법적 역할에 자격 대응·보완*), **작업 3**(*헌법적 공공기관 구축*), **작업 5**(*신규 기관과 시스템을 첫날부터 정합화*)가 주된 부담을 맡고,
- **작업 1**(*기존 현황 파악*)은 아직 채택하지 않은 외부 관할과의 접점 및 마찰 지점 파악에 집중한다.
- **영토 기반 도입 주체:** 기존 재판 기구, 기관, 공익사업 및 기존 기반시설은 생존 필수 서비스를 중단하지 않고 이전해야 하므로 다음과 같다.
- **작업 1**(*기존 현황 파악*)과 **작업 4**(*기존 기관과 시스템 전환*)의 업무량이 크고,
- **작업 2**(*헌법적 역할에 자격 대응·보완*), **작업 3**(*헌법적 공공기관 구축*), **작업 5**(*신규 기관과 시스템을 첫날부터 정합화*)가 함께 진행된다.
- **연방형 및 부분 도입 주체:** 구성 체제는 일부 업무를 공유하고 나머지는 스스로 수행한다.
- **구성 체제 간 조정:** **작업 2**(*헌법적 역할에 자격 대응·보완*)의 공동 자격 기준과 **작업 3**(*헌법적 공공기관 구축*)의 공동 공공기관,
- **각 구성원이 수행:** **작업 1**(*기존 현황 파악*)과 **작업 4**(*기존 기관과 시스템 전환*)에 따른 자체 이전.
