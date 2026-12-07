"""مولّد تلقائياً — مكتبة strawberry_sqlalchemy_mapper لـ APL.

مكتبة strawberry_sqlalchemy_mapper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية strawberry_sqlalchemy_mapper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STRAWBERRY_SQLALCHEMY_MAPPER_FUNCS = {
    "ستراوبيري_سقلالتشيمي_مابير_باجيناتيون_كورسور_وتيلس_ديكود_كورسور_فهرس": "strawberry_sqlalchemy_mapper.pagination_cursor_utils.decode_cursor_index",
    "ستراوبيري_سقلالتشيمي_مابير_باجيناتيون_كورسور_وتيلس_ينكود_كورسور_فهرس": "strawberry_sqlalchemy_mapper.pagination_cursor_utils.encode_cursor_index",
    "ستراوبيري_سقلالتشيمي_مابير_ريلي_ريسولف_موديل_نود": "strawberry_sqlalchemy_mapper.relay.resolve_model_node",
    "ستراوبيري_سقلالتشيمي_مابير_ريلي_ريسولف_موديل_نوديس": "strawberry_sqlalchemy_mapper.relay.resolve_model_nodes",
    "ستراوبيري_سقلالتشيمي_مابير_ريلي_ريسولف_موديل_يد": "strawberry_sqlalchemy_mapper.relay.resolve_model_id",
    "ستراوبيري_سقلالتشيمي_مابير_ريلي_ريسولف_موديل_يد_اتر": "strawberry_sqlalchemy_mapper.relay.resolve_model_id_attr",
    "ستراوبيري_سقلالتشيمي_مابير_ريلي_كيسيت_كونيكتيون": "strawberry_sqlalchemy_mapper.relay.KeysetConnection",
    "ستراوبيري_سقلالتشيمي_مابير_ريلي_كيسيت_كونيكتيون_ريسولف_كونيكتيون": "strawberry_sqlalchemy_mapper.relay.KeysetConnection.resolve_connection",
    "ستراوبيري_سقلالتشيمي_مابير_ريلي_يدج": "strawberry_sqlalchemy_mapper.relay.Edge",
    "ستراوبيري_سقلالتشيمي_مابير_ريلي_يدج_ريسولف_يدج": "strawberry_sqlalchemy_mapper.relay.Edge.resolve_edge",
    "ستراوبيري_سقلالتشيمي_مابير_لودير_باجيناتيد_لودير": "strawberry_sqlalchemy_mapper.loader.PaginatedLoader",
    "ستراوبيري_سقلالتشيمي_مابير_لودير_باجيناتيد_لودير_حمّل": "strawberry_sqlalchemy_mapper.loader.PaginatedLoader.load",
    "ستراوبيري_سقلالتشيمي_مابير_لودير_باجيناتيد_لودير_لودير_فور": "strawberry_sqlalchemy_mapper.loader.PaginatedLoader.loader_for",
    "ستراوبيري_سقلالتشيمي_مابير_لودير_ستراوبيري_SQL_التشيمي_لودير": "strawberry_sqlalchemy_mapper.loader.StrawberrySQLAlchemyLoader",
    "ستراوبيري_سقلالتشيمي_مابير_لودير_ستراوبيري_SQL_التشيمي_لودير_جلب_ريلاتيونشيب_ريكورد_عدد_فور_مفتاح": "strawberry_sqlalchemy_mapper.loader.StrawberrySQLAlchemyLoader.get_relationship_record_count_for_key",
    "ستراوبيري_سقلالتشيمي_مابير_لودير_ستراوبيري_SQL_التشيمي_لودير_لودير_فور": "strawberry_sqlalchemy_mapper.loader.StrawberrySQLAlchemyLoader.loader_for",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ستراوبيري_SQL_التشيمي_كسول": "strawberry_sqlalchemy_mapper.mapper.StrawberrySQLAlchemyLazy",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ستراوبيري_SQL_التشيمي_كسول_ريسولف_نوع": "strawberry_sqlalchemy_mapper.mapper.StrawberrySQLAlchemyLazy.resolve_type",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ستراوبيري_SQL_التشيمي_مابير": "strawberry_sqlalchemy_mapper.mapper.StrawberrySQLAlchemyMapper",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ستراوبيري_SQL_التشيمي_مابير_اسوسياتيون_بروكسي_ريسولفير_فور": "strawberry_sqlalchemy_mapper.mapper.StrawberrySQLAlchemyMapper.association_proxy_resolver_for",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ستراوبيري_SQL_التشيمي_مابير_ريلاتيونشيب_ريسولفير_فور": "strawberry_sqlalchemy_mapper.mapper.StrawberrySQLAlchemyMapper.relationship_resolver_for",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ستراوبيري_SQL_التشيمي_مابير_فيناليز": "strawberry_sqlalchemy_mapper.mapper.StrawberrySQLAlchemyMapper.finalize",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ستراوبيري_SQL_التشيمي_مابير_كونيكتيون_ريسولفير_فور": "strawberry_sqlalchemy_mapper.mapper.StrawberrySQLAlchemyMapper.connection_resolver_for",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ستراوبيري_SQL_التشيمي_مابير_ماك_كونيكتيون_غلاف_ريسولفير": "strawberry_sqlalchemy_mapper.mapper.StrawberrySQLAlchemyMapper.make_connection_wrapper_resolver",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ستراوبيري_SQL_التشيمي_مابير_موديل_إلى_نوع_ور_ينتيرفاك_اسم": "strawberry_sqlalchemy_mapper.mapper.StrawberrySQLAlchemyMapper.model_to_type_or_interface_name",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ستراوبيري_SQL_التشيمي_مابير_موديل_هل_ينتيرفاك": "strawberry_sqlalchemy_mapper.mapper.StrawberrySQLAlchemyMapper.model_is_interface",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ستراوبيري_SQL_التشيمي_مابير_نوع": "strawberry_sqlalchemy_mapper.mapper.StrawberrySQLAlchemyMapper.type",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ستراوبيري_SQL_التشيمي_مابير_ينتيرفاك": "strawberry_sqlalchemy_mapper.mapper.StrawberrySQLAlchemyMapper.interface",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ستراوبيري_SQL_التشيمي_نوع": "strawberry_sqlalchemy_mapper.mapper.StrawberrySQLAlchemyType",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ستراوبيري_SQL_التشيمي_نوع_فروم_نوع": "strawberry_sqlalchemy_mapper.mapper.StrawberrySQLAlchemyType.from_type",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ويث_ستراوبيري_SQL_التشيمي_وبجيكت_ديفينيتيون": "strawberry_sqlalchemy_mapper.mapper.WithStrawberrySQLAlchemyObjectDefinition",
    "ستراوبيري_سقلالتشيمي_مابير_وتيلس_ونوراب_نوع": "strawberry_sqlalchemy_mapper.utils.unwrap_type",
    "ستراوبيري_سقلالتشيمي_مابير_يكسك_هيبريد_بروبيرتي_نوت_انوتاتيد": "strawberry_sqlalchemy_mapper.exc.HybridPropertyNotAnnotated",
    "ستراوبيري_سقلالتشيمي_مابير_يكسك_ونسوبورتيد_اسوسياتيون_بروكسي_تارجيت": "strawberry_sqlalchemy_mapper.exc.UnsupportedAssociationProxyTarget",
    "ستراوبيري_سقلالتشيمي_مابير_يكسك_ونسوبورتيد_ديسكريبتور_نوع": "strawberry_sqlalchemy_mapper.exc.UnsupportedDescriptorType",
    "ستراوبيري_سقلالتشيمي_مابير_يكسك_ونسوبورتيد_كولومن_نوع": "strawberry_sqlalchemy_mapper.exc.UnsupportedColumnType",
    "ستراوبيري_سقلالتشيمي_مابير_يكسك_ينتيرفاك_موديل_نوت_بوليمورفيك": "strawberry_sqlalchemy_mapper.exc.InterfaceModelNotPolymorphic",
}

STRAWBERRY_SQLALCHEMY_MAPPER_CONSTS = {
    "ستراوبيري_سقلالتشيمي_مابير_ريلي_TYPE_تشيكينج": "strawberry_sqlalchemy_mapper.relay.TYPE_CHECKING",
    "ستراوبيري_سقلالتشيمي_مابير_لودير_TYPE_تشيكينج": "strawberry_sqlalchemy_mapper.loader.TYPE_CHECKING",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_TYPE_تشيكينج": "strawberry_sqlalchemy_mapper.mapper.TYPE_CHECKING",
    "ستراوبيري_سقلالتشيمي_مابير_مابير_ستراوبيري_SQL_التشيمي_نوع_TYPE_KEY_NAME": "strawberry_sqlalchemy_mapper.mapper.StrawberrySQLAlchemyType.TYPE_KEY_NAME",
}

IMPORT_MODULES = ['strawberry_sqlalchemy_mapper', 'strawberry_sqlalchemy_mapper.exc', 'strawberry_sqlalchemy_mapper.field', 'strawberry_sqlalchemy_mapper.loader', 'strawberry_sqlalchemy_mapper.mapper', 'strawberry_sqlalchemy_mapper.pagination_cursor_utils', 'strawberry_sqlalchemy_mapper.relay', 'strawberry_sqlalchemy_mapper.utils']
IMPORT_CHECK = r"(?<![\w.])(?:strawberry_sqlalchemy_mapper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STRAWBERRY_SQLALCHEMY_MAPPER_HELP = [
    "# strawberry_sqlalchemy_mapper - مكتبة strawberry_sqlalchemy_mapper للغة APL",
]

_STRAWBERRY_SQLALCHEMY_MAPPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _strawberry_sqlalchemy_mapper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STRAWBERRY_SQLALCHEMY_MAPPER_CONSTS:
        return STRAWBERRY_SQLALCHEMY_MAPPER_CONSTS[word]
    if word in STRAWBERRY_SQLALCHEMY_MAPPER_FUNCS:
        return STRAWBERRY_SQLALCHEMY_MAPPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STRAWBERRY_SQLALCHEMY_MAPPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STRAWBERRY_SQLALCHEMY_MAPPER_TOKEN.sub(_strawberry_sqlalchemy_mapper_replace, text)
