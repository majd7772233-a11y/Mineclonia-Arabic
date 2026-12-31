# تقدم التعريب

## آخر حالة — 2026-12-31 · Mineclonia Arabic v1.0.1 منشور

الإصدار المستقر [Mineclonia Arabic v1.0.1](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.1) متاح الآن. بُني الإصدار من commit `ff9f47b47453e6b69b3d6ffefe7f577c27bb3e97`؛ وقد أضيفت بعده commits توثيقية فقط على `main`.

نجح [Run #135](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/52935297620) كاملاً على Windows وLinux، بما في ذلك الوظائف الست ونشر الإصدار:
- `TestArabicTextLayout`: ‏18/18 على Windows وLinux.
- `TestFileSys`: ‏16/16 على Windows وLinux.
- حزمة الترجمة: 162 TR + ملف PO أصلي واحد، 163 وحدة، و5,018 رسالة.
- أُضيفت إشعارات Luanti والمكونات واعتماديات vcpkg إلى حزمتَي العميل؛ فحوص التغليف نجحت على النظامين.
- الأصول السبعة نشرت مع SHA-256. التفاصيل والأحجام في [جاهزية الإصدار](docs/RELEASE_READINESS.md).

**تنبيه المصدر:** Codeberg أعاد HTTP 504 خلال جلب Luanti Translation Tools في Run #135؛ لذلك استخدم workflow محوّل التوافق المحلي `tools/ltt_tr_compat.py` ودوّن `converter_is_official_ltt=false`. الحزمة نجحت، لكن لا يوجد إثبات تماثل مع الأداة الرسمية. الخيار الجاري تقييمه هو حزمة PO أصلية كاملة؛ وتظل المقارنة التفاضلية مطلوبة إذا استمر استخدام TR.

checkout المحلي `D:\MyApps\Mineclonia-Arabic` متزامن الآن مع `origin/main` عند `cc75d2a8be75e29e79c2b8a18b43b702fcf5c920` وشجرته نظيفة. محاولة تنزيل حزمة Windows لقبول GUI توقفت عند 866,174 من 20,947,700 بايت؛ أزيل الملف الجزئي ولم يُشغّل العميل.

المتبقي هو قبول GUI والتخزين على Windows فعلي، واختبار التفاعل، وتقييم توزيع PO أصلي كامل وفق توصية Luanti الحالية، مع إبقاء مقارنة محوّل TR مطلوبة إن استمر استخدامه، واستكمال قرار حقوق PO العربية. هذه لا تمنع تنزيل v1.0.1. راجع [RELEASE_READINESS.md](docs/RELEASE_READINESS.md) للحالة الكاملة.

## الأرشيف التاريخي (اللقطات التالية تصف حالة وقت تدوينها، لا الحالة الحالية)


> ## نقطة حالة محرك Luanti — 2026-11-13 · Run #118 ناجح؛ قبول Windows الفعلي هو التالي
>
> Branch: `work/arabic-engine-support`; tested source commit: `8896f0f3eaa7ca19a97bd0cfcfcfac5a05bf7192`; protected `main`: `a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d` (unchanged).
>
> Run #118 (ID 43385926666) اجتاز Jobs الأربعة: scheduling، catalog validation، Windows x64، Linux x64. اجتاز Windows وLinux configure/build وTestArabicTextLayout 17/17 وTestFileSys 16/16 وinstall/package/upload.
>
> أثبت سجل Windows نسخ ملفات AppData الأربعة بواسطة CopyFileEx إلى staging خاص بالعملية، وتفعيل مجلد `Minetest`، واستخدامه في التشغيل الثاني. نجحت فحوص المحتوى وCACHEDIR.TAG، تطابق SHA-256 لمصدر AppData قبل/بعد، الحفاظ على staging القديم، تنظيف staging الجديد، مسارات المسافات، وعدم الدمج فوق مجلد محمول موجود.
>
> Windows Artifact: 14018204334، الحجم 20,682,129 bytes، SHA-256 `88277ca613a04ffa255bedbc538229a260f32b94bc5bcb3558cc2402d45f8571`. ZIP الداخلي: 20,792,171 bytes، SHA-256 `36062ddb228fa9fec9bb864036012d4ac6a93e75c7e50f031b26a462baeebb39`، سلامة ZIP مؤكدة (533 entries). Linux Artifact: 14018973226، 22,731,333 bytes، SHA-256 `9072268c9b3a87bb75a5a01bd0c09fd713733e637c2ad01e9a12575ce7f38c6f`.
>
> اكتملت Phases 1–3 والاختبارات الآلية في Phase 4. بقي قبول Windows 10 الفعلي: GUI، تنزيل Content tab، إنشاء عالم، حفظ config، فحص logs/screenshots/texture/cache، عدم الكتابة الجديدة إلى AppData، وتجربة قرص غير النظام إن أمكن. لا تبدأ الخطوط/UI قبل تسجيل ذلك.
>
> التفاصيل في [خارطة الطريق](docs/ROADMAP.md)، [حالة المشروع](docs/PROJECT_STATE.md)، [سجل العمل](docs/ARABIC_ENGINE_WORKLOG.md)، و[رسالة الاستئناف](docs/NEXT_SESSION_PROMPT.md).

## تحديث عرض العربية المختلطة — 2026-11-13

بعد تأكيد تشغيل اللعبة وظهور العربية، أبلغ المستخدم عن نزول العربية عن الإنجليزية والأرقام وقص الجزء السفلي من النصوص الصغيرة وشريط التقدم وبعض عناصر الشنطة. التعديل الحالي يوحّد خط الأساس بين Arimo وNoto Sans Arabic ويحسب ارتفاع السطر من سلسلة الخطوط الاحتياطية كاملة. أضيف اختبار مختلط جديد ليصبح اختبار تخطيط العربية 18 حالة. ما زال البناء والاختبار على Linux وWindows والفحص البصري على جهاز المستخدم قيد الانتظار.

## نتيجة Run #119 — محاذاة النص المختلط (2026-11-13)

نجح Run #119 على Linux وWindows: البناء على النظامين ناجح، واختبارات العربية 18/18 واختبارات FileSys 16/16 على كليهما، وفحص حزمة Windows ورفع Artifact ناجحان.

Windows Artifact: 14039541061، الحجم 20,685,467 بايت، SHA-256: c8400dc4340a1390328a03eb93213f8fd22268b8ae00b11ee5567432bad5944e.

يبقى التحقق البصري على Windows: الكلمات القصيرة، عناصر الشنطة، شريط التحميل/التقدم، والجمل التي تجمع العربية والإنجليزية والأرقام في سطر واحد. إذا بقي القصّ في عنصر محدد، يجب فحص أبعاد العنصر وحدود القص الخاصة به.


## التحول إلى الإصدار الموحد — 2026-12-30

تقرر أن يكون عميل Luanti المعاد بناؤه هو المنتج الفعلي لدعم العربية. أزيلت رقعة التفعيل القديمة وملف MO bridge، وأصبح اختيار العربية والتشكيل وBiDi مضمناً في المحرك. أزيلت شجرة luanti/5.17.0 القديمة، وبقي luanti/code مصدراً وحيداً للبناء.

أكد مالك المشروع لعب Mineclonia واختبار الترجمة العربية على تثبيته المحلي release=39603. جرى تحسين ترجمات درج الخرسانة الأبيض والتيراكوتا الأبيض واسم Screwdriver؛ سيعاد توليد TR من PO في CI.

تم دمج بناء عميل Windows وLinux وحزمة الترجمة والنشر المستقر في Workflow واحد يستهدف main. البوابات: Arabic layout 18/18 وFileSys 16/16 على النظامين، وحزمة ترجمة 163 وحدة، ثم Release واحد مع SHA-256 بعد نجاحها.
