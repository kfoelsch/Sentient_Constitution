<!-- locale: zh -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 42042cc2d4e08248b9be9fd27a84ab363c916d62fe155ee782a43b5db5302437 -->
<!-- source-title: 1. Purpose, Role, and Scope -->
<!-- source-anchor: #1-purpose-role-and-scope -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="1-purpose-role-and-scope"></a>
### 1. 目的、作用与范围

<details>
<summary><strong><span style="color: #2563eb;">溯源</span></strong></summary>

- 上游: [第八章 系统一致性认证](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) (8.000); [子核心8-B 系统一致性认证评估](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- 参照阅读:
  - [风险](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
  - [重大影响](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact);
  - [依赖](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency); 以及
  - [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*系统分类机制*).

</details>

<br>

*简而言之，本文件说明系统的利害有多重大。每个系统根据实际影响获得影响等级和依赖类型，该等级决定其在宪法各处承担的审查、义务和管理照护程度。*

**目的：** 子核心8-A确立统一的宪法标准，按实际风险、影响和依赖对系统分类，使义务、监督和管理责任与利害程度相称。

**作用：** 所在位置：

- [第八章 系统一致性认证](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) 以及 [子核心8-B — 系统一致性认证 — 评估](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) 将系统分类用于认证与审查。
- [第三章 基础定义](core_03.000_definitions_home.md#chapter-three-foundational-definitions) 规定以下正式定义： *风险*, *重大影响*, 以及 *依赖*; 本子核心规定如何运用这些含义对系统分类。
- [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*系统分类机制*) 规定记录、披露、审计和质疑分类的程序。 §9 (*简易分类质疑程序*) 规定有关以下事项的质疑如何处理： [领域特定重大性](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) 。
- [CS-19.305](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship) (*关键系统管理*) 规定管理者义务。 [子核心9-A §6 作为管理者的分类](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) 决定谁是管理者。

**子核心范围：** 本子核心涵盖：

- **系统分类：**
  - [§3 如何对系统分类](#3-how-to-classify-a-system) 规定步骤、系统边界、核心维度（风险、影响、依赖和综合效应）、生存时间范围、运行关键性以及时间与对抗动态；
  - [§4 确定系统等级](#4-finding-the-system-class) 规定检验顺序、适用最高等级规则和风险线，并按风险、影响与依赖比较五个影响等级；
  - [§5 系统等级检验](#5-the-system-class-tests) 规定以下等级的完整检验： **A类**, **B类**, **C类**, **L类**, 以及 **P类**;
  - [§6 依赖类型（Dep-A–P）](#6-dependency-types-dep-ap) 定义标准化依赖类别 (**Dep-A** 至 **Dep-P**);
- **义务与重新分类：**
  - [§7 各系统等级义务](#7-duties-for-each-system-class) 指向分级义务，由以下规定 [子核心8-G 按系统等级规定的义务](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) 规定；
  - [§8 重新分类](#8-reclassification) 规定何时重新评估、评估深度、升级条件及内部人员如何报告越线；
- **质疑与实例：**
  - [§9 简易分类质疑程序](#9-light-classification-challenge-procedure) 规定如何质疑分类而不关闭任何一方；并
  - [§10 一般适用实例](#10-ordinary-application-examples) 说明检验如何适用于市场、平台和其他中介。
