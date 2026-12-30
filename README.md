# Mineclonia Arabic — تعريب Mineclonia ودعم العربية في Luanti

[العربية](README.md) | [English](README.en.md)

مشروع مستقل يجمع بين تعريب **Mineclonia** وتطوير دعم العربية الأصلي في **Luanti 5.17.0**. يضم ملفات ترجمة PO، وأدوات بناء الحزم، ومصدراً معدّلاً لمحرك Luanti لمعالجة تشكيل العربية واتجاه النصوص المختلطة.

> **مهم:** المشروع غير رسمي وليس إصداراً معتمداً من Mineclonia أو Luanti. نجاح CI لا يعني اكتمال الاختبار البصري على الأجهزة الفعلية.

## مسارا المشروع

| المسار | الوظيفة | الحالة |
|---|---|---|
| ترجمة Mineclonia | ترجمة نصوص اللعبة وإنتاج ملفات TR/PO للتثبيت | v7 تجريبية؛ يلزم اختبارها داخل اللعبة ومطابقة نسخة Mineclonia المستهدفة |
| محرك Luanti العربي | تشكيل العربية، اتجاه النص، النص المختلط، وواجهة المحرك | آخر CI موثق Run #119 نجح على Windows وLinux؛ القبول البصري النهائي ما زال مطلوباً |

المساران منفصلان: تثبيت ترجمة اللعبة لا يثبت المحرك المعدّل، وتثبيت المحرك لا يثبت Mineclonia أو ترجمتها تلقائياً.

## التنزيلات

### حزمة ترجمة Mineclonia v7
- [صفحة الإصدار](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-source-4ba113d1-language-code-bridge-v7)
- [تنزيل ZIP](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-source-4ba113d1-language-code-bridge-v7/Mineclonia-Arabic-TR-4ba113d1.zip)
- [SHA-256](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-source-4ba113d1-language-code-bridge-v7/Mineclonia-Arabic-TR-4ba113d1.zip.sha256)

البصمة المسجلة:
e851c3055a6dd54e4adc600e3de1c4e769399fba87c8f22d7bf99f8da8c44c94

بُنيت الحزمة من لقطة Mineclonia عند commit:
4ba113d1ce7afbc5b480b5b0e41b6c0037c8d8da
وتشير README لتلك اللقطة إلى الإصدار 0.123.0. لم تتم مطابقة شجرة اللعبة المحلية ذات release=39603 بصورة مستقلة مع هذه اللقطة.

