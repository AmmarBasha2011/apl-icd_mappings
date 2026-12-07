"""مولّد تلقائياً — مكتبة icd_mappings لـ APL.

مكتبة icdmappings للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية icdmappings، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ICD_MAPPINGS_FUNCS = {
    "يكدمابينجس_فاليداتورس_يكد_10_فاليداتور_ICD_10_فاليداتور": "icdmappings.validators.icd10_validator.ICD10Validator",
    "يكدمابينجس_فاليداتورس_يكد_10_فاليداتور_ICD_10_فاليداتور_فاليدات_بروسيدوريس": "icdmappings.validators.icd10_validator.ICD10Validator.validate_procedures",
    "يكدمابينجس_فاليداتورس_يكد_10_فاليداتور_ICD_10_فاليداتور_فاليدات_دياجنوستيكس": "icdmappings.validators.icd10_validator.ICD10Validator.validate_diagnostics",
    "يكدمابينجس_فاليداتورس_يكد_9_فاليداتور_ICD_9_فاليداتور": "icdmappings.validators.icd9_validator.ICD9Validator",
    "يكدمابينجس_فاليداتورس_يكد_9_فاليداتور_ICD_9_فاليداتور_فاليدات_بروسيدوريس": "icdmappings.validators.icd9_validator.ICD9Validator.validate_procedures",
    "يكدمابينجس_فاليداتورس_يكد_9_فاليداتور_ICD_9_فاليداتور_فاليدات_دياجنوستيكس": "icdmappings.validators.icd9_validator.ICD9Validator.validate_diagnostics",
    "يكدمابينجس_فاليداتورس_يكد_فاليداتور_ينتيرفاك_ICD_فاليداتور_ينتيرفاك": "icdmappings.validators.icd_validator_interface.ICDValidatorInterface",
    "يكدمابينجس_فاليداتورس_يكد_فاليداتور_ينتيرفاك_ICD_فاليداتور_ينتيرفاك_فاليدات_بروسيدوريس": "icdmappings.validators.icd_validator_interface.ICDValidatorInterface.validate_procedures",
    "يكدمابينجس_فاليداتورس_يكد_فاليداتور_ينتيرفاك_ICD_فاليداتور_ينتيرفاك_فاليدات_دياجنوستيكس": "icdmappings.validators.icd_validator_interface.ICDValidatorInterface.validate_diagnostics",
    "يكدمابينجس_مابيرس_مابير_ينتيرفاك_مابير_ينتيرفاك": "icdmappings.mappers.mapper_interface.MapperInterface",
    "يكدمابينجس_مابيرس_مابير_ينتيرفاك_مابير_ينتيرفاك_طبّق": "icdmappings.mappers.mapper_interface.MapperInterface.map",
    "يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_ICD_10_مدى": "icdmappings.mappers.utils.icd10_lookup_utils.ICD10Range",
    "يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_بارس_مدى_باوند": "icdmappings.mappers.utils.icd10_lookup_utils.parse_range_bound",
    "يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_بويلد_لوكوب_فروم_مدى_ديسكريبتيونس": "icdmappings.mappers.utils.icd10_lookup_utils.build_lookup_from_range_descriptions",
    "يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_طبّق_حسب_مدى_لوكوب": "icdmappings.mappers.utils.icd10_lookup_utils.map_by_range_lookup",
    "يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_ليتير_سبان": "icdmappings.mappers.utils.icd10_lookup_utils.letter_span",
    "يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_نورماليز_يكد_10_كود": "icdmappings.mappers.utils.icd10_lookup_utils.normalize_icd10_code",
    "يكدمابينجس_مابيرس_وتيلس_يكد_10_لوكوب_وتيلس_يكستراكت_كاتيجوري_رقم": "icdmappings.mappers.utils.icd10_lookup_utils.extract_category_number",
    "يكدمابينجس_مابيرس_يكد_10_إلى_بلوكس_ICD_10_إلى_بلوكس": "icdmappings.mappers.icd10_to_blocks.ICD10toBlocks",
    "يكدمابينجس_مابيرس_يكد_10_إلى_بلوكس_ICD_10_إلى_بلوكس_طبّق": "icdmappings.mappers.icd10_to_blocks.ICD10toBlocks.map",
    "يكدمابينجس_مابيرس_يكد_10_إلى_تشابتيرس_ICD_10_إلى_تشابتيرس": "icdmappings.mappers.icd10_to_chapters.ICD10toChapters",
    "يكدمابينجس_مابيرس_يكد_10_إلى_تشابتيرس_ICD_10_إلى_تشابتيرس_طبّق": "icdmappings.mappers.icd10_to_chapters.ICD10toChapters.map",
    "يكدمابينجس_مابيرس_يكد_10_إلى_ك_سوبكاتيجوري_ICD_10_إلى_CCC_سوبكاتيجوري": "icdmappings.mappers.icd10_to_ccc_subcategory.ICD10toCCCSubcategory",
    "يكدمابينجس_مابيرس_يكد_10_إلى_ك_سوبكاتيجوري_ICD_10_إلى_CCC_سوبكاتيجوري_طبّق": "icdmappings.mappers.icd10_to_ccc_subcategory.ICD10toCCCSubcategory.map",
    "يكدمابينجس_مابيرس_يكد_10_إلى_ك_كاتيجوري_ICD_10_إلى_CCC_كاتيجوري": "icdmappings.mappers.icd10_to_ccc_category.ICD10toCCCCategory",
    "يكدمابينجس_مابيرس_يكد_10_إلى_ك_كاتيجوري_ICD_10_إلى_CCC_كاتيجوري_طبّق": "icdmappings.mappers.icd10_to_ccc_category.ICD10toCCCCategory.map",
    "يكدمابينجس_مابيرس_يكد_10_إلى_كسر_ICD_10_إلى_CCSR": "icdmappings.mappers.icd10_to_ccsr.ICD10toCCSR",
    "يكدمابينجس_مابيرس_يكد_10_إلى_كسر_ICD_10_إلى_CCSR_طبّق": "icdmappings.mappers.icd10_to_ccsr.ICD10toCCSR.map",
    "يكدمابينجس_مابيرس_يكد_10_إلى_كسير_ICD_10_إلى_CCIR": "icdmappings.mappers.icd10_to_ccir.ICD10toCCIR",
    "يكدمابينجس_مابيرس_يكد_10_إلى_كسير_ICD_10_إلى_CCIR_طبّق": "icdmappings.mappers.icd10_to_ccir.ICD10toCCIR.map",
    "يكدمابينجس_مابيرس_يكد_10_إلى_يكد_9_ICD_10_إلى_ICD_9": "icdmappings.mappers.icd10_to_icd9.ICD10toICD9",
    "يكدمابينجس_مابيرس_يكد_10_إلى_يكد_9_ICD_10_إلى_ICD_9_طبّق": "icdmappings.mappers.icd10_to_icd9.ICD10toICD9.map",
    "يكدمابينجس_مابيرس_يكد_9_إلى_تشابتيرس_ICD_9_إلى_تشابتيرس": "icdmappings.mappers.icd9_to_chapters.ICD9toChapters",
    "يكدمابينجس_مابيرس_يكد_9_إلى_تشابتيرس_ICD_9_إلى_تشابتيرس_طبّق": "icdmappings.mappers.icd9_to_chapters.ICD9toChapters.map",
    "يكدمابينجس_مابيرس_يكد_9_إلى_ك_سوبكاتيجوري_ICD_9_إلى_CCC_سوبكاتيجوري": "icdmappings.mappers.icd9_to_ccc_subcategory.ICD9toCCCSubcategory",
    "يكدمابينجس_مابيرس_يكد_9_إلى_ك_سوبكاتيجوري_ICD_9_إلى_CCC_سوبكاتيجوري_طبّق": "icdmappings.mappers.icd9_to_ccc_subcategory.ICD9toCCCSubcategory.map",
    "يكدمابينجس_مابيرس_يكد_9_إلى_ك_كاتيجوري_ICD_9_إلى_CCC_كاتيجوري": "icdmappings.mappers.icd9_to_ccc_category.ICD9toCCCCategory",
    "يكدمابينجس_مابيرس_يكد_9_إلى_ك_كاتيجوري_ICD_9_إلى_CCC_كاتيجوري_طبّق": "icdmappings.mappers.icd9_to_ccc_category.ICD9toCCCCategory.map",
    "يكدمابينجس_مابيرس_يكد_9_إلى_كس_ICD_9_إلى_CCS": "icdmappings.mappers.icd9_to_ccs.ICD9toCCS",
    "يكدمابينجس_مابيرس_يكد_9_إلى_كس_ICD_9_إلى_CCS_طبّق": "icdmappings.mappers.icd9_to_ccs.ICD9toCCS.map",
    "يكدمابينجس_مابيرس_يكد_9_إلى_كسي_ICD_9_إلى_CCI": "icdmappings.mappers.icd9_to_cci.ICD9toCCI",
    "يكدمابينجس_مابيرس_يكد_9_إلى_كسي_ICD_9_إلى_CCI_طبّق": "icdmappings.mappers.icd9_to_cci.ICD9toCCI.map",
    "يكدمابينجس_مابيرس_يكد_9_إلى_يكد_10_ICD_9_إلى_ICD_10": "icdmappings.mappers.icd9_to_icd10.ICD9toICD10",
    "يكدمابينجس_مابيرس_يكد_9_إلى_يكد_10_ICD_9_إلى_ICD_10_طبّق": "icdmappings.mappers.icd9_to_icd10.ICD9toICD10.map",
    "يكدمابينجس_يكدمابينجس_فاليداتور": "icdmappings.icdmappings.Validator",
    "يكدمابينجس_يكدمابينجس_فاليداتور_شو_فاليداتورس": "icdmappings.icdmappings.Validator.show_validators",
    "يكدمابينجس_يكدمابينجس_فاليداتور_فاليدات": "icdmappings.icdmappings.Validator.validate",
    "يكدمابينجس_يكدمابينجس_مابير": "icdmappings.icdmappings.Mapper",
    "يكدمابينجس_يكدمابينجس_مابير_شو_مابيرس": "icdmappings.icdmappings.Mapper.show_mappers",
    "يكدمابينجس_يكدمابينجس_مابير_طبّق": "icdmappings.icdmappings.Mapper.map",
    "يكدمابينجس_يكدمابينجس_مابير_فاليدات_بروسيدوريس": "icdmappings.icdmappings.Mapper.validate_procedures",
    "يكدمابينجس_يكدمابينجس_مابير_فاليدات_دياجنوستيكس": "icdmappings.icdmappings.Mapper.validate_diagnostics",
}

ICD_MAPPINGS_CONSTS = {
}

IMPORT_MODULES = ['icdmappings', 'icdmappings.icdmappings', 'icdmappings.mappers.icd10_to_blocks', 'icdmappings.mappers.icd10_to_ccc_category', 'icdmappings.mappers.icd10_to_ccc_subcategory', 'icdmappings.mappers.icd10_to_ccir', 'icdmappings.mappers.icd10_to_ccsr', 'icdmappings.mappers.icd10_to_chapters', 'icdmappings.mappers.icd10_to_icd9', 'icdmappings.mappers.icd9_to_ccc_category', 'icdmappings.mappers.icd9_to_ccc_subcategory', 'icdmappings.mappers.icd9_to_cci', 'icdmappings.mappers.icd9_to_ccs', 'icdmappings.mappers.icd9_to_chapters', 'icdmappings.mappers.icd9_to_icd10', 'icdmappings.mappers.mapper_interface', 'icdmappings.mappers.utils.icd10_lookup_utils', 'icdmappings.validators.icd10_validator', 'icdmappings.validators.icd9_validator', 'icdmappings.validators.icd_validator_interface']
IMPORT_CHECK = r"(?<![\w.])(?:icdmappings)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ICD_MAPPINGS_HELP = [
    "# icd_mappings - مكتبة icdmappings للغة APL",
]

_ICD_MAPPINGS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _icd_mappings_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ICD_MAPPINGS_CONSTS:
        return ICD_MAPPINGS_CONSTS[word]
    if word in ICD_MAPPINGS_FUNCS:
        return ICD_MAPPINGS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ICD_MAPPINGS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ICD_MAPPINGS_TOKEN.sub(_icd_mappings_replace, text)
