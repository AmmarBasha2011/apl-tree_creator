"""مولّد تلقائياً — مكتبة tree_creator لـ APL.

مكتبة tree_creator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tree_creator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TREE_CREATOR_FUNCS = {
    "تري_كريتور_كور_إنشاء_فروم_ملف": "tree_creator.core.create_from_file",
    "تري_كريتور_كور_إنشاء_فروم_نص": "tree_creator.core.create_from_text",
    "تري_كريتور_كور_تري_بارس_خطأ": "tree_creator.core.TreeParseError",
    "تري_كريتور_كور_تري_كريتور": "tree_creator.core.TreeCreator",
    "تري_كريتور_كور_تري_كريتور_إنشاء_فروم_ملف": "tree_creator.core.TreeCreator.create_from_file",
    "تري_كريتور_كور_تري_كريتور_إنشاء_فروم_نص": "tree_creator.core.TreeCreator.create_from_text",
    "تري_كريتور_كور_تري_كريتيون_خطأ": "tree_creator.core.TreeCreationError",
    "تري_كريتور_كور_تري_ينتري": "tree_creator.core.TreeEntry",
    "تري_كريتور_كور_مين": "tree_creator.core.main",
    "تري_كريتور_كور_ينتري_نوع": "tree_creator.core.EntryType",
}

TREE_CREATOR_CONSTS = {
    "تري_كريتور_كور_تري_كريتور_MAX_DEPTH": "tree_creator.core.TreeCreator.MAX_DEPTH",
    "تري_كريتور_كور_تري_كريتور_MAX_NAME_طول": "tree_creator.core.TreeCreator.MAX_NAME_LENGTH",
    "تري_كريتور_كور_تري_كريتور_MAX_PATH_طول": "tree_creator.core.TreeCreator.MAX_PATH_LENGTH",
}

IMPORT_MODULES = ['tree_creator', 'tree_creator.core']
IMPORT_CHECK = r"(?<![\w.])(?:tree_creator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TREE_CREATOR_HELP = [
    "# tree_creator - مكتبة tree_creator للغة APL",
]

_TREE_CREATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tree_creator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TREE_CREATOR_CONSTS:
        return TREE_CREATOR_CONSTS[word]
    if word in TREE_CREATOR_FUNCS:
        return TREE_CREATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TREE_CREATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TREE_CREATOR_TOKEN.sub(_tree_creator_replace, text)
