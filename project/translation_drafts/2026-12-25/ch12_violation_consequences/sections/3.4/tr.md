<!-- locale: tr -->
<!-- source-file-sha256: ac0333416e0971a8d6812d5ba9ec9299d4040b00f428aa20630649970c246b95 -->
<!-- canonical-section-sha256: 74a80791545a0d4dd39f8c1314fb2b2c2fa97f9106b5a631571ddc287069c63d -->
<!-- source-title: 3.4 Remedy Parity and Lock Preconditions -->
<!-- source-anchor: #34-remedy-parity-and-lock-preconditions -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="34-remedy-parity-and-lock-preconditions"></a>
#### 3.4 Giderim dengesi ve kısıtlama ön koşulları

*Yalın ifadeyle kısıtlama çıkarmak ucuz, onarım, yeniden kazanım ve inceleme ise pahalıdır. Müdahale olmazsa bu bölümün ucuz yarısı işlerken pahalı yarısı kaynak kaybeder. Bu alt bölüm ikisini bağlar. Olağan bir kısıtlama, aynı ihlal tespiti için giderim dosyası açılmadan uygulanamaz. Bir benimseyenin bir kısıtlama sınıfındaki giderim veya yeniden kazanım işi süresini aşarsa o sınıftaki yeni olağan kısıtlamalar varsayılan olarak en hafif biçime geçer ve mevcut olanlar incelemeye alınır. En ağır kısıtlamalar muaftır, böylece giderim kuyruğunu doldurmak onları kaldıramaz.*

Bu alt bölüm dört kısımdan oluşur:

- [§3.4.1 Açık giderim dosyası ön koşulu](#341-opened-remedy-precondition);
- [§3.4.2 Giderim dengesi uyarısı](#342-remedy-parity-tripwire);
- [§3.4.3 Uyarıdan muafiyetler](#343-exemptions-from-the-tripwire); ve
- [§3.4.4 Giderim dengesinin ölçülmesi](#344-measuring-remedy-parity).
