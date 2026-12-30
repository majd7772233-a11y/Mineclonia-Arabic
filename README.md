# Mineclonia Arabic
### تعريب Mineclonia ودعم العربية الأصلي في Luanti

[العربية](README.md) · [English](README.en.md) · [الإصدارات](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases)

مشروع يقدم تجربة Mineclonia بالعربية عبر مسارين متكاملين: عميل Luanti معاد بناؤه يدعم تشكيل العربية واتجاه النصوص المختلطة، وحزمة ترجمة عربية للعبة Mineclonia.

**لا تستخدم نسخة Luanti القديمة غير المعدّلة لتجربة العربية الكاملة.** دعم التشكيل وBiDi وRTL موجود داخل العميل المعاد بناؤه، وليس في سكربت يضيف خيار العربية إلى قائمة الإعدادات.

## التنزيل

أحدث إصدار مستقر يجمع عميل المحرك وملفات الترجمة في صفحة Release واحدة:

[Mineclonia Arabic — Native Luanti Arabic Support v1.0.0](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.0)

| الملف | النظام/المحتوى |
|---|---|
| luanti-arabic-windows-x64.zip | عميل Luanti العربي لنظام Windows 64-bit |
| luanti-arabic-linux-x64.tar.gz | عميل Luanti العربي لنظام Linux 64-bit |
| Mineclonia-Arabic-TR-4ba113d1.zip | ملفات ترجمة Mineclonia العربية |
| SHA256SUMS.txt وملفات sha256 | التحقق من سلامة التنزيلات |

يمكن تنزيل الملفات مباشرة من [صفحة الإصدار](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.0).

## ما الذي يقدمه المشروع؟

**عميل Luanti العربي**

- مبني من مصدر luanti/code على Luanti 5.17.0.
- يستخدم Raqm مع HarfBuzz وFriBidi وFreeType لتشكيل الحروف العربية وتخطيط النص ثنائي الاتجاه.
- يدعم النصوص المختلطة مثل العربية والإنجليزية والأرقام في السطر الواحد.
- يضم خط Noto Sans Arabic وترخيصه.
- يتيح اختيار العربية من Settings ثم Language لأن دعم العربية الفعلي مضمّن في المحرك نفسه.

**ترجمة Mineclonia**

- 163 وحدة ترجمة.
- 162 كتالوج تشغيل ar.tr.
- كتالوج PO أصلي واحد لصيغ الجمع والسياقات التي تحتاج دعم gettext.
- 5,018 رسالة مترجمة وفق لقطة المصدر المثبتة.
- قام مالك المشروع بتجربة Mineclonia واللعب بها باللغة العربية على تثبيت محلي أبلغ عن أنه release=39603 باستخدام عميل Luanti المعاد بناؤه.

لقطة مصدر قوالب الترجمة مثبتة في SOURCE_VERSION.md عند commit 4ba113d1ce7afbc5b480b5b0e41b6c0037c8d8da، ويظهر في README المصدر الإصدار 0.123.0. تأكيد التجربة على تثبيت release=39603 هو اختبار يدوي من مالك المشروع؛ ولم يُسجّل تطابق Git كامل بين شجرة ذلك التثبيت ولقطة القوالب المثبتة. كما أن هذا المشروع ليس دمجاً رسمياً في Weblate أو إصداراً رسمياً من Mineclonia.

## التثبيت على Windows — خطوة بخطوة

### أولاً: تثبيت عميل Luanti الذي يدعم العربية

1. افتح [صفحة الإصدار](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.0).
2. نزّل luanti-arabic-windows-x64.zip.
3. فك ضغط الأرشيف كاملاً إلى مجلد جديد، مثل D:\Games\Luanti Arabic.
4. لا تنقل luanti.exe وحده ولا تخلط ملفات هذه الحزمة مع تثبيت Luanti آخر. يجب أن تبقى مجلدات bin وbuiltin وfonts وlocale والمكتبات معاً.
5. افتح bin\luanti.exe.
6. من القائمة افتح Settings ثم Language واختر العربية [ar].
7. احفظ الإعداد وأعد تشغيل العميل إذا طلب منك ذلك.

### ثانياً: تثبيت Mineclonia

1. من داخل العميل افتح تبويب Content.
2. ابحث عن Mineclonia وثبّتها، أو انسخ مجلد اللعبة إلى مجلد games الخاص بتثبيت Luanti.
3. تأكد من أن مجلد اللعبة يحتوي على game.conf.
4. أغلق Luanti قبل تثبيت ملفات الترجمة.

### ثالثاً: تثبيت ملفات التعريب

1. نزّل Mineclonia-Arabic-TR-4ba113d1.zip من صفحة الإصدار.
2. تحقق من SHA-256 باستخدام PowerShell:

   Get-FileHash .\Mineclonia-Arabic-TR-4ba113d1.zip -Algorithm SHA256

   قارن الناتج بملف sha256 أو SHA256SUMS.txt المرفق.
