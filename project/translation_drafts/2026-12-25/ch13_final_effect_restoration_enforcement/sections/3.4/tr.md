<!-- locale: tr -->
<!-- source-file-sha256: 4a3e6f7c8aaa6fca7f25228f78a1c47eae1da4619e7437e114749a367da0d0ef -->
<!-- canonical-section-sha256: 6bc7e11c3defbe3d684c1984de28407fc6ba2cc5d6efe768a21c9a7facbe20e9 -->
<!-- source-title: 3.4 Gatekeeper Checks Across Adopters and Levels of Trust -->
<!-- source-anchor: #34-gatekeeper-checks-across-adopters-and-levels-of-trust -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="34-gatekeeper-checks-across-adopters-and-levels-of-trust"></a>
#### 3.4 Benimseyenler Arası Kapı Denetimleri ve Güven Düzeyleri

*Yalın ifadeyle bir benimseyendeki denetçi, diğerinin kayıt sorumlusuna kendi bünyesinde sorabileceği aynı dar soruyu sorabilir ve karşı tarafın güveni ölçüsünde yanıt alır. Güven düzeyi kimin soracağını ve yanıt türünü değiştirir, açıklanan kayıt miktarını değiştirmez. Her benimseyen güveni kendisi belirler ve diğeri buna itiraz edemez. Her biri kendi kayıtlarını ve anahtarlarını tutar, ileride birleşme seçeneği açık kalır.*

Tam kurallar [Alt Çekirdek 13-A — §3 Benimseyenler Arası Kapı Denetimleri](subcore_13.010_cross_adopter_checks_remedy_durability.md#3-gatekeeper-checks-across-adopters) içindedir. Güvenceleri şunlardır:

**Soru ve güven düzeyleri:**

- **Aynı dar soru:** bir benimseyendeki denetçi diğerinin kayıt sorumlusuna Benimseme Şartı veya Geçiş Kaydındaki büro bağlantısıyla kendi bünyesinde sorabileceği aynı dar denetimi sorar.
- **Dört güven düzeyi, varsayılan açık:** her benimseyen diğerine verdiği [Güven Düzeyi](definitions/subcore_03.continuity_inter_adopter_relations.md#defc-s114-level-of-trust) düzeyini belirler (açık, bildirim, sorgu veya ortak). Varsayılan açıktır. İki taraf anlaşmadıkça güven tek yönlüdür.
- <a id="34-lock-floor"></a>**Kilit tabanı:** güven düzeyi ne olursa olsun her benimseyen, yayımlanmış Benimseme Şartı veya Geçiş Kaydı bulunan herhangi bir benimseyenin denetçisine yalnızca kilidin o yola uygulanıp uygulanmadığını söyler. Doğrulanmış kilit böylece dayanak kayıt olmadan varlığı izler.
- **Hiçbir düzeyin yapmadığı:** izin verilen yanıtı genişletmez, özel veriyi açık etmez, özneden kayıt göstermesini istemeye izin vermez ve kendi kaydını doğrudan açıklama hakkını bitirmez.

**Güven düzeyi nasıl belirlenir:**

- **Kim ve nasıl karar verir:** benimseyenin Kurumsal Forumu kayıt sorumlusu koltuğundan ayrı olarak yayımlanmış teknik görüşe dayanır. Görüşten ayrılma [Artırılmış İnceleme](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i6-heightened-scrutiny) gerektirir, karar Benimseme Şartında yayımlanır.
- **Bildirimle düşürme:** düzey yayımlanmış gerekçelerle ve diğer benimseyene bildirimle, acilse hemen, değilse on dört takvim günlük **düşürme bildirim süresi** sonrasında düşürülür. Düşürme mevcut kilidi bitirmez.
- **Kendi kararı ve denetimleri:** diğer benimseyen düzeye itiraz edemez, ancak karar verenin yetkisindeki bir varlık onun kendi forumlarında itiraz edebilir.

**Anahtarlar ve kaçış:**

- **Kendi anahtarları, zorunlu birleşme yok:** ortak düzeyin altında her benimseyen kendi veri ve anahtarlarını tutar. Ortak düzey, varlığa bilgi verildikten sonra geri alınabilir çıkışla yapılan bilinçli aktarımdır.
- **İlişki yokluğu kaçış sağlamaz:** doğrulanmış kilit, telafi, güvence veya inceleme yükümlülüğü, sorgu yolu olmasa da [§5.3 Yargı Alanları Arası Süreklilik](#53-cross-jurisdiction-continuity) uyarınca sınır ötesinde bağlayıcıdır.
