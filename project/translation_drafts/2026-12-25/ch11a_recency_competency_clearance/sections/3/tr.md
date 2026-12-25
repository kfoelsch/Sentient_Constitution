<!-- locale: tr -->
<!-- source-file-sha256: a65cee7fa5f3886c663598e35f2f2561e5b6ab90cadc4ed5ee58dd8c35b1412f -->
<!-- canonical-section-sha256: 21430df235f14377e105dfac7d5fe3414b3a68a07d208e7a622a2bdf4b3e67fd -->
<!-- source-title: 3. Currentness Calculation -->
<!-- source-anchor: #3-currentness-calculation -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-currentness-calculation"></a>
### 3. Mevcut geçerlilik hesabı

<details>
<summary><strong><span style="color: #2563eb;">İzleme</span></strong></summary>

- Önceki aşama: [On Birinci Bölüm §3.1 Güncellik ve Mevcut Geçerlilik](core_11.000_contribution_consequences.md#31-recency-and-currentness).
- Birlikte oku: [Alt çekirdek 10-E §3 Kullanılan Statü Kayıtlarının İçeriği](subcore_10.050_integration_record_processing_order.md#3-contents-of-the-standing-records-used).

</details>

<br>

*Yalın ifadeyle eski katkı daha az sayılır, ağırlığı her on yılda yarıya iner ve elli yıldan sonra onay için sayılmaz. Bütünleştirme kaydı her ağırlığa nasıl ulaşıldığını gösterir.*

Daha role özgü yayımlanmış bir kural daha sıkı ve anayasal olarak geçerli değilse mevcut statü ağırlığı tam günlerle hesaplanan 10 yıllık yarı ömür kullanır:

`currentness weight = 2^(-days / 3652.5)`

Tam yıl yaşlarında örnek ağırlıklar (kesin gün sayısı biraz değişebilir):

| Yaş (yıl) | Mevcut geçerlilik ağırlığı |
|---:|---:|
| 0 | 1.000 |
| 5 | 0.707 |
| 10 | 0.500 |
| 15 | 0.354 |
| 20 | 0.250 |
| 25 | 0.177 |
| 30 | 0.125 |
| 35 | 0.088 |
| 40 | 0.063 |
| 45 | 0.044 |
| 50+ | yok (yalnızca tarihsel) |

Sistem ağırlığı her katkıya ayrı uygular. 50 yıldan sonra katkı tarihsel kayıtta kalır ancak mevcut onay ağırlığı sağlamaz. Süren veya korunan katkı tek bir eski olay sayılmak yerine güncel Statü Kayıtlarıyla gösterilebilir. Çözümlenmemiş ihlale güncellik kuralı uygulanmaz: zamanın geçmesi tek başına onu düzeltmez, gidermez, geçersiz kılmaz veya çözmez.

Katkıya veya güncellik girdilerine itiraz edildiğinde sistem yine otomatik hesabı oluşturup korumalı, itirazı yetkili incelemeye yönlendirmeli ve sonucu denetlenebilir tutmalıdır. İtiraz tarihsel katkı kaydını silmez.

Otomatik hesaplanan bütünleştirme kaydı, güncellik girdisi olarak kullanılan her katkı için şunları gösterir:

- **Kaynak ve yaş:**
  - hangi katkı kaydı ve sürümü;
  - kullanılan yaş veya devam durumu dayanağı;
  - sonuçtaki güncellik ağırlığı;
- **Nasıl üretildi:**
  - ağırlığın otomatik mi yoksa itiraz incelemesi sonrası mı üretildiği;
  - katkının onay açısından yalnızca tarihsel olup olmadığı; ve
  - daha sıkı yayımlanmış role özgü bir kuralın bu katkı için varsayılan 10 yıllık yarı ömrün yerini alıp almadığı ve aldıysa hangi kural ve sürüm olduğu.
