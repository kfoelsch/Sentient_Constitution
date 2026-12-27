<!-- locale: tr -->
<!-- source-file-sha256: a166ae6e7dc53ff1dc159432f5a65da9ffcf1532b9b29862f5c47e1f49f6811f -->
<!-- canonical-section-sha256: 04d338aee393204ba1d843c74aab944e4821bc6879f6d7dd653411596bc2eec0 -->
<!-- source-title: 4.2 Weakening Defeats a Definition -->
<!-- source-anchor: #42-weakening-defeats-a-definition -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 Zayıflatma tanımı boşa çıkarır

Bu bölüm tanımların nasıl kurulduğunu ve okunduğunu düzenler. Bir sistemin uygulamada tanımı karşılayıp karşılamadığını ve hangi kaçınma örüntülerinin sayıldığını [Alt Çekirdek 3-B §3 Tanım Bütünlüğü ve Kaçınma Karşıtı Kısıtlar](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) ve [§4 Gözlenebilir Sistem Davranışından Uyumsuzluk](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) belirler.

Tanımın kurulması, okunması veya uygulanması bir parçanın karşılanmasına izin verirken
- başka bir parçayı zayıflatıyor, atlıyor veya onunla çelişiyorsa;
- tüm sistem çalıştığında tanımın tam anlamını, değerlendirmesini ve gerçek dünyadaki gereklerini karşılamayacak sonuçlar üretiyorsa;
- yalnızca kısmen, seçilmiş vakalarda veya belirli koşullarda geçmeye izin veriyor ve bu geçiş tanımın gerçekten gerektirdiği koşullarda geçerli kalmıyorsa tanım karşılanmaz.
