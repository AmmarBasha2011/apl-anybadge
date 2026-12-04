"""مولّد تلقائياً — مكتبة anybadge لـ APL.

مكتبة anybadge للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية anybadge، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANYBADGE_FUNCS = {
    "انيبادج_بادج_بادج": "anybadge.badge.Badge",
    "انيبادج_بادج_بادج_اكتب_بادج": "anybadge.badge.Badge.write_badge",
    "انيبادج_بادج_بادج_جلب_نص_ويدث": "anybadge.badge.Badge.get_text_width",
    "انيبادج_تيمبلاتيس_جلب_تيمبلات": "anybadge.templates.get_template",
    "انيبادج_ستيليس_ستيل": "anybadge.styles.Style",
    "انيبادج_ستيليس_ستيل_يكسيستس": "anybadge.styles.Style.exists",
    "انيبادج_سيرفير_ريكويست_هاندلير_أي_بادج_HTTP_ريكويست_هاندلير": "anybadge.server.request_handler.AnyBadgeHTTPRequestHandler",
    "انيبادج_سيرفير_ريكويست_هاندلير_أي_بادج_HTTP_ريكويست_هاندلير_دو_GET": "anybadge.server.request_handler.AnyBadgeHTTPRequestHandler.do_GET",
    "انيبادج_سيرفير_ريكويست_هاندلير_أي_بادج_HTTP_ريكويست_هاندلير_دو_HEAD": "anybadge.server.request_handler.AnyBadgeHTTPRequestHandler.do_HEAD",
    "انيبادج_سيرفير_كلي_أي_بادج_HTTP_سيرفير": "anybadge.server.cli.AnyBadgeHTTPServer",
    "انيبادج_سيرفير_كلي_بارس_ارجس": "anybadge.server.cli.parse_args",
    "انيبادج_سيرفير_كلي_شغّل": "anybadge.server.cli.run",
    "انيبادج_سيرفير_كلي_مين": "anybadge.server.cli.main",
    "انيبادج_كلي_بارس_ارجس": "anybadge.cli.parse_args",
    "انيبادج_كلي_مين": "anybadge.cli.main",
    "انيبادج_كولورس_كولور": "anybadge.colors.Color",
    "انيبادج_لوجوس_بويلتين_لوجوس": "anybadge.logos.builtin_logos",
    "انيبادج_لوجوس_جلب_لوجو_بايتات": "anybadge.logos.get_logo_bytes",
    "انيبادج_لوجوس_ريسولف_لوجو": "anybadge.logos.resolve_logo",
    "انيبادج_لوجوس_فيتش_لوجوس": "anybadge.logos.fetch_logos",
    "انيبادج_هيلبيرس_هل_يموجي": "anybadge.helpers.is_emoji",
    "انيبادج_هيلبيرس_وراب_يموجي_ين_تسبان": "anybadge.helpers.wrap_emoji_in_tspan",
    "انيبادج_هيلبيرس_يموجيز_نص": "anybadge.helpers.emojize_text",
    "انيبادج_يكسيبتيونس_ونكنون_بادج_تيمبلات": "anybadge.exceptions.UnknownBadgeTemplate",
}

ANYBADGE_CONSTS = {
    "انيبادج_إعداد_LOGO_SIZE": "anybadge.config.LOGO_SIZE",
    "انيبادج_إعداد_LOGO_TEXT_GAP": "anybadge.config.LOGO_TEXT_GAP",
    "انيبادج_إعداد_LOGO_Y": "anybadge.config.LOGO_Y",
    "انيبادج_إعداد_LOGO_مارجين": "anybadge.config.LOGO_MARGIN",
    "انيبادج_إعداد_MASK_ID_بريفيكس": "anybadge.config.MASK_ID_PREFIX",
    "انيبادج_إعداد_NUM_بادينج_CHARS": "anybadge.config.NUM_PADDING_CHARS",
    "انيبادج_إعداد_افتراضي_COLOR": "anybadge.config.DEFAULT_COLOR",
    "انيبادج_إعداد_افتراضي_FONT": "anybadge.config.DEFAULT_FONT",
    "انيبادج_إعداد_افتراضي_FONT_SIZE": "anybadge.config.DEFAULT_FONT_SIZE",
    "انيبادج_إعداد_افتراضي_LOGO_بوسيتيون": "anybadge.config.DEFAULT_LOGO_POSITION",
    "انيبادج_إعداد_افتراضي_TEXT_COLOR": "anybadge.config.DEFAULT_TEXT_COLOR",
    "انيبادج_بادج_بادج_LOGO_بوسيتيون_LEFT": "anybadge.badge.Badge.LOGO_POSITION_LEFT",
    "انيبادج_بادج_بادج_LOGO_بوسيتيون_RIGHT": "anybadge.badge.Badge.LOGO_POSITION_RIGHT",
    "انيبادج_سيرفير_إعداد_افتراضي_تسجيل_LEVEL": "anybadge.server.config.DEFAULT_LOGGING_LEVEL",
    "انيبادج_سيرفير_إعداد_افتراضي_سيرفير_PORT": "anybadge.server.config.DEFAULT_SERVER_PORT",
    "انيبادج_سيرفير_إعداد_افتراضي_سيرفير_ليستين_ادريس": "anybadge.server.config.DEFAULT_SERVER_LISTEN_ADDRESS",
    "انيبادج_سيرفير_إعداد_سيرفير_PORT": "anybadge.server.config.SERVER_PORT",
    "انيبادج_سيرفير_إعداد_سيرفير_ليستين_ادريس": "anybadge.server.config.SERVER_LISTEN_ADDRESS",
    "انيبادج_لوجوس_USER_AGENT": "anybadge.logos.USER_AGENT",
    "انيبادج_لوجوس_دونلود_مهلة": "anybadge.logos.DOWNLOAD_TIMEOUT",
    "انيبادج_لوجوس_سيمبل_ICONS_CDN_URL": "anybadge.logos.SIMPLE_ICONS_CDN_URL",
}

IMPORT_MODULES = ['anybadge', 'anybadge.badge', 'anybadge.cli', 'anybadge.colors', 'anybadge.config', 'anybadge.exceptions', 'anybadge.helpers', 'anybadge.logos', 'anybadge.server.cli', 'anybadge.server.config', 'anybadge.server.request_handler', 'anybadge.styles', 'anybadge.templates']
IMPORT_CHECK = r"(?<![\w.])(?:anybadge)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANYBADGE_HELP = [
    "# anybadge - مكتبة anybadge للغة APL",
]

_ANYBADGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _anybadge_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANYBADGE_CONSTS:
        return ANYBADGE_CONSTS[word]
    if word in ANYBADGE_FUNCS:
        return ANYBADGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANYBADGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANYBADGE_TOKEN.sub(_anybadge_replace, text)
