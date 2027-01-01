<!-- locale: tr -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: cd5004d6eeced6eb0529e0d9eab0dc032b31411090b71645e3626f161081f0e9 -->
<!-- source-title: 6. Dependency Types (Dep-A–P) -->
<!-- source-anchor: #6-dependency-types-dep-ap -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-dependency-types-dep-ap"></a>
### 6. Bağımlılık Türleri (Dep-A–P)

<details>
<summary><strong><span style="color: #2563eb;">Kaynaklar</span></strong></summary>

- Üst kaynak: [Altçekirdek 8-B Sistem Uyum Sertifikasyonu Değerlendirmesi](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Birlikte okuyun: [Sistem Sınıflandırma Kaydı](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).

</details>

<br>

*Basitçe söylemek gerekirse sistem sınıfı söz konusu olanın önemini gösterir. Bağımlılık türü başkalarının sisteme ne kadar dayandığını ve onu değiştirmenin ne kadar zor olduğunu gösterir. İkisini de yazın.*

Her sistem şu bağımlılık türlerinden birini veya birkaçını alır:

| Bağımlılık türü | Başkaları ona nasıl dayanır | Onun yerini doldurabilirler mi? |
|-----------------|-----------------------|----------------------|
| <a id="dep-a-absolute-dependency"></a>**Dep-A — Mutlak bağımlılık** | Kaybı hayatta kalma koşullarını hemen veya neredeyse hemen ortadan kaldırır | Hayır: **hayatta kalma açısından önemli** sürelerde uygulanabilir yedek seçenek, yedeklilik veya ikame yoktur |
| <a id="dep-b-operational-dependency"></a>**Dep-B — İşlevsel bağımlılık** | İşleyebilmek için ona ihtiyaç duyarlar **normal biçimde** | Evet, hayatta kalma açısından önemli sürelerde |
| <a id="dep-c-broad-dependency"></a>**Dep-C — Geniş bağımlılık** | Katılımcılar veya sistemler arasındaki koordinasyonu, etkileşimi ya da sonuçları önemli ölçüde şekillendirir veya daha büyük nüfuslar, kuruluşlar ya da sistemler ona **geniş ve kalıcı biçimde** dayanır | Katılımcılar veya sistemler arasındaki koordinasyonu, etkileşimi ya da sonuçları önemli ölçüde şekillendirir veya daha büyük nüfuslar, kuruluşlar ya da sistemler ona **geniş kapsamlı ve kalıcı** biçimde dayanır
| <a id="dep-l-limited-dependency"></a>**Dep-L — Sınırlı bağımlılık** | Ona yalnızca şu bağlamlarda dayanırlar **sınırlı** bağlamlarda | Ona yalnızca **sınırlı** bağlamlarda dayanırlar
| <a id="dep-p-no-meaningful-external-dependency"></a>**Dep-P — Anlamlı dış bağımlılık yok** | Özel bir birim veya gönüllü katılımcılar dışında kimse ona dayanmaz | İkame gerekmez |

Bağımlılık türünü şöyle bulun ve kaydedin:

- **Bulunan en güçlü bağımlılığı kullanın:** normal, bozulmuş ve hasmane koşullara bakın. Bağımlılık zincirlerinden geçen, birlikte çalışan sistemlerden doğan veya birçok sistemde biriken bağımlılığı dahil edin.
- **Sistem sınıfının yanına kaydedin:** bu [Sistem Sınıflandırma Kaydı](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) ikisini de belirtmelidir. Harfler sıkça eşleşir, ancak bir bulgu diğerinin yerini tutmaz. Örneğin çok büyük bir üretici yalnızca riski nedeniyle A Sınıfı olabilir, alıcıları ise ona yalnızca Dep-L düzeyinde dayanabilir.
- **Nerede kullanılır:** bağımlılık türü kimin Kritik Sistem Yöneticisi olduğunu belirlemeye yardımcı olur ([Altçekirdek 9-A §6 Sorumlu Yönetici Olarak Sınıflandırma](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward)) ve bir bileşene daha hafif görevler uygulanıp uygulanamayacağını ([CS-8.305 §7 Sınıflandırma Yönetişimi, Açıklama ve İtiraz](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge)).
