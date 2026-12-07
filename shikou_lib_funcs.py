"""مولّد تلقائياً — مكتبة shikou_lib لـ APL.

مكتبة sk_lib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sk_lib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHIKOU_LIB_FUNCS = {
    "سك_ليب_نيتورك_سش_تول_SSH_تول": "sk_lib.network.ssh_tool.SSHTool",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_احذف_دير": "sk_lib.network.ssh_tool.SSHTool.remove_dir",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_احذف_ملف": "sk_lib.network.ssh_tool.SSHTool.remove_file",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_تشمود": "sk_lib.network.ssh_tool.SSHTool.chmod",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_جلب_معلومات": "sk_lib.network.ssh_tool.SSHTool.get_info",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_دونلود_دير": "sk_lib.network.ssh_tool.SSHTool.download_dir",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_دونلود_ملف": "sk_lib.network.ssh_tool.SSHTool.download_file",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_دير_يكسيستس": "sk_lib.network.ssh_tool.SSHTool.dir_exists",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_ديسكونيكت": "sk_lib.network.ssh_tool.SSHTool.disconnect",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_رينام": "sk_lib.network.ssh_tool.SSHTool.rename",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_شغّل_كمد": "sk_lib.network.ssh_tool.SSHTool.run_cmd",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_كونيكت": "sk_lib.network.ssh_tool.SSHTool.connect",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_مسار_يكسيستس": "sk_lib.network.ssh_tool.SSHTool.path_exists",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_مكدير": "sk_lib.network.ssh_tool.SSHTool.mkdir",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_ملف_يكسيستس": "sk_lib.network.ssh_tool.SSHTool.file_exists",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_هل_دير": "sk_lib.network.ssh_tool.SSHTool.is_dir",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_هل_كونيكتيد": "sk_lib.network.ssh_tool.SSHTool.is_connected",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_هل_ملف": "sk_lib.network.ssh_tool.SSHTool.is_file",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_وبلود_دير": "sk_lib.network.ssh_tool.SSHTool.upload_dir",
    "سك_ليب_نيتورك_سش_تول_SSH_تول_وبلود_ملف": "sk_lib.network.ssh_tool.SSHTool.upload_file",
    "سك_ليب_نيتورك_سش_تول_ينسور_كونيكتيد": "sk_lib.network.ssh_tool.ensure_connected",
}

SHIKOU_LIB_CONSTS = {
}

IMPORT_MODULES = ['sk_lib', 'sk_lib.network.ssh_tool']
IMPORT_CHECK = r"(?<![\w.])(?:sk_lib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHIKOU_LIB_HELP = [
    "# shikou_lib - مكتبة sk_lib للغة APL",
]

_SHIKOU_LIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shikou_lib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHIKOU_LIB_CONSTS:
        return SHIKOU_LIB_CONSTS[word]
    if word in SHIKOU_LIB_FUNCS:
        return SHIKOU_LIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHIKOU_LIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHIKOU_LIB_TOKEN.sub(_shikou_lib_replace, text)
