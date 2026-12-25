<!-- locale: ar -->
<!-- source-file-sha256: ee46420acf59bb3b3cabdd5f7f8c5c766ad45b2df302cd9464f498b907bdc70a -->
<!-- canonical-section-sha256: 793caf5fe49c103494c7989c0c990d2b33d6dbc528130ecab1879eecbf6188ac -->
<!-- source-title: 4.1.6 Carry-through to Special Rules and Special Locks -->
<!-- source-anchor: #416-carry-through-to-special-rules-and-special-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="416-carry-through-to-special-rules-and-special-locks"></a>
##### 4.1.6 تطبيق الشروط على القواعد والقيود الخاصة

*بعبارة بسيطة: تستخدم قواعد الانتهاك الخاصة والقيود الخاصة الأجزاء نفسها ولا يجوز أن تقل عنها.*

لا تحل قواعد الانتهاك الخاصة والقيود الخاصة اللاحقة محل هذا القسم. يجب على كل منها ملء حقول الارتباط نفسها ([§4.1.1 حقول الارتباط](#411-attachment-fields))، وتطبيق شرط النتيجة المتحقق منها نفسه ([§4.1.2 ما يرتبط به القيد](#412-what-a-lock-attaches-to))، وتطبيق المحددات نفسها حيث يكون تقليل الخطر هو الغرض ([§4.1.3 محددات الخطر](#413-risk-qualifiers))، واحترام ما لا يقيده القيد بذاته ([§4.1.4 ما لا يقيده القيد بذاته](#414-what-a-lock-does-not-itself-restrict)).
