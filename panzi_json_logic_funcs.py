"""مولّد تلقائياً — مكتبة panzi_json_logic لـ APL.

مكتبة json_logic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json_logic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PANZI_JSON_LOGIC_FUNCS = {
    "جسون_لوجيك_ابلي_ابلي": "json_logic.apply.apply",
    "جسون_لوجيك_بويلتينس_إلى_رقم": "json_logic.builtins.to_number",
    "جسون_لوجيك_بويلتينس_إلى_منطقي": "json_logic.builtins.to_bool",
    "جسون_لوجيك_بويلتينس_إلى_نص": "json_logic.builtins.to_string",
    "جسون_لوجيك_بويلتينس_جريتير_ثان": "json_logic.builtins.greater_than",
    "جسون_لوجيك_بويلتينس_جريتير_ثان_ور_يكوال": "json_logic.builtins.greater_than_or_equal",
    "جسون_لوجيك_بويلتينس_جسون_افتراضي": "json_logic.builtins.json_default",
    "جسون_لوجيك_بويلتينس_ليس_ثان": "json_logic.builtins.less_than",
    "جسون_لوجيك_بويلتينس_ليس_ثان_ور_يكوال": "json_logic.builtins.less_than_or_equal",
    "جسون_لوجيك_بويلتينس_نوت": "json_logic.builtins.not_",
    "جسون_لوجيك_بويلتينس_وب_أضف": "json_logic.builtins.op_add",
    "جسون_لوجيك_بويلتينس_وب_جريتير_ثان": "json_logic.builtins.op_greater_than",
    "جسون_لوجيك_بويلتينس_وب_جريتير_ثان_ور_يكوال": "json_logic.builtins.op_greater_than_or_equal",
    "جسون_لوجيك_بويلتينس_وب_سجل": "json_logic.builtins.op_log",
    "جسون_لوجيك_بويلتينس_وب_سوبستر": "json_logic.builtins.op_substr",
    "جسون_لوجيك_بويلتينس_وب_سوبستر_وتف_16": "json_logic.builtins.op_substr_utf16",
    "جسون_لوجيك_بويلتينس_وب_فار": "json_logic.builtins.op_var",
    "جسون_لوجيك_بويلتينس_وب_ليس_ثان": "json_logic.builtins.op_less_than",
    "جسون_لوجيك_بويلتينس_وب_ليس_ثان_ور_يكوال": "json_logic.builtins.op_less_than_or_equal",
    "جسون_لوجيك_بويلتينس_وب_مول": "json_logic.builtins.op_mul",
    "جسون_لوجيك_بويلتينس_وب_ميرج": "json_logic.builtins.op_merge",
    "جسون_لوجيك_بويلتينس_وب_ميسينج": "json_logic.builtins.op_missing",
    "جسون_لوجيك_بويلتينس_وب_ميسينج_سوم": "json_logic.builtins.op_missing_some",
    "جسون_لوجيك_بويلتينس_وب_يكوالس": "json_logic.builtins.op_equals",
    "جسون_لوجيك_بويلتينس_وب_ين": "json_logic.builtins.op_in",
    "جسون_لوجيك_سيرت_لوجيك_ابلي_ابلي": "json_logic.cert_logic.apply.apply",
    "جسون_لوجيك_سيرت_لوجيك_بويلتينس_إلى_صحيح": "json_logic.cert_logic.builtins.to_int",
    "جسون_لوجيك_سيرت_لوجيك_بويلتينس_إلى_منطقي": "json_logic.cert_logic.builtins.to_bool",
    "جسون_لوجيك_سيرت_لوجيك_بويلتينس_بارس_وقت": "json_logic.cert_logic.builtins.parse_time",
    "جسون_لوجيك_سيرت_لوجيك_بويلتينس_نوت": "json_logic.cert_logic.builtins.not_",
    "جسون_لوجيك_سيرت_لوجيك_بويلتينس_وب_أضف": "json_logic.cert_logic.builtins.op_add",
    "جسون_لوجيك_سيرت_لوجيك_بويلتينس_وب_بعد": "json_logic.cert_logic.builtins.op_after",
    "جسون_لوجيك_سيرت_لوجيك_بويلتينس_وب_زائد_وقت": "json_logic.cert_logic.builtins.op_plus_time",
    "جسون_لوجيك_سيرت_لوجيك_بويلتينس_وب_قبل": "json_logic.cert_logic.builtins.op_before",
    "جسون_لوجيك_سيرت_لوجيك_بويلتينس_وب_نوت_بعد": "json_logic.cert_logic.builtins.op_not_after",
    "جسون_لوجيك_سيرت_لوجيك_بويلتينس_وب_نوت_قبل": "json_logic.cert_logic.builtins.op_not_before",
    "جسون_لوجيك_سيرت_لوجيك_بويلتينس_وب_يكستراكت_فروم_وفسي": "json_logic.cert_logic.builtins.op_extract_from_uvci",
    "جسون_لوجيك_يكستراس_توافيق": "json_logic.extras.combinations",
    "جسون_لوجيك_يكستراس_وب_وقت_سينك": "json_logic.extras.op_time_since",
}

PANZI_JSON_LOGIC_CONSTS = {
    "جسون_لوجيك_بويلتينس_NAN": "json_logic.builtins.NAN",
    "جسون_لوجيك_سيرت_لوجيك_بويلتينس_وبتيونال_بريفيكس": "json_logic.cert_logic.builtins.OPTIONAL_PREFIX",
}

IMPORT_MODULES = ['json_logic', 'json_logic.apply', 'json_logic.builtins', 'json_logic.cert_logic.apply', 'json_logic.cert_logic.builtins', 'json_logic.extras']
IMPORT_CHECK = r"(?<![\w.])(?:json_logic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PANZI_JSON_LOGIC_HELP = [
    "# panzi_json_logic - مكتبة json_logic للغة APL",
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
