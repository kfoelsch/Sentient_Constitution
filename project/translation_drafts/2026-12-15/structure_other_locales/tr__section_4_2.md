<!-- Provisional current §4.2 draft. Historical §2.2 body from translations/tr/core_02_definition_structure.md; current scope note added. Provenance and fidelity require review. -->

Bu bölüm, tanımların nasıl kurulduğu ve okunduğuna ilişkin bir kural koyar. Bir sistemin uygulamada tanımı ihlal edip etmediğini ve hangi kaçınma biçimlerinin sayıldığını [3-B §3](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) ve [3-B §4](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) belirler.

Bir tanım, kurulma, okunma ya da uygulanma biçimi bir parçanın karşılanmasına izin verirken şunlardan birini yapıyorsa karşılanmış sayılmaz:
- başka bir parçayı baltalamak, atlatmak ya da onunla çatışmak
- bütün sistem işlerken tanımın tam anlamını, değerlendirmesini ve gerçek-dünya gereklerini karşılamayacak sonuçlar üretmek
- yalnızca kısmen, yalnızca seçilmiş durumlar için ya da yalnızca belirli koşullar altında geçmesine izin vermek — tanımın gerçekten istediği koşullar altında durmayacak geçmeler
