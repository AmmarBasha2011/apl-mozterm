"""مولّد تلقائياً — مكتبة mozterm لـ APL.

مكتبة mozterm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mozterm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOZTERM_FUNCS = {
    "موزتيرم_تيرمينال_تيرمينال": "mozterm.terminal.Terminal",
    "موزتيرم_تيرمينال_نول_تيرمينال": "mozterm.terminal.NullTerminal",
    "موزتيرم_ويدجيتس_أساس_ويدجيت": "mozterm.widgets.BaseWidget",
    "موزتيرم_ويدجيتس_فوتير": "mozterm.widgets.Footer",
    "موزتيرم_ويدجيتس_فوتير_اكتب": "mozterm.widgets.Footer.write",
    "موزتيرم_ويدجيتس_فوتير_امسح": "mozterm.widgets.Footer.clear",
}

MOZTERM_CONSTS = {
}

IMPORT_MODULES = ['mozterm', 'mozterm.terminal', 'mozterm.widgets']
IMPORT_CHECK = r"(?<![\w.])(?:mozterm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOZTERM_HELP = [
    "# mozterm - مكتبة mozterm للغة APL",
]

_MOZTERM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mozterm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOZTERM_CONSTS:
        return MOZTERM_CONSTS[word]
    if word in MOZTERM_FUNCS:
        return MOZTERM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOZTERM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOZTERM_TOKEN.sub(_mozterm_replace, text)
