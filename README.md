# مكتبة icd_mappings للغة APL

مكتبة icdmappings للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `icdmappings`.

## التثبيت

```
عمار مكتبة تحميل icd_mappings
```

أو من داخل مشروعك:

```apl
استورد icdmappings
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `icdmappings`، فلازم تكون متسطبة:

```
pip install icd-mappings
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 52، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكدمابينجس_فاليداتورس_يكد_10_فاليداتور_ICD_10_فاليداتور` | `icdmappings.validators.icd10_validator.ICD10Validator` | دالة |
| `يكدمابينجس_فاليداتورس_يكد_10_فاليداتور_ICD_10_فاليداتور_فاليدات_بروسيدوريس` | `icdmappings.validators.icd10_validator.ICD10Validator.validate_procedures` | دالة |
| `يكدمابينجس_فاليداتورس_يكد_10_فاليداتور_ICD_10_فاليداتور_فاليدات_دياجنوستيكس` | `icdmappings.validators.icd10_validator.ICD10Validator.validate_diagnostics` | دالة |
| `يكدمابينجس_فاليداتورس_يكد_9_فاليداتور_ICD_9_فاليداتور` | `icdmappings.validators.icd9_validator.ICD9Validator` | دالة |
| `يكدمابينجس_فاليداتورس_يكد_9_فاليداتور_ICD_9_فاليداتور_فاليدات_بروسيدوريس` | `icdmappings.validators.icd9_validator.ICD9Validator.validate_procedures` | دالة |
| `يكدمابينجس_فاليداتورس_يكد_9_فاليداتور_ICD_9_فاليداتور_فاليدات_دياجنوستيكس` | `icdmappings.validators.icd9_validator.ICD9Validator.validate_diagnostics` | دالة |
| `يكدمابينجس_فاليداتورس_يكد_فاليداتور_ينتيرفاك_ICD_فاليداتور_ينتيرفاك` | `icdmappings.validators.icd_validator_interface.ICDValidatorInterface` | دالة |
| `يكدمابينجس_فاليداتورس_يكد_فاليداتور_ينتيرفاك_ICD_فاليداتور_ينتيرفاك_فاليدات_بروسيدوريس` | `icdmappings.validators.icd_validator_interface.ICDValidatorInterface.validate_procedures` | دالة |
| `يكدمابينجس_فاليداتورس_يكد_فاليداتور_ينتيرفاك_ICD_فاليداتور_ينتيرفاك_فاليدات_دياجنوستيكس` | `icdmappings.validators.icd_validator_interface.ICDValidatorInterface.validate_diagnostics` | دالة |
| `يكدمابينجس_مابيرس_مابير_ينتيرفاك_مابير_ينتيرفاك` | `icdmappings.mappers.mapper_interface.MapperInterface` | دالة |
| `يكدمابينجس_مابيرس_مابير_ينتيرفاك_مابير_ينتيرفاك_طبّق` | `icdmappings.mappers.mapper_interface.MapperInterface.map` | دالة |
| `يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_ICD_10_مدى` | `icdmappings.mappers.utils.icd10_lookup_utils.ICD10Range` | دالة |
| `يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_بارس_مدى_باوند` | `icdmappings.mappers.utils.icd10_lookup_utils.parse_range_bound` | دالة |
| `يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_بويلد_لوكوب_فروم_مدى_ديسكريبتيونس` | `icdmappings.mappers.utils.icd10_lookup_utils.build_lookup_from_range_descriptions` | دالة |
| `يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_طبّق_حسب_مدى_لوكوب` | `icdmappings.mappers.utils.icd10_lookup_utils.map_by_range_lookup` | دالة |
| `يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_ليتير_سبان` | `icdmappings.mappers.utils.icd10_lookup_utils.letter_span` | دالة |
| `يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_نورماليز_يكد_10_كود` | `icdmappings.mappers.utils.icd10_lookup_utils.normalize_icd10_code` | دالة |
| `يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_يكستراكت_كاتيجوري_رقم` | `icdmappings.mappers.utils.icd10_lookup_utils.extract_category_number` | دالة |
| `يكدمابينجس_مابيرس_يكد_10_إلى_بلوكس_ICD_10_إلى_بلوكس` | `icdmappings.mappers.icd10_to_blocks.ICD10toBlocks` | دالة |
| `يكدمابينجس_مابيرس_يكد_10_إلى_بلوكس_ICD_10_إلى_بلوكس_طبّق` | `icdmappings.mappers.icd10_to_blocks.ICD10toBlocks.map` | دالة |
| `يكدمابينجس_مابيرس_يكد_10_إلى_تشابتيرس_ICD_10_إلى_تشابتيرس` | `icdmappings.mappers.icd10_to_chapters.ICD10toChapters` | دالة |
| `يكدمابينجس_مابيرس_يكد_10_إلى_تشابتيرس_ICD_10_إلى_تشابتيرس_طبّق` | `icdmappings.mappers.icd10_to_chapters.ICD10toChapters.map` | دالة |
| `يكدمابينجس_مابيرس_يكد_10_إلى_ك_سوبكاتيجوري_ICD_10_إلى_CCC_سوبكاتيجوري` | `icdmappings.mappers.icd10_to_ccc_subcategory.ICD10toCCCSubcategory` | دالة |
| `يكدمابينجس_مابيرس_يكد_10_إلى_ك_سوبكاتيجوري_ICD_10_إلى_CCC_سوبكاتيجوري_طبّق` | `icdmappings.mappers.icd10_to_ccc_subcategory.ICD10toCCCSubcategory.map` | دالة |
| `يكدمابينجس_مابيرس_يكد_10_إلى_ك_كاتيجوري_ICD_10_إلى_CCC_كاتيجوري` | `icdmappings.mappers.icd10_to_ccc_category.ICD10toCCCCategory` | دالة |
| `يكدمابينجس_مابيرس_يكد_10_إلى_ك_كاتيجوري_ICD_10_إلى_CCC_كاتيجوري_طبّق` | `icdmappings.mappers.icd10_to_ccc_category.ICD10toCCCCategory.map` | دالة |
| `يكدمابينجس_مابيرس_يكد_10_إلى_كسر_ICD_10_إلى_CCSR` | `icdmappings.mappers.icd10_to_ccsr.ICD10toCCSR` | دالة |
| `يكدمابينجس_مابيرس_يكد_10_إلى_كسر_ICD_10_إلى_CCSR_طبّق` | `icdmappings.mappers.icd10_to_ccsr.ICD10toCCSR.map` | دالة |
| `يكدمابينجس_مابيرس_يكد_10_إلى_كسير_ICD_10_إلى_CCIR` | `icdmappings.mappers.icd10_to_ccir.ICD10toCCIR` | دالة |
| `يكدمابينجس_مابيرس_يكد_10_إلى_كسير_ICD_10_إلى_CCIR_طبّق` | `icdmappings.mappers.icd10_to_ccir.ICD10toCCIR.map` | دالة |
| `يكدمابينجس_مابيرس_يكد_10_إلى_يكد_9_ICD_10_إلى_ICD_9` | `icdmappings.mappers.icd10_to_icd9.ICD10toICD9` | دالة |
| `يكدمابينجس_مابيرس_يكد_10_إلى_يكد_9_ICD_10_إلى_ICD_9_طبّق` | `icdmappings.mappers.icd10_to_icd9.ICD10toICD9.map` | دالة |
| `يكدمابينجس_مابيرس_يكد_9_إلى_تشابتيرس_ICD_9_إلى_تشابتيرس` | `icdmappings.mappers.icd9_to_chapters.ICD9toChapters` | دالة |
| `يكدمابينجس_مابيرس_يكد_9_إلى_تشابتيرس_ICD_9_إلى_تشابتيرس_طبّق` | `icdmappings.mappers.icd9_to_chapters.ICD9toChapters.map` | دالة |
| `يكدمابينجس_مابيرس_يكد_9_إلى_ك_سوبكاتيجوري_ICD_9_إلى_CCC_سوبكاتيجوري` | `icdmappings.mappers.icd9_to_ccc_subcategory.ICD9toCCCSubcategory` | دالة |
| `يكدمابينجس_مابيرس_يكد_9_إلى_ك_سوبكاتيجوري_ICD_9_إلى_CCC_سوبكاتيجوري_طبّق` | `icdmappings.mappers.icd9_to_ccc_subcategory.ICD9toCCCSubcategory.map` | دالة |
| `يكدمابينجس_مابيرس_يكد_9_إلى_ك_كاتيجوري_ICD_9_إلى_CCC_كاتيجوري` | `icdmappings.mappers.icd9_to_ccc_category.ICD9toCCCCategory` | دالة |
| `يكدمابينجس_مابيرس_يكد_9_إلى_ك_كاتيجوري_ICD_9_إلى_CCC_كاتيجوري_طبّق` | `icdmappings.mappers.icd9_to_ccc_category.ICD9toCCCCategory.map` | دالة |
| `يكدمابينجس_مابيرس_يكد_9_إلى_كس_ICD_9_إلى_CCS` | `icdmappings.mappers.icd9_to_ccs.ICD9toCCS` | دالة |
| `يكدمابينجس_مابيرس_يكد_9_إلى_كس_ICD_9_إلى_CCS_طبّق` | `icdmappings.mappers.icd9_to_ccs.ICD9toCCS.map` | دالة |
| `يكدمابينجس_مابيرس_يكد_9_إلى_كسي_ICD_9_إلى_CCI` | `icdmappings.mappers.icd9_to_cci.ICD9toCCI` | دالة |
| `يكدمابينجس_مابيرس_يكد_9_إلى_كسي_ICD_9_إلى_CCI_طبّق` | `icdmappings.mappers.icd9_to_cci.ICD9toCCI.map` | دالة |
| `يكدمابينجس_مابيرس_يكد_9_إلى_يكد_10_ICD_9_إلى_ICD_10` | `icdmappings.mappers.icd9_to_icd10.ICD9toICD10` | دالة |
| `يكدمابينجس_مابيرس_يكد_9_إلى_يكد_10_ICD_9_إلى_ICD_10_طبّق` | `icdmappings.mappers.icd9_to_icd10.ICD9toICD10.map` | دالة |
| `يكدمابينجس_يكدمابينجس_فاليداتور` | `icdmappings.icdmappings.Validator` | دالة |
| `يكدمابينجس_يكدمابينجس_فاليداتور_شو_فاليداتورس` | `icdmappings.icdmappings.Validator.show_validators` | دالة |
| `يكدمابينجس_يكدمابينجس_فاليداتور_فاليدات` | `icdmappings.icdmappings.Validator.validate` | دالة |
| `يكدمابينجس_يكدمابينجس_مابير` | `icdmappings.icdmappings.Mapper` | دالة |
| `يكدمابينجس_يكدمابينجس_مابير_شو_مابيرس` | `icdmappings.icdmappings.Mapper.show_mappers` | دالة |
| `يكدمابينجس_يكدمابينجس_مابير_طبّق` | `icdmappings.icdmappings.Mapper.map` | دالة |
| `يكدمابينجس_يكدمابينجس_مابير_فاليدات_بروسيدوريس` | `icdmappings.icdmappings.Mapper.validate_procedures` | دالة |
| `يكدمابينجس_يكدمابينجس_مابير_فاليدات_دياجنوستيكس` | `icdmappings.icdmappings.Mapper.validate_diagnostics` | دالة |
