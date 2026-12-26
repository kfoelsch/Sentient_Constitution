<!-- locale: tr -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 4bc16aac5810869ea96b5121958120257b41f790a476d7e9f06ae9b4c271f7a1 -->
<!-- source-title: 7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed -->
<!-- source-anchor: #77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed"></a>

#### 7.7 Sistem veya Kurum Şartı Bir Koltuğu Adlandırmadığında

Adlandırılmış yol yoksa Kaydın nereye gideceği sırayla üç soruya bağlıdır. Bu bölüm Şartın koltuğu adlandırmamasını, [§7.8 Sistem veya Kurum Şartı Kayda Ulaşmadığında Yedek](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record) uygulanabilir Şart olmamasını kapsar.

<details>
<summary><strong><span style="color: #2563eb;">Okur rehberi (işlemsel değil): şema nasıl okunur</span></strong></summary>

> Basitçe Şartın adlandırdığı makamlar Kaydı işler. Şart koltuğu adlandırmazsa düzelene dek geçersizdir ve Kayıt Yedek Yetkili ve Muhafıza ya da foruma gider. Şart uygulanmıyorsa yayımlanmış koltuk yerleşimi karar verir; o da yoksa bağımsız doğrulamaya veya küçük gayriresmî işte dayanan kurula gider.
>
> Her yol aynı kutuda biter: bir makam olguları doğrular, diğeri girer ve tutar; sonraki işi [§8 Statü Kaydının İşlenmesi](#8-handling-a-standing-record) yönetir. Düz oklar ana yolu, noktalılar bölümle belirtilen devirleri gösterir. Çift kenarlı kutular başka bölüme aittir; sonuncusu Kaydı yazmadan etkileri çıkarır. Şema görev, koltuk veya alan eklemez.

</details>

<br>

```mermaid
flowchart TB
    S(["§7.2, §7.3 Kayıt için<br/>açma yetkilisi<br/>ve muhafız gerekir"])
    Q1{"§7.7, §7.8<br/>Sistem veya Kurum Şartı<br/>Kayda ulaşıyor mu?"}
    Q2{"§7.7<br/>Her gerekli koltuk<br/>adlandırılıp dolduruldu mu?"}
    Q3{"§7.8<br/>Yayımlanmış koltuk<br/>yerleşimi var mı?"}
    G["§7.7 Koltuk adsız veya boş<br/><br/>Şart düzelene dek geçersiz.<br/>Yedek Yetkili doğrular, Yedek<br/>Muhafız tutar ya da §4.7 forumu alır;<br/>Kayıt tek muhafızda<br/>bütün kalır"]
    N["§7.2, §7.3 Belirlenenler işler<br/><br/>Rol Haritası onları adlandırır.<br/>§7.4 ila §7.6 dışlamaları geçerli"]
    L["§7.8 Yayımlanmış yerleşim belirler<br/><br/>Doğrulama veya Yetki: doğrular<br/>Kayıt koltuğu: tutar<br/>Başlatan ikisini de yapmaz"]
    I["§7.8 Yayımlanmış yerleşim de yok<br/><br/>§7.4 bağımsız doğrulama<br/>veya §7.9 dayanan kurul<br/>küçük gayriresmî kayıtlar için"]
    X[["Bölüm Beş §6.7<br/><br/>Bu dosya dışında<br/><br/>Boşluk günlüğü, yanıt süreleri<br/>ve muhafazanın dönüşü"]]
    E["§8 Kayıt girildi ve tutuluyor<br/><br/>Bir makam doğrular, diğeri girer ve tutar.<br/>Her girdi yapanı ve yetkisini belirtir.<br/>§8 sonraki işi yönetir:<br/>girdiler, itirazlar ve düzeltmeler"]
    T[["Alt öz 10-F — Soru 3<br/><br/>Bu dosya dışında<br/><br/>Statü etkileri Kayıttan çıkarılır<br/>ve onu yeniden yazmaz"]]
    S --> Q1
    Q1 -->|"Evet"| Q2
    Q1 -->|"Hayır"| Q3
    Q2 -->|"Hayır"| G
    Q2 -->|"Evet"| N
    Q3 -->|"Evet"| L
    Q3 -->|"Hayır"| I
    G -.->|"§7.7 boşluk süreci"| X
    G --> E
    N --> E
    L --> E
    I --> E
    E -.->|"§8 Her etki atfedilmiş<br/>girdiye izlenmeli"| T
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style Q1 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q2 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q3 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style G fill:#1e293b,stroke:#db2777,color:#ffffff
    style N fill:#1e293b,stroke:#2563eb,color:#ffffff
    style L fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style T fill:#1e293b,stroke:#9333ea,color:#ffffff
```

Bu Şart altındaki Kayıtların tam kuralları [Alt öz 10-A §5 Sistem veya Kurum Şartında Adsız Koltuklar](subcore_10.010_standing_record_event_types_fields_custody.md#5-unnamed-seats-in-a-system-charter-or-institutional-charter) içindedir. Güvenceler:

- **Düzelene dek geçersiz:** Gerekli koltuğu veya bağımsız yolu adlandırmayan Şart geçersizdir, böyle değişiklik yasaktır; [Bölüm Beş §6.7 İşletici Kayıtları Haritasındaki Boşluklar](core_05.000_charters.md#67-gaps-in-the-map-for-operator-standing-records) boşluk sürecini yönetir.
- **Koltuğu kimse kendiliğinden doldurmaz:** Geçerli yedek yokken işlevi kimse yapmaz. Kayıt Yedek Yetkili ve Muhafıza veya [§4.7 Forum Sınırı](#47-forum-boundary) uyarınca foruma gider, tek muhafızda bütün kalır.
- **Hat içindeyse dışarı taşınır:** Bildirim forum, kayıtçı veya Yedek Yetkiliye ulaşınca Maddi Kontrol Hattındaki makamın Kaydı tam izle Yedek Muhafıza geçer.
- **Erişim yetki değildir:** Verilmemiş koltuğu istenen koruyucu reddeder, isteği ve boşluğu günlüğe yazar, Kaydı iletir, durdurma, kaydetme, koruma, bildirme ve yükseltme görevlerini sürdürür.

