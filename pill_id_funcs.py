"""مولّد تلقائياً — مكتبة pill_id لـ APL.

مكتبة pill_id للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pill_id، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PILL_ID_FUNCS = {
    "بيل_يد_إعداد_بيل_ID_إعداد": "pill_id.config.PillIDConfig",
    "بيل_يد_إعداد_جلب_افتراضي_إعداد": "pill_id.config.get_default_config",
    "بيل_يد_بروفيديرس_أساس_أساس_فيسيون_بروفيدير": "pill_id.providers.base.BaseVisionProvider",
    "بيل_يد_بروفيديرس_أساس_أساس_فيسيون_بروفيدير_يكستراكت_فيتوريس": "pill_id.providers.base.BaseVisionProvider.extract_features",
    "بيل_يد_بروفيديرس_انثروبيك_بروفيدير_انثروبيك_فيسيون_بروفيدير": "pill_id.providers.anthropic_provider.AnthropicVisionProvider",
    "بيل_يد_بروفيديرس_انثروبيك_بروفيدير_انثروبيك_فيسيون_بروفيدير_يكستراكت_فيتوريس": "pill_id.providers.anthropic_provider.AnthropicVisionProvider.extract_features",
    "بيل_يد_بروفيديرس_وبيني_بروفيدير_افتح_AI_فيسيون_بروفيدير": "pill_id.providers.openai_provider.OpenAIVisionProvider",
    "بيل_يد_بروفيديرس_وبيني_بروفيدير_افتح_AI_فيسيون_بروفيدير_يكستراكت_فيتوريس": "pill_id.providers.openai_provider.OpenAIVisionProvider.extract_features",
    "بيل_يد_بريبروسيسينج_برومبت_بويلدير_بويلد_يكستراكتيون_برومبت": "pill_id.preprocessing.prompt_builder.build_extraction_prompt",
    "بيل_يد_بريبروسيسينج_يماج_وتيلس_بريبار_يماج": "pill_id.preprocessing.image_utils.prepare_image",
    "بيل_يد_بريبروسيسينج_يماج_وتيلس_ريسيز_يف_نيديد": "pill_id.preprocessing.image_utils.resize_if_needed",
    "بيل_يد_بريبروسيسينج_يماج_وتيلس_فاليدات_يماج": "pill_id.preprocessing.image_utils.validate_image",
    "بيل_يد_بريبروسيسينج_يماج_وتيلس_يماج_إلى_أساس_64": "pill_id.preprocessing.image_utils.image_to_base64",
    "بيل_يد_بريبروسيسينج_يماج_وتيلس_يماج_فاليداتيون_خطأ": "pill_id.preprocessing.image_utils.ImageValidationError",
    "بيل_يد_سافيتي_وارنينجس_جينيرات_وارنينجس": "pill_id.safety.warnings.generate_warnings",
    "بيل_يد_كنوليدج_بيل_داتاباس_جلب_داتاباس_إحصاءات": "pill_id.knowledge.pill_database.get_database_stats",
    "بيل_يد_كنوليدج_كولورس_شابيس_نورماليز_شاب": "pill_id.knowledge.colors_shapes.normalize_shape",
    "بيل_يد_كنوليدج_كولورس_شابيس_نورماليز_كولور": "pill_id.knowledge.colors_shapes.normalize_color",
    "بيل_يد_كنوليدج_يمبرينت_كوديس_مانوفاكتورير_باتيرن": "pill_id.knowledge.imprint_codes.ManufacturerPattern",
    "بيل_يد_كنوليدج_يمبرينت_كوديس_يدينتيفي_مانوفاكتورير": "pill_id.knowledge.imprint_codes.identify_manufacturer",
    "بيل_يد_ماتشينج_سكورير_كومبوت_كونفيدينك": "pill_id.matching.scorer.compute_confidence",
    "بيل_يد_ماتشينج_فيتور_ماتشير_فيتور_ماتشير": "pill_id.matching.feature_matcher.FeatureMatcher",
    "بيل_يد_ماتشينج_فيتور_ماتشير_فيتور_ماتشير_سيرتش_حسب_يمبرينت": "pill_id.matching.feature_matcher.FeatureMatcher.search_by_imprint",
    "بيل_يد_ماتشينج_فيتور_ماتشير_فيتور_ماتشير_طابق": "pill_id.matching.feature_matcher.FeatureMatcher.match",
    "بيل_يد_موديلس_بيل_داتاباس_ينتري": "pill_id.models.PillDatabaseEntry",
    "بيل_يد_موديلس_بيل_طابق": "pill_id.models.PillMatch",
    "بيل_يد_موديلس_بيل_نتيجة": "pill_id.models.PillResult",
    "بيل_يد_موديلس_يكستراكتيد_فيتوريس": "pill_id.models.ExtractedFeatures",
    "بيل_يد_يدينتيفير_بيل_يدينتيفير": "pill_id.identifier.PillIdentifier",
    "بيل_يد_يدينتيفير_بيل_يدينتيفير_يدينتيفي": "pill_id.identifier.PillIdentifier.identify",
    "بيل_يد_يدينتيفير_بيل_يدينتيفير_يدينتيفي_باتش": "pill_id.identifier.PillIdentifier.identify_batch",
    "بيل_يد_يدينتيفير_بيل_يدينتيفير_يدينتيفي_فروم_فيتوريس": "pill_id.identifier.PillIdentifier.identify_from_features",
}

PILL_ID_CONSTS = {
    "بيل_يد_سافيتي_ديسكليمير": "pill_id.safety.DISCLAIMER",
    "بيل_يد_سافيتي_وارنينجس_HIGH_كونفيدينك_ثريشولد": "pill_id.safety.warnings.HIGH_CONFIDENCE_THRESHOLD",
    "بيل_يد_سافيتي_وارنينجس_LOW_كونفيدينك_ثريشولد": "pill_id.safety.warnings.LOW_CONFIDENCE_THRESHOLD",
    "بيل_يد_سافيتي_وارنينجس_ديسكليمير": "pill_id.safety.warnings.DISCLAIMER",
    "بيل_يد_سافيتي_وارنينجس_مولتيبل_HIGH_كونفيدينك_ثريشولد": "pill_id.safety.warnings.MULTIPLE_HIGH_CONFIDENCE_THRESHOLD",
    "بيل_يد_ماتشينج_سكورير_ويغت_COLOR": "pill_id.matching.scorer.WEIGHT_COLOR",
    "بيل_يد_ماتشينج_سكورير_ويغت_SHAPE": "pill_id.matching.scorer.WEIGHT_SHAPE",
    "بيل_يد_ماتشينج_سكورير_ويغت_سكورينج_كوتينج": "pill_id.matching.scorer.WEIGHT_SCORING_COATING",
    "بيل_يد_ماتشينج_سكورير_ويغت_مانوفاكتورير_CODE": "pill_id.matching.scorer.WEIGHT_MANUFACTURER_CODE",
    "بيل_يد_ماتشينج_سكورير_ويغت_يمبرينت_EXACT": "pill_id.matching.scorer.WEIGHT_IMPRINT_EXACT",
    "بيل_يد_ماتشينج_سكورير_ويغت_يمبرينت_بارتيال": "pill_id.matching.scorer.WEIGHT_IMPRINT_PARTIAL",
    "بيل_يد_يدينتيفير_ديسكليمير": "pill_id.identifier.DISCLAIMER",
}

IMPORT_MODULES = ['pill_id', 'pill_id.config', 'pill_id.identifier', 'pill_id.knowledge.colors_shapes', 'pill_id.knowledge.imprint_codes', 'pill_id.knowledge.pill_database', 'pill_id.matching.feature_matcher', 'pill_id.matching.scorer', 'pill_id.models', 'pill_id.preprocessing.image_utils', 'pill_id.preprocessing.prompt_builder', 'pill_id.providers.anthropic_provider', 'pill_id.providers.base', 'pill_id.providers.openai_provider', 'pill_id.safety', 'pill_id.safety.warnings']
IMPORT_CHECK = r"(?<![\w.])(?:pill_id)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PILL_ID_HELP = [
    "# pill_id - مكتبة pill_id للغة APL",
]

_PILL_ID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pill_id_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PILL_ID_CONSTS:
        return PILL_ID_CONSTS[word]
    if word in PILL_ID_FUNCS:
        return PILL_ID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PILL_ID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PILL_ID_TOKEN.sub(_pill_id_replace, text)
