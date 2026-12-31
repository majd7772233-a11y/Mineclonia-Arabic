# Mineclonia Arabic
### عالم Mineclonia بلغتك، مع دعم عربي أصلي داخل Luanti

أعمل على **Mineclonia Arabic** لأقدّم تجربة عربية متكاملة للعبة Mineclonia؛ لا تقتصر على ترجمة الكلمات، بل تمتد إلى محرك Luanti نفسه حتى تظهر الحروف العربية متصلة وسليمة، ويتعامل النص مع الاتجاه من اليمين إلى اليسار، وتنسجم العربية مع الإنجليزية والأرقام داخل الواجهة واللعبة.

يجمع المشروع بين تطوير المحرك وتعريب محتوى اللعبة ومراجعة تفاصيله أثناء اللعب. أعتز بما وصلت إليه، وبأنني اختبرت Mineclonia بالعربية على النسخة التي أستخدمها.

[العربية](README.md) · [English](README.en.md) · [الإصدار المستقر v1.0.1](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.1)

## ما الذي يميّز المشروع؟

### دعم العربية داخل المحرك

يتضمن عميل Luanti المعاد بناؤه تقنيات معالجة النصوص العربية:

- **تشكيل الحروف العربية:** عرض الحروف بأشكالها الصحيحة والمتصلة بحسب موضعها في الكلمة.
- **النص ثنائي الاتجاه (BiDi):** التعامل مع العربية والإنجليزية والأرقام وعلامات الترقيم داخل السطر نفسه.
- **الخطوط الاحتياطية:** تضمين Noto Sans Arabic لتوفير المحارف العربية بوضوح.
- **تخطيط النص والتحرير:** تحسين خط الأساس وارتفاع السطر والتعامل مع النص المختلط داخل عناصر الواجهة وحقول الكتابة.

يعتمد العمل على Raqm وHarfBuzz وFriBidi وFreeType، مع اختبارات مخصصة لتشكيل العربية وتخطيط النصوص.

### ترجمة Mineclonia

أعددت ترجمة واسعة تغطي وحدات اللعبة ومحتواها:

- **163 وحدة ترجمة.**
- **162 كتالوج تشغيل** بصيغة `.ar.tr`، وكتالوج PO أصلي واحد لصيغ الجمع والسياقات.
- **5,018 رسالة مترجمة** في لقطة قوالب المصدر المثبتة.
- مصطلحات عربية موحدة لأسماء الأدوات والكتل والعناصر.

اختبرت الترجمة بنفسي أثناء اللعب، وكانت التجربة العملية جزءاً أساسياً من مراجعة النصوص وتحسينها.

## التنزيل — الإصدار المستقر v1.0.1

الإصدار المستقر متاح الآن. اختر حزمة العميل المناسبة لنظامك، ثم نزّل حزمة ترجمة Mineclonia:

| الملف | التنزيل |
|---|---|
| عميل Windows x64 | [luanti-arabic-windows-x64.zip](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/luanti-arabic-windows-x64.zip) |
| عميل Linux x64 | [luanti-arabic-linux-x64.tar.gz](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/luanti-arabic-linux-x64.tar.gz) |
| ترجمة Mineclonia العربية | [Mineclonia-Arabic-TR-4ba113d1.zip](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/Mineclonia-Arabic-TR-4ba113d1.zip) |
| بصمات التحقق | [SHA256SUMS.txt](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/SHA256SUMS.txt) |

[عرض صفحة الإصدار وجميع ملفاته](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.1)

**الأنظمة المتاحة في v1.0.1:** Windows x64 وLinux x64. لا تتضمن هذه النسخة حزمة Android. وتتضمن حزمتا العميل الآن إشعارات ترخيص Luanti ومكوناته واعتماديات vcpkg الموزعة، مع manifest لبصمات ملفات الإشعارات.

## التثبيت على Windows

