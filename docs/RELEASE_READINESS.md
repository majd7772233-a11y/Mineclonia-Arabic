# جاهزية النشر — Mineclonia Arabic v1.0.0

آخر تحديث: 2026-12-30

## نموذج الإصدار

الإصدار الموحد يحتوي على:
- عميل Luanti 5.17.0 مع دعم العربية الأصلي، مبني من luanti/code.
- حزمة ترجمة Mineclonia من PO المصدرية وملفات TR/PO runtime.
- ملفات SHA-256 وتعليمات التثبيت بالعربية والإنجليزية.

لا تحتوي الحزمة على مجلد Luanti القديم أو سكربت التفعيل السابق أو MO bridge منفصل. اختيار العربية والتشكيل وBiDi وRTL مسؤولية العميل المعاد بناؤه.

## الترجمة واختبار المستخدم

تضم قاعدة الترجمة 163 وحدة (162 ملف TR وملف PO أصلي واحد لصيغ الجمع والسياقات)، وبها 5,018 رسالة مترجمة حسب لقطة المصدر المثبتة.

أكد مالك المشروع أنه لعب Mineclonia واختبر الترجمة العربية يدوياً على تثبيته المحلي المبلغ عنه release=39603 باستخدام عميل Luanti المعاد بناؤه. أُجريت مراجعة إضافية لصياغة درج الخرسانة الأبيض ودرج التيراكوتا الأبيض واسم Screwdriver. ستُعاد توليد TR من PO في CI بدلاً من تعديل TR يدوياً.

لقطة مصدر قوالب الترجمة المثبتة هي commit 4ba113d1ce7afbc5b480b5b0e41b6c0037c8d8da، والنسخة الظاهرة في README المصدر 0.123.0. لا توجد مقارنة Git كاملة تثبت أن كل ملفات تثبيت release=39603 مطابقة حرفياً لتلك اللقطة. ولا يعني اختبار مالك المشروع أن الترجمة دُمجت في Weblate أو اعتمدت رسمياً upstream.

## عميل Luanti العربي

آخر دليل CI سابق قبل هذه الدفعة هو Run #119، حيث نجح بناء Windows وLinux، واختبار TestArabicTextLayout (18/18) وTestFileSys (16/16) على النظامين، بالإضافة إلى اختبار نقل ملف تعريف Windows داخل CI. تضيف هذه الدفعة حزمة الترجمة إلى Workflow المحرك، وتزيل الشجرة القديمة؛ لذلك يجب تشغيل CI جديد قبل نشر v1.0.0.

## تنظيف المستودع

- إزالة مجلد luanti/5.17.0/ بالكامل لأنه نسخة مرجعية/تشغيل قديمة لا تحتوي دعم العربية الأصلي، ولا ينبغي خلطه بعميل البناء الحالي.
- إزالة ENABLE_ARABIC_LANGUAGE.ps1 و.bat واختبارهما، إذ لم تعد رقعة اللغة المنفصلة مطلوبة.
- إزالة MO bridge القديم من package builder.
- إزالة Workflow القديم الذي كان ينشر v7 تجريبياً وحده، وإضافة مهمة حزمة الترجمة إلى Workflow المحرك الموحد.
- الحفاظ على luanti/code والملفات المصدرية PO وملفات التراخيص والخطوط والاختبارات.

## بوابات الإصدار

- [ ] فحوص كتالوجات PO/TR وLua تنجح.
- [ ] بناء Windows ينجح مع 18/18 Arabic layout و16/16 FileSys.
- [ ] بناء Linux ينجح مع 18/18 Arabic layout و16/16 FileSys.
- [ ] اختبار Windows package smoke لملف المستخدم المحمول ينجح.
- [ ] حزمة Mineclonia تتولد وفيها 162 TR وPO واحد، وتطابق كل مخرجات TR مصادر PO.
- [ ] ينجح Release job على main ويحمّل ملفات الأنظمة والترجمة وchecksums.
- [ ] تحديث main محلياً والتحقق من release URL بعد النشر.

لا يُعلن إصدار Release مكتملاً قبل أن يثبت GitHub Actions جميع هذه البوابات.


## 2026-12-30 — Unified CI evidence, Run #124

Run #124 / 52699417173 on HEAD 3dbb6a36f1c2a63899f3759a860dff6781532277:
- [x] catalog validation, gettext/msgfmt and Lua parsing.
- [x] Mineclonia translation package: 162 TR + 1 PO, 5,018 translated entries, checksum verified.
- [x] Linux native client build.
- [x] Linux Arabic text-layout tests: 18/18.
- [x] Linux filesystem tests: 16/16.
- [x] Linux package verification and upload. Artifact ID 18220855636; SHA-256 85e3ddb45eef113b577df998c1ed0d063f1262baf313eadccc8a494e2004abbe.
- [ ] Windows native client build, Arabic 18/18, FileSys 16/16, package verification and upload. Job 163095188296 is still at vcpkg manifest dependency installation.

Run #125 / 52699424645 is the PR validation on the same commit: catalog and translation package passed; Linux moved into Build client; Windows remained in vcpkg install.

The final documentation and workflow narrative are prepared as commit e126b8a4a966551793b3e1618370839e25958b91 but have not been pushed yet; this avoids interrupting the existing runs. Stable Release and main merge remain pending the final PR CI on that documentation commit and a successful Windows build.
