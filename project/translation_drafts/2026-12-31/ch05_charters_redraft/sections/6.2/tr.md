<!-- locale: tr -->
<!-- source-file-sha256: 933a76109b8a6e3f6b316017c2942cd00ff97da69ea7546470e20e4e5cac633f -->
<!-- canonical-section-sha256: 40c2465df1ff05d17d19e1efbeeacf821e25ec784ddf74c6ad9fb5fbd08ab2fc -->
<!-- source-title: 6.2 What Makes a Seat Placement Valid -->
<!-- source-anchor: #62-what-makes-a-seat-placement-valid -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2026-12-31; checked against the English by a separate Claude Sonnet pass -->

#### 6.2 Bir Makam Yerleştirmesini Geçerli Kılan Nedir

Sınamaları Bölüm 6 (*İşlevsel Bağımsızlık ve Görevlerin Ayrılığı*) belirler; harita ise yalnızca kimin nerede bulunduğunu kaydeder:

- **Esaslı Kontrol Hattı:** tek bir eylemin etrafındaki gerçek güç zinciri. Eylemi söz konusu olan taraf, eylemi başlatan veya eylemi doğrulanan, itiraz edilen ya da kaydedilen taraftır. Bu taraf, o eylem bakımından makam sahibini yönlendirebiliyor, kararını geçersiz kılabiliyor, ödüllendirebiliyor, cezalandırabiliyor veya görevden alabiliyor ya da makam sahibinin işini geciktirebiliyorsa, makamı kontrol ediyor demektir. Bunu yapabilen duyarlı varlıklar, görevler ve sistemler, o tarafın eyleme ilişkin [Esaslı Kontrol Hattını](z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) oluşturur.
- **Bağımsızlık:** bir eylemi denetleyen makam, eylemi söz konusu olan taraf onu kontrol edebiliyorsa bağımsız değildir ([Bölüm 6 §4 Bağımsızlık, Çıkar Çatışması ve Kontrol Hatları](core_06.000_functional_independence_separation_of_duties.md#4-independence-conflict-and-control-lines)). Bu nedenle harita, kayıt makamını, itiraz makamını ve her doğrulama veya yetkilendirme makamını o tarafın Esaslı Kontrol Hattı dışına koymalıdır. Bu taraf, bu makamlarda kimin bulunduğunu yalnızca kendi kararıyla da değiştiremez ([§6.5 Makam Kurallarını ve Makam Sahiplerini Değiştirme](#65-changing-seat-rules-and-seat-holders)).
- **Boşalma, yedekler ve yetki devri** ([Bölüm 6 §6 Yayımlanmış Yerleştirme, Boşalma ve Yedekleme](core_06.000_functional_independence_separation_of_duties.md#6-published-placement-vacancy-and-substitution)): bir makam sahibi yokken veya çıkar çatışması içindeyken kimin devreye gireceği.
- **Makamların birleştirilmesi:** küçük bir tarafın iki makamı tek bir göreve koyabileceği yegâne durumlar. Harita, izin verilen her düzenlemeyi ve onunla birlikte gelen bağımsızlık güvencesini listeler ([Bölüm 6 §7 Orantılı Ölçekleme ve Makamların Birleştirilmesi](core_06.000_functional_independence_separation_of_duties.md#7-proportional-scaling-and-merged-hosting)).
