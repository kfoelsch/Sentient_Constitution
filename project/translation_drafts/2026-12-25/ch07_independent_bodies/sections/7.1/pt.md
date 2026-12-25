<!-- locale: pt -->
<!-- source-file-sha256: 9afd6b9242c04da1b47bbc495a89a8182bc279127cc66e6f36f213d09c10ed8d -->
<!-- canonical-section-sha256: 956091932ba81e6dd83089699f2b7e6f1da9dedcc5a4c74e5fb77276db16738f -->
<!-- source-title: 7.1 How the Bodies Connect -->
<!-- source-anchor: #71-how-the-bodies-connect -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 7.1 Como os órgãos se conectam

O gráfico mostra os escritórios em seis grupos. Uma linha entre grupos indica trabalho próximo segundo os subnúcleos e seu rótulo diz o que principalmente circula. Ligações menores, como de Finanças aos escritórios de informação e técnicos, ficam de fora. As ligações de cada escritório estão em [§7.3 Escritórios](#73-the-offices) sob *Trabalha com*. É auxílio de leitura, e valem os subnúcleos e entradas de §7.2 (*Famílias de fóruns*) e §7.3 (*Escritórios*).

```mermaid
flowchart TB
    subgraph SV["Serviços aos seres sencientes"]
        A["Gabinete Eleitoral"]
        K["Gabinete Público de Criação e Invenção"]
        V["Gabinete Público de Educação"]
        O["Gabinete Público Consular e de Tratados"]
        L["Gabinete Público de Reparação e Restauração"]
    end
    subgraph IS["Serviços de informação"]
        D["Gabinete de Informação Pública"]
        I["Gabinete de Divulgação Pública"]
        F["Gabinete de Segurança Pública"]
        X["Gabinete Público de Inteligência"]
    end
    subgraph GO["Governança e supervisão"]
        C["Gabinete de Gestão Pública"]
        B["Gabinete de Política Pública"]
        G["Gabinete de Auditoria Pública"]
        M["Gabinete Público de Apoio de Reserva"]
        W["Gabinete de Revisão de Poderes Excecionais"]
    end
    subgraph FI["Finanças"]
        H["Gabinete Tributário Público"]
        N["Gabinete de Compensação Pública"]
        R["Gabinete de Contratação Pública"]
        U["Gabinete Público de Reserva"]
    end
    subgraph TE["Técnica"]
        E["Gabinete de Risco Público"]
        J["Gabinete de Avaliação da Pesquisa Pública"]
        T["Gabinete Público de Avaliação de Causas Raiz"]
        S["Gabinete de Normas Públicas"]
        Y["Gabinete de Saúde Pública"]
    end
    subgraph IE["Infraestrutura e ecologia"]
        P["Gabinete Público de Infraestrutura"]
        Q["Gabinete Público de Ecologia"]
    end
    GO ---|"prioridades e avaliações"| SV
    GO ---|"medidas para decisões"| IS
    GO ---|"evidências para decisões"| TE
    GO ---|"planos e prioridades"| IE
    FI ---|"remuneração, pessoal e previsões"| GO
    FI ---|"financiamento e contratos"| IE
    IS ---|"listas, registros e dados de resultados"| SV
    IS ---|"dados e evidências"| TE
    SV ---|"evidências e normas"| TE
    IE ---|"normas e evidências"| TE
```

Três escritórios servem a todos os órgãos, por isso suas ligações individuais não aparecem no gráfico.

- **Auditoria:** o escritório público de auditoria verifica os números de cada órgão segundo §4 (*Financiamento protegido*) e §5 (*Capacidade emergencial e aumento*).
- **Reserva:** o escritório público de reserva mantém a reserva de cada órgão segundo §4.2 (*A reserva*).
- **Apoio:** o escritório público de apoio mantém a visão de pessoal de cada órgão e empresta pessoal treinado segundo §5.4 (*Pessoal para aumento*).

O escritório público de tributos paga o piso de financiamento de cada órgão, e o de avaliação de causa raiz pode liderar a análise de falha de qualquer órgão.
