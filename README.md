# tamrah-jeddah

## تحديث نسخة الضيوف

صفحة الضيوف هي `public/index.html`. ينشر مشروع `lingering-shape-de35` محتويات `public` فقط باستخدام إعدادات `wrangler.jsonc`.

1. راجع المصادر الرسمية والروابط قبل تعديل `events.json`. استخدم تاريخ انتهاء الفعالية في جدة بصيغة YYYY-MM-DD في `end`، واكتب الموعد بتوقيت السعودية في `when`. ضع الصورة داخل `public/images` واكتب مسارها من دون `public/`.
2. شغّل `python3 events.py` لتوليد البطاقات ثم `python3 events.py --check` لفحصها والصور. تختفي البطاقة تلقائيًا بعد نهاية يومها في جدة.
3. احفظ البيانات والصفحة معًا على `main` وتحقق من البطاقات على [رابط الضيوف](https://lingering-shape-de35.fahad999792.workers.dev/#events) بعد انتهاء نشر Cloudflare.

[تعديل مواعيد الدوري بتاريخ ١٤ ديسمبر ٢٠٢٦](https://www.spl.com.sa/ar/news/spl-announces-changes-20-rsl-fixtures)
