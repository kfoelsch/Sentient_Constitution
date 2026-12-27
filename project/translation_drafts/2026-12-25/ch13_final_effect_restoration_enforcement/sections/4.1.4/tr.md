<!-- locale: tr -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 Geri kazanımın kapsamı ve süren tekrara ilişkin kısıtlamalar

Eski hâle getirme otomatik bağışlama, kayıt silme veya katkı mahsubu değildir. Kısmi tamamlanma, ancak kalan koruma yeterliyse daha dar bir kilidi haklı çıkarabilir. Giderimin tamamlanması önleme ihtiyacını bitirmez. Giderim tamamlandıktan sonra aynı zarar veya örüntünün tekrarlandığı doğrulanırsa ya da doğrulanmış tekrar riski sürerse [§3.2 Önleme — Genel Statü Kilitleri](core_12.000_violation_consequences.md#32-prevention--general-standing-locks) uyarınca genel kilit konabilir veya sürdürülebilir (tekrarın sürmesi kilidi). Ayrı bir kilit türü değildir ve [§4 Kilit Tasarımı ve Uygulaması](core_12.000_violation_consequences.md#4-lock-design-and-enforcement) koşullarını karşılamalıdır. Forum Hizmeti, Paydaş Katılımı, Kurumsal Yetki ve Anayasa Karşıtı Güven kilitlerinin özel eski hâle getirme kuralları bu genel kurala üstün gelir. Dağıtma Reformu Kilidi [§4.2 Kalıcı Kilitler](#42-permanent-locks) içindeki kalıcılık kuralına uyar.
