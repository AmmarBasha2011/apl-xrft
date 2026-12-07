"""مولّد تلقائياً — مكتبة xrft لـ APL.

مكتبة xrft للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xrft، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XRFT_FUNCS = {
    "كسرفت_بادينج_حشو": "xrft.padding.pad",
    "كسرفت_بادينج_ونباد": "xrft.padding.unpad",
    "كسرفت_كسرفت_بوير_سبيكتروم": "xrft.xrft.power_spectrum",
    "كسرفت_كسرفت_دفت": "xrft.xrft.dft",
    "كسرفت_كسرفت_فت": "xrft.xrft.fft",
    "كسرفت_كسرفت_فيت_لوجلوج": "xrft.xrft.fit_loglog",
    "كسرفت_كسرفت_كروس_سبيكتروم": "xrft.xrft.cross_spectrum",
    "كسرفت_كسرفت_كروس_فاس": "xrft.xrft.cross_phase",
    "كسرفت_كسرفت_يدفت": "xrft.xrft.idft",
    "كسرفت_كسرفت_يسوتروبيز": "xrft.xrft.isotropize",
    "كسرفت_كسرفت_يسوتروبيك_بوير_سبيكتروم": "xrft.xrft.isotropic_power_spectrum",
    "كسرفت_كسرفت_يسوتروبيك_كروس_سبيكتروم": "xrft.xrft.isotropic_cross_spectrum",
    "كسرفت_كسرفت_يفت": "xrft.xrft.ifft",
    "كسرفت_وتيلس_جلب_سباسينج": "xrft.utils.get_spacing",
}

XRFT_CONSTS = {
}

IMPORT_MODULES = ['xrft', 'xrft.detrend', 'xrft.padding', 'xrft.utils', 'xrft.xrft']
IMPORT_CHECK = r"(?<![\w.])(?:xrft)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XRFT_HELP = [
    "# xrft - مكتبة xrft للغة APL",
]

_XRFT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xrft_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XRFT_CONSTS:
        return XRFT_CONSTS[word]
    if word in XRFT_FUNCS:
        return XRFT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XRFT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XRFT_TOKEN.sub(_xrft_replace, text)
