<!-- locale: te -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 54be406a480ddd0b9b61e8b50a16d7a0367b9be658c2f4f344efcbcb250a40bb -->
<!-- source-title: 8.5 Physical Backup and Certified Copies -->
<!-- source-anchor: #85-physical-backup-and-certified-copies -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="85-physical-backup-and-certified-copies"></a>

#### 8.5 భౌతిక బ్యాకప్, ధ్రువీకృత ప్రతులు

స్థితి రికార్డు మొదట ఉంచిన వ్యవస్థ కంటే ఎక్కువ కాలం ఉంటుంది. అది ఎవరికి సంబంధించినదో ఆ వ్యక్తికి దాన్ని ఉంచుకోగలగడంలో ప్రయోజనం ఉంది.

- **ఎత్తైన స్లాట్ రికార్డులు ఆవశ్యక రికార్డులు:** సహకార అక్షం లేదా ఉల్లంఘన అక్షంపై స్లాట్ 5 లేదా అంతకంటే పై రికార్డు ([Subcore 10-D §6.1 Table 1 — Slot Display Labels](subcore_10.040_standing_measurement.md#61-table-1--slot-display-labels)) ఒక [Essential Record](definitions/subcore_03.accountability_forums_and_routing.md#defa24-essential-record).
  - **ఎప్పుడు:** మొదట ఆ స్లాట్ ఇచ్చిన సంచిక నుండి స్లాట్ 5 లేదా పైస్థాయిలో ఉన్న ప్రతి సంచికకు సంరక్షకుడు భౌతిక బ్యాకప్ ఏర్పాటు చేస్తాడు ([§6.4 సంచికల నిర్వహణ](#64-versioning)). వ్యవస్థ నియమం ప్రకారం చేస్తుంది, ప్రత్యేక అభ్యర్థన అవసరం లేదు.
  - **ఎక్కడ:** [Subcore 15-D §4 Retention Classes and Physical Backup](subcore_16.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) ప్రకారం ఆవశ్యక రికార్డు బ్యాకప్‌లను వేర్వేరు ప్రాంతాల్లో కనీసం మూడు వేర్వేరు చోట్ల వేర్వేరు సంరక్షకులు ఉంచుతారు. రికార్డు సంరక్షకుడు లేదా విషయం లేదా సంరక్షకుడి [Material Control Line](definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) లోని ఎవరూ వాటిని ఉంచరు ([§7.4 స్వీయ సంరక్షణ నిషేధం](#74-no-self-custody)).
  - **మారనిది:** సంరక్షకుడు [§7.3 రికార్డు సంరక్షకుడు](#73-record-custodian) ప్రకారం పనిచేస్తున్న రికార్డును ఉంచుతాడు. బ్యాకప్ మాత్రమే ఇతరచోట ఉంటుంది.
- **అభ్యర్థనపై ధ్రువీకృత ప్రతులు:** ఎవరైనా తమకు సంబంధించిన ప్రతి స్థితి రికార్డుకు ఏ స్లాట్‌లోనైనా ధ్రువీకరించిన భౌతిక ప్రతిని సంరక్షకుని వద్ద అడగవచ్చు.
  - **ప్రతి, దాని ఖర్చు:**
    - **అది ఏమిటి:** కాగితం లేదా ఇతర మన్నికైన భౌతిక మాధ్యమంపై సంచిక, తేదీ, హాష్ ఉన్న ప్రస్తుత సంచిక నిజప్రతి. సంరక్షకుడు దాన్ని నిజప్రతిగా ధ్రువీకరిస్తాడు.
    - **ఖర్చు మేరకే:** తయారీ, ధ్రువీకరణ, పంపిణీకి అయ్యే నిజమైన ఖర్చు మాత్రమే సంరక్షకుడు వసూలు చేయవచ్చు. ఖర్చుతో అభ్యర్థనను నిరుత్సాహపరచడం, ఆలస్యం చేయడం లేదా ఇతర షరతులకు లోబరచడం చేయరాదు.
    - **మినహాయింపు:** చెల్లించలేనని చెప్పే ఎవరైనా ఖర్చును సంరక్షకుడు మాఫీ చేస్తాడు. ఆ ప్రకటన చాలు, ఆర్థిక స్థితి రుజువు, విచారణ, తిరిగి చెల్లింపు షరతు అవసరం లేదు. రికార్డు ఉంచే సంస్థ ఖర్చు భరిస్తుంది, వ్యక్తి నుండి తిరిగి వసూలు చేయరాదు.
  - **వేగం, విషయం, ప్రభావం:**
    - **వేగం:** ప్రతి అభ్యర్థన వ్యవస్థ లేదా సంస్థ దశ కాదు, ప్రత్యేక గడువు లేదు కాబట్టి సాధారణ గడువు వర్తిస్తుంది ([Chapter Two §15.6 Default Window](core_02.040_stewardship_capacity_principles.md#156-default-window)). సంరక్షకుడు Tier C స్వీకరణ లక్ష్యంలో స్పందించి, మినహాయింపు నిర్ణయించి, ప్రతి తయారీ మొదలుపెడతాడు, Tier C గరిష్ఠ పరిమితిలో పంపుతాడు ([Chapter Sixteen §5 Timely Resolution, Materiality Tiers, and Anti-Delay Discipline](core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline); [Subcore 15-B §3 Stage Targets and Outer Bounds](subcore_16.020_stage_targets_outer_bounds.md#3-stage-targets-and-outer-bounds)).
    - **వదిలివేయగలవి:** ఇతరుల డేటా, పరిమిత సమాచారం [Article XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) మరియు **CF-15.415 §10** ప్రకారం నిలిపివేయబడతాయి లేదా కప్పివేయబడతాయి. ప్రకటన వల్లే ముఖ్యమైన ప్రమాదం రానంతవరకు ఏ భాగాన్ని ఏ ఆధారంతో నిలిపారో ప్రతి తెలుపుతుంది.
    - **సవాలు కాదు:** ప్రతి అభ్యర్థన సవాలు కాదు, దేనినీ ఆపదు, కారణం తెలపనవసరం లేదు.
- **నిరాకరణ దుర్వినియోగం:** ధ్రువీకృత ప్రతి అభ్యర్థనను నిరాకరించడం, ఆలస్యం చేయడం లేదా అధిక రుసుము వసూలు చేయడం [§8.4 సంరక్షణ ఆలస్యం లేదా యాజమాన్యం కాదు](#84-custody-is-not-delay-and-custody-is-not-ownership) ప్రకారం సంరక్షణ దుర్వినియోగం.

**కొనసాగింపు.** ప్రశ్న 2 కొలత [Subcore 10-D](subcore_10.040_standing_measurement.md#subcore-10-d-standing-measurement--question-2-how-good-or-bad-was-it) లో కొనసాగుతుంది, [Subcore 10-D — section 3 — Question 2: how good or bad was it?](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) తో ప్రారంభమవుతుంది.

