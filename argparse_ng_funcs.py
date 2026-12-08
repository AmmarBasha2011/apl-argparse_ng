"""مولّد تلقائياً — مكتبة argparse_ng لـ APL.

مكتبة argparse_ng للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية argparse_ng، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARGPARSE_NG_FUNCS = {
    "ارجبارس_نج_بارسير_ارجومينت_بارسير": "argparse_ng.parser.ArgumentParser",
    "ارجبارس_نج_بارسير_ارجومينت_بارسير_بارس_كنون_ارجس": "argparse_ng.parser.ArgumentParser.parse_known_args",
    "ارجبارس_نج_بارسير_جلب_فورماتير_كلاس": "argparse_ng.parser.get_formatter_class",
    "ارجبارس_نج_تولس_يندينت": "argparse_ng.tools.indent",
    "ارجبارس_نج_يكستينسيون_دوبليكات_يكستينسيون_اسم_خطأ": "argparse_ng.extension.DuplicateExtensionNameError",
    "ارجبارس_نج_يكستينسيون_ميسينج_يكستينسيون_اسم_خطأ": "argparse_ng.extension.MissingExtensionNameError",
    "ارجبارس_نج_يكستينسيون_يكستينتيون_خطأ": "argparse_ng.extension.ExtentionError",
    "ارجبارس_نج_يكستينسيون_يكستينسيون_أساس": "argparse_ng.extension.ExtensionBase",
    "ارجبارس_نج_يكستينسيون_يكستينسيون_أساس_بروسيس": "argparse_ng.extension.ExtensionBase.process",
    "ارجبارس_نج_يكستينسيون_يكستينسيون_أساس_جلب": "argparse_ng.extension.ExtensionBase.get",
    "ارجبارس_نج_يكستينسيون_يكستينسيون_أساس_سيتوب": "argparse_ng.extension.ExtensionBase.setup",
}

ARGPARSE_NG_CONSTS = {
}

IMPORT_MODULES = ['argparse_ng', 'argparse_ng.extension', 'argparse_ng.parser', 'argparse_ng.tools']
IMPORT_CHECK = r"(?<![\w.])(?:argparse_ng)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARGPARSE_NG_HELP = [
    "# argparse_ng - مكتبة argparse_ng للغة APL",
]

_ARGPARSE_NG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _argparse_ng_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARGPARSE_NG_CONSTS:
        return ARGPARSE_NG_CONSTS[word]
    if word in ARGPARSE_NG_FUNCS:
        return ARGPARSE_NG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARGPARSE_NG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARGPARSE_NG_TOKEN.sub(_argparse_ng_replace, text)
