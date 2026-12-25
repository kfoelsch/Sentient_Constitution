<!-- locale: es -->
<!-- source-file-sha256: 9afd6b9242c04da1b47bbc495a89a8182bc279127cc66e6f36f213d09c10ed8d -->
<!-- canonical-section-sha256: 956091932ba81e6dd83089699f2b7e6f1da9dedcc5a4c74e5fb77276db16738f -->
<!-- source-title: 7.1 How the Bodies Connect -->
<!-- source-anchor: #71-how-the-bodies-connect -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 7.1 Cómo se conectan los organismos

El gráfico muestra las oficinas en seis grupos. Una línea entre dos grupos significa que las oficinas de ellos trabajan estrechamente juntas bajo sus subcórneres, y su etiqueta indica lo que pasa principalmente entre ellos. Los enlaces más claros, como los de Finanzas a las oficinas de información y técnicas, se omiten del gráfico. Los propios enlaces de cada oficina están bajo. *Trabaja con:* en [§7.3 Las Oficinas](#73-the-offices). Es una ayuda de lectura: los subcórneres y las entradas en §7.2 (*Las Familias del Foro*) y §7.3 (*Las Oficinas*) controlan.

```mermaid
flowchart TB
    subgraph SV["Servicios a los seres sintientes"]
        A["Oficina Electoral"]
        K["Oficina Pública de Creación e Invención"]
        V["Oficina Pública de Educación"]
        O["Oficina Pública Consular y de Tratados"]
        L["Oficina Pública de Reparación y Restauración"]
    end
    subgraph IS["Servicios de información"]
        D["Oficina de Información Pública"]
        I["Oficina de Divulgación Pública"]
        F["Oficina de Seguridad Pública"]
        X["Oficina Pública de Inteligencia"]
    end
    subgraph GO["Gobernanza y supervisión"]
        C["Oficina de Custodia Pública"]
        B["Oficina de Política Pública"]
        G["Oficina de Auditoría Pública"]
        M["Oficina Pública de Respaldo"]
        W["Oficina de Revisión de Poderes Excepcionales"]
    end
    subgraph FI["Finanzas"]
        H["Oficina Tributaria Pública"]
        N["Oficina de Compensación Pública"]
        R["Oficina de Contratación Pública"]
        U["Oficina Pública de Reserva"]
    end
    subgraph TE["Técnica"]
        E["Oficina de Riesgos Públicos"]
        J["Oficina de Evaluación de Investigación Pública"]
        T["Oficina Pública de Evaluación de Causas Raíz"]
        S["Oficina de Normas Públicas"]
        Y["Oficina de Salud Pública"]
    end
    subgraph IE["Infraestructura y ecología"]
        P["Oficina Pública de Infraestructura"]
        Q["Oficina Pública de Ecología"]
    end
    GO ---|"prioridades y evaluaciones"| SV
    GO ---|"medidas para decisiones"| IS
    GO ---|"pruebas para decisiones"| TE
    GO ---|"planes y prioridades"| IE
    FI ---|"remuneración, personal y previsiones"| GO
    FI ---|"financiación y contratos"| IE
    IS ---|"listas, registros y datos de resultados"| SV
    IS ---|"datos y pruebas"| TE
    SV ---|"pruebas y normas"| TE
    IE ---|"normas y pruebas"| TE
```

Tres oficinas sirven a todos, por lo que el gráfico no traza su vínculo con cada cuerpo:

- **Auditoría:** la Oficina de Auditoría Pública verifica las cifras de cada organismo, en virtud de los §§4 (*Financiación Protegida*) y §5 (*Capacidad de Emergencia y Aumento*).
- **Reserva:** la Oficina de Reserva Pública mantiene la reserva de todo cuerpo, según el §4.2 (*La Reserva*).
- **Respaldo:** la Oficina Pública de Respaldo sigue la dotación de personal de cada órgano y le presta personal capacitado según el §5.4 (*Dotación para un aumento de trabajo*).

La Oficina Tributaria Pública paga el piso de financiación de cada órgano, y la Oficina Pública de Evaluación de Causas Raíz puede dirigir el análisis de la falla de cualquier órgano.