### عميل Luanti المعدّل
آخر بناء موثق: [Run #119](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43428203852).

- [Windows x64 Artifact — 14039541061](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43428203852/artifacts/14039541061)
- [Linux x64 Artifact — 14037439127](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43428203852/artifacts/14037439127)

هذه GitHub Actions Artifacts وليست إصدارات دائمة في Releases، وقد تخضع لسياسة الاحتفاظ بالـArtifacts لدى GitHub.

## التثبيت الأول: ترجمة Mineclonia

هذه الخطوات تضيف ترجمات اللعبة. لا تثبّت عميل Luanti المعدّل ولا توفر وحدها تشكيل العربية الكامل.

### المتطلبات
1. Luanti 5.10.0 أو أحدث؛ أداة التفعيل مهيأة لـLuanti 5.17.0.
2. Mineclonia مثبتة كلعبة.
3. Windows لتشغيل أداة التفعيل.
4. إغلاق Luanti بالكامل قبل تعديل الملفات.

### خطوات التثبيت
1. نزّل ZIP الخاص بحزمة v7.
2. تحقق من SHA-256 في PowerShell:

   Get-FileHash .\Mineclonia-Arabic-TR-4ba113d1.zip -Algorithm SHA256

   قارن القيمة بالبصمة أعلاه أو بملف SHA-256 المرفق.
3. افتح مجلد Mineclonia الذي يحتوي على game.conf. لا تختر مجلد Luanti هنا.
4. استخرج **جميع محتويات** ZIP إلى مجلد Mineclonia نفسه.
5. عند طلب دمج مجلد mods اختر الدمج. لا تستبدل مجلد mods بالكامل؛ أضف locale العربية وحافظ على بقية اللعبة والإضافات.
6. اترك الملفات التالية بجانب مجلد mods:
   - ENABLE_ARABIC_LANGUAGE.bat
   - ENABLE_ARABIC_LANGUAGE.ps1
   - مجلد luanti-locale
   - INSTALL_ARABIC.txt
   - ARABIC_TRANSLATION_MANIFEST.json
7. شغّل ENABLE_ARABIC_LANGUAGE.bat.
8. اختر جذر تثبيت Luanti الذي يحتوي على bin وbuiltin. لا تختر مجلد Mineclonia. يمكن للأداة محاولة تحديد الجذر إذا اخترت bin أو builtin مباشرة.
9. قد يطلب Windows صلاحية المسؤول إذا كان التثبيت داخل مجلد محمي.
10. بعد ظهور رسالة النجاح، أغلق الأداة وشغّل Luanti مجدداً. تضبط الأداة اللغة العربية، وتضيفها لقائمة اللغات، وتثبت جسر رمز اللغة الذي يجعل العميل يعلن ar إلى خادم اللعبة.
11. افتح Mineclonia واختبر القوائم والعناصر والأوصاف داخل اللعبة.

### النسخ الاحتياطية وإزالة الحزمة
تنشئ الأداة نسخاً احتياطية قبل استبدال الملفات الموجودة في:

%LOCALAPPDATA%\Mineclonia-Arabic\LuantiBackups

يحتوي كل مجلد مؤرخ على backup-manifest.json.

للإزالة:
1. أغلق Luanti.
2. راجع ARABIC_TRANSLATION_MANIFEST.json لتحديد الملفات التابعة لهذه الحزمة.
3. أزل ملفات الترجمة التابعة للحزمة فقط من mods/*/locale؛ لا تحذف ترجمات عربية لألعاب أو إضافات أخرى.
4. لاستعادة ملفات Luanti، أعد النسخ الأصلية من LuantiBackups وفق backup-manifest.json.
5. لا توجد حالياً أداة إزالة تلقائية كاملة؛ الاستعادة اليدوية من النسخ الاحتياطية هي الطريقة الآمنة.

## التثبيت الثاني: عميل Luanti بدعم العربية الأصلي

هذا المسار يثبت محرك Luanti المعدّل. بعد تشغيله، ثبّت Mineclonia كلعبة منفصلة.

### Windows
1. افتح [Run #119](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43428203852) ونزّل Artifact رقم 14039541061.
2. فك ضغط Artifact الخارجي؛ ستجد بداخله luanti-arabic-windows-x64.zip.
3. فك ضغط ZIP الداخلي كاملاً إلى مجلد جديد وفارغ، ويفضل أن يكون خارج تثبيت Luanti الحالي.
4. لا تنقل luanti.exe وحده ولا تخلط ملفات الحزمة مع تثبيت آخر؛ أبقِ DLLs وbuiltin والخطوط والموارد معاً.
5. شغّل bin\luanti.exe.
6. افتح Settings ثم Language واختر العربية.
7. ثبّت Mineclonia من تبويب Content، أو ضع مجلد اللعبة الصحيح داخل games في الحزمة ثم أعد فتح قائمة الألعاب.
8. أنشئ عالماً تجريبياً واختبر القوائم والمخزون والعناوين القصيرة والنصوص التي تجمع العربية والإنجليزية والأرقام.
9. في أول تشغيل قد تنقل الحزمة ملف المستخدم القديم من %APPDATA%\Minetest إلى مجلد Minetest بجانب ملفات الحزمة. تترك عملية النقل ملف AppData القديم دون تعديل.
10. إذا كان مجلد Minetest المحمول موجوداً، فلن تدمج عملية التشغيل ملفات AppData فوقه تلقائياً. لا تحذف ملف AppData القديم قبل التأكد من وجود عوالمك وإعداداتك المطلوبة في المجلد الجديد.

### Linux
1. نزّل Artifact رقم 14037439127 من صفحة Run #119.
2. فك ضغط Artifact الخارجي، ثم استخرج luanti-arabic-linux-x64.tar.gz الموجود بداخله.
3. احتفظ ببنية المجلدات كاملة، بما فيها bin وshare والموارد والمكتبات.
4. شغّل bin/luanti من مجلد الحزمة.
5. اختر العربية من Settings ثم Language، وثبّت Mineclonia من تبويب Content.
6. أنشئ عالماً واختبر النص العربي والمختلط. لا تنقل الملف التنفيذي وحده إلى تثبيت مختلف.

### ما اجتاز الاختبار؟
نجح Run #119 على Windows وLinux في البناء، واختبار TestArabicTextLayout بنتيجة 18/18، واختبار TestFileSys بنتيجة 16/16. كما نجح اختبار حزمة Windows وترحيل ملف مستخدم اصطناعي داخل CI.

هذه النتائج لا تستبدل الاختبار البصري على جهاز فعلي. أعد فحص العناوين القصيرة، وعناصر المخزون، والنصوص الصغيرة، وشريط التقدم والتحميل، والأسطر التي تمزج العربية والإنجليزية والأرقام. لا يُعلن اكتمال قبول الواجهة قبل ذلك.

## استخدام المسارين معاً
1. ثبّت عميل Luanti المعدّل المناسب لنظامك.
2. ثبّت Mineclonia داخله كلعبة.
3. طبّق حزمة ترجمة Mineclonia على مجلد اللعبة وشغّل أداة التفعيل.
4. اختبر ترجمة اللعبة وواجهة المحرك كلّاً على حدة.

حزمة الترجمة v7 ما زالت تجريبية، ولم يثبت تشغيلها داخل عميل فعلي أو مطابقة مصدرها مع نسخة اللعبة المحلية. احتفظ بنسخة من مجلد اللعبة قبل تثبيتها.

## الفحص والبناء من المصدر

من جذر المستودع، مع Python 3.12:

    python -m pip install polib==1.2.0
    python tools/check_po.py
    python tools/validate_luanti_arabic.py
    python -m pip install luaparser==4.2.0
    python tools/validate_lua_syntax.py
    python tools/validate_arabic_test_source.py

راجع [docs/BUILD_TESTING.md](docs/BUILD_TESTING.md) لتعليمات CMake وvcpkg والبناء والاختبارات والتغليف.

## خريطة المستودع

| المسار | المحتوى |
|---|---|
| mods/ | ملفات PO العربية المصدرية |
| tools/ | أدوات الفحص والتحويل والتفعيل والاختبارات |
| luanti/code/ | مصدر Luanti المعدّل |
| luanti/5.17.0/ | شجرة مرجعية/اختبارية؛ وجود EXE فيها لا يثبت أنه بُني من HEAD الحالي |
| luanti/mineclonia-en/ | القوالب الإنجليزية المرجعية |
| docs/ | الحالة والبنية وخارطة الطريق والبناء والتسليم |
| .github/workflows/ | فحوص الترجمة وبناء المحرك |
| GLOSSARY.md | معجم المصطلحات |
| SOURCE_VERSION.md | لقطة مصدر Mineclonia |
| SOURCE_TEMPLATES.md | القوالب وبصماتها |

## القيود المعروفة
- ترجمة Mineclonia v7 إصدار Pre-release وليست اعتماداً upstream أو دمجاً في Weblate.
- لم تثبت مطابقة لقطة المصدر مع نسخة اللعبة المحلية release=39603.
- لم يثبت تشغيل حزمة الترجمة في عميل فعلي.
- آخر CI للمحرك وجد في هذا الفرع هو Run #119 بتاريخ 13 نوفمبر 2026؛ وهو يثبت الفحوص المسجلة فقط، ولا يثبت القبول البصري على كل الأجهزة.
- شجرة luanti/5.17.0 المرفقة ليست بديلاً عن Artifact مبني من HEAD الحالي.
- لا تحذف الخطوط أو ملفات MO/TR أو DLL/EXE لمجرد امتدادها؛ بعضها موارد لازمة أو ملفات مرجعية مقصودة.

## التراخيص والمساهمات
يحتوي المستودع على مكونات من مشاريع متعددة بتراخيص مختلفة. لا توجد رخصة واحدة تغطي كل ملف تلقائياً. راجع [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) وملفات الترخيص الأصلية قبل إعادة التوزيع.

عند المساهمة:
- افتح Issue مع خطوات إعادة الإنتاج وإصدار Luanti ونظام التشغيل.
- عند تعديل PO، حافظ على msgid والعناصر النائبة وصيغ الجمع، والتزم بـGLOSSARY.md.
- عند تعديل المحرك، اقرأ AGENTS.md والوثائق ذات الصلة وحدّث الوثائق مع التغيير.

[المستودع](https://github.com/majd7772233-a11y/Mineclonia-Arabic) · [Issues](https://github.com/majd7772233-a11y/Mineclonia-Arabic/issues) · [Releases](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases)