1. نزّل [حزمة Windows x64](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/luanti-arabic-windows-x64.zip) وفك ضغطها كاملة في مجلد مستقل.
2. شغّل `bin\\luanti.exe` من داخل المجلد المستخرج.
3. افتح Settings ثم Language واختر العربية `[ar]`.
4. ثبّت Mineclonia من تبويب Content، أو أضف مجلد اللعبة إلى مجلد `games`.
5. أغلق Luanti بالكامل.
6. نزّل [حزمة ترجمة Mineclonia](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/Mineclonia-Arabic-TR-4ba113d1.zip) واستخرجها داخل مجلد اللعبة الذي يحتوي على `game.conf`.
7. عند طلب دمج مجلد `mods` اختر الدمج، ولا تستبدل مجلد اللعبة كله.
8. افتح عميل Luanti العربي من جديد وشغّل Mineclonia.

## التثبيت على Linux

1. نزّل [حزمة Linux x64](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/luanti-arabic-linux-x64.tar.gz) وفك ضغط الأرشيف كاملاً في مجلد مستقل.
2. شغّل `bin/luanti`.
3. من Settings ثم Language اختر العربية.
4. ثبّت Mineclonia من تبويب Content، أو أضف مجلد اللعبة إلى `games`.
5. أغلق Luanti، واستخرج [حزمة الترجمة](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/Mineclonia-Arabic-TR-4ba113d1.zip) داخل مجلد Mineclonia الذي يحتوي على `game.conf` مع دمج `mods`.
6. افتح العميل من جديد وابدأ اللعب.

## التحقق من سلامة التنزيل

نزّل ملف `SHA256SUMS.txt` وضعه في المجلد نفسه الذي يحتوي على ملفات الإصدار الثلاثة. بعد ذلك:

على Linux:

```bash
sha256sum -c SHA256SUMS.txt
```

على Windows PowerShell:

```powershell
Get-Content ./SHA256SUMS.txt | ForEach-Object {
    $parts = $_ -split '\s+', 2
    $expected = $parts[0].ToLowerInvariant()
    $file = $parts[1].TrimStart('*')
    $actual = (Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -ne $expected) { throw "SHA-256 mismatch: $file" }
    Write-Host "OK $file"
}
```

يجب أن تكون الملفات الثلاثة موجودة في المجلد نفسه قبل تشغيل الفحص.

## نطاق الترجمة ومصدرها

تُولّد الحزمة من ملفات PO العربية بعد استخراج نصوص لقطة Mineclonia المثبتة عند commit `4ba113d1ce7afbc5b480b5b0e41b6c0037c8d8da`، ويظهر إصدار المصدر في README الخاص بتلك اللقطة على أنه `0.123.0`. أكد صاحب المشروع اختبار الترجمة يدوياً على تثبيت Mineclonia لديه الذي يحمل `release=39603`. لم تُسجّل مقارنة Git كاملة تثبت تطابق شجرة ذلك التثبيت مع لقطة المصدر حرفياً؛ تفاصيل ذلك محفوظة في `ARABIC_TRANSLATION_MANIFEST.json` داخل حزمة الترجمة.

## التطوير والمساهمة

ملفات PO هي مصدر الترجمة القابل للمراجعة، وتُولّد منها كتالوجات التشغيل داخل CI. لا تعدّل ملفات TR المولّدة يدوياً. للمساهمة، راجع [دليل المساهمة](CONTRIBUTING.md) و[معجم المصطلحات](GLOSSARY.md). تفاصيل البناء والاختبارات في [docs/BUILD_TESTING.md](docs/BUILD_TESTING.md).

## الشكر والتراخيص

أحافظ على إشعارات أصحاب المكونات وتراخيصها في المستودع وحزم التوزيع. لا أفترض وجود ترخيص واحد يشمل كل ملف؛ راجع [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) وملفات التراخيص المرفقة. المشروع توزيع مجتمعي غير رسمي، وليس إصداراً معتمداً من Mojang أو بديلاً عن Mineclonia الأصلي.

---

**Mineclonia Arabic** مشروع أواصل تطويره بعناية حتى تكون تجربة اللعب بالعربية طبيعية وممتعة، من أول قائمة تفتحها إلى أدق تفصيل تراه داخل العالم.

[المستودع على GitHub](https://github.com/majd7772233-a11y/Mineclonia-Arabic) · [الإصدار المستقر](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.1) · [الإبلاغ عن مشكلة](https://github.com/majd7772233-a11y/Mineclonia-Arabic/issues) · [سياسة الأمان](SECURITY.md)
