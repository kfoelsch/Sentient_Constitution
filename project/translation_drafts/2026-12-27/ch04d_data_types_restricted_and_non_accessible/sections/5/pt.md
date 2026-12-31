<!-- locale: pt -->
<!-- source-file-sha256: 8a9072b4a60a89a97fbfbb08a97025a600be51c9273e86d13aacab56d6529d08 -->
<!-- canonical-section-sha256: 3060b5215212e52ef17bbdc612c1f8552e8a2e97c88561c8d26efe67a91d9dba -->
<!-- source-title: 5. Type I: Personal Data -->
<!-- source-anchor: #5-type-i-personal-data -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-type-i-personal-data"></a>
### 5. Tipo I Dados pessoais

*Em termos simples: o tipo I é informação sobre você, inclusive saúde, identidade, atividade e história pessoal. Continua protegida mesmo se seu nome for removido, quando ainda for razoável descobrir quem você é.*

**Acesso:** restrito por padrão ([Subcore 4-A §4 Faixas de acesso](subcore_04.010_data_types.md#4-access-posture-bands); [Subcore 4-A §7 Classificações de dados](subcore_04.010_data_types.md#7-data-classifications)).

**Fundamentos de privacidade:**
- [Privacidade (informacional)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) — informações pessoais e de imagem
- [Proteção de dados de identidade](definitions/subcore_03.continuity_privacy_and_information.md#defc21-identity-data-protection) — inferências ligadas à identidade
- [Interface de imagem e representação documental](definitions/subcore_03.continuity_labor_and_economic_floor.md#defc15-likeness-and-documentary-depiction-interface) e [Artigo IX-A](core_04.010_rights_part_b.md#article-ix-a-self-ownership-of-likeness-and-reputation) (*Autopropriedade da imagem e reputação*) — imagem e voz
- [Artigo VII-A](core_04.010_rights_part_b.md#article-vii-a-self-ownership-of-body) (*Autopropriedade do corpo*) — registros de saúde, biométricos e ligados ao substrato
- [Artigo IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*Direitos sobre dados experienciais e derivados*) — dados próprios derivados de interações
- [Limite de vigilância](definitions/subcore_03.continuity_privacy_and_information.md#defc24-surveillance-boundary) — registro, monitoramento e rastreamento de atividades de sencientes

**Definição:** informação sobre um senciente identificado ou razoavelmente identificável, inclusive falecido, e informação que possa ser razoavelmente vinculada a ele isoladamente ou com outras informações razoavelmente disponíveis. Inclui informação pessoal, relacional, comportamental, de saúde, financeira, de identidade, atribuição e participação, e inferências sobre um senciente. Pseudônimo, remoção do nome, publicação anterior ou mudança de titular não encerram o tratamento de tipo I enquanto a reidentificação for razoavelmente possível. Material de identidade e verificação, como credenciais, chaves, assinaturas e identificadores, é **também tipo K** quando desempenha função de identificação ou autenticação ([§6 Tipo K](#6-type-k-key--identity-and-verification-data)). Inclui

- **Credenciais e identificadores**
  - **credenciais de identidade, chaves, assinaturas** ou mecanismos equivalentes de verificação
  - **identificadores** persistentes ou contextuais, inclusive **identificadores persistentes de dispositivos e publicidade** que individualizam um senciente entre contextos
- **Contato e identidade de sistema**
  - **contato e localização:** residência e outros endereços físicos, telefones, e-mails pessoais e, para um senciente sem endereço físico, os nomes de usuário e endereços de rede que permitem contatá-lo
  - **identificadores de sistema** que ligam ações a um senciente identificado ou razoavelmente identificável
  - **pseudônimos persistentes** quando funcionam como identidade em contexto de saúde ou bem-estar
- **Autoria e participação**
  - registros de **autoria, propriedade e atribuição de ações**, inclusive autoria e cadeia de titularidade dos registros de concessão de obras de **tipo U** e **T** ([Subcore 4-E §8.4 O registro de concessão](subcore_04.050_data_types_creative_works_and_grants.md#84-the-grant-record))
  - registros de **participação e consentimento sensíveis à identidade**, quando o próprio registro oficial estabelece, verifica ou vincula a identidade de um senciente
- **Saúde e finanças**
  - registros **pessoais de saúde, clínicos, de bem-estar e genômicos** quando identificam um senciente, inclusive perfis de alergias, dieta e medicação
  - **medições biométricas ou de saúde ligadas ao substrato** sob o mesmo teste de identificação
  - as mesmas categorias **ligadas à saúde** quando atribuíveis a identidade verificável
  - registros **financeiros sensíveis ou privados semelhantes** quando identificam um senciente

**Histórias pessoais incluem registros de eventos e histórias individuais de um senciente identificado ou razoavelmente identificável, incluindo**

- transações e transferências, compras e pagamentos, navegação, busca, leitura, visualização e escuta
- localização, movimento, contatos, grafos sociais, metadados de comunicação e interação, acesso a sistemas e uso de dispositivos e aplicativos
- participação e consentimento, inclusive comprovantes e revogações, e inferências, pontuações, classificações e segmentos de público

**Um piso comum de dados pessoais.** Todos os dados de tipo I seguem a regra de transferência posterior do [Subcore 4-A §4.6 Transferência posterior de dados pessoais de tipo I](subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data). Seu piso contra venda e corretagem aplica-se a identidade, saúde, finanças, participação, atividade ou outro assunto pessoal. A disponibilidade pública não elimina a privacidade nem autoriza corretagem. A atribuição exigida, a supervisão pública, a divulgação para coordenação de sobrevivência, a auditoria e os substitutos lícitos continuam sujeitos a suas próprias regras constitucionais e ao processo de conflito aplicável.

**Salvaguardas de histórias pessoais.** Os sistemas que as mantêm devem
- **Finalidade e acesso**
  - coletar e usar apenas o mínimo necessário para finalidade específica, definida e legítima, sem exceder a original. Ampliar o uso exige reclassificação e consentimento exigido ou exceção justificada, salvo autorização do [Subcore 4-A §4.6.4 Biografia e uso histórico](subcore_04.010_data_types.md#464-biography-and-historical-use)
  - exigir consentimento conforme o [padrão comum de integridade do consentimento](subcore_04.010_data_types.md#44-shared-consent-integrity), ou exceção justificada sob **CJS-3.125 §12** (*termos de ônus de justificação e restrição*), para uso além da necessidade operacional essencial, salvo as vias biográficas e históricas do [Subcore 4-A §4.6.4 Biografia e uso histórico](subcore_04.010_data_types.md#464-biography-and-historical-use)
  - dar aos sencientes acesso, quando viável, a seus dados de participação, troca e atividade, suas finalidades e as inferências ou classificações materiais que afetem direitos, posição ou oportunidades
- **Retenção e proteção**
  - guardar dados apenas pelo tempo necessário à finalidade justificada. Não guardar históricos comportamentais detalhados além do justificado pela finalidade, segurança, auditoria ou necessidade das partes interessadas. Revisá-los periodicamente para exclusão, agregação ou desidentificação e ajustar a retenção ao impacto, disputas, auditoria, reversibilidade e risco de vigilância
  - não usá-los para criar perfis comportamentais ocultos ou coercivos, inclusive pontuação social opaca, manipulação preditiva ou tratamento diferenciado sem transparência, possibilidade de contestação e alinhamento constitucional. Tampouco para vantagens informacionais materiais que impeçam compreender, contestar ou responder, nem para inferir, aproximar ou reconstruir dados de tipo N sem cumprir seus requisitos
  - não expor, combinar ou reter histórias de modo a permitir reconstrução latente de dados de tipo N ou de dados adicionais de tipo I. Aplicar as obrigações mais protetoras quando agregação, análise ou vinculação permitir reconstrução ou aproximação além do escopo original
  - não usar fluxos externos, de contratados, parceiros estrangeiros ou paralelos para contornar limites aplicáveis à coleta, vinculação ou análise diretas

**Sobreposição com tipo N:** quando dados ligados à saúde permitem materialmente reconstruir ou inferir estados cognitivos ou emocionais internos, devem também cumprir os requisitos de **tipo N**, aplicando as obrigações mais protetoras.

**Pseudonímia e identidade contextual:** participação pseudônima, identidades específicas de contexto e separação de identidades entre sistemas ou contextos são sempre permitidas quando compatíveis com responsabilização e prevenção de dano material.

**Pontos de contato públicos e privados:** um senciente pode manter um ou mais contatos públicos e outros privados separados. O sistema deve permitir isso. Não pode exigir revelar contato privado ou vinculá-lo a um público além do estritamente necessário ao serviço. Não pode usar contato dado para uma finalidade para alcançar, associar ou identificar o senciente em outro contexto. Um contato público não autoriza compilá-lo com outros dados sobre o senciente. Essa prática protege o senciente de atores que a regra de transferência posterior não alcança (veja os limites no [Subcore 4-A §4.6 Transferência posterior de dados pessoais de tipo I](subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data)).

**Divulgação:** **alta restrição** na faixa **restrito por padrão** ([Subcore 4-A §4 Faixas de acesso](subcore_04.010_data_types.md#4-access-posture-bands)).
- Nenhum sistema pode exigir identidade **global, persistente ou unificada** em todos os contextos sem **necessidade justificada** conforme **CJS-3.125 §12** (*termos de ônus de justificação e restrição*).
