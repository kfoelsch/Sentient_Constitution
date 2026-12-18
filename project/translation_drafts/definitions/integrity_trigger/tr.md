# Def.A-S4.5 · Dürüstlük Tetikleyicisi

İncelenmemiş çeviri taslağı. İngilizce kaynak `definitions/governance_architecture.md`, SHA-256 `5e30b0f74eac8cb5347be77f6a8b2f8cfdf1e555592ff231dcc5668adac6c7e6`.

<details><summary><strong>İz</strong></summary>

- Alt kaynaklar:
  - [Subcore 4-B §3 Dürüstlük Tetikleyicisi Kategorileri](../subcore_04.080_integrity_triggers_enforcement.md#3-integrity-trigger-categories) (S4-B §3), kategoriler ve her birinin taşıdığı taban düzey;
  - [Subcore 4-B §4 Bir Tetikleyici Neyi Başlatır](../subcore_04.080_integrity_triggers_enforcement.md#4-what-a-trigger-sets-off) (S4-B §4);
  - [Subcore 4-B §5 Bir Tetikleyici Ne Zaman Usulsüz Davranışa Dönüşür](../subcore_04.080_integrity_triggers_enforcement.md#5-when-a-trigger-becomes-misconduct) (S4-B §5);
  - **CI-6.210** (*Çatışma dürüstlüğü, ele geçirilme ve yolsuzluk karşıtı koruma*); ve
  - **CJS-3.110 §6** (*dürüstlük güvencesi ve dayanıklılık operasyonları*).
- Küme bileşeni: [Yönetişim Mimarisi, Ademimerkezileşme ve Yoğunlaşma](governance_architecture.md#governance-architecture-decentralization-and-concentration).
- Şunlarla birlikte okuyun:
  - [İlgili Taraf](governance_architecture.md#defa-s46-interested-party),
  - [Bağımsızlık](governance_architecture.md#independence),
  - [Sistemin Ele Geçirilmesi](capture_and_resistance.md#defc-s102-system-capture) ve
  - [Ele Geçirmeyi Önleme](capture_and_resistance.md#defc-s101-anti-capture).
- Katman: [Önsöz §3.2](../core_00.000_preamble.md#32-governance-layers) uyarınca hem Anayasal Sözleşme Katmanı (CCL) hem de Paydaş Sistemi Katılımı (SSP) içinde uygulanır.

</details>

<br>

*Basitçe: Bir dürüstlük tetikleyicisi, karar veren bir kurulun içinde veya çevresinde birinin yolsuzluk yapmış, sistemi ele geçirmiş ya da bir şeyi gizlemiş olabileceğini, belirtilen bir dayanakla bildiren rapor veya işarettir. Bağımsız bir incelemeyi başlatır. Bir tespit değildir ve tek başına hiçbir şeyi kanıtlamaz.*

- **Nedir**
  - **Kapsam içi:** [Subcore 4-B §3 Dürüstlük Tetikleyicisi Kategorileri](../subcore_04.080_integrity_triggers_enforcement.md#3-integrity-trigger-categories) içinde adlandırılan bir kategorinin kapsanan bir kurulun içinde veya çevresinde gerçekleştiğini, dayanağını belirterek bildiren rapor veya işaret; örneğin yolsuzluk, dolandırıcılık, çıkar sağlama, bir tedarikin veya güvence sürecinin ele geçirilmesi, bir raporun bastırılması, çıkar çatışmasının veya nüfuz temasının gizlenmesi, menfaat teklif edilmesi ya da kabul edilmesi, fonların yönlendirilmesi veya uydurma ya da sahte sesler. Herkes bunu gündeme getirebilir.
    - **Kapsar:** Belirtilen dayanağı olan ve bir Subcore 4-B tetikleyici kategorisinde bulunan rapor veya işaret.
    - **Kural:** Subcore 4-B tetikleyici kategorisinde, dayanağı belirtilmiş bir rapor veya işareti tanımlayın.
    - **Savunma değildir:** Tetikleyici, doğrulanmış ihlal tespiti veya usulsüz davranış sınıflandırması değildir.
  - **Kapsam dışı:** Tetikleyici, doğrulanmış ihlal tespiti, ihlal Kalıcı Kaydı veya anayasa karşıtı usulsüz davranış sınıflandırması değildir. Bir karara katılmamak, dayanağı belirtilmemiş şikâyet veya şikâyet sayısı tek başına tetikleyici değildir.
  - **Bağımlılıklar:**
    - [İlgili Taraf](governance_architecture.md#defa-s46-interested-party)
    - [Bağımsızlık](governance_architecture.md#independence)
<a id="integrity-trigger-a"></a>
- **Nasıl ölçülür ve değerlendirilir**
  - **Birincil ölçüm:** [Hesap verebilirlik ölçüm ailesi](apex_accountability_leg.md#measuring-accountability) ve [Gözetim ölçüm ailesi](apex_oversight_leg.md#measuring-oversight-preamble-measurement-family) — tetikleyicilerin tanınıp kaydedildiğini ve bağımsız bir makamca soruşturulduğunu birlikte sınamak için kullanılır.

    **Birincil değerlendirme:** Şunları değerlendirin:
    1. rapor veya işaretin doğru kategoriye alınıp dayanağının kaydedilip kaydedilmediğini;
    2. ilgili kişilerden bağımsız bir makamın veya Dürüstlük Forumu'nun soruşturma yapıp yapmadığını; ve
    3. doğrulanmış ihlal tespitinden önce, belirli konudan çekilmenin ötesinde bir yaptırım uygulanıp uygulanmadığını.
<a id="integrity-trigger-c"></a>
- **Nelerin sağlanması gerekir**
  - **Birincil başarısızlık:** Tetikleyiciyi tespit saymak veya yalnızca tetikleyiciye dayanarak sonuç uygulamak; ya da tetikleyici hakkında karar verecek tek makam olarak ilgili kurulu veya üyeyi bırakmak.
  - **İkincil başarısızlık:** İlgili kurulu veya üyeyi korumak için tetikleyiciyi görmezden gelmek, yeniden sınıflandırmak veya geciktirmek; ya da belirtilmiş bir dayanak olmadan veya misilleme amacıyla başlatmak.

