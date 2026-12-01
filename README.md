# مكتبة cattrs للغة APL

تحويل الكائنات. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cattrs`.

## التثبيت

```
عمار مكتبة تحميل cattrs
```

أو من داخل مشروعك:

```apl
استورد cattrs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cattrs`، فلازم تكون متسطبة:

```
pip install cattrs
```

## الكلمات اللي بتضيفها

**145 عنصراً عربياً** (الدوال: 138، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاتس_أنواع_سيمبل_ستروكتور_هوك` | `cattrs.types.SimpleStructureHook` | دالة |
| `كاتس_بريكونف_بيامل_بيامل_كونفيرتير` | `cattrs.preconf.pyyaml.PyyamlConverter` | دالة |
| `كاتس_بريكونف_بيامل_بيامل_كونفيرتير_دومبس` | `cattrs.preconf.pyyaml.PyyamlConverter.dumps` | دالة |
| `كاتس_بريكونف_بيامل_بيامل_كونفيرتير_لودس` | `cattrs.preconf.pyyaml.PyyamlConverter.loads` | دالة |
| `كاتس_بريكونف_بيامل_فاليدات_تاريخ` | `cattrs.preconf.pyyaml.validate_date` | دالة |
| `كاتس_بريكونف_بيامل_كونفيجور_كونفيرتير` | `cattrs.preconf.pyyaml.configure_converter` | دالة |
| `كاتس_بريكونف_بيامل_ماك_كونفيرتير` | `cattrs.preconf.pyyaml.make_converter` | دالة |
| `كاتس_بريكونف_توملكيت_توملكيت_كونفيرتير` | `cattrs.preconf.tomlkit.TomlkitConverter` | دالة |
| `كاتس_بريكونف_توملكيت_توملكيت_كونفيرتير_دومبس` | `cattrs.preconf.tomlkit.TomlkitConverter.dumps` | دالة |
| `كاتس_بريكونف_توملكيت_توملكيت_كونفيرتير_لودس` | `cattrs.preconf.tomlkit.TomlkitConverter.loads` | دالة |
| `كاتس_بريكونف_توملكيت_كونفيجور_كونفيرتير` | `cattrs.preconf.tomlkit.configure_converter` | دالة |
| `كاتس_بريكونف_توملكيت_ماك_كونفيرتير` | `cattrs.preconf.tomlkit.make_converter` | دالة |
| `كاتس_بريكونف_تومليب_تومليب_كونفيرتير` | `cattrs.preconf.tomllib.TomllibConverter` | دالة |
| `كاتس_بريكونف_تومليب_تومليب_كونفيرتير_دومبس` | `cattrs.preconf.tomllib.TomllibConverter.dumps` | دالة |
| `كاتس_بريكونف_تومليب_تومليب_كونفيرتير_لودس` | `cattrs.preconf.tomllib.TomllibConverter.loads` | دالة |
| `كاتس_بريكونف_تومليب_كونفيجور_كونفيرتير` | `cattrs.preconf.tomllib.configure_converter` | دالة |
| `كاتس_بريكونف_تومليب_ماك_كونفيرتير` | `cattrs.preconf.tomllib.make_converter` | دالة |
| `كاتس_بريكونف_جسون_جسون_كونفيرتير` | `cattrs.preconf.json.JsonConverter` | دالة |
| `كاتس_بريكونف_جسون_جسون_كونفيرتير_دومبس` | `cattrs.preconf.json.JsonConverter.dumps` | دالة |
| `كاتس_بريكونف_جسون_جسون_كونفيرتير_لودس` | `cattrs.preconf.json.JsonConverter.loads` | دالة |
| `كاتس_بريكونف_جسون_كونفيجور_كونفيرتير` | `cattrs.preconf.json.configure_converter` | دالة |
| `كاتس_بريكونف_جسون_ماك_كونفيرتير` | `cattrs.preconf.json.make_converter` | دالة |
| `كاتس_بريكونف_فاليدات_تاريخ_ووقت` | `cattrs.preconf.validate_datetime` | دالة |
| `كاتس_بريكونف_ليتيرالس_ويث_ينومس_ونستروكتور_فاكتوري` | `cattrs.preconf.literals_with_enums_unstructure_factory` | دالة |
| `كاتس_بريكونف_مسجباك_كونفيجور_كونفيرتير` | `cattrs.preconf.msgpack.configure_converter` | دالة |
| `كاتس_بريكونف_مسجباك_ماك_كونفيرتير` | `cattrs.preconf.msgpack.make_converter` | دالة |
| `كاتس_بريكونف_مسجباك_مسجباك_كونفيرتير` | `cattrs.preconf.msgpack.MsgpackConverter` | دالة |
| `كاتس_بريكونف_مسجباك_مسجباك_كونفيرتير_دومبس` | `cattrs.preconf.msgpack.MsgpackConverter.dumps` | دالة |
| `كاتس_بريكونف_مسجباك_مسجباك_كونفيرتير_لودس` | `cattrs.preconf.msgpack.MsgpackConverter.loads` | دالة |
| `كاتس_بريكونف_هل_بريميتيف_ينوم` | `cattrs.preconf.is_primitive_enum` | دالة |
| `كاتس_بريكونف_وجسون_كونفيجور_كونفيرتير` | `cattrs.preconf.ujson.configure_converter` | دالة |
| `كاتس_بريكونف_وجسون_ماك_كونفيرتير` | `cattrs.preconf.ujson.make_converter` | دالة |
| `كاتس_بريكونف_وجسون_وجسون_كونفيرتير` | `cattrs.preconf.ujson.UjsonConverter` | دالة |
| `كاتس_بريكونف_وجسون_وجسون_كونفيرتير_دومبس` | `cattrs.preconf.ujson.UjsonConverter.dumps` | دالة |
| `كاتس_بريكونف_وجسون_وجسون_كونفيرتير_لودس` | `cattrs.preconf.ujson.UjsonConverter.loads` | دالة |
| `كاتس_بريكونف_وراب` | `cattrs.preconf.wrap` | دالة |
| `كاتس_بريكونف_ورجسون_كونفيجور_كونفيرتير` | `cattrs.preconf.orjson.configure_converter` | دالة |
| `كاتس_بريكونف_ورجسون_ماك_كونفيرتير` | `cattrs.preconf.orjson.make_converter` | دالة |
| `كاتس_بريكونف_ورجسون_ورجسون_كونفيرتير` | `cattrs.preconf.orjson.OrjsonConverter` | دالة |
| `كاتس_بريكونف_ورجسون_ورجسون_كونفيرتير_دومبس` | `cattrs.preconf.orjson.OrjsonConverter.dumps` | دالة |
| `كاتس_بريكونف_ورجسون_ورجسون_كونفيرتير_لودس` | `cattrs.preconf.orjson.OrjsonConverter.loads` | دالة |
| `كاتس_بريكونف_ونستروكتور_تاريخ_ووقت_اس_تيميستامب` | `cattrs.preconf.unstructure_datetime_as_timestamp` | دالة |
| `كاتس_تيبيلياسيس_جلب_نوع_الياس_أساس` | `cattrs.typealiases.get_type_alias_base` | دالة |
| `كاتس_تيبيلياسيس_نوع_الياس_ستروكتور_فاكتوري` | `cattrs.typealiases.type_alias_structure_factory` | دالة |
| `كاتس_تيبيلياسيس_هل_نوع_الياس` | `cattrs.typealiases.is_type_alias` | دالة |
| `كاتس_جين_تيبيديكتس_جلب_انوتس` | `cattrs.gen.typeddicts.get_annots` | دالة |
| `كاتس_جين_تيبيديكتس_ماك_قاموس_ستروكتور_فن` | `cattrs.gen.typeddicts.make_dict_structure_fn` | دالة |
| `كاتس_جين_تيبيديكتس_ماك_قاموس_ونستروكتور_فن` | `cattrs.gen.typeddicts.make_dict_unstructure_fn` | دالة |
| `كاتس_جين_مابينج_ستروكتور_فاكتوري` | `cattrs.gen.mapping_structure_factory` | دالة |
| `كاتس_جين_مابينج_ونستروكتور_فاكتوري` | `cattrs.gen.mapping_unstructure_factory` | دالة |
| `كاتس_جين_ماك_قاموس_ستروكتور_فن` | `cattrs.gen.make_dict_structure_fn` | دالة |
| `كاتس_جين_ماك_قاموس_ستروكتور_فن_فروم_اترس` | `cattrs.gen.make_dict_structure_fn_from_attrs` | دالة |
| `كاتس_جين_ماك_قاموس_ونستروكتور_فن` | `cattrs.gen.make_dict_unstructure_fn` | دالة |
| `كاتس_جين_ماك_قاموس_ونستروكتور_فن_فروم_اترس` | `cattrs.gen.make_dict_unstructure_fn_from_attrs` | دالة |
| `كاتس_جين_ماك_هيتيرو_صف_ستروكتور_فن` | `cattrs.gen.make_hetero_tuple_structure_fn` | دالة |
| `كاتس_جين_ماك_هيتيرو_صف_ونستروكتور_فن` | `cattrs.gen.make_hetero_tuple_unstructure_fn` | دالة |
| `كاتس_جين_وفيريد` | `cattrs.gen.override` | دالة |
| `كاتس_جين_يتيرابل_ونستروكتور_فاكتوري` | `cattrs.gen.iterable_unstructure_factory` | دالة |
| `كاتس_ديسامبيجواتورس_إنشاء_افتراضي_ديس_فونك` | `cattrs.disambiguators.create_default_dis_func` | دالة |
| `كاتس_ديسامبيجواتورس_هل_سوبورتيد_اتحاد` | `cattrs.disambiguators.is_supported_union` | دالة |
| `كاتس_ديسباتش_فونكتيون_ديسباتش` | `cattrs.dispatch.FunctionDispatch` | دالة |
| `كاتس_ديسباتش_فونكتيون_ديسباتش_انسخ_إلى` | `cattrs.dispatch.FunctionDispatch.copy_to` | دالة |
| `كاتس_ديسباتش_فونكتيون_ديسباتش_جلب_نوم_فنس` | `cattrs.dispatch.FunctionDispatch.get_num_fns` | دالة |
| `كاتس_ديسباتش_فونكتيون_ديسباتش_ديسباتش` | `cattrs.dispatch.FunctionDispatch.dispatch` | دالة |
| `كاتس_ديسباتش_فونكتيون_ديسباتش_ريجيستير` | `cattrs.dispatch.FunctionDispatch.register` | دالة |
| `كاتس_ديسباتش_مولتي_ستراتيجي_ديسباتش` | `cattrs.dispatch.MultiStrategyDispatch` | دالة |
| `كاتس_ديسباتش_مولتي_ستراتيجي_ديسباتش_امسح_ديريكت` | `cattrs.dispatch.MultiStrategyDispatch.clear_direct` | دالة |
| `كاتس_ديسباتش_مولتي_ستراتيجي_ديسباتش_امسح_ذاكرة_مؤقتة` | `cattrs.dispatch.MultiStrategyDispatch.clear_cache` | دالة |
| `كاتس_ديسباتش_مولتي_ستراتيجي_ديسباتش_انسخ_إلى` | `cattrs.dispatch.MultiStrategyDispatch.copy_to` | دالة |
| `كاتس_ديسباتش_مولتي_ستراتيجي_ديسباتش_جلب_نوم_فنس` | `cattrs.dispatch.MultiStrategyDispatch.get_num_fns` | دالة |
| `كاتس_ديسباتش_مولتي_ستراتيجي_ديسباتش_ديسباتش_ويثاوت_كاتشينج` | `cattrs.dispatch.MultiStrategyDispatch.dispatch_without_caching` | دالة |
| `كاتس_ديسباتش_مولتي_ستراتيجي_ديسباتش_ريجيستير_فونك_قائمة` | `cattrs.dispatch.MultiStrategyDispatch.register_func_list` | دالة |
| `كاتس_ديسباتش_مولتي_ستراتيجي_ديسباتش_ريجيستير_كلس_قائمة` | `cattrs.dispatch.MultiStrategyDispatch.register_cls_list` | دالة |
| `كاتس_سوبكلاسيس_سوبكلاسيس` | `cattrs.subclasses.subclasses` | دالة |
| `كاتس_ف_ترانسفورم_خطأ` | `cattrs.v.transform_error` | دالة |
| `كاتس_ف_فورمات_استثناء` | `cattrs.v.format_exception` | دالة |
| `كاتس_فنس_ريس_خطأ` | `cattrs.fns.raise_error` | دالة |
| `كاتس_فنس_يدينتيتي` | `cattrs.fns.identity` | دالة |
| `كاتس_كولس_ديفاولتديكت_ستروكتور_فاكتوري` | `cattrs.cols.defaultdict_structure_factory` | دالة |
| `كاتس_كولس_قائمة_ستروكتور_فاكتوري` | `cattrs.cols.list_structure_factory` | دالة |
| `كاتس_كولس_ناميدتوبل_ستروكتور_فاكتوري` | `cattrs.cols.namedtuple_structure_factory` | دالة |
| `كاتس_كولس_ناميدتوبل_قاموس_ستروكتور_فاكتوري` | `cattrs.cols.namedtuple_dict_structure_factory` | دالة |
| `كاتس_كولس_ناميدتوبل_قاموس_ونستروكتور_فاكتوري` | `cattrs.cols.namedtuple_dict_unstructure_factory` | دالة |
| `كاتس_كولس_ناميدتوبل_ونستروكتور_فاكتوري` | `cattrs.cols.namedtuple_unstructure_factory` | دالة |
| `كاتس_كولس_هل_أي_ضبط` | `cattrs.cols.is_any_set` | دالة |
| `كاتس_كولس_هل_ديفاولتديكت` | `cattrs.cols.is_defaultdict` | دالة |
| `كاتس_كولس_هل_مجرد_ضبط` | `cattrs.cols.is_abstract_set` | دالة |
| `كاتس_كولس_هل_ناميدتوبل` | `cattrs.cols.is_namedtuple` | دالة |
| `كاتس_كولس_هوموجيناوس_صف_ستروكتور_فاكتوري` | `cattrs.cols.homogenous_tuple_structure_factory` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير` | `cattrs.converters.BaseConverter` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_انسخ` | `cattrs.converters.BaseConverter.copy` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_جلب_ستروكتور_هوك` | `cattrs.converters.BaseConverter.get_structure_hook` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_جلب_ونستروكتور_هوك` | `cattrs.converters.BaseConverter.get_unstructure_hook` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_جين_ستروكتور_هيتيرو_صف` | `cattrs.converters.BaseConverter.gen_structure_hetero_tuple` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_ريجيستير_ستروكتور_هوك` | `cattrs.converters.BaseConverter.register_structure_hook` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_ريجيستير_ستروكتور_هوك_فاكتوري` | `cattrs.converters.BaseConverter.register_structure_hook_factory` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_ريجيستير_ستروكتور_هوك_فونك` | `cattrs.converters.BaseConverter.register_structure_hook_func` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_ريجيستير_ونستروكتور_هوك` | `cattrs.converters.BaseConverter.register_unstructure_hook` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_ريجيستير_ونستروكتور_هوك_فاكتوري` | `cattrs.converters.BaseConverter.register_unstructure_hook_factory` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_ريجيستير_ونستروكتور_هوك_فونك` | `cattrs.converters.BaseConverter.register_unstructure_hook_func` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_ستروكتور` | `cattrs.converters.BaseConverter.structure` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_ستروكتور_اترس_فرومتوبل` | `cattrs.converters.BaseConverter.structure_attrs_fromtuple` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_ستروكتور_اترس_فرومديكت` | `cattrs.converters.BaseConverter.structure_attrs_fromdict` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_ونستروكتور` | `cattrs.converters.BaseConverter.unstructure` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_ونستروكتور_اترس_استوبل` | `cattrs.converters.BaseConverter.unstructure_attrs_astuple` | دالة |
| `كاتس_كونفيرتيرس_أساس_كونفيرتير_ونستروكتور_اترس_اسديكت` | `cattrs.converters.BaseConverter.unstructure_attrs_asdict` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير` | `cattrs.converters.Converter` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_انسخ` | `cattrs.converters.Converter.copy` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_جلب_ستروكتور_نيوتيب` | `cattrs.converters.Converter.get_structure_newtype` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_جين_ستروكتور_اترس_فرومديكت` | `cattrs.converters.Converter.gen_structure_attrs_fromdict` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_جين_ستروكتور_انوتاتيد` | `cattrs.converters.Converter.gen_structure_annotated` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_جين_ستروكتور_تيبيديكت` | `cattrs.converters.Converter.gen_structure_typeddict` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_جين_ستروكتور_كاونتير` | `cattrs.converters.Converter.gen_structure_counter` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_جين_ستروكتور_مابينج` | `cattrs.converters.Converter.gen_structure_mapping` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_جين_ونستروكتور_اترس_فرومديكت` | `cattrs.converters.Converter.gen_unstructure_attrs_fromdict` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_جين_ونستروكتور_انوتاتيد` | `cattrs.converters.Converter.gen_unstructure_annotated` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_جين_ونستروكتور_تيبيديكت` | `cattrs.converters.Converter.gen_unstructure_typeddict` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_جين_ونستروكتور_مابينج` | `cattrs.converters.Converter.gen_unstructure_mapping` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_جين_ونستروكتور_هيتيرو_صف` | `cattrs.converters.Converter.gen_unstructure_hetero_tuple` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_جين_ونستروكتور_وبتيونال` | `cattrs.converters.Converter.gen_unstructure_optional` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_جين_ونستروكتور_يتيرابل` | `cattrs.converters.Converter.gen_unstructure_iterable` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_ريجيستير_ستروكتور_هوك_فاكتوري` | `cattrs.converters.Converter.register_structure_hook_factory` | دالة |
| `كاتس_كونفيرتيرس_كونفيرتير_ريجيستير_ونستروكتور_هوك_فاكتوري` | `cattrs.converters.Converter.register_unstructure_hook_factory` | دالة |
| `كاتس_كونفيرتيرس_ونستروكتور_ستراتيجي` | `cattrs.converters.UnstructureStrategy` | دالة |
| `كاتس_ليتيرالس_هل_ليتيرال_كونتينينج_ينومس` | `cattrs.literals.is_literal_containing_enums` | دالة |
| `كاتس_يرورس_أساس_فاليداتيون_خطأ` | `cattrs.errors.BaseValidationError` | دالة |
| `كاتس_يرورس_أساس_فاليداتيون_خطأ_ديريف` | `cattrs.errors.BaseValidationError.derive` | دالة |
| `كاتس_يرورس_اتريبوت_فاليداتيون_نوت` | `cattrs.errors.AttributeValidationNote` | دالة |
| `كاتس_يرورس_ستروكتور_هاندلير_نوت_فاوند_خطأ` | `cattrs.errors.StructureHandlerNotFoundError` | دالة |
| `كاتس_يرورس_فوربيدين_يكسترا_مفاتيح_خطأ` | `cattrs.errors.ForbiddenExtraKeysError` | دالة |
| `كاتس_يرورس_كاترس_خطأ` | `cattrs.errors.CattrsError` | دالة |
| `كاتس_يرورس_كلاس_فاليداتيون_خطأ` | `cattrs.errors.ClassValidationError` | دالة |
| `كاتس_يرورس_كلاس_فاليداتيون_خطأ_جمّع_يكسيبتيونس` | `cattrs.errors.ClassValidationError.group_exceptions` | دالة |
| `كاتس_يرورس_يتيرابل_فاليداتيون_خطأ` | `cattrs.errors.IterableValidationError` | دالة |
| `كاتس_يرورس_يتيرابل_فاليداتيون_خطأ_جمّع_يكسيبتيونس` | `cattrs.errors.IterableValidationError.group_exceptions` | دالة |
| `كاتس_يرورس_يتيرابل_فاليداتيون_نوت` | `cattrs.errors.IterableValidationNote` | دالة |
| `كاتس_ينومس_ينوم_ستروكتور_فاكتوري` | `cattrs.enums.enum_structure_factory` | دالة |
| `كاتس_ينومس_ينوم_ونستروكتور_فاكتوري` | `cattrs.enums.enum_unstructure_factory` | دالة |
| `كاتس_تيبيلياسيس_TYPE_تشيكينج` | `cattrs.typealiases.TYPE_CHECKING` | ثابت |
| `كاتس_جين_TYPE_تشيكينج` | `cattrs.gen.TYPE_CHECKING` | ثابت |
| `كاتس_جين_تيبيديكتس_TYPE_تشيكينج` | `cattrs.gen.typeddicts.TYPE_CHECKING` | ثابت |
| `كاتس_ديسامبيجواتورس_TYPE_تشيكينج` | `cattrs.disambiguators.TYPE_CHECKING` | ثابت |
| `كاتس_ديسباتش_TYPE_تشيكينج` | `cattrs.dispatch.TYPE_CHECKING` | ثابت |
| `كاتس_كولس_TYPE_تشيكينج` | `cattrs.cols.TYPE_CHECKING` | ثابت |
| `كاتس_ينومس_TYPE_تشيكينج` | `cattrs.enums.TYPE_CHECKING` | ثابت |
