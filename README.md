# مكتبة minilog للغة APL

مكتبة log للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `log`.

## التثبيت

```
عمار مكتبة تحميل minilog
```

أو من داخل مشروعك:

```apl
استورد log
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `log`، فلازم تكون متسطبة:

```
pip install minilog
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 18، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سجل_فيلتيرس_ريلباث_فورمات_صفّي` | `log.filters.RelpathFormatFilter` | دالة |
| `سجل_فيلتيرس_ريلباث_فورمات_صفّي_صفّي` | `log.filters.RelpathFormatFilter.filter` | دالة |
| `سجل_فيلتيرس_ينستال` | `log.filters.install` | دالة |
| `سجل_لوجير_استثناء` | `log.logger.exception` | دالة |
| `سجل_لوجير_خطأ` | `log.logger.error` | دالة |
| `سجل_لوجير_ديبوج` | `log.logger.debug` | دالة |
| `سجل_لوجير_سجل` | `log.logger.log` | دالة |
| `سجل_لوجير_كريتيكال` | `log.logger.critical` | دالة |
| `سجل_لوجير_معلومات` | `log.logger.info` | دالة |
| `سجل_لوجير_وارنينج` | `log.logger.warning` | دالة |
| `سجل_هيلبيرس_ريسيت` | `log.helpers.reset` | دالة |
| `سجل_هيلبيرس_سيلينك` | `log.helpers.silence` | دالة |
| `سجل_هيلبيرس_ينيت` | `log.helpers.init` | دالة |
| `سجل_وتيلس_إنشاء_لوجير_ريكورد` | `log.utils.create_logger_record` | دالة |
| `سجل_وتيلس_بارس_اسم` | `log.utils.parse_name` | دالة |
| `سجل_وتيلس_بارس_فيلينام` | `log.utils.parse_filename` | دالة |
| `سجل_وتيلس_جلب_لوجير` | `log.utils.get_logger` | دالة |
| `سجل_وتيلس_فورمات_ميساج` | `log.utils.format_message` | دالة |
| `سجل_DEBUG` | `log.DEBUG` | ثابت |
| `سجل_ERROR` | `log.ERROR` | ثابت |
| `سجل_INFO` | `log.INFO` | ثابت |
| `سجل_WARN` | `log.WARN` | ثابت |
| `سجل_سيتينجس_افتراضي_LEVEL` | `log.settings.DEFAULT_LEVEL` | ثابت |
| `سجل_سيتينجس_افتراضي_فورمات` | `log.settings.DEFAULT_FORMAT` | ثابت |
| `سجل_كريتيكال` | `log.CRITICAL` | ثابت |
| `سجل_وارنينج` | `log.WARNING` | ثابت |
