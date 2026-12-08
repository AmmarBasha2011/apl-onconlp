"""مولّد تلقائياً — مكتبة onconlp لـ APL.

مكتبة onconlp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية onconlp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ONCONLP_FUNCS = {
    "ونكونلب_كور_بروسيسينج_نتيجة": "onconlp.core.ProcessingResult",
    "ونكونلب_كور_حمّل_ونكولوجي_فوكابولاري": "onconlp.core.load_oncology_vocabulary",
    "ونكونلب_كور_فاليدات_تنم_ستاجينج": "onconlp.core.validate_tnm_staging",
    "ونكونلب_كور_ونكولوجي_اناليزير": "onconlp.core.OncologyAnalyzer",
    "ونكونلب_كور_ونكولوجي_اناليزير_اناليز_كلينيكال_ريبورت": "onconlp.core.OncologyAnalyzer.analyze_clinical_report",
    "ونكونلب_كور_ونكولوجي_نص_بروسيسور": "onconlp.core.OncologyTextProcessor",
    "ونكونلب_كور_ونكولوجي_نص_بروسيسور_باتش_بروسيس": "onconlp.core.OncologyTextProcessor.batch_process",
    "ونكونلب_كور_ونكولوجي_نص_بروسيسور_بروسيس": "onconlp.core.OncologyTextProcessor.process",
    "ونكونلب_كور_ونكولوجي_نص_بروسيسور_بريبروسيس_نص": "onconlp.core.OncologyTextProcessor.preprocess_text",
    "ونكونلب_كور_ونكولوجي_نص_بروسيسور_يكستراكت_بيوماركيرس": "onconlp.core.OncologyTextProcessor.extract_biomarkers",
    "ونكونلب_كور_ونكولوجي_نص_بروسيسور_يكستراكت_ستاجينج_معلومات": "onconlp.core.OncologyTextProcessor.extract_staging_info",
    "ونكونلب_كور_ونكولوجي_نص_بروسيسور_يكستراكت_كانسير_نوع": "onconlp.core.OncologyTextProcessor.extract_cancer_type",
}

ONCONLP_CONSTS = {
    "ونكونلب_بروجيكت_NAME": "onconlp.PROJECT_NAME",
    "ونكونلب_بروجيكت_ستاتوس": "onconlp.PROJECT_STATUS",
}

IMPORT_MODULES = ['onconlp', 'onconlp.core']
IMPORT_CHECK = r"(?<![\w.])(?:onconlp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ONCONLP_HELP = [
    "# onconlp - مكتبة onconlp للغة APL",
]

_ONCONLP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _onconlp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ONCONLP_CONSTS:
        return ONCONLP_CONSTS[word]
    if word in ONCONLP_FUNCS:
        return ONCONLP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ONCONLP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ONCONLP_TOKEN.sub(_onconlp_replace, text)
