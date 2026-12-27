<!-- locale: pt -->
<!-- source-file-sha256: 4e4f44bb10867d2365be39eac00bac5f999bd6797cc44a0121fd038e829fd7f3 -->
<!-- canonical-section-sha256: a7d3b602291f580c68f450d8723b86fd5eeaff83d81933201d283b0e3f4e56ab -->
<!-- source-title: 5.3 Checking the Result -->
<!-- source-anchor: #53-checking-the-result -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="53-checking-the-result"></a>
#### 5.3 Verificação do resultado

Antes de certificar qualquer resultado, o escritório verifica a contagem por auditorias estatísticas manuais, dados abertos de apuração e equipamentos de votação reforçados:

- **Auditoria após cada votação:** antes da certificação, o escritório compara uma amostra aleatória de cédulas com a contagem por método publicado de limitação de risco e amplia a amostra até atingir a confiança do método. Publica a amostra, o método e os resultados.
- **Dados verificáveis por qualquer pessoa:** o escritório publica os dados das cédulas e da apuração em formato que permita a qualquer pessoa refazê-la sem revelar o voto de nenhum ser senciente, conforme exige o Capítulo Dezenove §6.2 *Registros, requisitos e neutralidade do método*, em *Resultados verificáveis*.
- **Máquinas:** todo software ou dispositivo usado para registrar ou contar votos deve cumprir rigorosas salvaguardas de equipamento e verificação:
  - **Aberto, durável e testado independentemente:** seu projeto e código são publicados para inspeção, deixa um registro em papel ou outro meio durável que qualquer ser senciente pode inspecionar, e um revisor externo o testa antes de cada uso;
  - **Sem rede e verificado antes e depois de cada votação:** as máquinas devem estar fisicamente isoladas, sem hardware sem fio ou de rede externa, e executar instalações verificadas cujos resumos criptográficos são verificados antes da abertura e novamente após o fechamento das urnas, e
  - **Arquitetura de longo prazo apenas ROM:** os adotantes devem avançar para equipamentos de marcação e contagem somente de leitura, cuja imagem ROM, código-fonte e projeto sejam públicos e plenamente auditáveis como **Tipo O** (*Dados básicos de divulgação aberta para supervisão pública*) conforme [o Subnúcleo 4-A §7 Classificações de dados](subcore_04.010_data_types.md#7-data-classifications). Devem conter apenas memória volátil suficiente para uma única cédula até sua impressão, sem armazenamento persistente gravável.
