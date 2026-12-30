# جاهزية نشر Mineclonia Arabic v1.0.0

آخر تحديث: 2026-12-30
فرع العمل: work/arabic-engine-support
HEAD المفحوص: c240da7abc01a3a3d57f1db1a053f2ec72bc4d8c
main قبل الدمج: a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d
Pull Request: #1

## محتوى الإصدار

يقدّم الإصدار تجربة Mineclonia عربية متكاملة، ويضم:
- عميل Luanti بدعم عربي أصلي وتخطيط للنصوص المختلطة.
- حزمة تعريب Mineclonia وملفات التشغيل.
- دليل تثبيت عربي وإنجليزي بصياغة موجهة للاعب.
- بصمات SHA-256 للتحقق من ملفات التنزيل.

## الترجمة

تضم الحزمة 163 وحدة: 162 كتالوج تشغيل TR وكتالوج PO أصلي واحد لصيغ الجمع والسياقات، بإجمالي 5,018 رسالة مترجمة. أكد صاحب المشروع أنه لعب Mineclonia وراجع الترجمة بنفسه أثناء اللعب.

ملفات الترجمة المصدرية هي ملفات PO، وتُولّد منها ملفات TR في CI. تمت مراجعة صيغ:
- White Concrete Stairs: درج خرساني أبيض.
- White Terracotta Stairs: درج تيراكوتا أبيض.
- White Concrete Slab: بلاطة خرسانية بيضاء.
- White Terracotta Slab: بلاطة تيراكوتا بيضاء.
- Screwdriver: مفك البراغي.

## أدلة البناء — Run #126

Run #126 / 52705087944 اكتمل بنجاح على HEAD أعلاه:
- [x] جدولة الوظائف.
- [x] كتالوجات المحرك وgettext وLua وتسجيل اختبارات C++.
- [x] حزمة Mineclonia: 162 TR + 1 PO، و5,018 رسالة، مع manifest وchecksum مطابق.
- [x] عميل Linux: بناء ناجح، TestArabicTextLayout 18/18، TestFileSys 16/16، وفحص الحزمة.
- [x] عميل Windows: بناء ناجح، TestArabicTextLayout 18/18، TestFileSys 16/16، وفحص الحزمة المحمولة.
- [x] رفع Artifacts للمنصتين.

ملفات البناء:
- Linux artifact 18221963050، الحجم 22,733,868 bytes، SHA-256: c25640aa0f9d3ab34327693b52fb1839a53ca12f3d01356919aaa3aab3c331f3. ملف TAR الداخلي 22,845,587 bytes، SHA-256: 12bb3655db946a823dd7c2b8d6150b94c32933dd14cf0702f59d5d7cca0de174.
- Windows artifact 18221728032، الحجم 20,683,460 bytes، SHA-256: 6d182bb2e88b8256fd38d54abd622d44bbc3a0e3ecc02c0b52dce696eed0cb23. ملف ZIP الداخلي 20,794,285 bytes، SHA-256: f3d68115b181d6d077bcf08758a4a74d273ceeb3d6c2ea24fd34bdafa39a61bc.
- Translation artifact 18221389194، الحجم 218,039 bytes. ملف ZIP الداخلي SHA-256: 56014c90aea4c6f0ff7981f5009beadb6617531470ff63f37f1d6fc09e73083a ويطابق ملف .sha256.

تم فحص محتويات حزمتَي النظامين بعد تنزيلهما. يحتوي Linux على bin/luanti وخط Noto Sans Arabic وترخيصه. ويحتوي Windows على bin/luanti.exe وخط Noto Sans Arabic وترخيصه وملفات الواجهة العربية.

## دفعة دليل التثبيت النهائية

تحديث مولّد tools/build_tr_package.py جاهز في دفعة التوثيق التالية، ليولّد INSTALL_ARABIC.txt بخطوات واضحة لتنزيل العميل، واختيار العربية، وتثبيت Mineclonia، ودمج mods، ثم التحديث والإزالة. يجب إعادة بناء حزمة الترجمة وفحص الملف المولد داخل Artifact بعد اعتماد هذا التحديث.

## بوابات النشر المتبقية

- [x] اكتمال بناء Windows وLinux واختباراتهما وتغليفهما على HEAD c240da7.
- [x] اجتياز PR check الحالي على HEAD c240da7.
- [ ] اعتماد تحديث دليل التثبيت المولد وفحص Artifact الترجمة الجديد في PR check تالٍ.
- [ ] دمج Pull Request #1 إلى main بعد نجاح الفحص الأخير.
- [ ] نجاح Workflow النشر على main وإنشاء Release موحد بالعميلين وحزمة الترجمة وملفات SHA-256.
- [ ] التحقق من أصول Release وروابطها.
- [ ] تحديث النسخة المحلية في D:\MyApps\Mineclonia-Arabic fast-forward فقط.

## حالة نسخة العمل المحلية

تم الوصول إلى الجهاز والتحقق من أن D:\MyApps\Mineclonia-Arabic نظيف وعلى main عند a738a6b. لم يتم تعديل مجلد المشروع محلياً، ولم يتم لمس D:\Programs\Luanti Portable Test أو عوالم اللعب. تُنفذ المزامنة بعد دمج الإصدار والتحقق من Release.
