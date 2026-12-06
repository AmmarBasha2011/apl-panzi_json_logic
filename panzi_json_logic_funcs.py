"""مولّد تلقائياً — مكتبة panzi_json_logic لـ APL.

مكتبة panzi_json_logic — مكتبة json_logic للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json_logic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PANZI_JSON_LOGIC_FUNCS = {
    "جسون_إلى_نوميريك": "json_logic.to_numeric",
    "جسون_جسون_لوجيك": "json_logic.jsonLogic",
    "جسون_جلب_فار": "json_logic.get_var",
    "جسون_زائد": "json_logic.plus",
    "جسون_سوفت_يكوالس": "json_logic.soft_equals",
    "جسون_ليس": "json_logic.less",
    "جسون_ليس_ور_يكوال": "json_logic.less_or_equal",
    "جسون_ميرج": "json_logic.merge",
    "جسون_ميسينج": "json_logic.missing",
    "جسون_ميسينج_سوم": "json_logic.missing_some",
    "جسون_ناقص": "json_logic.minus",
    "جسون_هارد_يكوالس": "json_logic.hard_equals",
    "جسون_يف": "json_logic.if_",
}

PANZI_JSON_LOGIC_CONSTS = {
}

IMPORT_MODULES = ['json_logic']
IMPORT_CHECK = r"(?<![\w.])(?:json_logic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PANZI_JSON_LOGIC_HELP = [
    "# panzi_json_logic - مكتبة panzi_json_logic — مكتبة json_logic للغة APL للغة APL",
]

_PANZI_JSON_LOGIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _panzi_json_logic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PANZI_JSON_LOGIC_CONSTS:
        return PANZI_JSON_LOGIC_CONSTS[word]
    if word in PANZI_JSON_LOGIC_FUNCS:
        return PANZI_JSON_LOGIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PANZI_JSON_LOGIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PANZI_JSON_LOGIC_TOKEN.sub(_panzi_json_logic_replace, text)
