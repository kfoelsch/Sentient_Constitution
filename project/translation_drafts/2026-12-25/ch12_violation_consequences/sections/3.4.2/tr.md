<!-- locale: tr -->
<!-- source-file-sha256: ee46420acf59bb3b3cabdd5f7f8c5c766ad45b2df302cd9464f498b907bdc70a -->
<!-- canonical-section-sha256: 0ee63d4902799b08dccd3ef43eebfee275b96f2810ce479dd3c6c5fc53d1c261 -->
<!-- source-title: 3.4.2 Remedy-Parity Tripwire -->
<!-- source-anchor: #342-remedy-parity-tripwire -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="342-remedy-parity-tripwire"></a>
##### 3.4.2 Giderim dengesi uyarısı

*Yalın ifadeyle bir kısıtlama sınıfında giderim veya yeniden kazanım geciktiğinde, o sınıftaki yeni kısıtlamalar varsayılan olarak en hafif biçime geçer ve mevcut olanlar incelemeye alınır.*

Benimseyenler, her dönem ve yönettikleri her kısıtlama sınıfı için şu sayıları yayımlamalıdır:

- çıkarılan genel kısıtlamaların;
- başlatılan giderimlerin;
- tamamlanan giderimlerin;
- karara bağlanan yeniden kazanımların; ve
- bekleyen yeniden değerlendirmelerin sayısını.

Bir kısıtlama sınıfında giderimin başlaması veya yeniden kazanım incelemesi [Bölüm On Yedi §5 Zamanında çözüm, maddilik düzeyleri ve gecikme karşıtı disiplin](core_17.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) düzeyinin üst sınırını aşarsa:

- o sınıftaki yeni genel kısıtlamalar [§3 Nihai Statü Etkisi](core_13.000_final_effect_restoration_enforcement.md#3-final-standing-effect) uyarınca varsayılan olarak **güvencelerle açık** olur, bütünleştirme kaydı **engelli** olmayı gerektiren belirli bir geri döndürülemez zarar veya güvenlik riski belgelemedikçe;
- o sınıftaki mevcut genel kısıtlamalar aynı düzey süresinde [§4 Geri Yükleme ve Yeniden Değerlendirme](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment) uyarınca zorunlu yeniden değerlendirmeye girer; ve
- kapasite başarısızlığı [§5.2 Giderim sisteminin kalıcılığı](core_13.000_final_effect_restoration_enforcement.md#52-remedy-system-durability) kapsamında kalıcılık başarısızlığı olarak kaydedilir ve [Bölüm On Altı §6 Aktarım, birleştirme ve kendi kendini yargılamama — süreklilik ve ele geçirmeyi önleme](core_16.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture) kapasite başarısızlığı kuralıyla kapasitesi sorgulanan aile veya sistem dışına yönlendirilir.
