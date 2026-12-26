<!-- locale: tr -->
<!-- source-file-sha256: ac0333416e0971a8d6812d5ba9ec9299d4040b00f428aa20630649970c246b95 -->
<!-- canonical-section-sha256: 9f64b9fe3559ef55702c4a99188b4d92e1ba41effeadf1f0ade9e0562e410025 -->
<!-- source-title: 3.2.5 What Every Lock Must Meet -->
<!-- source-anchor: #325-what-every-lock-must-meet -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="325-what-every-lock-must-meet"></a>
##### 3.2.5 Her kısıtlamanın karşılaması gerekenler

*Yalın ifadeyle her kısıtlama gerekli, orantılı, denetlenebilir, itiraz edilebilir, gerekenden geniş olmayan ve mümkünse süreli olmalıdır. Kimliğe, statüye, suçlamaya veya itibara değil, doğrulanmış ihlal tespitine bağlanır.*

Her kısıtlama [§4 Kilit Tasarımı ve Uygulaması](#4-lock-design-and-enforcement) içindeki gereklilikleri karşılamalıdır:

- [§4.1 Tanım ve bağlama](#41-definition-and-attachment) (*doğrulanmış tespit koşulu, karakterin yapabilecekleri ve yapamayacakları ve bağlama alanları*);
- [§4.2 Orantılılık ve ayarlama](#42-proportionality-and-calibration) (*gerekli, orantılı, gerekenden geniş olmayan ve süreli*);
- [§4.3 Kayıt görünürlüğü ve üst makama iletme](#43-record-visibility-and-escalation) (*denetlenebilir ve itiraz edilebilir*); ve
- [§4.4 Özel ihlal kuralları](#44-special-violation-rules) ve [§4.5 Özel kısıtlamalar](#45-special-locks), aynı bağlama alanlarında belirtilir.

Mahsup yasağı ve katkının görünürlüğü [Alt Çekirdek 10-B §4.4 Bağlı statü kayıtları ve mahsupsuz bağlantı](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge) tarafından düzenlenmeye devam eder; bu bölüm kısıtlamaları tasarlarken ve uygularken bu kuralı uygular.
