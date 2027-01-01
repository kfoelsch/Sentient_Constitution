<!-- locale: tr -->
<!-- source-file-sha256: 3ca93385c98973ad0937b9f3687c546ba3b1fc7f99528dd5be9e2054ba65b239 -->
<!-- canonical-section-sha256: 3d9323847c78b6c8bcccffded4d11b5b4930408983dd7d2f0c859621f415249a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 Uyuşmazlık Sıralaması

<a id="dispute-sequencing"></a>
Önceden yetkilendirilmiş sistem, kurum veya karar alanında olağan uyuşmazlık iki adım izler:

- Önce itiraz ve adil usul için yayımlanmış [Paydaşların Sisteme Katılımı](definitions/subcore_03.participation_collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight) yolunu kullanır.
- Bu bölüm, yol şu durumlardaysa konuyu **4. kısım** uyarınca birincil menfaate uygun mercie gönderir:
  - sonucu ihtilaflı bırakırsa;
  - yoksa;
  - ele geçirilmişse; veya
  - gerekli giderimi hukuken sağlayamazsa.

Üç kural bu sıralamanın geciktirme yoluna dönüşmesini önler:

- **Bütünlük**, **Teknik Merci Alanları**, **Çevre** ve **Anayasal** merciler, alanları birincil menfaat olduğunda varsayılan olarak liderlik eder. Bu sıralamanın olağan düzenidir.
- Bitmemiş iç süreç, “tüketme” etiketi veya iç incelemenin tamamlanmadığı iddiası bu liderleri geciktirmemeli, esas kararlarını engellememeli ya da **XXX-C Maddesi** (*Zamanında Çözüm ve Gecikmeyi Önleme Temeli*) sürelerini tüketmemelidir.
- Beklemek hakları, kanıtları, bağımsızlığı veya kaybı geri getirme yolunu esaslı biçimde tehlikeye atacaksa doğrudan erişim açık kalır.

```mermaid
flowchart TB
  dispute[Önceden yetkilendirilmiş sistemde olağan uyuşmazlık]
  challengePath[["Paydaş Sisteme Katılımına İlişkin Yayımlanmış İtiraz Yolu<br/><br/>Bu bölümün dışında"]]
  stillOpen["Hâlâ itirazlı, eksik, ele geçirilmiş veya giderim sağlayamıyor"]
  route[On beşinci Bölüm birincil menfaate göre yönlendirir]
  lead["Öncü aile: Duyarlı, Teknik, Kurumsal, Çevre, Bütünlük veya Anayasal"]
  direct["Gecikme hakları, kanıtları, bağımsızlığı veya onarımı tehlikeye atarsa doğrudan erişim"]
  dispute -.-> challengePath
  challengePath -.-> stillOpen
  stillOpen --> route
  route --> lead
  dispute --> direct
  direct --> route
  style dispute fill:#1e293b,stroke:#64748b,color:#ffffff
  style challengePath fill:#1e293b,stroke:#0f766e,color:#ffffff
  style stillOpen fill:#1e293b,stroke:#ea580c,color:#ffffff
  style route fill:#1e293b,stroke:#ea580c,color:#ffffff
  style lead fill:#1e293b,stroke:#ea580c,color:#ffffff
  style direct fill:#1e293b,stroke:#ea580c,color:#ffffff
```
