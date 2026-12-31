<!-- locale: tr -->
<!-- source-file-sha256: edb48f12a3c990a46559082cb0f386e6daf508f5046e3727e559ca823b700144 -->
<!-- canonical-section-sha256: a13e7dd81ba728943eab90d63ce0338ca68d37f86b7b379709ba55db16bab276 -->
<!-- source-title: 3.4 When Seat Placement Fails -->
<!-- source-anchor: #34-when-seat-placement-fails -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="34-when-seat-placement-fails"></a>
#### 3.4 Koltuk Yerleştirmesi Ne Zaman Başarısız Olur

Gerekli bir koltuk tanımsızsa, birleştirilmişse veya zorunlu ayrımı, denetlenebilirliği, itirazı, halefiyeti ya da bağlayıcı rol sorumluluğunu bozan biçimde doldurulmuşsa yerleştirme başarısızdır. Şart Rol Haritası şu durumlarda başarısızdır:

- **bir koltuğu dışarıda bırakırsa:** dört Statü Kaydı koltuğunun (Başlatma, Doğrulama veya Yetkilendirme, Kayıt ve İtiraz) ya da Yönlendirme koltuğunun yerini göstermez veya bir sistemin bütün Kayıt koltuğu sahiplerini onu işleten dairenin emir hattında bırakırsa;
- **yedekleri dışarıda bırakır veya aynı kontrol hattına koyarsa:** [Altıncı Bölüm §6.1 Haritanın Belirtmesi Gerekenler](core_06.000_functional_independence_separation_of_duties.md#61-what-the-map-must-say) uyarınca nitelikli yedek (yoksa bağımsız bir yol) belirlemezse ya da yedeği denetlenen tarafın [Maddi Kontrol Hattı](definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) içine koyarsa; veya
- **yasak bir çifti birleştirirse:** [Altıncı Bölüm §3 Dört Koltuklu Anayasal Gereklilik](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) tarafından yasaklanan bir eşleşmeyi tek bir sahibin üstlenmesine izin verirse, ortak barındırma için yayımlanmış bir güvence bulunsa bile:
  - **kendi işlemini doğrulama:** Başlatma koltuğu kendi işlemini doğrular veya yetkilendirir;
  - **doğrulama ve kaydetme:** Doğrulama veya Yetkilendirme koltuğu Kayıt koltuğunu da tutar;
  - **doğrulama ve itirazı dinleme:** Doğrulama veya Yetkilendirme koltuğu İtiraz koltuğunu da tutar; veya
  - **kendisini doğrulama:** bir sistemin işletmecisi ya da kurumun yönetim yetkilisi kendi sistemi veya kurumu hakkındaki işlemi doğrular ya da yetkilendirir.
