"""مولّد تلقائياً — مكتبة graphlib لـ APL.

مكتبة graphlib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية graphlib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRAPHLIB_FUNCS = {
    "جرافليب_توبولوجيكال_سورتير": "graphlib.TopologicalSorter",
    "جرافليب_توبولوجيكال_سورتير_أضف": "graphlib.TopologicalSorter.add",
    "جرافليب_توبولوجيكال_سورتير_بريبار": "graphlib.TopologicalSorter.prepare",
    "جرافليب_توبولوجيكال_سورتير_جلب_ريدي": "graphlib.TopologicalSorter.get_ready",
    "جرافليب_توبولوجيكال_سورتير_دون": "graphlib.TopologicalSorter.done",
    "جرافليب_توبولوجيكال_سورتير_ستاتيك_وردير": "graphlib.TopologicalSorter.static_order",
    "جرافليب_توبولوجيكال_سورتير_هل_اكتيف": "graphlib.TopologicalSorter.is_active",
    "جرافليب_دورة_خطأ": "graphlib.CycleError",
}

GRAPHLIB_CONSTS = {
}

IMPORT_MODULES = ['graphlib']
IMPORT_CHECK = r"(?<![\w.])(?:graphlib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRAPHLIB_HELP = [
    "# graphlib - مكتبة graphlib للغة APL",
]

_GRAPHLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _graphlib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRAPHLIB_CONSTS:
        return GRAPHLIB_CONSTS[word]
    if word in GRAPHLIB_FUNCS:
        return GRAPHLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRAPHLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRAPHLIB_TOKEN.sub(_graphlib_replace, text)
