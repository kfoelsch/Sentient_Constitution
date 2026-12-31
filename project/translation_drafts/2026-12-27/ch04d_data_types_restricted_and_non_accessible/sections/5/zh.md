<!-- locale: zh -->
<!-- source-file-sha256: 8a9072b4a60a89a97fbfbb08a97025a600be51c9273e86d13aacab56d6529d08 -->
<!-- canonical-section-sha256: 3060b5215212e52ef17bbdc612c1f8552e8a2e97c88561c8d26efe67a91d9dba -->
<!-- source-title: 5. Type I: Personal Data -->
<!-- source-anchor: #5-type-i-personal-data -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-type-i-personal-data"></a>
### 5. I类：个人数据

*简言之，I类是有关你的信息，包括健康、身份、活动和个人历史。即使删除姓名，只要仍可合理识别你，数据就继续受到保护。*

**访问等级：** 默认受限（[Subcore 4-A §4 访问等级](subcore_04.010_data_types.md#4-access-posture-bands)；[Subcore 4-A §7 数据分类](subcore_04.010_data_types.md#7-data-classifications)）。

**隐私依据：**
- [隐私（信息）](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational)——个人和肖像信息
- [身份数据保护](definitions/subcore_03.continuity_privacy_and_information.md#defc21-identity-data-protection)——与身份关联的推断
- [肖像与文献描绘接口](definitions/subcore_03.continuity_labor_and_economic_floor.md#defc15-likeness-and-documentary-depiction-interface)和[第IX-A条](core_04.010_rights_part_b.md#article-ix-a-self-ownership-of-likeness-and-reputation)（*肖像与名誉自我所有权*）——肖像和声音
- [第VII-A条](core_04.010_rights_part_b.md#article-vii-a-self-ownership-of-body)（*身体自我所有权*）——健康、生物识别及基底关联记录
- [第IX-B条](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights)（*体验与衍生数据权利*）——个体自身互动产生的数据
- [监控边界](definitions/subcore_03.continuity_privacy_and_information.md#defc24-surveillance-boundary)——对个体的记录、监测和活动追踪

**定义：** 有关已识别或可合理识别个体的信息，包括已故个体，以及单独或结合其他可合理获得的信息可合理关联回该个体的信息。它包括个人、关系、行为、健康、财务、身份、归属、参与信息和有关个体的推断。只要重新识别仍有合理可能，化名、删除姓名、此前公布或持有者变更均不终止I类处理。下列例子中的身份和核验材料，如凭证、密钥、签名和标识符，在发挥识别或认证功能时**也属于K类**（[§6 K类](#6-type-k-key--identity-and-verification-data)）。例如
- **凭证与标识符：**
  - **身份凭证、密钥、签名**或等效核验机制
  - **标识符**（持久或依情境），包括跨情境区分个体的**持久设备和广告标识符**
- **联系与系统身份：**
  - **联系和位置信息：** 住所及其他物理地址、电话号码、个人电子邮件地址，以及无物理地址个体可供联系的账号和网络地址
  - **系统级标识符**，将行动与已识别或可合理识别的个体联系起来
  - 在健康或福祉情境中充当身份的**持久化名**
- **创作与参与：**
  - **创作、所有权和行为归属**记录，包括**U类**和**T类**作品授权记录中的创作及权利链内容（[Subcore 4-E §8.4 权利记录](subcore_04.050_data_types_creative_works_and_grants.md#84-the-grant-record)）
  - **身份敏感的参与与同意**记录——正式记录本身确立、核验或绑定个体身份时
- **健康与财务信息：**
  - 可识别个体的**个人健康、临床、福祉及基因组**记录，包括过敏、饮食和用药档案
  - 符合同一个体识别标准的**生物识别或基底关联健康测量**
  - 数据可归于可核验身份时相同的**健康关联**类别
  - 可识别个体的**敏感财务或类似私人**记录

**个人历史包括有关已识别或可合理识别个体的单项事件和历史记录，包括：**
- 交易与转账、购买与付款，以及浏览、搜索、阅读、观看和聆听活动
- 位置、移动、联系人列表、社交关系图、通信和互动元数据、系统访问、设备和应用使用
- 参与和同意信息，包括同意凭据、撤回事件、推断、评分、分类和受众细分

**统一的个人数据底线。** 所有I类数据遵循[Subcore 4-A §4.6 I类个人数据后续转移](subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data)中的后续转移规则。无论信息涉及身份、健康、财务、参与、活动或其他个人事项，禁止出售和经纪的底线均适用。公开可得性不会消除隐私或授权经纪。必要的归属、公​​共监督、生存协调披露、审计和合法替代措施仍由各自的宪法规则及适用的冲突处理程序管辖。

**个人历史保障。** 持有个人历史的系统必须
- **目的与访问：**
  - 仅为具体、明确、正当的目的收集和使用最低必要的信息，不得超出原目的；扩大使用须重新分类并取得所需同意或有正当理由的例外，但[Subcore 4-A §4.6.4 传记与历史使用](subcore_04.010_data_types.md#464-biography-and-historical-use)授权的情形除外
  - 对超出核心运营必要性的使用，依[共同同意完整性标准](subcore_04.010_data_types.md#44-shared-consent-integrity)要求同意，或依**CJS-3.125 §12**（*论证负担与约束规定*）要求有正当理由的例外，但[Subcore 4-A §4.6.4 传记与历史使用](subcore_04.010_data_types.md#464-biography-and-historical-use)规定的传记和历史使用途径除外
  - 在可行时，向个体开放其参与、交换和活动信息、这些信息的用途，以及对其权利、地位或机会有重大影响的推断或分类
- **保留与保护：**
  - 保留时间不得超过正当目的所需，不得超出目的、安全、审计或利益相关方需求所能证明的期限保留细粒度行为历史；定期审查以删除、汇总或去标识，并根据影响、争议和审计需要、可逆性及监控风险调整保留期限
  - 不得用其建立隐蔽或强制性行为画像，包括不透明的社会评分、预测性操纵或不透明、不可质疑且不符合本宪法的差别待遇；损害个体理解、质疑或回应能力的重大信息优势；或未满足N类要求的N类数据推断、近似或重构
  - 不得以可能潜在重构N类或额外I类数据的方式暴露、合并或保留个人历史；汇总、分析或关联使超出原范围的重构或近似成为可能时，适用保护程度更高的义务
  - 不得利用外部、承包商持有、外国伙伴或平行数据流规避直接收集、关联或分析所受的限制

**与N类重叠：** 健康关联数据如实质性地使内部认知或情绪状态的**重构或推断**成为可能，也须满足**N类**要求，并适用**保护程度更高的**义务。

**化名与情境身份：** 在符合问责要求和防止重大伤害的情况下，始终允许化名参与、特定情境身份以及跨系统或情境的身份分离。

**公共与私人联络点：** 个体可保有一个或多个公共联络点及独立的私人联络点，系统必须允许。系统不得要求超出服务严格所需的范围披露私人联络点或将其与公共联络点关联。不得将为一项目的提供的联络点用于在另一情境中联系、匹配或识别个体。公共联络点不构成将其与其他个人数据汇编的许可。这一做法最可靠地保护个体免受后续转移规则无法触及的行为者侵害（见[Subcore 4-A §4.6 I类个人数据后续转移](subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data)中的限制）。

**披露等级：** [Subcore 4-A §4 访问等级](subcore_04.010_data_types.md#4-access-posture-bands)的**默认受限**等级下实行**高度限制**。
- 无**正当化的必要性**，系统不得依**CJS-3.125 §12**（*论证负担与约束规定*）要求跨所有情境的**全局、持久或统一**身份。
