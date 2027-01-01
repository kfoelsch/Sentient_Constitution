<!-- locale: tr -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: de5c8d6c06d1adf34dd77dc965d87dbcea1750654c94f3b8dbeea098534860fb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Madde XX-B: Karmaşıklık Denetimi ve Modülerlik Gereklilikleri
<details>
<summary><strong><span style="color: #2563eb;">İz</span></strong></summary>

- Üst kaynak: İkinci Bölüm İlkeleri
  - [§4 Güvenlik](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Alt Çekirdek 8-B §4 Bütün Sistem Sertifikasyon Değerlendirmesi](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) aracılığıyla
  - [Alt Çekirdek 8-B §6 Haklar Tabanı ve Alan Değerlendirmeleri](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), ve
  - [İkinci Bölüm §17.5 Modüler Mimari ve Bağımlılık Disiplini](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) (2.050 §17.5), ve
  - [İkinci Bölüm §20 Bütünleşik Uygulama](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Tanımlar (O · M · A · C)</span></strong></summary>

- [Denetlenebilirlik](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Bağımlılık](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Sistem Sınırı Bütünlüğü](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-c)

</details>

<strong><span style="color: #2563eb;">Uygulama:</span></strong> [Anlaşılabilirlik ve Karmaşıklık Yönetimi](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship).

*Sade biçimde: Karmaşıklık; teknik, kurumsal, sözleşmesel veya usule ilişkin yollarla denetim, itiraz ya da düzeltmenin önünde duvar olarak kullanılamaz.*

Bu Madde; karmaşıklık denetimleri, modülerlik, katmanlamayı önleme ve protokol uyumu için taban gereklilikleri belirler:

- **Karmaşıklık denetimleri ve modülerlik:** Kritik sistemler aşağıdakilerin bağımsız değerlendirmesini desteklemelidir:
  - karmaşıklık;
  - bağımlılıkların birbirine bağlanma düzeyi;
  - arıza biçimleri;
  - sorumluluğun veya gözlemlenebilirliğin devredildiği sınırlar.
- **Modüler mimari:** Kritik sistemler, bileşenlerinin, her birinin sorumluluklarının ve bileşenler arasındaki bağımlılıkların bağımsız olarak belirlenip incelenebileceği biçimde yapılandırılmalıdır. Bağımlılıklar arayüzlerde açıklanmalı, işlevin gerektirdiğinden daha geniş tutulmamalı ve denetlenen aynı sınırlara göre haritalanmalıdır. Sorumluluk ve gözlemlenebilirlik her iç sınır boyunca korunmalıdır. Sorumluluğu gizleyen veya bütün sistem denetimini boşa çıkaran modüler yapı, sonraki hüküm kapsamındaki katmanlamayı önleme kuralını ihlal eder ve bu gerekliliği karşılamaz.
- **Katmanlamayı önleme:** Karmaşıklık; teknik, kurumsal, sözleşmesel veya usule ilişkin katmanlama yoluyla denetimi, itirazı ya da düzeltmeyi boşa çıkarmak için kullanılamaz. Bu, [İkinci Bölüm §5.2.4 (*Karmaşıklığın Engelleme Olarak Kullanılmasına Karşı Disiplin*)](core_02.000_values_principles.md#524-complexity-as-defeat-discipline) ilkeler düzeyindeki disiplinin Haklar Tabanı karşılığıdır.
- **Protokol uyumu:** Değerlendirme şunlarla tutarlı olmalıdır:
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Anlaşılabilirlik ve Karmaşıklık Yönetimi*) — *anlaşılabilirlik ve karmaşıklık yönetimi***;
  - kabul edilmiş sunum ve mimari uygulama gereklilikleri.

  CS-4.315 (*Anlaşılabilirlik ve Karmaşıklık Yönetimi*) ile dahil edilmiş uygulama arasında çelişki varsa, [En Yüksek Koruyucu Etki](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i8-fullest-protective-effect) sağlayan gereklilik geçerlidir.
