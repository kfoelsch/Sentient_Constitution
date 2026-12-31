<!-- locale: pt -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. Testes das classes de sistema

<details>
<summary><strong><span style="color: #2563eb;">Referências</span></strong></summary>

- **Encaminhamento temático:**
  - [§3](#3-how-to-classify-a-system) (*Como classificar um sistema*).
  - [§6](#6-dependency-types-dep-ap) (*Tipos de dependência* — frequentemente coincidem com a classe do sistema).
  - [§3.3 Prazos de sobrevivência](#33-survival-timeframes), [Subnúcleo 8-G §9.1 Falha e resiliência](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), e [Subnúcleo 8-G §9.2 Continuidade](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Governança, divulgação e contestação da classificação*).
- **Ler junto com:**
  - **Termos de implementação:**
    - **Compreensibilidade e divulgação:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Gestão responsável da compreensibilidade e da complexidade*); **Artigo XX** (*Gestão responsável da compreensibilidade e da complexidade*);
      - **CJS-3.120 §8** (*Participação: termos de compreensibilidade e acessibilidade cognitiva*)–
      - **CJS-3.120 §10** (*Participação: termos de suficiência de divulgação e observabilidade*),
    - **Verificação (Classe C):** **CJS-3.110 §5** (*Supervisão: termos de verificação independente e integridade de alegações*);
    - **Continuidade:**
      - **CJS-3.130 §16** (*Continuidade: termos de integridade e divulgação de dependências*),
      - **CJS-3.130 §19** (*Continuidade: termos de degradação gradual e integridade dos modos de falha*),
      - **CJS-3.130 §21** (*Continuidade: termos de robustez adversarial e resistência ao abuso*).
  - [CS-19.305 §11 Governança integrada de risco (Classe A/B)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*honestidade material do registro de classificação*).
  - [Risco existencial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk); [Falha em cascata](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 «sistêmico» local](#cs-local-systemic-classification-language).

</details>

<br>

*Em termos simples: este é o teste completo de cada classe de sistema, da Classe A à Classe P. A tabela da seção anterior é a versão breve.*

Esta seção apenas determina a classe adequada. As tabelas posteriores dizem o que vem a seguir para cada classe, da Classe A à Classe P:

- [§6 Tipos de dependência (Dep-A–P)](#6-dependency-types-dep-ap): o segundo resultado a registrar junto à classe do sistema
- [Subnúcleo 8-G Deveres por classe de sistema](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): os deveres que uma Parte Operadora deve cumprir para um sistema de cada classe e seu rigor
- [§8 Reclassificação](#8-reclassification): quando um sistema deve ser testado novamente e como passa a uma classe superior
