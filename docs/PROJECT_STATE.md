# الحالة التنفيذية الحالية للمشروع

آخر تحديث: 2026-12-31  
المستودع: `majd7772233-a11y/Mineclonia-Arabic`  
الفرع المرجعي الوحيد: `main`  
commit المصدر الذي بُني منه الإصدار v1.0.1: `ff9f47b47453e6b69b3d6ffefe7f577c27bb3e97`  
الإصدار المستقر الحالي: [Mineclonia Arabic v1.0.1](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.1)

## الحالة الحالية

**Mineclonia Arabic v1.0.1 منشور ومستقر.** أصبح عميل Luanti العربي المدمج مع الترجمة متاحاً لحواسيب Windows x64 وLinux x64. مصدر المحرك الوحيد هو `luanti/code`.

### إثبات الإصدار الحالي

- [Run #135 — build, test, package and publish](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/52935297620)، رقم التشغيل `52935297620`، على commit مصدر الإصدار الموضح أعلاه. أضيفت بعده commits توثيقية فقط.
- checkout المحلي `D:\MyApps\Mineclonia-Arabic` جرى تحديثه بـfast-forward من `0104af4f2f402ca798e0a3abe22281a49e89cf32` إلى `cc75d2a8be75e29e79c2b8a18b43b702fcf5c920`؛ انتهى `git status` نظيفاً ومتزامناً مع `origin/main`.
- الوظائف الست نجحت: جدولة الوظائف، الترجمة، التحقق من مصادر المحرك، بناء Linux، بناء Windows، ونشر Release.
- `TestArabicTextLayout`: ‏18/18 على Windows وLinux.
- `TestFileSys`: ‏16/16 على Windows وLinux.
- حزمة الترجمة: 162 ملف TR + ملف PO أصلي واحد، 163 وحدة، و5,018 رسالة (5,005 TR + 13 PO).
- نُشرت صفحة الإصدار مع سبعة أصول وبصمات SHA-256. الأحجام والبصمات والروابط في [RELEASE_READINESS.md](RELEASE_READINESS.md).

### تصحيح إشعارات التراخيص في v1.0.1

حزم v1.0.1 تشمل إشعارات Luanti ومكوناته ومنافذ vcpkg الموزعة، مع manifest يسجل بصمات الملفات. نجح جامع الإشعارات مع 38/40 من سجلات Linux (والباقي metadata-only بلا payload قابل للتوزيع) و29/29 من سجلات Windows. بقيت أصول v1.0.0 كما نُشرت، ويظل نقص الإشعارات فيها موثقاً تاريخياً؛ لا تدّعِ أنها تتضمن مخزون v1.0.1 الكامل.

### ملاحظة مسار حزمة الترجمة

في Run #135 لم يتوفر Codeberg، إذ أعاد HTTP 504 أثناء جلب Luanti Translation Tools. لذلك استخدم workflow محوّل التوافق المحلي `tools/ltt_tr_compat.py`، وسجل `converter_is_official_ltt=false`. نجحت فحوص الحزمة وظهر 5,018 رسالة، لكن المقارنة التفاضلية مع الأداة الرسمية لا تزال متابعة مطلوبة. التفاصيل في [SOURCE_VERSION.md](../SOURCE_VERSION.md).

### حدود الاختبار والمنتج

- أكد المالك اختبار Mineclonia يدوياً باللغة العربية على تثبيته المحلي `release=39603`. هذا الاختبار ليس آلياً في CI.
- لقطة قوالب PO مثبتة عند commit `4ba113d1ce7afbc5b480b5b0e41b6c0037c8d8da` (الإصدار الظاهر في مصدرها `0.123.0`). لم تسجل مقارنة Git-tree كاملة تثبت أنها مطابقة حرفياً للتثبيت المحلي.
- لا يزال قبول GUI بصرياً شاملاً لحزمة v1.0.1 على Windows الفعلي، واختبار التفاعل والنسخ/اللصق، والتحقق الواقعي من التخزين المحمول، غير موثق. محاولة تنزيل ZIP إلى مجلد مؤقت توقفت عند `866,174` من `20,947,700` بايت؛ أزيل الملف الجزئي ولم يُستخرج أو يُشغّل العميل.
- Android ليس هدفاً مدعوماً في v1.0.1.
- لا يوجد ترخيص واحد لجذر المستودع، ولم يُحسم ترخيص PO العربية بشكل منفصل. راجع [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

### ما تبقى

1. قبول GUI للحزمة المنشورة v1.0.1 على Windows: الواجهة، العربية، Mineclonia، النص المختلط، القصّ، والحقول.
2. اختبار النسخ/اللصق والتحديد بالفأرة ولوحة المفاتيح وContent tab وإنشاء عالم وحفظ الموارد.
3. تأكيد مسارات التخزين وعدم الكتابة غير المقصودة إلى AppData أو التأثير في بيانات مستخدم موجودة.
4. تقييم تجربة حزمة PO أصلية لجميع الوحدات، والتحقق من مطابقة domains والسياقات والجمع؛ إذا بقي TR مستخدماً لبعض الوحدات، قارن المحوّل المحلي مع Luanti Translation Tools الرسمية عند عودة Codeberg.
5. مراجعة ترخيص الترجمة والمحتوى المشتق؛ لا تضف ترخيصاً جذرياً عاماً دون مراجعة.
6. مراجعة حماية `main` ووسيلة الإبلاغ الأمني الخاص؛ الفرع كان غير محمي في قراءة API بتاريخ 2026-12-31.
7. checkout المحلي متزامن بالفعل مع `origin/main` عند `cc75d2a8be75e29e79c2b8a18b43b702fcf5c920` وبشجرة نظيفة؛ عند التحديث التالي استخدم fast-forward فقط.

## سجل التنفيذ التاريخي (لقطات مؤرخة لا تمثل الحالة الحالية)

الأقسام التالية تحتفظ بأدلة التشغيل والإخفاقات السابقة كما حدثت. أرقام الاختبارات القديمة ورؤوس الفروع والتشغيلات المذكورة فيها تخص وقتها، ولا تصف الحالة الحالية بعد إصدار v1.0.0.

## 2. Run #109 — الدليل الكامل

- Run number: 109
- Run ID: 43212062926
- HEAD SHA: 69c62784baf96e3456239d5b954055be5e855501
- الحدث: push
- بدأ: 2026-11-12T11:46:47Z
- اكتمل: 2026-11-12T11:57:15Z
- الحالة: completed / success
- رابط التشغيل: https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43212062926

### نتائج الوظائف الأربع

| الوظيفة | Job ID | النتيجة |
|---|---:|---|
| Verify GitHub Actions job scheduling | 131161916735 | success |
| Validate Arabic engine catalogs and sources | 131161957086 | success |
| Linux x64 build, tests, and install package | 131162246258 | success |
| Windows x64 MSVC build, tests, and install package | 131162246670 | success |

### Catalog / Lua / PO / C++ source
- builtin: 245 template keys و245 Arabic keys، صفر فارغ، والنسخة المعبأة byte-identical.
- Luanti gettext: 1,575 رسالة، 1,575 فعالة، 0 غير مترجمة، 0 fuzzy، وLANG_CODE='ar'.
- msgfmt --check --check-format: success.
- Lua parser: 210 ملفات builtin تم تحليلها بنجاح عبر شجرتي المصدر والنسخة المرجعية.
- validate_arabic_test_source.py: 17 اختباراً معلناً ومسجلاً ومُعرّفاً مرة واحدة.

### Linux
- vcpkg bootstrap/cache restore/install: success؛ save cache تخطى لأن cache hit كان true.
- CMake Configure: success.
- Client Build: success.
- TestArabicTextLayout: 17/17، 0 failures. سجل الوظيفة يحتوي 17 سطر PASS والملخص الحرفي:
  `Module TestArabicTextLayout passed (0 failures / 17 tests)`.
- cmake --install: success.
- تم فحص وجود executable وbuiltin؛ ملف dlg_settings.lua المعبأ مطابق للمصدر بـcmp.
- تم فحص Noto Sans Arabic والترخيص؛ ldd لم يُظهر dependency بحالة not found.
- Package/Artifact upload: success.

**Linux Artifact**
- الاسم: luanti-arabic-linux-x64
- ID: 13941099252
- الحجم: 22,718,197 bytes
- SHA-256: `8c845dcb78a8c7d1d201da457b54178582326c31b47d952eab6a25bc292a5999`
- الرابط: https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43212062926/artifacts/13941099252

### Windows
- vcpkg bootstrap/cache restore/install: success؛ save cache تخطى لأن cache hit كان true.
- CMake Configure: success.
- MSVC Client Build: success.
- خطوة TestArabicTextLayout: success. PowerShell step لا تعتبر الاختبار ناجحاً إلا بعد exit code صفر والعثور على النص الحرفي `Module TestArabicTextLayout passed (0 failures / 17 tests)`.
- cmake --install: success.
- تم فحص تطابق SHA-256 للـbuiltin المصدر والمعبأ، والفاصلة بعد خيار العربية قبل be، ووجود exe وخط Noto والترخيص وDLLs الخاصة بـRaqm/HarfBuzz/FriBidi/OpenAL/Ogg/Vorbis.
- ZIP/Artifact upload: success.

**Windows Artifact**
- الاسم: luanti-arabic-windows-x64
- ID: 13941743588
- الحجم: 20,672,848 bytes
- SHA-256: `112edd28d9dbbf8e2694198317a912afb97a0f4db8e4e4a482cceee17cf897d6`
- الرابط: https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43212062926/artifacts/13941743588

لم يُرفع artifact جديد أثناء Run #109 إلا الحزمتان أعلاه. لا تستخدم artifacts الأقدم لتمثيل HEAD 69c62784baf96e3456239d5b954055be5e855501.

## 3. إصلاحات دفعة التنفيذ

Commit التنفيذ 69c62784baf96e3456239d5b954055be5e855501 (Repair Arabic engine CI workflow and Lua validator) أصلح بنية Workflow إلى أربع Jobs فريدة، وأزال package fragments/Windows jobs المكررة، وأكمل شروط Bash/PowerShell. حافظ على cancel-in-progress=true وعلى cache restore/save في النظامين. وصُحح double escaping في regex الخاص بـtools/validate_lua_syntax.py. لم تُخفّض assertions ولم يُحذف اختبار ولم يتغير C++ production shaping في هذه الدفعة.

## 4. الحالة غير المنجزة

- لم يُختبر تشغيل Windows GUI على جهاز المستخدم.
- لم يُثبت بعد اختفاء Lua menu error أو SHA warnings في تشغيل فعلي من الحزمة الجديدة.
- لم تكتمل اختبارات EditBox للحافظة/السحب/Shift/اختصارات الكلمات على عميل فعلي.
- لم تكتمل اختبارات عرض clipping/shadows/centering/alignment/scrolling وemoji/supplementary Unicode.
- Android مؤجل بعد تثبيت Desktop.

## 5. نقطة العمل التالية

1. استخدم حزمة Windows الحديثة أعلاه كاملة، لا تستبدل exe وحده في تثبيت قديم.
2. افتح القائمة الرئيسية ثم Settings > Language وتحقق من خيار العربية.
3. راقب سجل التشغيل بحثاً عن Lua parser errors وNo SHA256 known warnings؛ أرسل السجل إذا ظهر شيء.
4. نفذ/وثّق اختبارات clipboard copy/cut/paste وmouse drag وShift selection والتنقل والحذف بالنص المختلط.
5. تابع مصفوفة Rendering GUI، ثم Android بعد استقرار Desktop.
6. أي تعديل جديد يجب أن يضم تحديث Markdown في commit نفسه، وألا يدفع أثناء CI لأن cancel-in-progress=true.

لا يُعد دعم العربية مكتملاً بعد؛ نجاح Desktop build و17/17 والحزمتين إنجاز مهم لكنه لا يعوض تجربة GUI والتفاعل على عميل فعلي.


## 6. فحص مستقل للحزم بعد تنزيل Artifacts — 2026-11-12

تم تنزيل الـArtifactين من Run #109 إلى بيئة الفحص، ثم فك أرشيف GitHub الخارجي والأرشيف الداخلي.

### مطابقة Artifact SHA-256

- Linux Artifact 13941099252: بصمة الملف المنزّل `8c845dcb78a8c7d1d201da457b54178582326c31b47d952eab6a25bc292a5999`، مطابقة تماماً لبصمة upload action في سجل Run #109. الأرشيف الخارجي ZIP سليم، ويحتوي tar.gz داخلياً.
- Windows Artifact 13941743588: بصمة الملف المنزّل `112edd28d9dbbf8e2694198317a912afb97a0f4db8e4e4a482cceee17cf897d6`، مطابقة تماماً لبصمة upload action في سجل Run #109. الأرشيف الخارجي ZIP سليم، ويحتوي ZIP الحزمة المحمولة داخلياً.
- لم يفشل اختبار سلامة أعضاء ZIP الخارجي؛ `ZipFile.testzip()` أعاد `None` لكليهما.

### Linux extracted package

- `bin/luanti`: ELF 64-bit x86-64.
- `ldd bin/luanti`: لا توجد مكتبة runtime بحالة `not found`.
- تشغيل `./bin/luanti --version` من جذر الحزمة نجح exit code 0، وأظهر Luanti 5.17.0 / Release / RUN_IN_PLACE=1 / USE_CURL=1 / USE_GETTEXT=1 / USE_SOUND=1.
- `builtin/common/settings/dlg_settings.lua` موجود ويحوي السطر `ar = "العربية [ar]",`.
- `builtin/locale/__builtin.ar.tr` موجود.
- `fonts/NotoSansArabic-Regular.ttf` موجود (844,676 bytes)، و`fonts/NotoSansArabic-OFL.txt` موجود (4,382 bytes).
- شغّلت الاختبارات من النسخة المستخرجة نفسها: `./bin/luanti --run-unittests --test-module TestArabicTextLayout`.
- النتيجة الفعلية: 17 سطراً PASS، والملخص `Module TestArabicTextLayout passed (0 failures / 17 tests)`، ثم `Unit Test Results: PASSED` و`0 / 17 failed tests`.

### Windows extracted package

تم فك ZIP وفحص وجود الملفات التالية وأحجامها:
- `bin/luanti.exe` (9,920,000 bytes).
- DLLs: `raqm-0.dll`، `harfbuzz.dll`، `fribidi-0.dll`، `freetype.dll`، `OpenAL32.dll`، `ogg.dll`، `vorbis.dll`، `vorbisfile.dll`.
- `builtin/common/settings/dlg_settings.lua` ويحوي خيار العربية مع الفاصلة.
- `fonts/NotoSansArabic-Regular.ttf` و`fonts/NotoSansArabic-OFL.txt`.

هذا الفحص يثبت سلامة تنزيل Artifact وحضور الملفات المحددة، لكنه **لا** يثبت تشغيل exe على Windows أو فتح GUI؛ لم يُنفّذ تشغيل Windows محلياً.

## 7. نقطة التوقف الحالية

1. الاختبار المستقل للحزمة Linux و17/17 اكتمل.
2. الاختبار المستقل للحزمة Windows يقتصر على سلامة الأرشيف وفحص محتويات الملفات؛ التشغيل الفعلي لم يُختبر.
3. الخطوة الخارجية التالية هي تشغيل حزمة Windows كاملة على جهاز المستخدم، فتح القائمة ثم Settings > Language، وجمع log جديد للتحقق من Lua parser وSHA warnings.
4. بعد ذلك تستكمل اختبارات clipboard/drag/Shift/keyboard والـrendering. Android يظل مؤجلاً.

هذا التحديث توثيقي فقط، مبني على تنفيذ 69c62784baf96e3456239d5b954055be5e855501؛ HEAD الوثائقي السابق كان 596c9dd10e98f37057f87a92873d77a21ebc4a95. اقرأ HEAD النهائي مباشرة من GitHub بعد هذا التحديث.

## 8. Windows portable profile implementation — in progress

**Starting HEAD:** 01a3dbbb196da678448211f818f9f5ab0a99f8d0  
**Branch:** work/arabic-engine-support  
**main:** a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d (unchanged at pre-edit check).  
**Implementation status:** code and CI regression coverage have been prepared in the current commit; CI has not yet run for this change.

### Intended Windows ZIP layout

- Application/share data remains at the package root: builtin, fonts, textures, locale, client resources, and binaries.
- Writable profile becomes <package>/Minetest.
- Therefore worlds are <package>/Minetest/worlds, downloaded games are <package>/Minetest/games, and config/log/cache/content data rooted in path_user stay under this profile.
- Windows RUN_IN_PLACE will not read minetest.conf from the package parent or its parent.
- Existing %APPDATA%/Minetest is copied on first launch only if the portable destination is absent. The source is retained; an existing destination is never automatically merged.

### Files changed in the implementation batch

- luanti/code/src/porting.h and porting.cpp: portable profile path and safe first-launch profile copy.
- luanti/code/src/main.cpp: Windows config lookup remains inside path_user.
- luanti/code/src/unittest/test_filesys.cpp: portable profile path unit test (TestFileSys now has 14 cases).
- .github/workflows/build-luanti-arabic-engine.yml: Linux/Windows TestFileSys gates and Windows synthetic AppData migration smoke test.
- luanti/code/README.md and project Markdown: path and workflow documentation.

### Evidence status after Run #110

- Source review: completed.
- Catalog/Lua/C++ source validation: passed in Run #110.
- Linux Configure and Build: passed.
- Linux TestArabicTextLayout: passed, 0 failures / 17 tests.
- Linux TestFileSys: passed, 0 failures / 14 tests.
- Linux install/package checks: passed.
- Linux artifact: ID 13950892008, 22,717,628 bytes, SHA-256 ac9c301921e1443b0bd89383a1b2a0d58bbeb0def9e5a404a293ebdb12eaee1b.
- Windows Configure and Build: passed.
- Windows TestArabicTextLayout: passed, 0 failures / 17 tests.
- Windows TestFileSys: passed, 0 failures / 14 tests.
- Windows install and runtime DLL checks: passed.
- Windows package migration smoke test: failed at the extra installed-package TestFileSys invocation; output was empty in the job log, so the cause is not proven. The preceding installed-package `--worldlist=path` command exited 0.
- Windows artifact: not uploaded because package verification failed.
- vcpkg cache restore: successful on both platforms; cache save skipped on both because the restore was a hit.

The package smoke test was revised to check packaged world discovery on first and second starts, migrated-file presence/content, portable cache tag location, and legacy AppData immutability. The independent build-tree TestFileSys checks on both platforms remain mandatory and unchanged.

See ROADMAP.md for the four phases. Next exact step: commit this workflow correction and its Markdown updates together, run the next complete workflow, and inspect the Windows package smoke test and artifact result. Do not call Windows portable verified until the package smoke test passes.


## Current portable-profile status — after Run #111 (2026-11-12)

**Branch:** `work/arabic-engine-support`  
**Run under review:** [Run #111](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43236622672), HEAD `bb3df102f129b2ef11b50f16911f292e20881f74`.  
**Protected main:** `a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d` (unchanged).

### Run #111 evidence
- Workflow scheduling and Arabic catalog/source validation: passed.
- Linux x64: configure/build passed; TestArabicTextLayout 17/17; TestFileSys 14/14; package checks and artifact upload passed.
- Linux artifact 13953262107: 22,719,344 bytes; SHA-256 `86dd6ecab7085bcde58b03fbd2225e347bed4326e86c46753fbf28070bc6889d`.
- Windows x64: configure/build passed; TestArabicTextLayout 17/17; TestFileSys 14/14; install and runtime DLL checks passed.
- Windows package smoke test failed at the stdout assertion after `--worldlist=path`; the command returned exit code 0 but the GUI-subsystem executable provided no captured output. Source review found the MSVC Release linker flag `/SUBSYSTEM:WINDOWS`. The job stopped before its post-launch filesystem checks, so migration itself was not confirmed or disproven by Run #111.
- Windows artifact upload was skipped. No Windows package from Run #111 is available.

### Corrective work in the current batch
- Do not parse stdout from `luanti.exe` in this Windows GUI build. Require a successful process exit and verify the resulting portable directory and all migrated file contents on disk.
- Expand TestFileSys from 14 to 15 tests. The added test calls `getAvailableWorlds()` and `getAvailableGameIds()` against a temporary profile containing spaces, so world and user-installed game discovery are tested directly by engine code rather than inferred from console output.
- Run the package migration probe from a path containing spaces, verify first and second startup, cache tag location/signature, original AppData file hashes, and absence of staging leftovers.
- Add a second isolated package scenario where `Minetest` already exists. It verifies that existing portable settings remain unchanged, legacy-only content is not merged, and the source profile is retained.

### Validation boundary
The corrective source/workflow batch still requires a full Run after commit. Until the Windows package smoke checks and artifact upload pass, portable migration is not CI-validated. Even after that, Phase 4 requires real Windows acceptance for Content Tab downloads, world creation, config/log/screenshot/cache writes, a removable/non-system drive, and no new AppData writes. Do not call the package fully portable before those user-side checks.


## Current portable-profile status — after Run #112 (2026-11-12)

**Branch:** `work/arabic-engine-support`  
**Run:** [Run #112](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43245244962), HEAD `cc9ff808542bafd0d5849203684798d74eaf2fcf`.  
**Protected main:** `a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d` (unchanged).

### Run #112 evidence
- Workflow scheduling and Arabic engine catalog/source validation: passed.
- Linux x64 configure/build: passed; TestArabicTextLayout 17/17; TestFileSys 15/15; portable package install and upload: passed.
- Linux artifact 13957061595: 22,727,482 bytes; SHA-256 `660232c9ddeae37fabe2e9a2264be3fa0d0493145b96c8da8cfd76a0306a756f`.
- Windows configure/build: passed; TestArabicTextLayout 17/17; TestFileSys 15/15.
- Windows package smoke: failed because the test passed `--worldlist=path`. The executable explicitly reported `Unknown command-line parameter "--worldlist=path"`; help lists `--worldlist <value>`. The process did not reach initialization, so the missing portable `minetest.conf` was the expected result of invalid CLI syntax, not a confirmed migration bug.
- Windows artifact upload: skipped; no Windows artifact was produced.

### Corrective action
Use `& $exe --worldlist path` (two PowerShell arguments) for both first/second startup and the existing-profile scenario. Keep the filesystem/content checks and no-merge assertions. Do not rely on captured stdout from the Windows GUI executable. The full CI run after this correction is pending.

### Validation boundary
The Linux portable package and both platforms' 15-test C++ modules passed. Windows package migration is still unverified until its smoke test passes and the Windows artifact uploads. Phase 4 still needs real Windows acceptance: ContentDB download, world creation, settings/log/screenshot/texture/cache writes, no new AppData writes, and launch from a removable/non-system drive.


## Current portable-profile status — after Run #113 (2026-11-12)

**Branch:** `work/arabic-engine-support`  
**Run:** [Run #113](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43247942695), tested HEAD `e0b1fc5bf517f216523f5a53d3d6b049673432d0`.  
**Protected main:** `a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d` (unchanged).

### Run #113 evidence
- Workflow scheduling and Arabic catalog/source validation: passed.
- Linux x64 configure/build: passed; TestArabicTextLayout 17/17; TestFileSys 15/15; portable package install and upload: passed.
- Linux Artifact 13957134160: 22,723,769 bytes; SHA-256 `9b4178bba4ac2e284e51b85b170a3311b5d8f4adb753cd9323be6f67eb290ee6`.
- Windows x64 configure/build: passed; TestArabicTextLayout 17/17; TestFileSys 15/15.
- Windows package smoke: failed during first-launch profile migration. The client accepted `--worldlist path` and reached path initialization. The log reported a pre-existing fixed staging path ending in `bin\..\Minetest.migration-tmp`, then reported it could not activate the portable profile. The subsequent file assertion found `Minetest/minetest.conf` absent. This establishes a staging-path collision/activation failure; the log does not establish the origin of the old staging directory.
- Windows artifact upload: skipped; no Windows ZIP was produced.

### Corrective implementation in the current batch
- Normalize the existing Windows share path with `fs::AbsolutePath()` before deriving `path_user`, so installed `bin/luanti.exe` no longer produces a writable profile path containing `bin\..`. If normalization cannot be performed, retain the original path rather than returning an empty profile path.
- Replace the single fixed `.migration-tmp` staging directory with a process-specific sibling name and numeric collision suffix. Existing staging data is preserved; the temporary directory created by this attempt is removed if copy/activation fails.
- Include the underlying CRT rename error code and message in activation failures.
- Add a TestFileSys assertion for path normalization from a share path containing `bin/..`.
- Make the Windows smoke test start with clean package/probe folders, explicitly seed a stale legacy staging folder and marker, verify it remains unchanged, and verify no process-specific temporary staging folder remains after migration.

### Validation boundary and next action
This source/workflow batch is not yet compiled or tested. Re-run the full Linux and Windows workflow after this commit. Require both 15-test FileSys suites, first-run migration/content checks, stale-stage preservation, existing-profile/no-merge, AppData hash preservation, and Windows artifact upload. Even after CI passes, Phase 4 requires real Windows acceptance for Content tab downloads, world creation, config/log/screenshot/cache writes, no new AppData writes, and launch from a removable/non-system drive. Do not call the package fully portable until those user-side checks pass.

## Current portable-profile status — after Run #114 (2026-11-12)

**Branch:** work/arabic-engine-support  
**Run:** [Run #114](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43289640898), tested HEAD 334f6fba00c9a093b2e5511a2987f45aab91296e.  
**Protected main:** a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d (unchanged at the latest pre-edit check).

### Run #114 evidence
- Workflow scheduling and Arabic catalog/source validation: passed.
- Linux x64 configure/build: passed; TestArabicTextLayout 17/17; TestFileSys 15/15; package install and upload passed.
- Linux Artifact 13976243943: 22,728,834 bytes; SHA-256 5966c9a2f7be474973eaa12881970ae71778b76a8aee77b6549f8d933a5ef1bb.
- Windows x64 configure/build: passed; TestArabicTextLayout 17/17; TestFileSys 15/15.
- Windows package smoke: accepted --worldlist path and printed the synthetic world beneath the portable Minetest/worlds directory on both invocations. It then failed because Minetest/minetest.conf was absent.
- Windows artifact upload: skipped; no Windows artifact was produced.

### Interpretation
The application reached path initialization, and the world was discoverable beneath the portable profile. However, the package check does not yet prove a complete profile copy because a root-level configuration file was missing. The Run #114 log does not include a source/destination file inventory, so the reason for that one missing file is not proven. The production migration code is not changed in this corrective batch; first isolate fs::CopyDir behavior and print the actual fixture/destination inventories.

### Current corrective batch
- Add a 16th TestFileSys case. It calls fs::CopyDir() on a temporary source profile containing a root-level minetest.conf and a nested world file, both under paths containing spaces, then verifies exact contents.
- Raise the TestFileSys CI expectation to 16/16 on Linux and Windows.
- Assert that the synthetic AppData config file exists before launching the package and print the seeded source inventory.
- When the package's required files are missing, report the missing paths together with the complete source and destination inventories so the next CI result identifies whether the fixture or copy operation is responsible.
- Preserve the current first/second start, cache signature, AppData hashes, stale staging, process-specific staging cleanup, and existing-profile/no-merge checks.

### Validation boundary and next action
This corrective batch still needs a full CI run. Phase 3 remains open until Windows file migration/content assertions and Windows artifact upload succeed. Phase 4 still requires real-device Windows acceptance: ContentDB download, world creation, config/log/screenshot/texture/cache writes, no new AppData writes, and launch from a removable/non-system drive. Do not start font/UI work until portability has passed those checks.

## Current portable-profile status — after Run #115 (2026-11-13)

**Branch:** `work/arabic-engine-support`  
**Current HEAD:** `dab127e225c2083f37255ed4d829d207506aad4d`  
**Run:** [Run #115](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43297133596)  
**Protected main:** `a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d` (unchanged).

### Run #115 evidence
- Workflow scheduling and catalog/source validation: passed.
- Linux x64: configure/build passed; TestArabicTextLayout 17/17; TestFileSys 16/16; package install/upload passed.
- Linux Artifact 13979992497: 22,730,451 bytes; SHA-256 `6f00827ab6f3de6dca56f195e857881116993271838d03c279d6ec4b0685c579`.
- Windows x64: configure/build passed; TestArabicTextLayout 17/17; TestFileSys 16/16.
- Windows package: valid `--worldlist path` invocation ran twice and printed a world path below the copied package's `Minetest/worlds`. The synthetic AppData profile was verified to contain four files before launch. After both launches, all five required portable files were reported missing and the PowerShell recursive file inventory was empty. Windows Artifact upload was skipped.
- The trace-level copy/activation path was not enabled in Run #115, so the underlying mismatch remains unresolved. Do not infer a production CopyDir defect or a successful complete profile migration from the current log.

### Corrective batch prepared after Run #115
- Pre-create the TestFileSys `CopyDir` destination before invoking `fs::CopyDir()`, reproducing migration's staging-root setup.
- Run both first/second and existing-profile package probes with `--trace`; capture combined output so the info/verbose/trace streams expose path initialization and file-copy/rename operations.
- On missing files, report PowerShell file inventory, .NET file inventory and destination directories separately.

### Phase status
Still in **Phase 3 — package regression coverage and documentation**. Do not mark Phase 2/3 complete or move to real-device Phase 4 until the Windows migration checks and Windows Artifact upload pass. Font/UI work remains deferred.


## الحالة الحالية — Run #116 وبدء قبول Windows الفعلي (2026-11-13)

**المستودع:** `majd7772233-a11y/Mineclonia-Arabic`  
**الفرع:** `work/arabic-engine-support`  
**رأس التنفيذ المختبَر:** `b0c486db3a0960c7779c2f341198fe267356f61b` ([commit](https://github.com/majd7772233-a11y/Mineclonia-Arabic/commit/b0c486db3a0960c7779c2f341198fe267356f61b))  
**رأس main:** `a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d` — لم يُعدّل.  
**Run #116:** [43376273868](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43376273868) — completed / success.

### وظائف CI
| Job | Job ID | النتيجة |
|---|---:|---|
| Verify GitHub Actions job scheduling | 131723388273 | success |
| Validate Arabic engine catalogs and sources | 131723410331 | success |
| Windows x64 MSVC build, tests, and install package | 131723573694 | success |
| Linux x64 build, tests, and install package | 131723573700 | success |

### الاختبارات والحزمة
- Windows: configure/build نجح؛ TestArabicTextLayout **17/17**؛ TestFileSys **16/16**؛ portable package smoke ورفع Windows Artifact نجحا.
- Linux: configure/build نجح؛ TestArabicTextLayout **17/17**؛ TestFileSys **16/16**؛ install/package ورفع Linux Artifact نجحا.
- vcpkg binary cache restore نجح على النظامين؛ save تخطى على cache hit، وليس إخفاقاً.

### دليل Windows migration من سجل --trace
- نسخت عملية التشغيل الأولى ملفات AppData الأربع (cache marker، game.conf، minetest.conf، world.mt) بواسطة CopyFileEx إلى `Minetest.migration-tmp-<pid>`.
- سجل المحرك تفعيل المسار المحمول `<package>/Minetest` مع الإبقاء على ملف AppData الأصلي.
- تشغيل ثانٍ تعرف على `Minetest` المحمول وصرّح بأنه لن يدمج AppData مرة أخرى.
- نجحت مقارنة محتويات config/world/game/cache وCACHEDIR.TAG، ومقارنة SHA-256 لقائمة ملفات AppData قبل وبعد التشغيل.
- احتُفظ بمجلد staging قديم وعلامته كما هي، ولم يتبق مجلد staging جديد خاص بالعملية.
- نجح أيضاً اختبار وجود Minetest مسبقاً: الإعداد الموجود لم يُستبدل، وملفات AppData القديمة لم تُدمج، وبقي المصدر كما هو.
- نجحت مسارات الحزمة التي تحتوي مسافات، واكتشاف العوالم والألعاب داخل path_user ذي المسافات في اختبار C++.

### Artifacts الخاصة بـRun #116
| النظام | Artifact ID | الحجم | SHA-256 |
|---|---:|---:|---|
| Windows x64 | 14015073206 | 20,682,182 bytes | `66e58c0a28de9b99215fb348a70f80a77a7f186875b6b97646119e348bf32ecc` |
| Linux x64 | 14014987601 | 22,731,184 bytes | `d9ee80d7af0a291bc83479870598634b530f68b301818c903efdd83e6c7428d9` |

تم تنزيل Windows artifact والتحقق من الغلاف. داخله الحزمة الفعلية `luanti-arabic-windows-x64.zip` بحجم 20,792,245 bytes وSHA-256 `b14c92260b6c9a315f63594d71c5008df24a95a229f8bf4d6b7bd33d65bd146f`. الأرشيف الداخلي سليم (533 entries)، ويحوي `bin/luanti.exe` وbuiltin وخط Noto Sans Arabic وترخيصه. هذا هو الملف المباشر المرفق للمستخدم؛ أما SHA أعلاه فيخص غلاف GitHub Artifact.

### حدود التحقق والمرحلة التالية
- **اكتمل:** Phase 1 فصل ملفات التطبيق عن البيانات، Phase 2 الترحيل والعزل، Phase 3 اختبارات الحزمة والتوثيق، والاختبارات الآلية الأربع في Phase 4.
- **متبقٍ:** اختبار الملف الكامل على Windows 10 لدى المستخدم: تشغيل القائمة وواجهة GUI، تنزيل لعبة من Content tab، إنشاء عالم، حفظ config، وفحص logs/screenshots/texture packs/cache، التأكد من عدم إنشاء/تعديل بيانات جديدة في AppData، وتشغيل الحزمة من قرص غير النظام إن أمكن.
- لا نعتبر قابلية النقل مكتملة واقعياً قبل نجاح هذه الاستخدامات على جهاز Windows. أصلح الخطوط/UI بعد إكمال هذه الجولة حسب ترتيب المشروع.


## الحالة الحالية بعد Run #117 — استعادة آخر نسخة اجتازت Windows (2026-11-13)

**الفرع:** `work/arabic-engine-support`  
**الرأس قبل الإصلاح:** `efbf5dc3b1d73b99df3ec1a14a30666540d729ca`  
**main:** `a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d` — لم يتغير.

Run #116 (ID 43376273868) نجح على الرأس `b0c486db3a0960c7779c2f341198fe267356f61b` ورفع حزم Windows وLinux. لكن Run #117 (ID 43382276907) اختبر commit أحدث وفشل فقط في Windows package smoke:
- البناء واختبارات TestArabicTextLayout 17/17 وTestFileSys 14/14 نجحت.
- فشل الاختبار عندما بحث عن مسار العالم داخل stdout الفارغ من تطبيق Windows GUI؛ لم يصل إلى فحوص الملفات.
- Linux نجح ورفع Artifact 14017277623؛ لا يوجد Windows Artifact من Run #117.

مقارنة HEAD الحالي بالنسخة التي نجحت في Run #116 كشفت تراجعاً في أربع ملفات: إزالة تطبيع `bin/..` من `getPortableUserPath`، الرجوع إلى staging ثابت غير محمي من التصادم، حذف اختبار CopyDir واختبارات المسار التي رفعت FileSys إلى 16، وإعادة فحص stdout بدلاً من trace وملفات القرص.

**التصحيح الجاري:** استعادة `porting.cpp` و`porting.h` و`test_filesys.cpp` وWorkflow حرفياً من الرأس المختبر `b0c486db3a0960c7779c2f341198fe267356f61b`. ستبقى بقية هذه الحالة موثقة كما هي، ولا نعلن عودة القبول حتى يجتاز Run #118 الجديد.

**المرحلة التالية بعد CI:** استلام ZIP Windows من Run #118، ثم اختبار GUI وContent tab وإنشاء عالم وحفظ الإعدادات وفحص logs/screenshots/texture/cache وعدم وجود كتابات جديدة إلى AppData؛ ثم اختبار قرص غير النظام إن أمكن. لا تبدأ الخطوط/UI قبل تسجيل نتائج ذلك.


## الحالة الحالية بعد Run #118 — CI مستعاد وناجح بالكامل (2026-11-13)

**المستودع:** `majd7772233-a11y/Mineclonia-Arabic`  
**الفرع:** `work/arabic-engine-support`  
**الرأس البرمجي المختبر:** `8896f0f3eaa7ca19a97bd0cfcfcfac5a05bf7192`  
**main:** `a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d` — لم يتغير.  
**Run #118:** [43385926666](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43385926666) — completed / success.

### وظائف CI
| Job | Job ID | النتيجة |
|---|---:|---|
| Verify GitHub Actions job scheduling | 131754268500 | success |
| Validate Arabic engine catalogs and sources | 131754303790 | success |
| Windows x64 MSVC build, tests, and install package | 131754595207 | success |
| Linux x64 build, tests, and install package | 131754594968 | success |

نجح configure/build على المنصتين، واختبار العربية **17/17**، واختبار الملفات **16/16**، وتثبيت الحزمة ورفع Artifact لكل منصة.

### دليل Windows migration
أثبت trace نسخ ملفات cache marker وgame.conf وminetest.conf وworld.mt بواسطة CopyFileEx إلى staging خاص بالعملية، ثم تفعيل مجلد `Minetest` المحمول. التشغيل الثاني استخدم الملف المحمول ولم يدمج AppData مجدداً. نجحت أيضاً:
- مقارنة محتويات الملفات المنقولة وCACHEDIR.TAG.
- الحفاظ على AppData الأصلي دون تغيير.
- الحفاظ على staging قديم ذي علامة، وتنظيف staging الجديد الخاص بالعملية.
- التشغيل من مسار يحوي مسافات.
- وجود مجلد Minetest مسبقاً دون دمج أو استبدال محتواه.

### Artifacts
| النظام | Artifact ID | الحجم | SHA-256 |
|---|---:|---:|---|
| Windows x64 | 14018204334 | 20,682,129 bytes | `88277ca613a04ffa255bedbc538229a260f32b94bc5bcb3558cc2402d45f8571` |
| Linux x64 | 14018973226 | 22,731,333 bytes | `9072268c9b3a87bb75a5a01bd0c09fd713733e637c2ad01e9a12575ce7f38c6f` |

تم تنزيل Artifact Windows وفك غلافه والتحقق من ZIP الداخلي:
- الاسم: `luanti-arabic-windows-x64.zip`
- الحجم: 20,792,171 bytes
- SHA-256: `36062ddb228fa9fec9bb864036012d4ac6a93e75c7e50f031b26a462baeebb39`
- اختبار سلامة ZIP: ناجح؛ 533 مدخلاً، مع `bin/luanti.exe` وخط Noto Sans Arabic وترخيص OFL.

### ما تبقى
كل اختبارات portability الآلية اكتملت. لم يجرِ بعد قبول GUI الفعلي على جهاز Windows 10: تشغيل الواجهة، تنزيل لعبة من Content tab، إنشاء عالم، حفظ الإعدادات، وفحص logs/screenshots/texture packs/cache، والتأكد من عدم إنشاء بيانات جديدة تحت AppData، وتجربة قرص غير النظام إذا أمكن. لا نعلن اكتمال القابلية الواقعية للنقل حتى تسجل نتائج هذه الخطوة. تبقى الخطوط/UI مؤجلة إلى ما بعد قبول تخزين بيانات المستخدم.

## 2026-11-13 — Mixed-script baseline and fallback-aware line box

**Starting HEAD:** bc446c40f7d4f37625052fed7dec4cbdc21421a1  
**Branch:** `work/arabic-engine-support`  
**Protected main:** a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d (unchanged)  
**User report:** Arabic words and mixed Arabic/English/digits appeared vertically staggered; the lower parts of small labels, progress text and inventory elements were clipped.

### Source diagnosis
- The default UI chain uses Arimo for Latin/digits and Noto Sans Arabic as the primary Arabic fallback.
- CGUITTFont previously computed glyph y positions using the ascender of each glyph owner's face. A line mixing Arimo and Noto therefore had more than one baseline.
- getLineHeight/getDimension used only the primary face's metrics, leaving the fallback's deeper descender outside the measured line box.
- Font initialization requested vertical metrics with width=size and height=0, while shaping and glyph rasterization use width=0 and height=size.

### Corrective implementation in this batch
- Collect ascender, descender and nominal height for the complete fallback chain in signed 26.6 units.
- Establish one baseline from the maximum ascender and use it for all glyphs in the line, regardless of the face that supplied the glyph.
- Compute line height to cover the maximum nominal height and the combined maximum ascender/deepest descender, plus one pixel of clearance.
- Initialize the font's stored FreeType metrics using the same pixel-height sizing as shaping and rasterization.
- Convert signed Raqm y offsets symmetrically.
- Add an 18th Arabic layout test using Arimo + Noto Sans Arabic and a mixed Latin/Arabic/digit line; assert the rasterized glyphs fit the shared line box.
- Update both Linux and Windows CI gates to require the exact 18-test success summary.

### Validation boundary
This batch is committed with its supporting documentation. The next full Linux/Windows workflow must prove compilation, Arabic 18/18, package integrity and artifact upload. Real Windows GUI acceptance must then confirm that short labels, loading/progress text, inventory components and mixed lines no longer clip or appear staggered. The issue is not declared resolved before those checks.

### Immediate next step
Run one full CI after commit. Require TestArabicTextLayout 18/18 on both platforms. Then have the user retest short labels, loading/progress text, inventory elements and mixed Arabic/English/digit strings. If any clipping remains, trace the specific widget bounds and clipping rectangle before changing layout geometry.

## Current rendering status after Run #119 — 2026-11-13

## 2026-11-13 — Run #119: shared mixed-script baseline passed on Linux and Windows

**Tested source commit:** d2f2803d56943b5489837209d365a85308e99d7b  
**Documentation parent:** same tested source commit; this update is documentation-only.  
**Branch:** work/arabic-engine-support  
**Protected main:** a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d (unchanged)  
**Run:** [#119 / 43428203852](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43428203852) — completed / success.

### Jobs and tests
- Workflow scheduling — Job 131894787922: success.
- Arabic catalog/source validation — Job 131894825803: success (10/10 steps).
- Windows x64 MSVC build, tests and install package — Job 131895050946: success.
- Linux x64 build, tests and install package — Job 131895050989: success.
- Linux log explicitly reports TestArabicTextLayout: **0 failures / 18 tests** and TestFileSys: **0 failures / 16 tests**.
- Windows PowerShell gates successfully matched the exact required TestArabicTextLayout 18/18 and TestFileSys 16/16 summaries; both steps completed successfully.
- Both platforms configured, compiled, ran tests, installed packages and uploaded artifacts.

### Windows package integration
The Windows trace confirms the first launch copied the seeded AppData cache marker, game.conf, minetest.conf and world.mt to a process-specific staging folder, then activated the portable Minetest directory. It discovered the synthetic world under that portable directory on the first and second launches. The package smoke also verified path-with-spaces, stale-stage preservation, AppData immutability and the existing-profile/no-merge case. Both package verification and artifact upload passed.

### Artifacts
- Windows x64 Artifact **14039541061** — 20,685,467 bytes — SHA-256 `c8400dc4340a1390328a03eb93213f8fd22268b8ae00b11ee5567432bad5944e`.
- Linux x64 Artifact **14037439127** — 22,739,780 bytes — SHA-256 `546ff3ccd3a4e2bd65dece1e1793ef9412745f0e18d7ffb1451b55a16aa4dc4f`.

### Rendering acceptance boundary
CI now proves both platforms compile the shared-baseline implementation and the mixed-font regression passes. The user must still retest the fresh Windows package visually: short one-line labels, inventory slots/components, loading/progress text, and a single line mixing Arabic, English and digits. Check for shared baseline and any remaining bottom clipping. If a specific widget still clips, inspect its own bounds/clip rectangle rather than changing the global font metrics again.


**Next:** download the Windows Artifact from Run #119 and repeat the user's GUI cases. The visual correction is CI-verified but is not finally accepted until the new package is viewed on Windows and the bottom clipping is confirmed gone.


## 2026-12-30 — إعداد وثائق النشر وتنظيف المستودع

**Repository:** majd7772233-a11y/Mineclonia-Arabic  
**Branch:** work/arabic-engine-support  
**Starting HEAD:** 0140bb03005fb94c313f06a5e5e156d28916f08f  
**Protected main:** a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d (unchanged)

هذه دفعة توثيق وتنظيم؛ لا تغيّر C++ أو Lua أو ملفات PO أو منطق توليد الحزم أو Workflows.

### ما أُنجز
- تحديث README.md كدليل عربي يفصل حزمة ترجمة Mineclonia عن محرك Luanti المعدّل.
- إضافة README.en.md باللغة الإنجليزية.
- إضافة .gitignore لمخرجات البناء والبيانات المحلية دون تجاهل موارد التشغيل والترجمة.
- إضافة THIRD_PARTY_NOTICES.md لتسجيل تعدد التراخيص.
- إزالة علامة الاستخراج الفارغة luanti/5.17.0/.extracted.
- إزالة الإعداد المحلي المولد luanti/5.17.0/minetest.conf (language = ar) وإضافة مساره إلى .gitignore.

### الملفات التي احتُفظ بها
بقيت شجرة Luanti المعدّلة والمرجعية، وقوالب Mineclonia الإنجليزية، وكل ملفات PO/TR/MO والخطوط وتراخيصها وDLL/EXE والسكربتات والاختبارات وWorkflows دون حذف.

### حدود التحقق
- آخر CI موثق هو Run #119 / 43428203852 على commit d2f2803d56943b5489837209d365a85308e99d7b؛ نجح على Windows وLinux مع TestArabicTextLayout 18/18 وTestFileSys 16/16.
- لم يُشغّل CI جديد لأن التغيير تنظيمي وتوثيقي.
- الجهاز المحلي عبر Desktop Commander كان Offline؛ لم يتم فحص نسخة العمل أو مجلد Luanti Portable Test.
- حزمة الترجمة v7 ما زالت Pre-release، وmanifest يقول runtime_tested=false. مطابقة إصدار اللعبة المحلي release=39603 مع لقطة المصدر غير مثبتة.
- القبول البصري الفعلي على Windows وحسم ترخيص نصوص الترجمة العربية ما زالا من متطلبات الإصدار.

راجع docs/RELEASE_READINESS.md لقائمة ما تبقى.


## Documentation index and license wording follow-up — 2026-12-30

docs/FILE_MAP.md now indexes the bilingual README pair, the third-party notices, release-readiness record, and root .gitignore. The licensing notice distinguishes luanti/code/COPYING.LESSER (engine source-code notice) from luanti/code/LICENSE.txt (media and attribution inventory). This follow-up is documentation-only; no code, catalogs, binaries, or workflows changed. Latest CI evidence remains Run #119 / 43428203852.


## 2026-12-30 — Native-client release integration and legacy-tree removal

**Project direction confirmed by owner:** the rebuilt Luanti client is the actual Arabic engine product. The old language activation helper only exposed an option in legacy Luanti and is no longer part of the supported install path.

### Owner runtime-test confirmation
The owner confirms having played Mineclonia and tested the Arabic translation in the local Mineclonia installation reporting game.conf release=39603, using the rebuilt Arabic-capable Luanti 5.17.0 client. The translation manifest now records this as owner-reported manual gameplay validation. The pinned translation snapshot remains commit 4ba113d1ce7afbc5b480b5b0e41b6c0037c8d8da (source README version 0.123.0); an exact Git-tree comparison with the local release=39603 tree has not been recorded.

### Translation refinement
- White Concrete Slab -> بلاطة خرسانية بيضاء.
- White Concrete Stairs -> درج خرساني أبيض.
- White Terracotta Slab -> بلاطة تيراكوتا بيضاء.
- White Terracotta Stairs -> درج تيراكوتا أبيض.
- Screwdriver -> مفك البراغي.

The source PO already contained these keys; their wording was refined and the translation-package job will regenerate the runtime TR catalogs from PO. The installed local game was also inspected: its current screwdriver.ar.tr contained the key Screwdriver=مفك براغي and its white-stair catalogs were present. No user game data was changed.

### Legacy removal
- Remove the entire luanti/5.17.0/ tree (old unmodified reference/runtime bundle).
- Remove tools/ENABLE_ARABIC_LANGUAGE.ps1, tools/ENABLE_ARABIC_LANGUAGE.bat, and tools/tests/Test-EnableArabicLanguage.ps1.
- Remove the obsolete standalone .github/workflows/build-arabic-package.yml; its helper test and its v7 prerelease publication are superseded by the unified workflow.
- Remove the generated standalone LANG_CODE MO bridge code and helper-file copies from tools/build_tr_package.py.
- Change tools/validate_luanti_arabic.py to validate the source builtin catalog only, without comparing against the deleted old tree.

### Unified release pipeline
The engine workflow now builds Windows and Linux, runs Arabic layout 18/18 and FileSys 16/16, builds the Mineclonia translation overlay, and contains a main-only release job that uploads both platform clients, the translation ZIP, and SHA-256 checksums into one stable Release. The release job must not execute from a feature branch or a pull request.

### Evidence boundary
The last previously verified client CI is Run #119 / 43428203852: Windows and Linux builds and packages passed, TestArabicTextLayout 18/18, TestFileSys 16/16. This new combined workflow has not yet run; its YAML, PO builder changes, source-tree deletion, Windows/Linux builds, translation archive, and final Release still require a new CI cycle.

The local Windows package D:\Programs\Luanti Portable Test and the user's Mineclonia worlds/profile were inspected but not changed. The local project checkout was on main at a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d and was clean at inspection time. All source updates are being staged in work/arabic-engine-support for a reviewed PR to main.


## 2026-12-30 — CI correction: Lua validator now follows the sole engine source

The first unified CI run completed the Mineclonia translation-package job successfully and passed builtin/gettext validation. The Lua syntax step reported one error: the validator still expected luanti/5.17.0/builtin, which had been deleted as requested. It parsed the new source files but failed on the missing legacy path. No Lua syntax defect was reported.

tools/validate_lua_syntax.py is updated to parse only luanti/code/builtin, keeping the Arabic language-entry syntax assertion. Run #122 / 52698847155 did not reach Windows/Linux engine builds because this catalog-validation gate stopped. All build/package/Release claims remain pending the next CI run.


## 2026-12-30 — تحديث العرض العام وتقليل تكرار CI

أعيدت صياغة README.md وREADME.en.md بصوت صاحب المشروع وبأسلوب يبرز تجربة Mineclonia العربية والميزات الفعلية للمحرك وجهد الترجمة، مع دليل تثبيت واضح. أصبحت المقدمة عامة ولا تعرض تاريخ تنظيف المستودع أو تفاصيل إصدارات قديمة. حُدّث docs/PROJECT_OVERVIEW.md ووصف Pull Request #1 وملاحظات Release بالنبرة نفسها.

تم تعديل Workflows بحيث يكون تشغيل فرع العمل عبر Pull Request، بينما push إلى main يشغّل بناء النشر النهائي فقط. هذا يمنع تشغيل Windows/Linux مرتين للـcommit نفسه. سيجري توثيق النتيجة النهائية لـCI بعد اكتمال التشغيل الحالي.

رأس فرع العمل المفحوص: 3dbb6a36f1c2a63899f3759a860dff6781532277؛ main: a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d. آخر تشغيلين على هذا الرأس (#124 push و#125 PR) اجتازا catalog/Lua/translation-package؛ Windows وLinux ما زالا في vcpkg manifest install.


## 2026-12-30 — نتائج البناء الموحد (Run #124)

Run #124 / 52699417173 على HEAD 3dbb6a36f1c2a63899f3759a860dff6781532277:
- workflow-sanity: success.
- catalog-validation: success، بما في ذلك builtin/gettext وmsgfmt وLua parser والتحقق من تسجيل اختبارات C++.
- translation-package: success؛ artifact ID 18218977772. الحزمة الداخلية تضم 162 ملف TR وملف PO واحداً، و5,018 رسالة، وSHA-256 = e16165ce4b08a19568fdc2ea4fd987f38e04d1de59b2ac41c6b3f2bb8d501b7e. ملف .sha256 يطابق الأرشيف.
- Linux job 163095188338: success. TestArabicTextLayout 18/18، TestFileSys 16/16، CMake build/package/ldd/upload success. Artifact ID 18220855636، size 22,739,311 bytes، SHA-256 = 85e3ddb45eef113b577df998c1ed0d063f1262baf313eadccc8a494e2004abbe. ملف Linux TAR الداخلي size 22,846,584 bytes، SHA-256 = 531af0911f4d1f066c55972ce55a1d73ccf29cb42428134cefbac36d0b173503.
- Windows job 163095188296 ما زال داخل Install manifest dependencies، ولم يصل إلى Configure/Build/Tests/Package بعد.

Run #125 / 52699424645 هو PR check على نفس HEAD: sanity/catalog/translation-package success؛ Linux بدأ Build client؛ Windows ما زال في Install manifest dependencies.

لم يُنشر Release ولم يُدمج PR بعد. يجب إكمال Windows على الرأس النهائي ثم PR check بعد commit التوثيق الأخير، وبعدها الدمج إلى main وترك main push يشغّل Release job.


## 2026-12-30 — دمج المشروع وتشغيل Release رقم #127

تم دمج Pull Request #1 بنجاح في main. رأس الدمج: 8b85140ed73b509e0e7f1fe0bd8ed22a50e25220، وأصبح هذا هو الفرع الأساسي للمشروع.

Run #126 / 52705087944 على فرع PR قبل الدمج نجح كاملاً:
- بناء Windows وLinux.
- TestArabicTextLayout: 18/18 في النظامين.
- TestFileSys: 16/16 في النظامين.
- فحص الحزم المحمولة ورفع Artifacts.
- التحقق من حزمة الترجمة: 162 TR + 1 PO، 5,018 رسالة، وSHA-256 مطابق.

بعد الدمج بدأ Run #127 / 52706995635 على main. فحوص catalog وLua وحزمة الترجمة نجحت. Windows وLinux ما زالا في مرحلة تثبيت اعتماديات vcpkg عند آخر فحص، ولذلك لم ينشر Release بعد.

تم إعداد تحديث لاحق لمولّد tools/build_tr_package.py حتى يكون ملف INSTALL_ARABIC.txt داخل حزمة الترجمة دليلاً موجهاً للاعب: تنزيل العميل، اختيار العربية، تثبيت Mineclonia، دمج mods، والتحديث أو الإزالة. سيضاف هذا التحديث إلى main في commit لاحق مع إعادة بناء وتحقق جديدين قبل اعتماد الإصدار النهائي.

حالة جهاز المستخدم: مجلد D:\MyApps\Mineclonia-Arabic كان نظيفاً على main عند الرأس السابق a738a6b أثناء الفحص المحلي. لم تُحدّث النسخة المحلية بعد، ولم يتم لمس D:\Programs\Luanti Portable Test أو عوالم اللعب.
