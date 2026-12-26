<!-- locale: tr -->
<!-- source-file-sha256: ac0333416e0971a8d6812d5ba9ec9299d4040b00f428aa20630649970c246b95 -->
<!-- canonical-section-sha256: 3e5d76a53c40059fc49155050fe277951a6e0c153483119c10039a882241c15f -->
<!-- source-title: CHAPTER TWELVE: VIOLATION CONSEQUENCES — REMEDY, CORRECTION, AND LOCKS -->
<!-- source-anchor: #chapter-twelve-violation-consequences--remedy-correction-and-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

# ON İKİNCİ BÖLÜM: İHLAL SONUÇLARI — GİDERİM, DÜZELTME VE KİLİTLER
<details>
<summary><strong><span style="color: #2563eb;">Derlemde konum (işlevsel değil): dosya yapısı ve okuma kuralları</span></strong></summary>

> Bu dosya **Duyarlı Varlıklar Anayasasının bir parçasıdır** ve ana metnin geri kalanıyla tek metin olarak okunduğunda **yalnızca birlikte bağlayıcıdır**. **On İkinci Bölümü** içerir — ihlal sonuçları (§§3–4): giderim ve düzeltme, kullanıldığı yerde gönüllü kamusal hesap verebilirlik ifadesi ve giderim eşitliğiyle genel statü kilitleri yoluyla önleme, özel ihlal kuralları, özel kilitler ve geçici tutmalar dahil kilit tasarımı ve uygulanması. Diğer üç bölüm [Alt çekirdek 10-F](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) — amaç ve rol, sabit girdiler, bütünleştirme kaydı ve karar sırası, tanımlayıcı ve eklerin normalleştirilmesi (§§1–5); [On Birinci Bölüm](core_11.000_contribution_consequences.md#chapter-eleven-contribution-consequences) — katkı sonuçları (On altıncı Bölüm §3); ve [On Üçüncü Bölüm](core_13.000_final_effect_restoration_enforcement.md#chapter-thirteen-final-standing-effect-restoration-and-enforcement) — nihai statü etkisi, geri yükleme ve yeniden değerlendirme ile uygulama gerçekçiliği (On sekizinci Bölüm §§3–5). Her bölüm kendi kısımlarını numaralandırır.
>
> - **Anayasal yetki (Onuncu, On Birinci ve On Üçüncü Bölümlerle ortak):** doğrulanmış ihlal statü kaydından doğanlar. On İkinci Bölüm giderimi, düzeltmeyi, güvenceleri ve kilitleri yalnızca bu kayıttan belirler. Katkı bunlara girdi değildir, ancak ihlal sonrası yardım iade sayılabilir ([§3.1.2 Giderim](#312-remedy)).
> - **Yer değiştirmeyi önleme kuralı:** On İkinci Bölüm, 10-F alt çekirdeğindeki karar sırasını, On Birinci Bölümdeki katkı kurallarını veya On Üçüncü Bölümdeki nihai statü etkisini tekrarlamaz. Anayasa karşıtı davranışın belirlenme ölçütleri [On Dördüncü Bölüm](core_14.000_misconduct_designation.md#chapter-fourteen-anti-constitutional-misconduct-designation) içinde kalır.
> - **Tüzüklü Tarafa yönelik sonuç emirleri:** konunun açılması, her emir öncesi bulgular, yönlendirilmiş düzeltmeden kayyımlığa uzanan aşamalar, fesih ve her emrin incelenmesi ve uygulanması [Alt çekirdek 12-C Sonuç Emirleri ve Tasfiye](subcore_12.030_consequence_orders_dissolution.md#subcore-12-c-consequence-orders-and-dissolution) içinde yer alır.

</details>

<details>
<summary><strong><span style="color: #2563eb;">İzleme</span></strong></summary>

- Önceki kaynaklar:
  - [Alt çekirdek 10-F](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (*girdiler ve karar sırası*);
  - [On Birinci Bölüm](core_11.000_contribution_consequences.md#chapter-eleven-contribution-consequences) (11.000) (*katkı sonuçları; burada girdi veya mahsup değildir*);
  - [Alt çekirdek 10-B](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened) ve [Alt çekirdek 10-D Sorular 1 ve 2](subcore_10.040_standing_measurement.md#subcore-10-d-standing-measurement--question-2-how-good-or-bad-was-it).
- Bu dosya: Soru 3, ihlal sonuçları: giderim ve düzeltme, genel statü kısıtlamaları, gönüllü kamusal hesap verebilirlik ifadesi, giderim dengesi ve kısıtlama tasarımı ve uygulanması.
- Sonraki kaynaklar:
  - [On Üçüncü Bölüm](core_13.000_final_effect_restoration_enforcement.md#chapter-thirteen-final-standing-effect-restoration-and-enforcement) (13.000) (*nihai statü etkisi, geri yükleme ve uygulama gerçekçiliği*);
  - [On Dördüncü Bölüm](core_14.000_misconduct_designation.md#chapter-fourteen-anti-constitutional-misconduct-designation) (14.000) (*yalnızca belirleme*);
  - [On beşinci Bölüm](core_15.000_forum.md#chapter-fifteen-standards-routing-and-forum-cases) (15.000) (*forum denetimi*);
  - [CI-18.210](corpus_institutions/ci_18.210_remedy_systems_institutional_redress_capacity.md#ci-18210-remedy-systems-and-institutional-redress-capacity) (*Giderim sistemleri ve kurumsal telafi kapasitesi*).
- Birlikte oku:
  - [CS-19.305 §10 incelenebilir ve atfedilebilir eylem](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action) (*İncelenebilir ve atfedilebilir eylem*) [§4.4.3 Direnme görevi](#443-duty-to-resist) ret kaydının kullandığı asgari incelenebilir eylem kümesi için;
  - sorumlu rehberi (süreç desteği, bu bölümü daraltamaz): [`implementation/STEWARD_ENTRY_DOORS.md#shared-refusal-and-logging`](implementation/STEWARD_ENTRY_DOORS.md#shared-refusal-and-logging).
- Çözümlü örnekler (kural eklemez): [CJS-14.105 Uygulama örnekleri](corpus_joint_structure/cjs_14.105_application_vignettes.md#cjs-14105-application-vignettes): [CJS-14.105 §9 Havza sorumlusunun ihmali](corpus_joint_structure/cjs_14.105_application_vignettes.md#cjs-14105-9-watershed-steward-negligence-with-concealed-test-results-violation-measurement) ve [CJS-14.105 §10 Soru 3 yönlendirme örüntüleri](corpus_joint_structure/cjs_14.105_application_vignettes.md#cjs-14105-10-question-3-routing-patterns).
</details>

<br>

On İkinci Bölüm **ihlal sonuçlarının** anayasal sahibidir. Doğrulanmış ihlal sonrası gereken giderim ve düzeltmeyi, tekrarı önleyen kilitleri ve bunların tasarım ve uygulanmasını belirler. İlk kısım sırayı giderim ve düzeltme, ardından kilitler olarak koyar.
