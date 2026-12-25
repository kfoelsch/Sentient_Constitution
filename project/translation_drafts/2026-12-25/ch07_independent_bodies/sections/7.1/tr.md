<!-- locale: tr -->
<!-- source-file-sha256: 9afd6b9242c04da1b47bbc495a89a8182bc279127cc66e6f36f213d09c10ed8d -->
<!-- canonical-section-sha256: 956091932ba81e6dd83089699f2b7e6f1da9dedcc5a4c74e5fb77276db16738f -->
<!-- source-title: 7.1 How the Bodies Connect -->
<!-- source-anchor: #71-how-the-bodies-connect -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 7.1 Organlar Nasıl Bağlanır

Şema ofisleri altı grupta gösterir. İki grup arasındaki çizgi, alt çekirdeklerine göre ofislerin yakın çalıştığını gösterir; etiketi aralarında başlıca neyin geçtiğini söyler. Maliye ile bilgi ve teknik ofisleri arasındakiler gibi daha zayıf bağlantılar çizilmez. Her ofisin kendi bağlantıları [§7.3 Ofisler](#73-the-offices) içindeki *Birlikte çalışır:* altında yer alır. Şema okumaya yardımcıdır. Alt çekirdekler ile §7.2 (*Forum Aileleri*) ve §7.3 (*Ofisler*) kayıtları belirleyicidir.

```mermaid
flowchart TB
    subgraph SV["Duyarlı varlıklara hizmetler"]
        A["Seçim Ofisi"]
        K["Kamu Yaratım ve Buluş Ofisi"]
        V["Kamu Eğitim Ofisi"]
        O["Kamu Konsolosluk ve Antlaşma Ofisi"]
        L["Kamu Giderim ve Onarım Ofisi"]
    end
    subgraph IS["Bilgi hizmetleri"]
        D["Kamu Bilgi Ofisi"]
        I["Kamu Açıklama Ofisi"]
        F["Kamu Güvenliği Ofisi"]
        X["Kamu İstihbarat Ofisi"]
    end
    subgraph GO["Yönetişim ve gözetim"]
        C["Kamu Gözetim ve Koruma Ofisi"]
        B["Kamu Politikası Ofisi"]
        G["Kamu Denetim Ofisi"]
        M["Kamu Yedek Destek Ofisi"]
        W["Olağanüstü Yetkileri İnceleme Ofisi"]
    end
    subgraph FI["Maliye"]
        H["Kamu Vergi Ofisi"]
        N["Kamu Tazminat Ofisi"]
        R["Kamu Sözleşme Ofisi"]
        U["Kamu Rezerv Ofisi"]
    end
    subgraph TE["Teknik"]
        E["Kamu Risk Ofisi"]
        J["Kamu Araştırma Değerlendirme Ofisi"]
        T["Kamu Kök Neden Değerlendirme Ofisi"]
        S["Kamu Standartlar Ofisi"]
        Y["Kamu Sağlık Ofisi"]
    end
    subgraph IE["Altyapı ve ekoloji"]
        P["Kamu Altyapı Ofisi"]
        Q["Kamu Ekoloji Ofisi"]
    end
    GO ---|"öncelikler ve değerlendirmeler"| SV
    GO ---|"kararlar için ölçümler"| IS
    GO ---|"kararlar için kanıtlar"| TE
    GO ---|"planlar ve öncelikler"| IE
    FI ---|"ücret, personel ve tahminler"| GO
    FI ---|"finansman ve sözleşmeler"| IE
    IS ---|"listeler, kayıtlar ve sonuç verileri"| SV
    IS ---|"veri ve kanıtlar"| TE
    SV ---|"kanıtlar ve standartlar"| TE
    IE ---|"standartlar ve kanıtlar"| TE
```

Üç ofis her organa hizmet eder, bu yüzden şema bunların her organla bağlantısını çizmez:

- **Denetim:** Kamu Denetim Ofisi her organın rakamlarını §4 (*Korunan Finansman*) ve §5 (*Acil Kapasite ve Yük Artışı*) uyarınca doğrular.
- **Rezerv:** Kamu Rezerv Ofisi her organın rezervini §4.2 (*Rezerv*) uyarınca tutar.
- **Destek:** Kamu Destek Ofisi her organın personel durumunu izler ve §5.4 (*Artışta Personel*) uyarınca eğitimli çalışanları ödünç verir.

Kamu Vergi Ofisi her organın finansman tabanını öder ve Kamu Temel Neden Değerlendirme Ofisi herhangi bir organın başarısızlığının analizine öncülük edebilir.
