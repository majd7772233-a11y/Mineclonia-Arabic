# Mineclonia Arabic — نقطة التسليم الحالية

آخر تحديث: 2026-12-31  
المستودع: `majd7772233-a11y/Mineclonia-Arabic`  
الفرع المعتمد: `main`  
commit مصدر الإصدار v1.0.1: `ff9f47b47453e6b69b3d6ffefe7f577c27bb3e97`  
الإصدار المنشور: [Mineclonia Arabic v1.0.1](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.1)

## الحالة المثبتة

الإصدار v1.0.1 منشور كـstable release، وليس draft أو prerelease. يحتوي على عميل Windows x64 وعميل Linux x64 وحزمة ترجمة Mineclonia، إضافةً إلى ملفات SHA-256 و`SHA256SUMS.txt`.

[Run #135](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/52935297620) على HEAD الحالي اكتمل بنتيجة success. الوظائف الست كلها نجحت، بما فيها بناء واختبار وتغليف النظامين ووظيفة نشر الإصدار. اجتاز كل نظام:
- `TestArabicTextLayout`: ‏18/18.
- `TestFileSys`: ‏16/16.
- بوابات تجميع إشعارات Luanti ومكوناته واعتماديات vcpkg.
- رفع حزمة العميل.

## نقطة لا يجوز إخفاؤها

أعاد Codeberg HTTP 504 عند جلب Luanti Translation Tools أثناء Run #135، لذلك استخدم workflow محوّل التوافق المحلي `tools/ltt_tr_compat.py`، مع تسجيل `converter_is_official_ltt=false`. نجحت الحزمة: 162 TR وملف PO واحد، 5,018 رسالة؛ لكن يلزم قياس تطابقها مع الأداة الرسمية لاحقاً. انظر [SOURCE_VERSION.md](../SOURCE_VERSION.md).

## ترتيب الأولويات التالي

1. قبول حزمة Windows المنشورة v1.0.1 على جهاز حقيقي: فتح الواجهة، اختيار العربية، تشغيل Mineclonia، وفحص الخطوط والنص المختلط والقصّ.
2. اختبار clipboard والنسخ/اللصق وتحديد النص بالفأرة ولوحة المفاتيح.
3. اختبار Content tab وإنشاء عالم وحفظ settings وlogs وscreenshots وtextures/cache، والتأكد من عدم الكتابة غير المقصودة إلى AppData أو المساس ببيانات قديمة.
4. عند عودة Codeberg، مقارنة ناتج `tools/ltt_tr_compat.py` مع إصدار Luanti Translation Tools المثبت، وتوثيق أي فرق قبل تحديث حزمة الترجمة.
5. حسم ترخيص PO العربية والمحتوى المشتق قبل إعلان ترخيص جذري موحد.
6. مراجعة حماية `main` والإبلاغ الأمني الخاص من إعدادات المستودع. آخر قراءة للفرع أظهرت أن الحماية غير مفعلة.
7. مزامنة مجلد العمل المحلي بـfast-forward بعد عودة اتصال الجهاز، والتحقق من HEAD بعد المزامنة.

## قواعد الاستمرار

- `main` هو المرجع الوحيد؛ لا تنشئ فروعاً متوازية ولا تستخدم force-push.
- لا تغيّر ملفات المحرك أو ملفات الإصدار المنشور لمجرد تحديث توثيق.
- لا تخلط بين نجاح CI وقبول GUI اليدوي.
- لا تدّع استخدام أداة upstream في Run #135؛ الـmanifest يسجل fallback محلياً.
- لا تضف ترخيصاً عاماً واحداً قبل مراجعة حقوق كل مجموعة ملفات.
- لا تلمس مجلدات تثبيت Luanti أو عوالم المستخدم أثناء مزامنة المستودع.
