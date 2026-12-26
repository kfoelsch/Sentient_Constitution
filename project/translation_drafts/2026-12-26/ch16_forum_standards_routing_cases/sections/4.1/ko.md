<!-- locale: ko -->
<!-- source-file-sha256: b63d3fc34ba0e3ddd4a70d5641b1508867792ffecb3c22da21b863d4f8f04824 -->
<!-- canonical-section-sha256: cec26b6c8041ba366d3d17af96262c3a4cf70213b04d9fd3fa96587c7b9f0d0a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 분쟁 처리 순서

<a id="dispute-sequencing"></a>
이미 승인된 시스템, 기관 또는 결정 영역의 일반 분쟁은 두 단계로 진행된다.

- 먼저 이의와 적법 절차를 위한 공표된 [시스템 이해관계자 참여](definitions/collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight) 경로를 이용한다.
- 다음 경우 이 장은 **제4절**에 따라 주요 쟁점에 맞는 기관으로 사안을 보낸다.
  - 결과에 여전히 다툼이 있다;
  - 경로가 없다;
  - 경로가 포획되었다; 또는
  - 필요한 구제를 적법하게 제공할 수 없다.

세 규칙은 이 순서가 지연 수단이 되지 않게 한다.

- **청렴성**, **기술 심의 분야**, **환경**, **헌법** 기관은 그 영역이 주요 쟁점이면 기본적으로 주도한다. 이것이 정상 순서다.
- 미완료 내부 절차, "소진" 표지 또는 내부 심사 미완료 주장은 주도를 지연하거나 실질 판단을 밀어내거나 **제XXX-C조**(*적시 해결과 지연 방지 최저선*)의 기간을 소모해서는 안 된다.
- 기다림이 권리, 증거, 독립성 또는 상실의 실질적 회복 방법을 중대하게 위협하면 직접 접근은 열려 있다.

```mermaid
flowchart TB
  dispute[이미 승인된 시스템 내 일반 분쟁]
  challengePath[["공개된 이해관계자 시스템 참여 이의 경로<br/><br/>이 장의 범위 밖"]]
  stillOpen["여전히 다툼이 있거나 부재, 포획 또는 구제 불가"]
  route[제16장이 주요 이해관계에 따라 분류]
  lead["주관 계열: 감각적 존재, 기술, 기관, 환경, 청렴성 또는 헌법"]
  direct["지연이 권리, 증거, 독립성 또는 회복을 위협하면 직접 접근"]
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
