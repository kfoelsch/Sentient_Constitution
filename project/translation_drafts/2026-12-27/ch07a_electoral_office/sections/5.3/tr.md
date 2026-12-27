<!-- locale: tr -->
<!-- source-file-sha256: 4e4f44bb10867d2365be39eac00bac5f999bd6797cc44a0121fd038e829fd7f3 -->
<!-- canonical-section-sha256: a7d3b602291f580c68f450d8723b86fd5eeaff83d81933201d283b0e3f4e56ab -->
<!-- source-title: 5.3 Checking the Result -->
<!-- source-anchor: #53-checking-the-result -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="53-checking-the-result"></a>
#### 5.3 Sonucun doğrulanması

Daire herhangi bir sonucu onaylamadan önce sayımı istatistiksel elle denetimlerle, açık sayım verileriyle ve güçlendirilmiş oy donanımıyla doğrular:

- **Her oylamadan sonra denetim:** sonuç onaylanmadan daire, yayımlanmış risk sınırlayıcı yöntemle rastgele bir oy pusulası örneğini sayımla karşılaştırır ve yöntemin güven düzeyine ulaşılana dek örneği genişletir. Örnek, yöntem ve bulgular yayımlanır.
- **Herkesçe doğrulanabilir sayım verileri:** daire, On Dokuzuncu Bölüm §6.2 Kayıtlar, Eşikler ve Yöntem Tarafsızlığı kapsamında *Doğrulanabilir sonuçlar* hükmünün gerektirdiği gibi, herhangi bir varlığın oyunu açıklamadan herkesin sayımı tekrarlamasına olanak veren pusula ve sayım verilerini yayımlar.
- **Makineler:** oyları kaydetmek veya saymak için kullanılan her yazılım ya da aygıt sıkı donanım ve doğrulama güvencelerini karşılamalıdır:
  - **Açık, dayanıklı ve bağımsız sınanmış:** tasarımı ve kodu incelemeye açıktır, herkesin inceleyebileceği kâğıt veya başka dayanıklı kayıt bırakır ve dışarıdan bir incelemeci her kullanımdan önce sınar;
  - **Ağsız ve her oylama öncesi ve sonrası doğrulanmış:** oy ve sayım makineleri kablosuz ya da harici ağ donanımı olmadan fiziksel olarak ayrılmış olmalı ve kriptografik özetleri sandıklar açılmadan ve kapandıktan sonra doğrulanan kurulumları çalıştırmalıdır, ve
  - **Uzun vadeli yalnızca ROM mimarisi:** benimseyenler, ROM görüntüsü, kaynak kodu ve donanım tasarımı [Alt Çekirdek 4-A §7 Veri Sınıflandırmaları](subcore_04.010_data_types.md#7-data-classifications) uyarınca **Tip O** (*Kamu Gözetimi İçin Açık Temel Açıklama Verileri*) olarak halka açık ve tamamen denetlenebilir olan salt okunur oy işaretleme ve sayım donanımına yönelmelidir. Yazılabilir kalıcı depolama olmadan, yalnızca tek pusulayı basılana dek tutacak kadar geçici bellek bulunmalıdır.
