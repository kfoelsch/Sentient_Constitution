<!-- locale: pt -->
<!-- source-file-sha256: 15a7e92382b88b6159715d30894d454a258aa980001d7db48cad7407bbd0a5e0 -->
<!-- canonical-section-sha256: f47733d72db11017543471df41b00a02ff7531e2811640daa0d5b9e9b2a39e63 -->
<!-- source-title: 4.4 Temporal Integrity and Continuity Constraint -->
<!-- source-anchor: #44-temporal-integrity-and-continuity-constraint -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="44-temporal-integrity-and-continuity-constraint"></a>
#### 4.4 Restrição de integridade temporal e continuidade

*Em termos simples: a conformidade deve durar. Passar uma vez ou numa etapa da vida do sistema não basta.*

Todos os componentes devem ser satisfeitos continuamente nas condições funcionais plenas ao longo do ciclo de vida.

A conformidade deve ser mantida no tempo, inclusive em atualizações, mudanças de versão, retreinamento, reconfiguração e mudanças de contexto de implantação.

Um sistema não está conforme quando
- demonstra conformidade apenas num momento ou sob observação limitada;
- mudanças degradam ou invalidam componentes antes satisfeitos;
- a conformidade se fragmenta entre etapas de modo que nenhuma satisfaça todos os componentes em condições plenas.
