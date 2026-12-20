"""مولّد تلقائياً — مكتبة duplicate_url_discarder لـ APL.

مكتبة duplicate_url_discarder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية duplicate_url_discarder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DUPLICATE_URL_DISCARDER_FUNCS = {
    "دوبليكيت_يو_آر_إل_بروسيسورس_أساس_ورل_بروسيسور_أساس": "duplicate_url_discarder.processors.base.UrlProcessorBase",
    "دوبليكيت_يو_آر_إل_بروسيسورس_أساس_ورل_بروسيسور_أساس_بروسيس": "duplicate_url_discarder.processors.base.UrlProcessorBase.process",
    "دوبليكيت_يو_آر_إل_بروسيسورس_أساس_ورل_بروسيسور_أساس_فاليدات_ارجس": "duplicate_url_discarder.processors.base.UrlProcessorBase.validate_args",
    "دوبليكيت_يو_آر_إل_بروسيسورس_جلب_بروسيسور": "duplicate_url_discarder.processors.get_processor",
    "دوبليكيت_يو_آر_إل_بروسيسورس_سوباث_ريموفال_سوباث_ريموفال_بروسيسور": "duplicate_url_discarder.processors.subpath_removal.SubpathRemovalProcessor",
    "دوبليكيت_يو_آر_إل_بروسيسورس_سوباث_ريموفال_سوباث_ريموفال_بروسيسور_بروسيس": "duplicate_url_discarder.processors.subpath_removal.SubpathRemovalProcessor.process",
    "دوبليكيت_يو_آر_إل_بروسيسورس_سوباث_ريموفال_سوباث_ريموفال_بروسيسور_فاليدات_ارجس": "duplicate_url_discarder.processors.subpath_removal.SubpathRemovalProcessor.validate_args",
    "دوبليكيت_يو_آر_إل_بروسيسورس_كويري_ريموفال_كويري_ريموفال_بروسيسور": "duplicate_url_discarder.processors.query_removal.QueryRemovalProcessor",
    "دوبليكيت_يو_آر_إل_بروسيسورس_كويري_ريموفال_كويري_ريموفال_بروسيسور_بروسيس": "duplicate_url_discarder.processors.query_removal.QueryRemovalProcessor.process",
    "دوبليكيت_يو_آر_إل_بروسيسورس_كويري_ريموفال_كويري_ريموفال_بروسيسور_فاليدات_ارجس": "duplicate_url_discarder.processors.query_removal.QueryRemovalProcessor.validate_args",
    "دوبليكيت_يو_آر_إل_بروسيسورس_كويري_ريموفال_يكسيبت_كويري_ريموفال_يكسيبت_بروسيسور": "duplicate_url_discarder.processors.query_removal_except.QueryRemovalExceptProcessor",
    "دوبليكيت_يو_آر_إل_بروسيسورس_كويري_ريموفال_يكسيبت_كويري_ريموفال_يكسيبت_بروسيسور_بروسيس": "duplicate_url_discarder.processors.query_removal_except.QueryRemovalExceptProcessor.process",
    "دوبليكيت_يو_آر_إل_بروسيسورس_كويري_ريموفال_يكسيبت_كويري_ريموفال_يكسيبت_بروسيسور_فاليدات_ارجس": "duplicate_url_discarder.processors.query_removal_except.QueryRemovalExceptProcessor.validate_args",
    "دوبليكيت_يو_آر_إل_بروسيسورس_نورماليز_نورماليزير_بروسيسور": "duplicate_url_discarder.processors.normalize.NormalizerProcessor",
    "دوبليكيت_يو_آر_إل_بروسيسورس_نورماليز_نورماليزير_بروسيسور_بروسيس": "duplicate_url_discarder.processors.normalize.NormalizerProcessor.process",
    "دوبليكيت_يو_آر_إل_بروسيسورس_نورماليز_نورماليزير_بروسيسور_فاليدات_ارجس": "duplicate_url_discarder.processors.normalize.NormalizerProcessor.validate_args",
    "دوبليكيت_يو_آر_إل_بيبيلينيس_دوبليكات_ورل_ديسكاردير_بيبيلين": "duplicate_url_discarder.pipelines.DuplicateUrlDiscarderPipeline",
    "دوبليكيت_يو_آر_إل_بيبيلينيس_دوبليكات_ورل_ديسكاردير_بيبيلين_بروسيس_عنصر": "duplicate_url_discarder.pipelines.DuplicateUrlDiscarderPipeline.process_item",
    "دوبليكيت_يو_آر_إل_بيبيلينيس_دوبليكات_ورل_ديسكاردير_بيبيلين_فروم_كراولير": "duplicate_url_discarder.pipelines.DuplicateUrlDiscarderPipeline.from_crawler",
    "دوبليكيت_يو_آر_إل_رول_حمّل_روليس": "duplicate_url_discarder.rule.load_rules",
    "دوبليكيت_يو_آر_إل_رول_ساف_روليس": "duplicate_url_discarder.rule.save_rules",
    "دوبليكيت_يو_آر_إل_رول_ورل_رول": "duplicate_url_discarder.rule.UrlRule",
    "دوبليكيت_يو_آر_إل_رول_ورل_رول_إلى_قاموس": "duplicate_url_discarder.rule.UrlRule.to_dict",
    "دوبليكيت_يو_آر_إل_رول_ورل_رول_فروم_قاموس": "duplicate_url_discarder.rule.UrlRule.from_dict",
    "دوبليكيت_يو_آر_إل_وتيلس_حمّل_مفاتيح_فروم_مسار": "duplicate_url_discarder.utils.load_keys_from_path",
    "دوبليكيت_يو_آر_إل_وتيلس_عنصر_سيجناتور": "duplicate_url_discarder.utils.item_signature",
    "دوبليكيت_يو_آر_إل_ورل_كانونيكاليزير_ورل_كانونيكاليزير": "duplicate_url_discarder.url_canonicalizer.UrlCanonicalizer",
    "دوبليكيت_يو_آر_إل_ورل_كانونيكاليزير_ورل_كانونيكاليزير_بروسيس_ورل": "duplicate_url_discarder.url_canonicalizer.UrlCanonicalizer.process_url",
}

DUPLICATE_URL_DISCARDER_CONSTS = {
    "دوبليكيت_يو_آر_إل_رول_TYPE_تشيكينج": "duplicate_url_discarder.rule.TYPE_CHECKING",
}

IMPORT_MODULES = ['duplicate_url_discarder', 'duplicate_url_discarder.pipelines', 'duplicate_url_discarder.processors', 'duplicate_url_discarder.processors.base', 'duplicate_url_discarder.processors.normalize', 'duplicate_url_discarder.processors.query_removal', 'duplicate_url_discarder.processors.query_removal_except', 'duplicate_url_discarder.processors.subpath_removal', 'duplicate_url_discarder.rule', 'duplicate_url_discarder.url_canonicalizer', 'duplicate_url_discarder.utils']
IMPORT_CHECK = r"(?<![\w.])(?:duplicate_url_discarder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DUPLICATE_URL_DISCARDER_HELP = [
    "# duplicate_url_discarder - مكتبة duplicate_url_discarder للغة APL",
]

_DUPLICATE_URL_DISCARDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _duplicate_url_discarder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DUPLICATE_URL_DISCARDER_CONSTS:
        return DUPLICATE_URL_DISCARDER_CONSTS[word]
    if word in DUPLICATE_URL_DISCARDER_FUNCS:
        return DUPLICATE_URL_DISCARDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DUPLICATE_URL_DISCARDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DUPLICATE_URL_DISCARDER_TOKEN.sub(_duplicate_url_discarder_replace, text)
