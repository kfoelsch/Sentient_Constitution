<!-- locale: fr -->
<!-- source-file-sha256: ee46420acf59bb3b3cabdd5f7f8c5c766ad45b2df302cd9464f498b907bdc70a -->
<!-- canonical-section-sha256: 9f64b9fe3559ef55702c4a99188b4d92e1ba41effeadf1f0ade9e0562e410025 -->
<!-- source-title: 3.2.5 What Every Lock Must Meet -->
<!-- source-anchor: #325-what-every-lock-must-meet -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="325-what-every-lock-must-meet"></a>
##### 3.2.5 Ce que tout verrou doit respecter

*En termes simples : tout verrou doit être nécessaire, proportionné, vérifiable, contestable, limité au strict besoin et, si possible, dans le temps. Il se rattache à une constatation de violation vérifiée, non à une identité, un statut, une accusation ou une réputation.*

Tout verrou doit satisfaire aux exigences de [§4 Conception et mise en œuvre des verrous](#4-lock-design-and-enforcement) :

- [§4.1 Définition et rattachement](#41-definition-and-attachment) (*la condition de constatation vérifiée, ce que le caractère peut ou ne peut pas faire et les champs de rattachement*) ;
- [§4.2 Proportionnalité et calibrage](#42-proportionality-and-calibration) (*nécessaire, proportionné, limité au besoin et dans le temps*) ;
- [§4.3 Visibilité du registre et escalade](#43-record-visibility-and-escalation) (*vérifiable et contestable*) ; et
- [§4.4 Règles spéciales relatives aux violations](#44-special-violation-rules) et [§4.5 Verrous spéciaux](#45-special-locks), énoncés dans les mêmes champs de rattachement.

L’interdiction de compensation et la visibilité des contributions restent régies par [Sous-noyau 10-B §4.4 Registres de statut liés et lien sans compensation](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge) ; ce chapitre applique cette règle à la conception et à l’application des verrous.
