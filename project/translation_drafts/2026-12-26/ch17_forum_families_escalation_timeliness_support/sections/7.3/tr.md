<!-- locale: tr -->
<!-- source-file-sha256: 4e120e5edeb7b649670d5bc430d1f0e1dc62af8192c4016d0b348dcbf63a5bc7 -->
<!-- canonical-section-sha256: cb7636481e147aa0407d4f82fb6b378426a9fff06942c98df2c3a5b630cdf27b -->
<!-- source-title: 7.3 Starting and Ending a Capacity Emergency -->
<!-- source-anchor: #73-starting-and-ending-a-capacity-emergency -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="73-starting-and-ending-a-capacity-emergency"></a>
#### 7.3 Kapasite Acil Durumunun Başlaması ve Bitmesi

Kapasite acil durumu doğrulanmış rakamlarla başlar ve biter. Hiçbir düzeyde meclis onayı gerekmez ve onay yok diye sona ermez:

- **Başlatan:**
  - **Tetikleyici:** Doğrulanmış kapasite rakamları zincirin hiçbir adımında kapasite olmadığını gösterince başlar ve bu rakamlarla derecelenir.
  - **Kapasiteli yedek yok:** Zincirde hiçbir adımın kapasitesi yoksa On Sekizinci Bölüm §8 (*Acil Durumlar*) kapsamındaki *Kurumsal bozulma* otomatik ilan edilir ve acil heyet ön karar verir. Bu sırada aktarma, geçici koruma ve bekleyen duyarlı varlığın hakları sürer.
  - **Yayılmadan ilan:** Taşma iki veya daha çok adımı eşik üstüne çıkaracaksa her birinin sırayla bozulması beklenmeden kapasite acil durumu hemen ilan edilir.
- **Bitiren:**
  - **Bitiş:** Zincir adımlarının doğrulanmış rakamları, **CF-16.445 §6** (*Performans Eşikleri ve Uyarılar*) kapsamındaki yaşlanma uyarı eşiklerinin altına inince otomatik biter. Bu eşikler küçük değişikliklerle başlayıp bitmemesi için başlangıç eşiklerinden düşüktür. Kimse uzatamaz.
  - **Engellenmez:** Tetikleyici sürerken meclis durduramaz veya engelleyemez. [Alt çekirdek 17-C §10 Acil Durumda Bağımsız İnceleme](subcore_17.030_forum_continuity.md#10-independent-review-during-emergency-mode) uyarınca her incelemede açık rapor alır ve kaynak ekleyebilir.
  - **Çok uzun:** [Alt çekirdek 17-C §10 Acil Durumda Bağımsız İnceleme](subcore_17.030_forum_continuity.md#10-independent-review-during-emergency-mode) uyarınca üç ardışık incelemeyi aşan kapasite acil durumu, zinciri finanse eden organın kapasite kusurudur ve [Bölüm On Altı §6.5 Kapasite Kusuru Kaynaksız Bırakılan Organ Dışında İncelenir](core_16.000_forum.md#65-capacity-failure-is-heard-outside-the-starved-body) uyarınca organ dışında incelenir. Merci finansman organına acil durumu belirlenen tarihe dek bitirecek kalıcı kapasiteyi finanse etmesini emreder. Bundan sonra kendi düzey süresinden eski her ön kararı, başka alanı hizmetleyen kapasitesi olan aynı aileden merci kesin karara bağlar.
- **Güvenceler:**
  - **Sınırlı yetkiler:** Yalnız §7 (*Üst Mercie Aktarma Zinciri, Kapasite ve Acil Halefiyet*) içindekileri kapasiteyi geri getirmek ve büyütmekle sınırlı açar, [Alt çekirdek 17-C §10 Acil Durumda Bağımsız İnceleme](subcore_17.030_forum_continuity.md#10-independent-review-during-emergency-mode) uyarınca kaydedilir ve incelenir.
  - **İtiraz:** Her duyarlı varlık veya organ tetikleyicinin karşılanıp karşılanmadığını başka alana hizmet eden Bütünlük Merciinde [§3.5 Bütünlük Mercileri](#35-integrity-forums) uyarınca A süresinde sorgulayabilir.
  - **Manipülasyon kusurlu davranıştır:** Kapasite acil durumunu başlatmak veya uzatmak ya da fonlarını, terfilerini veya yetkilerini elde etmek için birikim veya kapasite rakamlarını yanlış göstermek ehliyet sonuçlu ihlaldir ve [On Dördüncü Bölüm Anayasa Karşıtı Davranış Sınıflandırması](core_14.000_misconduct_designation.md#chapter-fourteen-anti-constitutional-misconduct-designation) uyarınca anayasa karşıtı davranış olabilir.
