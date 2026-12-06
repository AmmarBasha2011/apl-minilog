"""مولّد تلقائياً — مكتبة minilog لـ APL.

مكتبة log للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية log، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MINILOG_FUNCS = {
    "سجل_فيلتيرس_ريلباث_فورمات_صفّي": "log.filters.RelpathFormatFilter",
    "سجل_فيلتيرس_ريلباث_فورمات_صفّي_صفّي": "log.filters.RelpathFormatFilter.filter",
    "سجل_فيلتيرس_ينستال": "log.filters.install",
    "سجل_لوجير_استثناء": "log.logger.exception",
    "سجل_لوجير_خطأ": "log.logger.error",
    "سجل_لوجير_ديبوج": "log.logger.debug",
    "سجل_لوجير_سجل": "log.logger.log",
    "سجل_لوجير_كريتيكال": "log.logger.critical",
    "سجل_لوجير_معلومات": "log.logger.info",
    "سجل_لوجير_وارنينج": "log.logger.warning",
    "سجل_هيلبيرس_ريسيت": "log.helpers.reset",
    "سجل_هيلبيرس_سيلينك": "log.helpers.silence",
    "سجل_هيلبيرس_ينيت": "log.helpers.init",
    "سجل_وتيلس_إنشاء_لوجير_ريكورد": "log.utils.create_logger_record",
    "سجل_وتيلس_بارس_اسم": "log.utils.parse_name",
    "سجل_وتيلس_بارس_فيلينام": "log.utils.parse_filename",
    "سجل_وتيلس_جلب_لوجير": "log.utils.get_logger",
    "سجل_وتيلس_فورمات_ميساج": "log.utils.format_message",
}

MINILOG_CONSTS = {
    "سجل_DEBUG": "log.DEBUG",
    "سجل_ERROR": "log.ERROR",
    "سجل_INFO": "log.INFO",
    "سجل_WARN": "log.WARN",
    "سجل_سيتينجس_افتراضي_LEVEL": "log.settings.DEFAULT_LEVEL",
    "سجل_سيتينجس_افتراضي_فورمات": "log.settings.DEFAULT_FORMAT",
    "سجل_كريتيكال": "log.CRITICAL",
    "سجل_وارنينج": "log.WARNING",
}

IMPORT_MODULES = ['log', 'log.filters', 'log.helpers', 'log.logger', 'log.settings', 'log.utils']
IMPORT_CHECK = r"(?<![\w.])(?:log)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MINILOG_HELP = [
    "# minilog - مكتبة log للغة APL",
]

_MINILOG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _minilog_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MINILOG_CONSTS:
        return MINILOG_CONSTS[word]
    if word in MINILOG_FUNCS:
        return MINILOG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MINILOG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MINILOG_TOKEN.sub(_minilog_replace, text)
