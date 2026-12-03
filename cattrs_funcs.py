"""مولّد تلقائياً — مكتبة cattrs لـ APL.

تحويل الكائنات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cattrs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CATTRS_FUNCS = {
    "كاتس_بريكونف_بيامل_بيامل_كونفيرتير": "cattrs.preconf.pyyaml.PyyamlConverter",
    "كاتس_بريكونف_بيامل_بيامل_كونفيرتير_دومبس": "cattrs.preconf.pyyaml.PyyamlConverter.dumps",
    "كاتس_بريكونف_بيامل_بيامل_كونفيرتير_لودس": "cattrs.preconf.pyyaml.PyyamlConverter.loads",
    "كاتس_بريكونف_بيامل_كونفيجور_كونفيرتير": "cattrs.preconf.pyyaml.configure_converter",
    "كاتس_بريكونف_بيامل_ماك_كونفيرتير": "cattrs.preconf.pyyaml.make_converter",
    "كاتس_بريكونف_توملكيت_توملكيت_كونفيرتير": "cattrs.preconf.tomlkit.TomlkitConverter",
    "كاتس_بريكونف_توملكيت_توملكيت_كونفيرتير_دومبس": "cattrs.preconf.tomlkit.TomlkitConverter.dumps",
    "كاتس_بريكونف_توملكيت_توملكيت_كونفيرتير_لودس": "cattrs.preconf.tomlkit.TomlkitConverter.loads",
    "كاتس_بريكونف_توملكيت_كونفيجور_كونفيرتير": "cattrs.preconf.tomlkit.configure_converter",
    "كاتس_بريكونف_توملكيت_ماك_كونفيرتير": "cattrs.preconf.tomlkit.make_converter",
    "كاتس_بريكونف_جسون_جسون_كونفيرتير": "cattrs.preconf.json.JsonConverter",
    "كاتس_بريكونف_جسون_جسون_كونفيرتير_دومبس": "cattrs.preconf.json.JsonConverter.dumps",
    "كاتس_بريكونف_جسون_جسون_كونفيرتير_لودس": "cattrs.preconf.json.JsonConverter.loads",
    "كاتس_بريكونف_جسون_كونفيجور_كونفيرتير": "cattrs.preconf.json.configure_converter",
    "كاتس_بريكونف_جسون_ماك_كونفيرتير": "cattrs.preconf.json.make_converter",
    "كاتس_بريكونف_فاليدات_تاريخ_ووقت": "cattrs.preconf.validate_datetime",
    "كاتس_بريكونف_مسجباك_كونفيجور_كونفيرتير": "cattrs.preconf.msgpack.configure_converter",
    "كاتس_بريكونف_مسجباك_ماك_كونفيرتير": "cattrs.preconf.msgpack.make_converter",
    "كاتس_بريكونف_مسجباك_مسجباك_كونفيرتير": "cattrs.preconf.msgpack.MsgpackConverter",
    "كاتس_بريكونف_مسجباك_مسجباك_كونفيرتير_دومبس": "cattrs.preconf.msgpack.MsgpackConverter.dumps",
    "كاتس_بريكونف_مسجباك_مسجباك_كونفيرتير_لودس": "cattrs.preconf.msgpack.MsgpackConverter.loads",
    "كاتس_جين_تيبيديكتس_جلب_انوتس": "cattrs.gen.typeddicts.get_annots",
    "كاتس_جين_تيبيديكتس_ماك_قاموس_ستروكتور_فن": "cattrs.gen.typeddicts.make_dict_structure_fn",
    "كاتس_جين_تيبيديكتس_ماك_قاموس_ونستروكتور_فن": "cattrs.gen.typeddicts.make_dict_unstructure_fn",
    "كاتس_جين_ماك_قاموس_ستروكتور_فن": "cattrs.gen.make_dict_structure_fn",
    "كاتس_جين_ماك_قاموس_ونستروكتور_فن": "cattrs.gen.make_dict_unstructure_fn",
    "كاتس_جين_ماك_هيتيرو_صف_ونستروكتور_فن": "cattrs.gen.make_hetero_tuple_unstructure_fn",
    "كاتس_جين_وفيريد": "cattrs.gen.override",
    "كاتس_ديسباتش_فونكتيون_ديسباتش": "cattrs.dispatch.FunctionDispatch",
    "كاتس_ديسباتش_فونكتيون_ديسباتش_انسخ_إلى": "cattrs.dispatch.FunctionDispatch.copy_to",
    "كاتس_ديسباتش_فونكتيون_ديسباتش_جلب_نوم_فنس": "cattrs.dispatch.FunctionDispatch.get_num_fns",
    "كاتس_ديسباتش_فونكتيون_ديسباتش_ديسباتش": "cattrs.dispatch.FunctionDispatch.dispatch",
    "كاتس_ديسباتش_فونكتيون_ديسباتش_ريجيستير": "cattrs.dispatch.FunctionDispatch.register",
    "كاتس_ديسباتش_مولتي_ستراتيجي_ديسباتش": "cattrs.dispatch.MultiStrategyDispatch",
    "كاتس_ديسباتش_مولتي_ستراتيجي_ديسباتش_امسح_ديريكت": "cattrs.dispatch.MultiStrategyDispatch.clear_direct",
    "كاتس_ديسباتش_مولتي_ستراتيجي_ديسباتش_امسح_ذاكرة_مؤقتة": "cattrs.dispatch.MultiStrategyDispatch.clear_cache",
    "كاتس_ديسباتش_مولتي_ستراتيجي_ديسباتش_انسخ_إلى": "cattrs.dispatch.MultiStrategyDispatch.copy_to",
    "كاتس_ديسباتش_مولتي_ستراتيجي_ديسباتش_جلب_نوم_فنس": "cattrs.dispatch.MultiStrategyDispatch.get_num_fns",
    "كاتس_ديسباتش_مولتي_ستراتيجي_ديسباتش_ريجيستير_فونك_قائمة": "cattrs.dispatch.MultiStrategyDispatch.register_func_list",
    "كاتس_ديسباتش_مولتي_ستراتيجي_ديسباتش_ريجيستير_كلس_قائمة": "cattrs.dispatch.MultiStrategyDispatch.register_cls_list",
    "كاتس_ف_ترانسفورم_خطأ": "cattrs.v.transform_error",
    "كاتس_ف_فورمات_استثناء": "cattrs.v.format_exception",
    "كاتس_كونفيرتيرس_أساس_كونفيرتير": "cattrs.converters.BaseConverter",
    "كاتس_كونفيرتيرس_أساس_كونفيرتير_انسخ": "cattrs.converters.BaseConverter.copy",
    "كاتس_كونفيرتيرس_أساس_كونفيرتير_ريجيستير_ستروكتور_هوك": "cattrs.converters.BaseConverter.register_structure_hook",
    "كاتس_كونفيرتيرس_أساس_كونفيرتير_ريجيستير_ستروكتور_هوك_فاكتوري": "cattrs.converters.BaseConverter.register_structure_hook_factory",
    "كاتس_كونفيرتيرس_أساس_كونفيرتير_ريجيستير_ستروكتور_هوك_فونك": "cattrs.converters.BaseConverter.register_structure_hook_func",
    "كاتس_كونفيرتيرس_أساس_كونفيرتير_ريجيستير_ونستروكتور_هوك": "cattrs.converters.BaseConverter.register_unstructure_hook",
    "كاتس_كونفيرتيرس_أساس_كونفيرتير_ريجيستير_ونستروكتور_هوك_فاكتوري": "cattrs.converters.BaseConverter.register_unstructure_hook_factory",
    "كاتس_كونفيرتيرس_أساس_كونفيرتير_ريجيستير_ونستروكتور_هوك_فونك": "cattrs.converters.BaseConverter.register_unstructure_hook_func",
    "كاتس_كونفيرتيرس_أساس_كونفيرتير_ستروكتور": "cattrs.converters.BaseConverter.structure",
    "كاتس_كونفيرتيرس_أساس_كونفيرتير_ستروكتور_اترس_فرومتوبل": "cattrs.converters.BaseConverter.structure_attrs_fromtuple",
    "كاتس_كونفيرتيرس_أساس_كونفيرتير_ستروكتور_اترس_فرومديكت": "cattrs.converters.BaseConverter.structure_attrs_fromdict",
    "كاتس_كونفيرتيرس_أساس_كونفيرتير_ونستروكتور": "cattrs.converters.BaseConverter.unstructure",
    "كاتس_كونفيرتيرس_أساس_كونفيرتير_ونستروكتور_اترس_استوبل": "cattrs.converters.BaseConverter.unstructure_attrs_astuple",
    "كاتس_كونفيرتيرس_أساس_كونفيرتير_ونستروكتور_اترس_اسديكت": "cattrs.converters.BaseConverter.unstructure_attrs_asdict",
    "كاتس_كونفيرتيرس_كونفيرتير": "cattrs.converters.Converter",
    "كاتس_كونفيرتيرس_كونفيرتير_انسخ": "cattrs.converters.Converter.copy",
    "كاتس_كونفيرتيرس_كونفيرتير_جلب_ستروكتور_نيوتيب": "cattrs.converters.Converter.get_structure_newtype",
    "كاتس_كونفيرتيرس_كونفيرتير_جين_ستروكتور_اترس_فرومديكت": "cattrs.converters.Converter.gen_structure_attrs_fromdict",
    "كاتس_كونفيرتيرس_كونفيرتير_جين_ستروكتور_انوتاتيد": "cattrs.converters.Converter.gen_structure_annotated",
    "كاتس_كونفيرتيرس_كونفيرتير_جين_ستروكتور_تيبيديكت": "cattrs.converters.Converter.gen_structure_typeddict",
    "كاتس_كونفيرتيرس_كونفيرتير_جين_ستروكتور_كاونتير": "cattrs.converters.Converter.gen_structure_counter",
    "كاتس_كونفيرتيرس_كونفيرتير_جين_ستروكتور_مابينج": "cattrs.converters.Converter.gen_structure_mapping",
    "كاتس_كونفيرتيرس_كونفيرتير_جين_ونستروكتور_اترس_فرومديكت": "cattrs.converters.Converter.gen_unstructure_attrs_fromdict",
    "كاتس_كونفيرتيرس_كونفيرتير_جين_ونستروكتور_انوتاتيد": "cattrs.converters.Converter.gen_unstructure_annotated",
    "كاتس_كونفيرتيرس_كونفيرتير_جين_ونستروكتور_تيبيديكت": "cattrs.converters.Converter.gen_unstructure_typeddict",
    "كاتس_كونفيرتيرس_كونفيرتير_جين_ونستروكتور_مابينج": "cattrs.converters.Converter.gen_unstructure_mapping",
    "كاتس_كونفيرتيرس_كونفيرتير_جين_ونستروكتور_هيتيرو_صف": "cattrs.converters.Converter.gen_unstructure_hetero_tuple",
    "كاتس_كونفيرتيرس_كونفيرتير_جين_ونستروكتور_يتيرابل": "cattrs.converters.Converter.gen_unstructure_iterable",
    "كاتس_كونفيرتيرس_كونفيرتير_ريجيستير_ستروكتور_هوك_فاكتوري": "cattrs.converters.Converter.register_structure_hook_factory",
    "كاتس_كونفيرتيرس_كونفيرتير_ريجيستير_ونستروكتور_هوك_فاكتوري": "cattrs.converters.Converter.register_unstructure_hook_factory",
    "كاتس_كونفيرتيرس_ونستروكتور_ستراتيجي": "cattrs.converters.UnstructureStrategy",
    "كاتس_يرورس_أساس_فاليداتيون_خطأ": "cattrs.errors.BaseValidationError",
    "كاتس_يرورس_أساس_فاليداتيون_خطأ_ديريف": "cattrs.errors.BaseValidationError.derive",
    "كاتس_يرورس_اتريبوت_فاليداتيون_نوت": "cattrs.errors.AttributeValidationNote",
    "كاتس_يرورس_ستروكتور_هاندلير_نوت_فاوند_خطأ": "cattrs.errors.StructureHandlerNotFoundError",
    "كاتس_يرورس_فوربيدين_يكسترا_مفاتيح_خطأ": "cattrs.errors.ForbiddenExtraKeysError",
    "كاتس_يرورس_كلاس_فاليداتيون_خطأ": "cattrs.errors.ClassValidationError",
    "كاتس_يرورس_كلاس_فاليداتيون_خطأ_جمّع_يكسيبتيونس": "cattrs.errors.ClassValidationError.group_exceptions",
    "كاتس_يرورس_يتيرابل_فاليداتيون_خطأ": "cattrs.errors.IterableValidationError",
    "كاتس_يرورس_يتيرابل_فاليداتيون_خطأ_جمّع_يكسيبتيونس": "cattrs.errors.IterableValidationError.group_exceptions",
    "كاتس_يرورس_يتيرابل_فاليداتيون_نوت": "cattrs.errors.IterableValidationNote",
}

CATTRS_CONSTS = {
    "كاتس_جين_TYPE_تشيكينج": "cattrs.gen.TYPE_CHECKING",
    "كاتس_جين_تيبيديكتس_TYPE_تشيكينج": "cattrs.gen.typeddicts.TYPE_CHECKING",
}

IMPORT_MODULES = ['cattrs', 'cattrs.cols', 'cattrs.converters', 'cattrs.disambiguators', 'cattrs.dispatch', 'cattrs.enums', 'cattrs.errors', 'cattrs.fns', 'cattrs.gen', 'cattrs.gen.typeddicts', 'cattrs.literals', 'cattrs.preconf', 'cattrs.preconf.json', 'cattrs.preconf.msgpack', 'cattrs.preconf.orjson', 'cattrs.preconf.pyyaml', 'cattrs.preconf.tomlkit', 'cattrs.preconf.tomllib', 'cattrs.preconf.ujson', 'cattrs.subclasses', 'cattrs.typealiases', 'cattrs.types', 'cattrs.v']
IMPORT_CHECK = r"(?<![\w.])(?:cattrs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CATTRS_HELP = [
    "# cattrs - تحويل الكائنات",
]

_CATTRS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cattrs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CATTRS_CONSTS:
        return CATTRS_CONSTS[word]
    if word in CATTRS_FUNCS:
        return CATTRS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CATTRS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CATTRS_TOKEN.sub(_cattrs_replace, text)
