<!-- locale: ko -->
<!-- source-file-sha256: 6d548d329a1f705a2f33831897260896bd62d655c7ba9557921717d1699ab55d -->
<!-- canonical-section-sha256: 8f234af7916f8c81567928b1117f8c006348d1f0e64f6cdda7a98bfb450e4c66 -->
<!-- source-title: 3. Contents of the Standing Records Used -->
<!-- source-anchor: #3-contents-of-the-standing-records-used -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-contents-of-the-standing-records-used"></a>
### 3. 사용되는 지위 기록의 내용

<details>
<summary><strong><span style="color: #2563eb;">참조 경로</span></strong></summary>

- 상위 참조: [Subcore 10-A §4 Standing Record Fields](subcore_10.010_standing_record_event_types_fields_custody.md#4-standing-record-fields).
- 함께 읽기: [Subcore 10-B §6.1 Minimum Record Contents](subcore_10.020_standing_assessment.md#61-minimum-record-contents).

</details>

<br>

*쉽게 말해 각 경로는 이 필드를 갖춘 자체 검증 지위 기록을 가져온다.*

결정은 적용 축마다 다음 검증된 지위 기록 하나를 사용한다.

- 기여가 적용되면 다음을 포함한 **기여 지위 기록**을 사용한다.
  - **사실과 슬롯:**
    - 검증된 사실
    - 기여 축 슬롯
  - **증거, 범위 및 시간:**
    - 뒷받침 증거
    - 범위
    - 기간
  - **상태와 기술자:**
    - 심사 상태 및
    - 기여 기술자
- 위반이 적용되면 다음을 포함한 **위반 지위 기록**을 사용한다.
  - **사실과 슬롯:**
    - 검증된 사실
    - 위반 축 슬롯
  - **증거, 범위 및 시간:**
    - 뒷받침 증거
    - 범위
    - 기간
  - **상태, 성격과 기술자:**
    - 심사 상태 및
    - 절차 또는 대응 성격 및
    - 위반 기술자

