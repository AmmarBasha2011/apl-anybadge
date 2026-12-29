Last updated: 2026-12-04

# مكتبة anybadge للغة APL

مكتبة anybadge للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `anybadge`.

## التثبيت

```
عمار مكتبة تحميل anybadge
```

أو من داخل مشروعك:

```apl
استورد anybadge
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `anybadge`، فلازم تكون متسطبة:

```
pip install anybadge
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 24، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `انيبادج_بادج_بادج` | `anybadge.badge.Badge` | دالة |
| `انيبادج_بادج_بادج_اكتب_بادج` | `anybadge.badge.Badge.write_badge` | دالة |
| `انيبادج_بادج_بادج_جلب_نص_ويدث` | `anybadge.badge.Badge.get_text_width` | دالة |
| `انيبادج_تيمبلاتيس_جلب_تيمبلات` | `anybadge.templates.get_template` | دالة |
| `انيبادج_ستيليس_ستيل` | `anybadge.styles.Style` | دالة |
| `انيبادج_ستيليس_ستيل_يكسيستس` | `anybadge.styles.Style.exists` | دالة |
| `انيبادج_سيرفير_ريكويست_هاندلير_أي_بادج_HTTP_ريكويست_هاندلير` | `anybadge.server.request_handler.AnyBadgeHTTPRequestHandler` | دالة |
| `انيبادج_سيرفير_ريكويست_هاندلير_أي_بادج_HTTP_ريكويست_هاندلير_دو_GET` | `anybadge.server.request_handler.AnyBadgeHTTPRequestHandler.do_GET` | دالة |
| `انيبادج_سيرفير_ريكويست_هاندلير_أي_بادج_HTTP_ريكويست_هاندلير_دو_HEAD` | `anybadge.server.request_handler.AnyBadgeHTTPRequestHandler.do_HEAD` | دالة |
| `انيبادج_سيرفير_كلي_أي_بادج_HTTP_سيرفير` | `anybadge.server.cli.AnyBadgeHTTPServer` | دالة |
| `انيبادج_سيرفير_كلي_بارس_ارجس` | `anybadge.server.cli.parse_args` | دالة |
| `انيبادج_سيرفير_كلي_شغّل` | `anybadge.server.cli.run` | دالة |
| `انيبادج_سيرفير_كلي_مين` | `anybadge.server.cli.main` | دالة |
| `انيبادج_كلي_بارس_ارجس` | `anybadge.cli.parse_args` | دالة |
| `انيبادج_كلي_مين` | `anybadge.cli.main` | دالة |
| `انيبادج_كولورس_كولور` | `anybadge.colors.Color` | دالة |
| `انيبادج_لوجوس_بويلتين_لوجوس` | `anybadge.logos.builtin_logos` | دالة |
| `انيبادج_لوجوس_جلب_لوجو_بايتات` | `anybadge.logos.get_logo_bytes` | دالة |
| `انيبادج_لوجوس_ريسولف_لوجو` | `anybadge.logos.resolve_logo` | دالة |
| `انيبادج_لوجوس_فيتش_لوجوس` | `anybadge.logos.fetch_logos` | دالة |
| `انيبادج_هيلبيرس_هل_يموجي` | `anybadge.helpers.is_emoji` | دالة |
| `انيبادج_هيلبيرس_وراب_يموجي_ين_تسبان` | `anybadge.helpers.wrap_emoji_in_tspan` | دالة |
| `انيبادج_هيلبيرس_يموجيز_نص` | `anybadge.helpers.emojize_text` | دالة |
| `انيبادج_يكسيبتيونس_ونكنون_بادج_تيمبلات` | `anybadge.exceptions.UnknownBadgeTemplate` | دالة |
| `انيبادج_إعداد_LOGO_SIZE` | `anybadge.config.LOGO_SIZE` | ثابت |
| `انيبادج_إعداد_LOGO_TEXT_GAP` | `anybadge.config.LOGO_TEXT_GAP` | ثابت |
| `انيبادج_إعداد_LOGO_Y` | `anybadge.config.LOGO_Y` | ثابت |
| `انيبادج_إعداد_LOGO_مارجين` | `anybadge.config.LOGO_MARGIN` | ثابت |
| `انيبادج_إعداد_MASK_ID_بريفيكس` | `anybadge.config.MASK_ID_PREFIX` | ثابت |
| `انيبادج_إعداد_NUM_بادينج_CHARS` | `anybadge.config.NUM_PADDING_CHARS` | ثابت |
| `انيبادج_إعداد_افتراضي_COLOR` | `anybadge.config.DEFAULT_COLOR` | ثابت |
| `انيبادج_إعداد_افتراضي_FONT` | `anybadge.config.DEFAULT_FONT` | ثابت |
| `انيبادج_إعداد_افتراضي_FONT_SIZE` | `anybadge.config.DEFAULT_FONT_SIZE` | ثابت |
| `انيبادج_إعداد_افتراضي_LOGO_بوسيتيون` | `anybadge.config.DEFAULT_LOGO_POSITION` | ثابت |
| `انيبادج_إعداد_افتراضي_TEXT_COLOR` | `anybadge.config.DEFAULT_TEXT_COLOR` | ثابت |
| `انيبادج_بادج_بادج_LOGO_بوسيتيون_LEFT` | `anybadge.badge.Badge.LOGO_POSITION_LEFT` | ثابت |
| `انيبادج_بادج_بادج_LOGO_بوسيتيون_RIGHT` | `anybadge.badge.Badge.LOGO_POSITION_RIGHT` | ثابت |
| `انيبادج_سيرفير_إعداد_افتراضي_تسجيل_LEVEL` | `anybadge.server.config.DEFAULT_LOGGING_LEVEL` | ثابت |
| `انيبادج_سيرفير_إعداد_افتراضي_سيرفير_PORT` | `anybadge.server.config.DEFAULT_SERVER_PORT` | ثابت |
| `انيبادج_سيرفير_إعداد_افتراضي_سيرفير_ليستين_ادريس` | `anybadge.server.config.DEFAULT_SERVER_LISTEN_ADDRESS` | ثابت |
| `انيبادج_سيرفير_إعداد_سيرفير_PORT` | `anybadge.server.config.SERVER_PORT` | ثابت |
| `انيبادج_سيرفير_إعداد_سيرفير_ليستين_ادريس` | `anybadge.server.config.SERVER_LISTEN_ADDRESS` | ثابت |
| `انيبادج_لوجوس_USER_AGENT` | `anybadge.logos.USER_AGENT` | ثابت |
| `انيبادج_لوجوس_دونلود_مهلة` | `anybadge.logos.DOWNLOAD_TIMEOUT` | ثابت |
| `انيبادج_لوجوس_سيمبل_ICONS_CDN_URL` | `anybadge.logos.SIMPLE_ICONS_CDN_URL` | ثابت |
