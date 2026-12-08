"""مولّد تلقائياً — مكتبة flake8_black لـ APL.

مكتبة flake8_black للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_black، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_BLACK_FUNCS = {
    "فلاك_8_بلاك_باد_بلاك_إعداد": "flake8_black.BadBlackConfig",
    "فلاك_8_بلاك_بلاك_ستيل_تشيكير": "flake8_black.BlackStyleChecker",
    "فلاك_8_بلاك_بلاك_ستيل_تشيكير_أضف_خيارات": "flake8_black.BlackStyleChecker.add_options",
    "فلاك_8_بلاك_بلاك_ستيل_تشيكير_بارس_خيارات": "flake8_black.BlackStyleChecker.parse_options",
    "فلاك_8_بلاك_بلاك_ستيل_تشيكير_شغّل": "flake8_black.BlackStyleChecker.run",
    "فلاك_8_بلاك_جد_ديف_بدء": "flake8_black.find_diff_start",
    "فلاك_8_بلاك_حمّل_بلاك_نمط": "flake8_black.load_black_mode",
}

FLAKE8_BLACK_CONSTS = {
}

IMPORT_MODULES = ['flake8_black']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_black)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_BLACK_HELP = [
    "# flake8_black - مكتبة flake8_black للغة APL",
]

_FLAKE8_BLACK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_black_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_BLACK_CONSTS:
        return FLAKE8_BLACK_CONSTS[word]
    if word in FLAKE8_BLACK_FUNCS:
        return FLAKE8_BLACK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_BLACK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_BLACK_TOKEN.sub(_flake8_black_replace, text)
