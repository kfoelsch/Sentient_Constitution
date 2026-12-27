<!-- locale: ko -->
<!-- source-file-sha256: 15a7e92382b88b6159715d30894d454a258aa980001d7db48cad7407bbd0a5e0 -->
<!-- canonical-section-sha256: 7eb9960c01c63723d0ae3d87f9ca6f3207a986b2f485b1651cfdd238d65a3cb6 -->
<!-- source-title: 4.3 Cross-System Interaction Integrity Constraint -->
<!-- source-anchor: #43-cross-system-interaction-integrity-constraint -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="43-cross-system-interaction-integrity-constraint"></a>
#### 4.3 시스템 간 상호작용 무결성 제약

*간단히 말해 시스템은 자신이 의존하고 영향을 미치는 시스템과 함께 평가한다. 피해를 다른 시스템에 넘겨도 피해는 사라지지 않는다.*

시스템은 작동하는 더 넓은 기능 시스템의 일부로 평가해야 한다. 중대하게 관련된 상류 의존성, 하류 영향 및 상호작용 경로를 포함한다. 상호작용이 정의가 규율하는 결과에 중대한 영향을 주면 상호작용 시스템 전체에 정의를 적용해야 한다.

다음의 경우 시스템은 비준수다.
- 다른 시스템과 결합한 행동이 적용 정의를 위반하는 결과를 낳는 경우
- 국소 준수를 유지하려고 영향을 다른 시스템, 집단 또는 환경에 전가하는 경우
- 시스템 경계로 중대하게 관련된 상호작용 영향을 제외하는 경우
