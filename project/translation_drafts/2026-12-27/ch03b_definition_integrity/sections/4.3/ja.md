<!-- locale: ja -->
<!-- source-file-sha256: 15a7e92382b88b6159715d30894d454a258aa980001d7db48cad7407bbd0a5e0 -->
<!-- canonical-section-sha256: 7eb9960c01c63723d0ae3d87f9ca6f3207a986b2f485b1651cfdd238d65a3cb6 -->
<!-- source-title: 4.3 Cross-System Interaction Integrity Constraint -->
<!-- source-anchor: #43-cross-system-interaction-integrity-constraint -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="43-cross-system-interaction-integrity-constraint"></a>
#### 4.3 システム間相互作用の完全性制約

*要するに、システムは依存し影響する他のシステムとともに評価する。害を別のシステムへ移しても害は消えない。*

システムは、それが稼働するより広い機能的システムの一部として評価する。重大に関連する上流の依存関係、下流の影響、相互作用の経路を含む。相互作用が定義の規律する結果に重大な影響を及ぼす場合、定義を相互作用するシステム全体に適用する。

次の場合は不遵守である。
- 他のシステムとの行動の組合せが、適用定義に反する結果を生む。
- 局所的な遵守を保つため、影響を他のシステム、集団、環境に転嫁する。
- システム境界を使って重大な相互作用の影響を除外する。
