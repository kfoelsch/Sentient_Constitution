<!-- locale: es -->
<!-- source-file-sha256: 4e120e5edeb7b649670d5bc430d1f0e1dc62af8192c4016d0b348dcbf63a5bc7 -->
<!-- canonical-section-sha256: faccede35467ff9370ebfbd8716dde0b9432b10c144e6c01915a7719d75159dc -->
<!-- source-title: 7.2 Capacity -->
<!-- source-anchor: #72-capacity -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="72-capacity"></a>
#### 7.2 Capacidad

Un asunto solo va a un respaldo con capacidad de decidirlo a tiempo:

- **Medida publicada:** Un respaldo tiene capacidad si sus cifras publicadas están por debajo del umbral de acumulación grave según **CF-16.445 §6** (*Umbrales y alertas de desempeño*), o, si no es foro, por debajo del umbral correspondiente que publican sus propias reglas de capacidad según **CI-19.210 §4** (*Durabilidad, acumulación y publicación*), y puede comenzar dentro del objetivo de admisión.
- **Espacio para el excedente:** Un respaldo tiene capacidad para un asunto solo si seguiría bajo ese umbral después de recibirlo y recibir el resto del excedente dirigido a él. Los respaldos que comparten lista de reserva, personal o financiación con el órgano retrasado o entre sí cuentan como un solo órgano para esta prueba, evitando que la sobrecarga se propague.
- **Cifras verificadas:** Las cifras que omiten un respaldo o inician, gradúan o terminan una emergencia de capacidad solo cuentan tras la verificación de [Subnúcleo 7-G Oficina de Auditoría Pública](subcore_07.070_public_audit_office.md#subcore-7-g-public-audit-office). Mientras tanto se usan las cifras publicadas del órgano y la oficina las comprueba dentro del límite externo A. Las cifras que no pueda verificar se interpretan según su §8 (*Cifras que no puede verificar*).
- **Pasar al siguiente con capacidad:** Se omite al respaldo sin capacidad y el asunto va al siguiente paso con ella, nunca a uno inferior o menos independiente.
- **Según la regla, sin elección:** El encaminamiento sigue la cadena y las cifras publicadas. Ninguna parte ni el órgano retrasado elige el respaldo, y cada omisión se consigna en el Registro de Caso de Foro con las cifras leídas.
- **La sobrecarga es un defecto:** Un órgano omitido por sobrecarga, o que supera su umbral más allá de su plazo de reparación de clase, constituye una falla de capacidad examinada fuera de él según [Capítulo Dieciséis §6.5 La falla de capacidad se examina fuera del órgano privado de recursos](core_16.000_forum.md#65-capacity-failure-is-heard-outside-the-starved-body) y recibe capacidad de reserva y aumento según [Subnúcleo 17-C §13 Capacidad de reserva, sustitución y aumento](subcore_17.030_forum_continuity.md#13-reserve-substitute-and-surge-capacity).
- **No es excusa:** La sobrecarga no excusa un plazo incumplido salvo que el órgano la notificara y pidiera ayuda antes de vencer el plazo.
