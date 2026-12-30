# خريطة ملفات المستودع

## المستوى الأعلى

| المسار | المسؤولية |
|---|---|
| AGENTS.md | قواعد العمل والتكامل إلى main |
| README.md / README.en.md | أدلة التثبيت بالعربية والإنجليزية |
| PROGRESS.md | تقدم الترجمة والمحرك |
| SOURCE_VERSION.md | لقطة Mineclonia المصدرية وحدود مطابقتها |
| SOURCE_TEMPLATES.md | قوالب PO وبصمات Git blob |
| GLOSSARY.md | المصطلحات العربية الموحدة |
| mods/ | ملفات PO العربية المصدرية |
| luanti/code/ | مصدر Luanti الوحيد لبناء عميل العربية |
| tools/ | أدوات التحقق وبناء حزمة الترجمة |
| .github/workflows/ | Workflow الموحد للبناء والاختبارات والحزمة وRelease |
| docs/ | الحالة والبنية وخطة العمل والتسليم |

## شجرة اللعبة والترجمة

    mods/<CATEGORY>/<MOD>/locale/<MOD>.ar.po

ملفات PO هي المصدر القابل للمراجعة. أداة tools/build_tr_package.py تولد ملفات التشغيل .ar.tr وتحتفظ بملف PO الأصلي للوحدة التي تحتاج صيغ الجمع/السياقات.

## شجرة محرك Luanti

مصدر البناء الوحيد:

    luanti/code/

أهم المسارات:
- builtin/: واجهات Lua المدمجة في العميل، بما فيها خيار اللغة العربية.
- fonts/: خط Noto Sans Arabic وترخيصه وخطوط الواجهة الأخرى.
- po/ar/luanti.po: رسائل gettext العربية للمحرك، بما فيها LANG_CODE=ar.
- src/irrlicht_changes/: تشكيل النص وخط الأساس والقياس والتحرير.
- src/unittest/test_arabic_text_layout.cpp: اختبارات تخطيط العربية.
- src/unittest/test_filesys.cpp: اختبارات مسارات وملف المستخدم المحمول.
- vcpkg.json وCMakeLists.txt: اعتماديات البناء.

## الأدوات

| الملف | المسؤولية |
|---|---|
| tools/check_po.py | التحقق من PO العربية |
| tools/build_tr_package.py | فحص PO وتحويلها إلى ملفات TR وحزمة ZIP |
| tools/ltt_tr_compat.py | بديل تحويل متوافق عند تعذر الوصول إلى LTT |
| tools/validate_luanti_arabic.py | فحص builtin وgettext العربيين داخل مصدر المحرك |
| tools/validate_lua_syntax.py | تحليل ملفات Lua المدمجة |
| tools/validate_arabic_test_source.py | التحقق من تسجيل اختبارات C++ |

## البناء والإصدار

- .github/workflows/build-luanti-arabic-engine.yml: المصدر الوحيد الذي يبني Windows وLinux، ويولد حزمة Mineclonia، وينشر Release موحداً على main بعد نجاح جميع الوظائف.
- لا توجد شجرة Luanti قديمة مرفقة ولا سكربت تفعيل منفصل.
- Release assets هي المخرجات النهائية للمستخدم؛ Artifacts داخل Actions تستخدم للتدقيق بين المراحل.
