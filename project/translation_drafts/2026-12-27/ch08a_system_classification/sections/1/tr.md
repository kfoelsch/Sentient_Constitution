<!-- locale: tr -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 42042cc2d4e08248b9be9fd27a84ab363c916d62fe155ee782a43b5db5302437 -->
<!-- source-title: 1. Purpose, Role, and Scope -->
<!-- source-anchor: #1-purpose-role-and-scope -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="1-purpose-role-and-scope"></a>
### 1. Amaç, rol ve kapsam

<details>
<summary><strong><span style="color: #2563eb;">Kaynaklar</span></strong></summary>

- Üst kaynak: [Sekizinci Bölüm Sistem Uyum Sertifikasyonu](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) (8.000); [Altçekirdek 8-B Sistem Uyum Sertifikasyonu Değerlendirmesi](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Birlikte okuyun:
  - [Risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
  - [Maddi etki](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact);
  - [Bağımlılık](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency); ve
  - [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*Sistem sınıflandırma mekanizması*).

</details>

<br>

*Basitçe söylemek gerekirse bu dosya bir sistemde neyin ne ölçüde söz konusu olduğunu belirtir. Her sistem gerçek etkilerine göre bir etki sınıfı ve bağımlılık türü alır. Bu sınıf Anayasa genelinde ne kadar inceleme, görev ve gözetim özeni gerektirdiğini belirler.*

**Amaç:** Altçekirdek 8-A sistemleri gerçek risk, etki ve bağımlılığa göre sınıflandırmak için tek bir anayasal standart belirler. Böylece görevler, gözetim ve sorumlu yönetim söz konusu olanla orantılı olur.

**Rol:** Yapıdaki yeri:

- [Sekizinci Bölüm Sistem Uyum Sertifikasyonu](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) ve [Altçekirdek 8-B — Sistem Uyum Sertifikasyonu — Değerlendirme](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) sistem sınıflandırmasını sertifikasyon ve incelemeye uygular.
- [Üçüncü Bölüm Temel Tanımlar](core_03.000_definitions_home.md#chapter-three-foundational-definitions) kanonik tanımlarını içerir: *Risk*, *Maddi etki*, ve *Bağımlılık*; bu Altçekirdek bu anlamlarla sistemlerin nasıl sınıflandırıldığını belirler.
- [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*Sistem sınıflandırma mekanizması*) bir sınıflandırmayı kaydetme, açıklama, denetleme ve itiraz etme usullerini belirler. §9 (*Hafif Sınıflandırma İtiraz Usulü*) şuna ilişkin bir itirazın nasıl [Alana Özgü Önemlilik](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) bu yoldan yürütüldüğünü belirler.
- [CS-19.305](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship) (*Kritik sistemlerin sorumlu yönetimi*) sorumlu yöneticinin yükümlülüklerini belirler. [Altçekirdek 9-A §6 Sorumlu Yönetici Olarak Sınıflandırma](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) kimin sorumlu yönetici olduğunu belirler.

**Altçekirdeğin kapsamı:** Bu Altçekirdek kapsar:

- **Bir sistemi sınıflandırma:**
  - [§3 Bir Sistem Nasıl Sınıflandırılır](#3-how-to-classify-a-system) adımları, sistem sınırlarını, temel boyutları (risk, etki, bağımlılık ve toplam etkiler), hayatta kalma sürelerini, operasyonel kritiklik düzeyini ve zamansal ve hasmane dinamikleri belirler;
  - [§4 Sistem Sınıfını Belirleme](#4-finding-the-system-class) test sırasını, uygulanabilir en yüksek sınıf kuralını ve risk çizgisini belirler; beş etki sınıfını risk, etki ve bağımlılığa göre karşılaştırır;
  - [§5 Sistem Sınıfı Testleri](#5-the-system-class-tests) şunların tam testini belirtir **A Sınıfı**, **B Sınıfı**, **C Sınıfı**, **L Sınıfı**, ve **P Sınıfı**;
  - [§6 Bağımlılık Türleri (Dep-A–P)](#6-dependency-types-dep-ap) standart bağımlılık kategorilerini tanımlar (**Dep-A** ile **Dep-P**);
- **Görevler ve yeniden sınıflandırma:**
  - [§7 Her Sistem Sınıfının Görevleri](#7-duties-for-each-system-class) orantılı görevleri gösterir, bunları [Altçekirdek 8-G Sistem Sınıfına Göre Görevler](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) belirler;
  - [§8 Yeniden Sınıflandırma](#8-reclassification) bir sistemin ne zaman yeniden değerlendirileceğini, değerlendirmenin derinliğini, onu daha yüksek sınıfa neyin taşıdığını ve içeridekilerin bir sınırın aşıldığını nasıl bildireceğini belirler;
- **İtirazlar ve örnekler:**
  - [§9 Hafif Sınıflandırma İtiraz Usulü](#9-light-classification-challenge-procedure) kimseyi durdurmadan bir sınıflandırmaya nasıl itiraz edileceğini belirler; ve
  - [§10 Olağan Uygulama Örnekleri](#10-ordinary-application-examples) testlerin piyasalara, platformlara ve diğer aracılara nasıl uygulandığını gösterir.
