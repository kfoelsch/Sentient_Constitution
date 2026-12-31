# Def.C-S10.3 - tr

<!-- AI-assisted draft, unreviewed. Source: definitions/capture_and_resistance.md, definition SHA-256 80f984458253bf2b8d675c5d4bf30a284cc9890c713698979591e837e7ed8826. -->

<a id="systemic"></a>

#### Def.C-S10.3 Sistemik

<details>
<summary><strong><span style="color: #2563eb;">İzlenebilirlik</span></strong></summary>

- Grup bileşeni: [Sistemik Etkiler ve Ele Geçirme](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s10-systemic-effects-and-capture).
- Birlikte okuyun:
  - [Sistemik Önemlilik](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality),
  - [Bağımlılık](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
  - [Risk](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk),
  - [Zincirleme Arıza](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure), [Önemlilik](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

</details>

<br>

*Basitçe, sistemlerin etkileşiminden ve birbirine bağımlılığından doğan etkiler; tek bir parçanın tek başına etkileri değildir.*

- **Nedir**
  - **Kapsam içinde:**
    - **Sistem etkileşimleri ve Bağımlılık ilişkilerinden doğan etkileri kapsar, bunlar dahil [Bağımlılık](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency):**
      - iki veya daha çok bileşenin etkileşimi;
      - bağımlılığa bağlı sistemler arası yayılma;
      - bileşenler ve bağımlılıkları arasındaki geri besleme;
      - tek tek eşik altındaki etkilerin birikimi.
    - Kural: sistem etkileşimleri ve bağımlılık ilişkilerinden doğan etkileri değerlendirin.
    - Savunma değildir: tek başına etki sistemik etkileşimi kanıtlamaz.
  - **Kapsam dışı:**
    - etkileşimsiz tek bileşen etkileri;
    - bağımlılığa bağlı sistemler arası yayılma olmadan etkiler.
<a id="systemic-a"></a>
- **Ölçme ve değerlendirme**
  - **Birincil ölçü:** [Süreklilik ölçüm ailesi](../../../../z_subcore_definitions/subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Duyarlı varlıklar ve sistemler ekolojik, güvenilir biçimde ve arızalar boyunca sürebilir mi?*

    **Birincil değerlendirme: etkileşim etkilerini şunlar arasında izleyin**
    - bileşenler;
    - Bağımlılık ilişkileri [Bağımlılık](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - aralarındaki geri besleme döngüleri.

    Ayrı analiz aşağıdakiler için önemli etkileşim yollarını küçümsediğinde izlemeyi uygulayın:
    - [Önemlilik](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality);
    - [Risk](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
    - [Sistemik Önemlilik](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality).
  - İkincil ölçü: tek bileşen analizinin kaçırdığı etkileşimleri gösteren eş ölçüler:
    - [Sistemik Önemlilik](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality);
    - [Bağımlılık](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - [Zincirleme Arıza](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
    - [Önemlilik](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

    İkincil değerlendirme: birincil bulguları denetlerken ilgili her ölçüyü kullanın ve etkileşim ile yayılma bulgularını önemlilik ve risk incelemesine katın. Her parça tek başına iyi görünürken durmayın.
<a id="systemic-c"></a>
- **Sağlanması gerekenler**
  - Birincil başarısızlık: hiçbir unsur eşiği aşmıyor diye sistemik örüntüleri dışlamak, buna dahil:
    - etkileşimi değerlendirmeden bileşen bazında değerlendirme;
    - bağımlılığa bağlı yayılmayı değerlendirmemek;
    - birikim önemliyken eşik altı etkileri yalnızca ayrı değerlendirmek.
  - İkincil başarısızlık: [Sistemik Önemlilik](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality) veya ortak grup disiplini etkileşim ve yayılma değerlendirmesi gerektirirken tek unsur analiziyle değerlendirmeyi kapatmak.

---
