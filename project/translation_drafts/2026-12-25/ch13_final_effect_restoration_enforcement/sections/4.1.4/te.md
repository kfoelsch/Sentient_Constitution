<!-- locale: te -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 పునరుద్ధరణ పరిధి మరియు కొనసాగే పునరావృత పరిమితులు

పునరుద్ధరణ స్వయంచాలక క్షమ, రికార్డు తొలగింపు లేదా సహకారంతో సర్దుబాటు కాదు. మిగిలిన రక్షణ సరిపోతేనే పాక్షిక పూర్తి సన్నని లాక్‌కు ఆధారం. పరిహారం పూర్తయినా నివారణ అవసరం ముగియదు. పరిహారం తరువాత అదే హాని లేదా నమూనా పునరావృతమైందని ధృవీకరించినా, ధృవీకరించిన పునరావృత ప్రమాదం కొనసాగినా [§3.2 నివారణ — సాధారణ స్థిర నిరోధాలు](core_12.000_violation_consequences.md#32-prevention--general-standing-locks) కింద సాధారణ స్థితి లాక్ పెట్టవచ్చు లేదా కొనసాగించవచ్చు (పునరావృత కొనసాగింపు లాక్). ఇది వేరే లాక్ రకం కాదు, [§4 నిరోధ రూపకల్పన, అమలు](core_12.000_violation_consequences.md#4-lock-design-and-enforcement)ను కూడా నెరవేర్చాలి. వేదిక సేవ, భాగస్వామ్య, సంస్థాగత అధికారం, రాజ్యాంగ వ్యతిరేక విశ్వాస లాక్‌ల ప్రత్యేక పునరుద్ధరణ నియమాలు దీనిపై ప్రాధాన్యం పొందుతాయి. రద్దు పునర్వ్యవస్థీకరణ లాక్ [§4.2 శాశ్వత నిర్బంధాలు](#42-permanent-locks) శాశ్వతత్వ నియమాన్ని అనుసరిస్తుంది.
