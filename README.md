Last updated: 2026-12-08

# مكتبة pill_id للغة APL

مكتبة pill_id للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pill_id`.

## التثبيت

```
عمار مكتبة تحميل pill_id
```

أو من داخل مشروعك:

```apl
استورد pill_id
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pill_id`، فلازم تكون متسطبة:

```
pip install pill-id
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 32، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيل_يد_إعداد_بيل_ID_إعداد` | `pill_id.config.PillIDConfig` | دالة |
| `بيل_يد_إعداد_جلب_افتراضي_إعداد` | `pill_id.config.get_default_config` | دالة |
| `بيل_يد_بروفيديرس_أساس_أساس_فيسيون_بروفيدير` | `pill_id.providers.base.BaseVisionProvider` | دالة |
| `بيل_يد_بروفيديرس_أساس_أساس_فيسيون_بروفيدير_يكستراكت_فيتوريس` | `pill_id.providers.base.BaseVisionProvider.extract_features` | دالة |
| `بيل_يد_بروفيديرس_انثروبيك_بروفيدير_انثروبيك_فيسيون_بروفيدير` | `pill_id.providers.anthropic_provider.AnthropicVisionProvider` | دالة |
| `بيل_يد_بروفيديرس_انثروبيك_بروفيدير_انثروبيك_فيسيون_بروفيدير_يكستراكت_فيتوريس` | `pill_id.providers.anthropic_provider.AnthropicVisionProvider.extract_features` | دالة |
| `بيل_يد_بروفيديرس_وبيني_بروفيدير_افتح_AI_فيسيون_بروفيدير` | `pill_id.providers.openai_provider.OpenAIVisionProvider` | دالة |
| `بيل_يد_بروفيديرس_وبيني_بروفيدير_افتح_AI_فيسيون_بروفيدير_يكستراكت_فيتوريس` | `pill_id.providers.openai_provider.OpenAIVisionProvider.extract_features` | دالة |
| `بيل_يد_بريبروسيسينج_برومبت_بويلدير_بويلد_يكستراكتيون_برومبت` | `pill_id.preprocessing.prompt_builder.build_extraction_prompt` | دالة |
| `بيل_يد_بريبروسيسينج_يماج_وتيلس_بريبار_يماج` | `pill_id.preprocessing.image_utils.prepare_image` | دالة |
| `بيل_يد_بريبروسيسينج_يماج_وتيلس_ريسيز_يف_نيديد` | `pill_id.preprocessing.image_utils.resize_if_needed` | دالة |
| `بيل_يد_بريبروسيسينج_يماج_وتيلس_فاليدات_يماج` | `pill_id.preprocessing.image_utils.validate_image` | دالة |
| `بيل_يد_بريبروسيسينج_يماج_وتيلس_يماج_إلى_أساس_64` | `pill_id.preprocessing.image_utils.image_to_base64` | دالة |
| `بيل_يد_بريبروسيسينج_يماج_وتيلس_يماج_فاليداتيون_خطأ` | `pill_id.preprocessing.image_utils.ImageValidationError` | دالة |
| `بيل_يد_سافيتي_وارنينجس_جينيرات_وارنينجس` | `pill_id.safety.warnings.generate_warnings` | دالة |
| `بيل_يد_كنوليدج_بيل_داتاباس_جلب_داتاباس_إحصاءات` | `pill_id.knowledge.pill_database.get_database_stats` | دالة |
| `بيل_يد_كنوليدج_كولورس_شابيس_نورماليز_شاب` | `pill_id.knowledge.colors_shapes.normalize_shape` | دالة |
| `بيل_يد_كنوليدج_كولورس_شابيس_نورماليز_كولور` | `pill_id.knowledge.colors_shapes.normalize_color` | دالة |
| `بيل_يد_كنوليدج_يمبرينت_كوديس_مانوفاكتورير_باتيرن` | `pill_id.knowledge.imprint_codes.ManufacturerPattern` | دالة |
| `بيل_يد_كنوليدج_يمبرينت_كوديس_يدينتيفي_مانوفاكتورير` | `pill_id.knowledge.imprint_codes.identify_manufacturer` | دالة |
| `بيل_يد_ماتشينج_سكورير_كومبوت_كونفيدينك` | `pill_id.matching.scorer.compute_confidence` | دالة |
| `بيل_يد_ماتشينج_فيتور_ماتشير_فيتور_ماتشير` | `pill_id.matching.feature_matcher.FeatureMatcher` | دالة |
| `بيل_يد_ماتشينج_فيتور_ماتشير_فيتور_ماتشير_سيرتش_حسب_يمبرينت` | `pill_id.matching.feature_matcher.FeatureMatcher.search_by_imprint` | دالة |
| `بيل_يد_ماتشينج_فيتور_ماتشير_فيتور_ماتشير_طابق` | `pill_id.matching.feature_matcher.FeatureMatcher.match` | دالة |
| `بيل_يد_موديلس_بيل_داتاباس_ينتري` | `pill_id.models.PillDatabaseEntry` | دالة |
| `بيل_يد_موديلس_بيل_طابق` | `pill_id.models.PillMatch` | دالة |
| `بيل_يد_موديلس_بيل_نتيجة` | `pill_id.models.PillResult` | دالة |
| `بيل_يد_موديلس_يكستراكتيد_فيتوريس` | `pill_id.models.ExtractedFeatures` | دالة |
| `بيل_يد_يدينتيفير_بيل_يدينتيفير` | `pill_id.identifier.PillIdentifier` | دالة |
| `بيل_يد_يدينتيفير_بيل_يدينتيفير_يدينتيفي` | `pill_id.identifier.PillIdentifier.identify` | دالة |
| `بيل_يد_يدينتيفير_بيل_يدينتيفير_يدينتيفي_باتش` | `pill_id.identifier.PillIdentifier.identify_batch` | دالة |
| `بيل_يد_يدينتيفير_بيل_يدينتيفير_يدينتيفي_فروم_فيتوريس` | `pill_id.identifier.PillIdentifier.identify_from_features` | دالة |
| `بيل_يد_سافيتي_ديسكليمير` | `pill_id.safety.DISCLAIMER` | ثابت |
| `بيل_يد_سافيتي_وارنينجس_HIGH_كونفيدينك_ثريشولد` | `pill_id.safety.warnings.HIGH_CONFIDENCE_THRESHOLD` | ثابت |
| `بيل_يد_سافيتي_وارنينجس_LOW_كونفيدينك_ثريشولد` | `pill_id.safety.warnings.LOW_CONFIDENCE_THRESHOLD` | ثابت |
| `بيل_يد_سافيتي_وارنينجس_ديسكليمير` | `pill_id.safety.warnings.DISCLAIMER` | ثابت |
| `بيل_يد_سافيتي_وارنينجس_مولتيبل_HIGH_كونفيدينك_ثريشولد` | `pill_id.safety.warnings.MULTIPLE_HIGH_CONFIDENCE_THRESHOLD` | ثابت |
| `بيل_يد_ماتشينج_سكورير_ويغت_COLOR` | `pill_id.matching.scorer.WEIGHT_COLOR` | ثابت |
| `بيل_يد_ماتشينج_سكورير_ويغت_SHAPE` | `pill_id.matching.scorer.WEIGHT_SHAPE` | ثابت |
| `بيل_يد_ماتشينج_سكورير_ويغت_سكورينج_كوتينج` | `pill_id.matching.scorer.WEIGHT_SCORING_COATING` | ثابت |
| `بيل_يد_ماتشينج_سكورير_ويغت_مانوفاكتورير_CODE` | `pill_id.matching.scorer.WEIGHT_MANUFACTURER_CODE` | ثابت |
| `بيل_يد_ماتشينج_سكورير_ويغت_يمبرينت_EXACT` | `pill_id.matching.scorer.WEIGHT_IMPRINT_EXACT` | ثابت |
| `بيل_يد_ماتشينج_سكورير_ويغت_يمبرينت_بارتيال` | `pill_id.matching.scorer.WEIGHT_IMPRINT_PARTIAL` | ثابت |
| `بيل_يد_يدينتيفير_ديسكليمير` | `pill_id.identifier.DISCLAIMER` | ثابت |
