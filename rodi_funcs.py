"""مولّد تلقائياً — مكتبة rodi لـ APL.

مكتبة rodi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rodi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RODI_FUNCS = {
    "رودي_DI_استثناء": "rodi.DIException",
    "رودي_إلى_ستاندارد_بارام_اسم": "rodi.to_standard_param_name",
    "رودي_ارجس_نوع_بروفيدير": "rodi.ArgsTypeProvider",
    "رودي_اكتيفاتيون_سكوب": "rodi.ActivationScope",
    "رودي_اكتيفاتيون_سكوب_جلب": "rodi.ActivationScope.get",
    "رودي_اكتيفاتيون_سكوب_ديسبوس": "rodi.ActivationScope.dispose",
    "رودي_الياس_الريدي_ديفينيد": "rodi.AliasAlreadyDefined",
    "رودي_الياس_كونفيجوراتيون_خطأ": "rodi.AliasConfigurationError",
    "رودي_تراكينج_اكتيفاتيون_سكوب": "rodi.TrackingActivationScope",
    "رودي_تراكينج_اكتيفاتيون_سكوب_ديسبوس": "rodi.TrackingActivationScope.dispose",
    "رودي_جلب_انوتاتيونس_نوع_بروفيدير": "rodi.get_annotations_type_provider",
    "رودي_ديبيندينسي": "rodi.Dependency",
    "رودي_ديناميك_ريسولفير": "rodi.DynamicResolver",
    "رودي_ريسولوتيون_كونتيكست": "rodi.ResolutionContext",
    "رودي_ريسولوتيون_كونتيكست_ديسبوس": "rodi.ResolutionContext.dispose",
    "رودي_سكوبيد_ارجس_نوع_بروفيدير": "rodi.ScopedArgsTypeProvider",
    "رودي_سكوبيد_فاكتوري_نوع_بروفيدير": "rodi.ScopedFactoryTypeProvider",
    "رودي_سكوبيد_نوع_بروفيدير": "rodi.ScopedTypeProvider",
    "رودي_سيرفيسيس": "rodi.Services",
    "رودي_سيرفيسيس_إنشاء_سكوب": "rodi.Services.create_scope",
    "رودي_سيرفيسيس_جلب": "rodi.Services.get",
    "رودي_سيرفيسيس_جلب_يكسيكوتور": "rodi.Services.get_executor",
    "رودي_سيرفيسيس_ضبط": "rodi.Services.set",
    "رودي_سيرفيسيس_يكسيك": "rodi.Services.exec",
    "رودي_سيرفيك_ليف_ستيل": "rodi.ServiceLifeStyle",
    "رودي_سيركولار_ديبيندينسي_استثناء": "rodi.CircularDependencyException",
    "رودي_سينجليتون_فاكتوري_نوع_بروفيدير": "rodi.SingletonFactoryTypeProvider",
    "رودي_سينجليتون_نوع_بروفيدير": "rodi.SingletonTypeProvider",
    "رودي_فاكتوري_ريسولفير": "rodi.FactoryResolver",
    "رودي_فاكتوري_غلاف_كونتيكست_ارج": "rodi.FactoryWrapperContextArg",
    "رودي_فاكتوري_غلاف_نو_ارجس": "rodi.FactoryWrapperNoArgs",
    "رودي_فاكتوري_ميسينج_كونتيكست_استثناء": "rodi.FactoryMissingContextException",
    "رودي_فاكتوري_نوع_بروفيدير": "rodi.FactoryTypeProvider",
    "رودي_كانوت_ريسولف_باراميتير_استثناء": "rodi.CannotResolveParameterException",
    "رودي_كانوت_ريسولف_نوع_استثناء": "rodi.CannotResolveTypeException",
    "رودي_كلاس_اسم": "rodi.class_name",
    "رودي_كونتينير": "rodi.Container",
    "رودي_كونتينير_أضف_الياس": "rodi.Container.add_alias",
    "رودي_كونتينير_أضف_الياسيس": "rodi.Container.add_aliases",
    "رودي_كونتينير_أضف_ترانسينت": "rodi.Container.add_transient",
    "رودي_كونتينير_أضف_ترانسينت_حسب_فاكتوري": "rodi.Container.add_transient_by_factory",
    "رودي_كونتينير_أضف_سكوبيد": "rodi.Container.add_scoped",
    "رودي_كونتينير_أضف_سكوبيد_حسب_فاكتوري": "rodi.Container.add_scoped_by_factory",
    "رودي_كونتينير_أضف_سينجليتون": "rodi.Container.add_singleton",
    "رودي_كونتينير_أضف_سينجليتون_حسب_فاكتوري": "rodi.Container.add_singleton_by_factory",
    "رودي_كونتينير_أضف_ينستانك": "rodi.Container.add_instance",
    "رودي_كونتينير_بروتوكول": "rodi.ContainerProtocol",
    "رودي_كونتينير_بروتوكول_ريجيستير": "rodi.ContainerProtocol.register",
    "رودي_كونتينير_بروتوكول_ريسولف": "rodi.ContainerProtocol.resolve",
    "رودي_كونتينير_بويلد_بروفيدير": "rodi.Container.build_provider",
    "رودي_كونتينير_بيند_أنواع": "rodi.Container.bind_types",
    "رودي_كونتينير_ريجيستير": "rodi.Container.register",
    "رودي_كونتينير_ريجيستير_فاكتوري": "rodi.Container.register_factory",
    "رودي_كونتينير_ريسولف": "rodi.Container.resolve",
    "رودي_كونتينير_ضبط_الياس": "rodi.Container.set_alias",
    "رودي_كونتينير_ضبط_الياسيس": "rodi.Container.set_aliases",
    "رودي_ميسينج_نوع_استثناء": "rodi.MissingTypeException",
    "رودي_نوع_بروفيدير": "rodi.TypeProvider",
    "رودي_وفيريدينج_سيرفيك_استثناء": "rodi.OverridingServiceException",
    "رودي_ينجيكت": "rodi.inject",
    "رودي_ينستانك_بروفيدير": "rodi.InstanceProvider",
    "رودي_ينستانك_ريسولفير": "rodi.InstanceResolver",
    "رودي_ينفاليد_فاكتوري": "rodi.InvalidFactory",
    "رودي_ينفاليد_وبيراتيون_ين_صارم_نمط": "rodi.InvalidOperationInStrictMode",
}

RODI_CONSTS = {
}

IMPORT_MODULES = ['rodi']
IMPORT_CHECK = r"(?<![\w.])(?:rodi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RODI_HELP = [
    "# rodi - مكتبة rodi للغة APL",
]

_RODI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rodi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RODI_CONSTS:
        return RODI_CONSTS[word]
    if word in RODI_FUNCS:
        return RODI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RODI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RODI_TOKEN.sub(_rodi_replace, text)
