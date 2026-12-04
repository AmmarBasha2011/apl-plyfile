"""مولّد تلقائياً — مكتبة plyfile لـ APL.

مكتبة plyfile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plyfile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLYFILE_FUNCS = {
    "بليفيل_بلي_بارس_خطأ": "plyfile.PlyParseError",
    "بليفيل_بلي_بروبيرتي": "plyfile.PlyProperty",
    "بليفيل_بلي_بروبيرتي_دتيب": "plyfile.PlyProperty.dtype",
    "بليفيل_بلي_بيانات": "plyfile.PlyData",
    "بليفيل_بلي_بيانات_اقرأ": "plyfile.PlyData.read",
    "بليفيل_بلي_بيانات_اكتب": "plyfile.PlyData.write",
    "بليفيل_بلي_قائمة_بروبيرتي": "plyfile.PlyListProperty",
    "بليفيل_بلي_قائمة_بروبيرتي_دتيب": "plyfile.PlyListProperty.dtype",
    "بليفيل_بلي_قائمة_بروبيرتي_قائمة_دتيب": "plyfile.PlyListProperty.list_dtype",
    "بليفيل_بلي_هيدير_بارس_خطأ": "plyfile.PlyHeaderParseError",
    "بليفيل_بلي_يليمينت": "plyfile.PlyElement",
    "بليفيل_بلي_يليمينت_بارس_خطأ": "plyfile.PlyElementParseError",
    "بليفيل_بلي_يليمينت_بلي_بروبيرتي": "plyfile.PlyElement.ply_property",
    "بليفيل_بلي_يليمينت_دتيب": "plyfile.PlyElement.dtype",
    "بليفيل_بلي_يليمينت_ديسكريب": "plyfile.PlyElement.describe",
}

PLYFILE_CONSTS = {
}

IMPORT_MODULES = ['plyfile']
IMPORT_CHECK = r"(?<![\w.])(?:plyfile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLYFILE_HELP = [
    "# plyfile - مكتبة plyfile للغة APL",
]

_PLYFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plyfile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLYFILE_CONSTS:
        return PLYFILE_CONSTS[word]
    if word in PLYFILE_FUNCS:
        return PLYFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLYFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLYFILE_TOKEN.sub(_plyfile_replace, text)