3. افتح مجلد لعبة Mineclonia الذي يحتوي على game.conf، وليس مجلد Luanti الرئيسي.
4. استخرج محتويات ZIP إلى مجلد اللعبة.
5. عند ظهور خيار دمج مجلد mods اختر الدمج. لا تستبدل mods بالكامل حتى لا تفقد إضافاتك الحالية.
6. افتح عميل Luanti العربي، وتأكد أن اللغة المختارة هي العربية، ثم شغّل Mineclonia.

**لا يوجد سكربت تفعيل منفصل.** لا تحتاج إلى نسخ ملف MO أو تعديل builtin أو تعديل minetest.conf يدوياً. التشكيل واتجاه العربية مدمجان في عميل Luanti، وملفات هذه الحزمة مخصصة لترجمة Mineclonia.

## التثبيت على Linux — خطوة بخطوة

1. نزّل luanti-arabic-linux-x64.tar.gz من صفحة الإصدار.
2. فك الضغط إلى مجلد جديد مع الحفاظ على بنية المجلدات كاملة.
3. شغّل bin/luanti من داخل مجلد الحزمة.
4. افتح Settings ثم Language واختر العربية.
5. ثبّت Mineclonia من تبويب Content أو انسخ مجلد اللعبة إلى games.
6. أغلق العميل، ثم استخرج حزمة Mineclonia-Arabic-TR-4ba113d1.zip إلى مجلد اللعبة الذي يحتوي على game.conf، مع دمج mods.
7. شغّل العميل واختبر الواجهة واللعبة.

## تحديث الترجمة أو إزالتها

- عند تثبيت حزمة ترجمة أحدث، أغلق Luanti واستخرجها إلى مجلد Mineclonia مع دمج mods.
- يحتوي ARABIC_TRANSLATION_MANIFEST.json داخل الحزمة على قائمة ملفات الترجمة ومعلومات المصدر.
- لإزالة التعريب، احذف ملفات ar.tr وملف PO العربي الذي تضيفه الحزمة فقط من مجلدات mods/*/locale. لا تحذف ترجمات عربية تخص إضافات أخرى.
- لا تحذف مجلد بيانات Luanti أو مجلد العوالم عند إزالة ملفات الترجمة؛ فهذه بيانات مستخدم منفصلة.

## التحقق والبناء من المصدر

يتحقق GitHub Actions من كتالوج المحرك وترجمات gettext وملفات Lua، ثم يبني العميل على Windows وLinux ويشغّل الاختبارات التالية على النظامين:

- TestArabicTextLayout: 18 اختباراً.
- TestFileSys: 16 اختباراً.

كما يولّد حزمة ترجمة Mineclonia ويقارن مخرجات TR مع ملفات PO المصدرية. أوامر الفحص السريع من جذر المستودع:

    python -m pip install polib==1.2.0
    python tools/check_po.py
    python tools/validate_luanti_arabic.py
    python -m pip install luaparser==4.2.0
    python tools/validate_lua_syntax.py
    python tools/validate_arabic_test_source.py

تفاصيل CMake وvcpkg والبناء والتغليف في [docs/BUILD_TESTING.md](docs/BUILD_TESTING.md).

## بنية المستودع

| المسار | المحتوى |
|---|---|
| luanti/code/ | مصدر Luanti المعدّل الذي يُبنى منه عميل العربية |
| mods/ | ملفات PO العربية المصدرية لمكونات Mineclonia |
| tools/ | أدوات فحص PO/Lua، ومحرك توليد ملفات TR |
| .github/workflows/ | بناء المحرك، اختبار الترجمة، وإصدار Release موحد |
| docs/ | البنية والحالة وخارطة الطريق وإرشادات الإصدار |
| GLOSSARY.md | المصطلحات العربية الموحدة |
| SOURCE_VERSION.md | لقطة مصدر Mineclonia المستخدمة في الترجمة |
| SOURCE_TEMPLATES.md | قوالب الترجمة وبصماتها |

أزلنا شجرة Luanti القديمة luanti/5.17.0/ من المستودع؛ مصدر البناء الوحيد هو luanti/code/. لا تعتمد على ملفات تنفيذية قديمة أو نسخ مرجعية مرفقة.

## التراخيص والمساهمات

يحتوي المستودع على مصادر وخطوط وموارد من مشاريع مختلفة بتراخيص متعددة. راجع [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) وملفات التراخيص الأصلية قبل إعادة التوزيع. لم يُضف ترخيص جذري موحد دون مراجعة جميع المكونات.

للمساهمة في الترجمة، حافظ على msgid والعناصر النائبة وصيغ الجمع واتبع GLOSSARY.md. ولتعديل المحرك، راجع AGENTS.md ووثائق docs/ وحدّث التوثيق مع التغيير.

[المستودع](https://github.com/majd7772233-a11y/Mineclonia-Arabic) · [الإصدارات](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases) · [المشكلات](https://github.com/majd7772233-a11y/Mineclonia-Arabic/issues)
