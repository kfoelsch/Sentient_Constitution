<!-- locale: ko -->
<!-- source-file-sha256: 8a9072b4a60a89a97fbfbb08a97025a600be51c9273e86d13aacab56d6529d08 -->
<!-- canonical-section-sha256: 94003910c6632ff5468be11070b623a050489b1d0754e7be8e97848498c46a6d -->
<!-- source-title: 5.1 Type I Access and Handling Duties -->
<!-- source-anchor: #51-type-i-access-and-handling-duties -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="51-type-i-access-and-handling-duties"></a>
#### 5.1 유형 I 접근 및 처리 의무

<details>
<summary><strong><span style="color: #2563eb;">참조 경로</span></strong></summary>

- Topic routing (mandatory read-with): [Subcore 4-B §7.1 신원 자기 소유와 복구 가능성](subcore_04.020_data_governance_and_control.md#71-identity-self-ownership-and-recoverability).
- Topic routing (mandatory read-with): [Subcore 4-A §4](subcore_04.010_data_types.md#4-access-posture-bands) (*Access-posture bands* — restricted by default; shared anti-abuse limits; shared consent integrity; Type H, Type I, and Type K anti-capture limits).
- 함께 읽기: [§7 유형 N](#7-type-n-neurocognitive-and-internal-data); **제VII-A조** (*신체 자기 소유*); **CJS-3.130 §17** (*interoperability, portability, and exit-integrity terms*); **제XXVII-A조** (*안보, 정보 및 비밀 권력의 한계*).

</details>

<br>

*간단히 말해 개인 데이터는 제공되거나 허가된 목적에 필요한 만큼만 사용한다. 추가 공유에는 개인의 동의나 헌법에 명시된 다른 권한이 필요하다. 신원 자기 소유와 복구 가능성을 실질적으로 유지하고 개인 데이터를 영구 추적이나 참여의 차단 수단으로 만들지 않는다.*

**핵심 의무.** 개인 데이터는 돌봄, 요청한 서비스, 검증, 귀속 또는 책임성 등 수집되거나 허가된 목적에 기여해야 하며, 개인을 불필요한 위험, 강압 또는 자율성 상실에 노출해서는 안 된다.

**접근.** 시스템은 다음을 해야 한다.
- 감사, 재판 및 시스템 무결성을 포함해 허가된 목적에 필요한 범위로 접근을 제한한다. **신원, 저작 또는 소유권**을 검증할 때 [§6 유형 K](#6-type-k-key--identity-and-verification-data)의 **유형 K** 무결성 의무도 적용한다.
- 그 목적과 [Subcore 4-A §4.6.2 공개, 동의 및 공유](subcore_04.010_data_types.md#462-disclosure-consent-and-sharing)의 허가 경로를 넘어 공개할 때에는 다음 중 하나를 요구한다.
  - [Subcore 4-A §4 접근 등급](subcore_04.010_data_types.md#4-access-posture-bands)의 공통 동의 무결성 기준을 충족하는 동의
  - **CJS-3.125 §12**(*정당화 부담과 제약 규정*)에 따른 **정당화되고 문서화된 예외**
  - [Subcore 4-A §4.6.4 전기 및 역사적 이용](subcore_04.010_data_types.md#464-biography-and-historical-use)에 따른 권한
- [Subcore 4-B §7.1 신원 자기 소유와 복구 가능성](subcore_04.020_data_governance_and_control.md#71-identity-self-ownership-and-recoverability)에 따른 **철회, 교체, 정정 및 복구 가능성** 의무를 유지한다.

**처리 — 금지.** 유형 H, I, K에 공통인 포획 방지 제한은 중앙집중과 보안·정보 시스템의 감시목록 등재, 맥락 간 추적, 신념 연계 프로파일링을 포함하여 [Subcore 4-A §4 접근 등급](subcore_04.010_data_types.md#4-access-posture-bands)에 규정된다. 중개나 착취를 위한 **유형 I 개인 데이터**의 판매, 거래, 재판매 목적 구매 또는 취합 금지는 같은 절의 [재전송 규칙](subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data)에 규정된다.
