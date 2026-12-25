<!-- locale: es -->
<!-- source-file-sha256: 9afd6b9242c04da1b47bbc495a89a8182bc279127cc66e6f36f213d09c10ed8d -->
<!-- canonical-section-sha256: 956091932ba81e6dd83089699f2b7e6f1da9dedcc5a4c74e5fb77276db16738f -->
<!-- source-title: 7.1 How the Bodies Connect -->
<!-- source-anchor: #71-how-the-bodies-connect -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 7.1 Cómo se conectan los organismos

El gráfico muestra las oficinas en seis grupos. Una línea entre dos grupos significa que las oficinas de ellos trabajan estrechamente juntas bajo sus subcórneres, y su etiqueta indica lo que pasa principalmente entre ellos. Los enlaces más claros, como los de Finanzas a las oficinas de información y técnicas, se omiten del gráfico. Los propios enlaces de cada oficina están bajo *Trabaja con:* en [§7.3 Las Oficinas](#73-the-offices). Es una ayuda de lectura: los subcórneres y las entradas en §7.2 (*Las Familias del Foro*) y §7.3 (*Las Oficinas*) controlan.

```mermaid
flowchart TB
    subgraph SV["Servicios para los seres sintientes"]
        A["Electoral"]
        K["Creación e Invención"]
        V["Educación"]
        O["Consular y Tratado"]
        L["Remedio y Restauración"]
    end
    subgraph IS["Servicios de información"]
        D["Información"]
        I["Revelación"]
        F["Seguridad"]
        X["Inteligencia"]
    end
    subgraph GO["Gobierno y supervisión"]
        C["Custodia"]
        B["Política"]
        G["Auditoría"]
        M["Batería de respaldo"]
        W["Reseña de Poderes Excepcionales"]
    end
    subgraph FI["Finanzas"]
        H["Impuesto"]
        N["Compensación"]
        R["Contratación"]
        U["Reservar"]
    end
    subgraph TE["Técnico"]
        E["Riesgo"]
        J["Evaluación de la investigación"]
        T["Evaluación de la causa raíz"]
        S["Estándares"]
        Y["Salud"]
    end
    subgraph IE["Infraestructura y ecología"]
        P["Infraestructura"]
        Q["Ecología"]
    end
    GO ---|"prioridades y evaluaciones"| SV
    GO ---|"medidas para las decisiones"| IS
    GO ---|"evidencia para las decisiones"| TE
    GO ---|"planes y prioridades"| IE
    FI ---|"salarios, personal y pronósticos"| GO
    FI ---|"financiación y contratos"| IE
    IS ---|"vueltas, registros y datos de resultados"| SV
    IS ---|"datos y pruebas"| TE
    SV ---|"evidencia y estándares"| TE
    IE ---|"estándares y evidencia"| TE
```

Tres oficinas sirven a todos, por lo que el gráfico no traza su vínculo con cada organismo:

- **Auditoría:** la Oficina de Auditoría Pública verifica las cifras de cada organismo, en virtud de los §§4 (*Financiación Protegida*) y §5 (*Capacidad de Emergencia y Aumento*).
- **Reserva:** la Oficina de Reserva Pública mantiene la reserva de todo organismo, según el §4.2 (*La Reserva*).
- **Contención:** la Oficina de Contención Pública mantiene una visión de la dotación de personal de cada persona y proporciona personal capacitado, según el §5.4 (*Dotación de personal en una emergencia*).

La Oficina de Impuestos Públicos paga el nivel de financiación de todos, y la Oficina de Evaluación de Causa Raíz Pública puede dirigir el análisis del fracaso de cualquier persona.
