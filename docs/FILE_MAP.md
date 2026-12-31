# خريطة ملفات المستودع

## المستوى الأعلى

| المسار | المسؤولية |
|---|---|
| `README.md` / `README.en.md` | التعريف العام، التنزيل، التثبيت والتحقق من البصمات |
| `CONTRIBUTING.md` | إرشادات المساهمة في الترجمة والكود |
| `SECURITY.md` | سياسة الإبلاغ المسؤول عن الثغرات |
| `AGENTS.md` | قواعد تطوير المشروع وتسليمه |
| `docs/DOCUMENTATION_RULES.md` | سياسة تحديث التوثيق وسجلات الأدلة |
| `PROGRESS.md` | تقدم الترجمة والمحرك |
| `SOURCE_VERSION.md` | لقطة Mineclonia المصدرية وحدود مطابقتها |
| `SOURCE_TEMPLATES.md` | قوالب PO وبصمات Git blob |
| `GLOSSARY.md` | المصطلحات العربية الموحدة |
| `THIRD_PARTY_NOTICES.md` | جرد تراخيص وإشعارات المكونات ومصدرها |
| `mods/` | ملفات PO العربية المصدرية |
| `luanti/code/` | مصدر Luanti الوحيد لبناء عميل العربية |
| `tools/` | أدوات التحقق وبناء حزمة الترجمة |
| `.github/workflows/` | Workflows التحقق والبناء والحزمة والإصدار |
| `docs/` | الحالة والبنية وخطة العمل والتسليم والتراخيص |

## شجرة اللعبة والترجمة

```
mods/<CATEGORY>/<MOD>/locale/<MOD>.ar.po
```

ملفات PO هي المصدر القابل للمراجعة. أداة `tools/build_tr_package.py` تولد ملفات التشغيل `.ar.tr` وتحتفظ بملف PO الأصلي للوحدة التي تحتاج صيغ الجمع والسياقات.

## شجرة محرك Luanti

مصدر البناء الوحيد:

```
luanti/code/
```

أهم المسارات:
- `builtin/`: واجهات Lua المدمجة في العميل، بما فيها خيار اللغة العربية.
- `fonts/`: خط Noto Sans Arabic وترخيصه وخطوط الواجهة الأخرى.
- `po/ar/luanti.po`: رسائل gettext العربية للمحرك، بما فيها `LANG_CODE=ar`.
- `src/irrlicht_changes/`: تشكيل النص وخط الأساس والقياس والتحرير.
- `src/unittest/test_arabic_text_layout.cpp`: اختبارات تخطيط العربية.
- `src/unittest/test_filesys.cpp`: اختبارات مسارات وملف المستخدم المحمول.
- `vcpkg.json` و`CMakeLists.txt`: اعتماديات البناء.

## الأدوات

| الملف | المسؤولية |
|---|---|
| `tools/check_po.py` | التحقق من PO العربية |
| `tools/build_tr_package.py` | فحص PO وتحويلها إلى TR وبناء ZIP وmanifest ودليل التثبيت |
| `tools/ltt_tr_compat.py` | بديل تحويل متوافق عند تعذر الوصول إلى LTT |
| `tools/validate_luanti_arabic.py` | فحص builtin وgettext العربيين داخل مصدر المحرك |
| `tools/validate_lua_syntax.py` | تحليل ملفات Lua المدمجة |
| `tools/validate_arabic_test_source.py` | التحقق من تسجيل اختبارات C++ |
| `tools/package_vcpkg_licenses.py` و`tools/test_package_vcpkg_licenses.py` | جمع إشعارات تراخيص vcpkg وفحص حالات المسارات والحزم الفارغة |

## البناء والإصدار

- `.github/workflows/build-luanti-arabic-engine.yml`: يبني Windows x64 وLinux x64، ويولد حزمة Mineclonia، وينشر Release موحداً على `main` بعد نجاح الوظائف المطلوبة.
- مصدر المحرك الوحيد هو `luanti/code/`؛ لا توجد شجرة Luanti قديمة ولا سكربت تفعيل لغة منفصل.
- صفحة Release تحتوي الأصول النهائية للمستخدم؛ Artifacts داخل Actions تستخدم للتدقيق بين مراحل البناء والنشر.
- `docs/RELEASE_READINESS.md` يسجل أدلة الإصدار المستقر v1.0.1، وبصمات الأصول، وحدود القبول بعد النشر.
