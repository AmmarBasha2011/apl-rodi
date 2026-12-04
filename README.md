# مكتبة rodi للغة APL

مكتبة rodi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rodi`.

## التثبيت

```
عمار مكتبة تحميل rodi
```

أو من داخل مشروعك:

```apl
استورد rodi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rodi`، فلازم تكون متسطبة:

```
pip install rodi
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 64، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رودي_DI_استثناء` | `rodi.DIException` | دالة |
| `رودي_إلى_ستاندارد_بارام_اسم` | `rodi.to_standard_param_name` | دالة |
| `رودي_ارجس_نوع_بروفيدير` | `rodi.ArgsTypeProvider` | دالة |
| `رودي_اكتيفاتيون_سكوب` | `rodi.ActivationScope` | دالة |
| `رودي_اكتيفاتيون_سكوب_جلب` | `rodi.ActivationScope.get` | دالة |
| `رودي_اكتيفاتيون_سكوب_ديسبوس` | `rodi.ActivationScope.dispose` | دالة |
| `رودي_الياس_الريدي_ديفينيد` | `rodi.AliasAlreadyDefined` | دالة |
| `رودي_الياس_كونفيجوراتيون_خطأ` | `rodi.AliasConfigurationError` | دالة |
| `رودي_تراكينج_اكتيفاتيون_سكوب` | `rodi.TrackingActivationScope` | دالة |
| `رودي_تراكينج_اكتيفاتيون_سكوب_ديسبوس` | `rodi.TrackingActivationScope.dispose` | دالة |
| `رودي_جلب_انوتاتيونس_نوع_بروفيدير` | `rodi.get_annotations_type_provider` | دالة |
| `رودي_ديبيندينسي` | `rodi.Dependency` | دالة |
| `رودي_ديناميك_ريسولفير` | `rodi.DynamicResolver` | دالة |
| `رودي_ريسولوتيون_كونتيكست` | `rodi.ResolutionContext` | دالة |
| `رودي_ريسولوتيون_كونتيكست_ديسبوس` | `rodi.ResolutionContext.dispose` | دالة |
| `رودي_سكوبيد_ارجس_نوع_بروفيدير` | `rodi.ScopedArgsTypeProvider` | دالة |
| `رودي_سكوبيد_فاكتوري_نوع_بروفيدير` | `rodi.ScopedFactoryTypeProvider` | دالة |
| `رودي_سكوبيد_نوع_بروفيدير` | `rodi.ScopedTypeProvider` | دالة |
| `رودي_سيرفيسيس` | `rodi.Services` | دالة |
| `رودي_سيرفيسيس_إنشاء_سكوب` | `rodi.Services.create_scope` | دالة |
| `رودي_سيرفيسيس_جلب` | `rodi.Services.get` | دالة |
| `رودي_سيرفيسيس_جلب_يكسيكوتور` | `rodi.Services.get_executor` | دالة |
| `رودي_سيرفيسيس_ضبط` | `rodi.Services.set` | دالة |
| `رودي_سيرفيسيس_يكسيك` | `rodi.Services.exec` | دالة |
| `رودي_سيرفيك_ليف_ستيل` | `rodi.ServiceLifeStyle` | دالة |
| `رودي_سيركولار_ديبيندينسي_استثناء` | `rodi.CircularDependencyException` | دالة |
| `رودي_سينجليتون_فاكتوري_نوع_بروفيدير` | `rodi.SingletonFactoryTypeProvider` | دالة |
| `رودي_سينجليتون_نوع_بروفيدير` | `rodi.SingletonTypeProvider` | دالة |
| `رودي_فاكتوري_ريسولفير` | `rodi.FactoryResolver` | دالة |
| `رودي_فاكتوري_غلاف_كونتيكست_ارج` | `rodi.FactoryWrapperContextArg` | دالة |
| `رودي_فاكتوري_غلاف_نو_ارجس` | `rodi.FactoryWrapperNoArgs` | دالة |
| `رودي_فاكتوري_ميسينج_كونتيكست_استثناء` | `rodi.FactoryMissingContextException` | دالة |
| `رودي_فاكتوري_نوع_بروفيدير` | `rodi.FactoryTypeProvider` | دالة |
| `رودي_كانوت_ريسولف_باراميتير_استثناء` | `rodi.CannotResolveParameterException` | دالة |
| `رودي_كانوت_ريسولف_نوع_استثناء` | `rodi.CannotResolveTypeException` | دالة |
| `رودي_كلاس_اسم` | `rodi.class_name` | دالة |
| `رودي_كونتينير` | `rodi.Container` | دالة |
| `رودي_كونتينير_أضف_الياس` | `rodi.Container.add_alias` | دالة |
| `رودي_كونتينير_أضف_الياسيس` | `rodi.Container.add_aliases` | دالة |
| `رودي_كونتينير_أضف_ترانسينت` | `rodi.Container.add_transient` | دالة |
| `رودي_كونتينير_أضف_ترانسينت_حسب_فاكتوري` | `rodi.Container.add_transient_by_factory` | دالة |
| `رودي_كونتينير_أضف_سكوبيد` | `rodi.Container.add_scoped` | دالة |
| `رودي_كونتينير_أضف_سكوبيد_حسب_فاكتوري` | `rodi.Container.add_scoped_by_factory` | دالة |
| `رودي_كونتينير_أضف_سينجليتون` | `rodi.Container.add_singleton` | دالة |
| `رودي_كونتينير_أضف_سينجليتون_حسب_فاكتوري` | `rodi.Container.add_singleton_by_factory` | دالة |
| `رودي_كونتينير_أضف_ينستانك` | `rodi.Container.add_instance` | دالة |
| `رودي_كونتينير_بروتوكول` | `rodi.ContainerProtocol` | دالة |
| `رودي_كونتينير_بروتوكول_ريجيستير` | `rodi.ContainerProtocol.register` | دالة |
| `رودي_كونتينير_بروتوكول_ريسولف` | `rodi.ContainerProtocol.resolve` | دالة |
| `رودي_كونتينير_بويلد_بروفيدير` | `rodi.Container.build_provider` | دالة |
| `رودي_كونتينير_بيند_أنواع` | `rodi.Container.bind_types` | دالة |
| `رودي_كونتينير_ريجيستير` | `rodi.Container.register` | دالة |
| `رودي_كونتينير_ريجيستير_فاكتوري` | `rodi.Container.register_factory` | دالة |
| `رودي_كونتينير_ريسولف` | `rodi.Container.resolve` | دالة |
| `رودي_كونتينير_ضبط_الياس` | `rodi.Container.set_alias` | دالة |
| `رودي_كونتينير_ضبط_الياسيس` | `rodi.Container.set_aliases` | دالة |
| `رودي_ميسينج_نوع_استثناء` | `rodi.MissingTypeException` | دالة |
| `رودي_نوع_بروفيدير` | `rodi.TypeProvider` | دالة |
| `رودي_وفيريدينج_سيرفيك_استثناء` | `rodi.OverridingServiceException` | دالة |
| `رودي_ينجيكت` | `rodi.inject` | دالة |
| `رودي_ينستانك_بروفيدير` | `rodi.InstanceProvider` | دالة |
| `رودي_ينستانك_ريسولفير` | `rodi.InstanceResolver` | دالة |
| `رودي_ينفاليد_فاكتوري` | `rodi.InvalidFactory` | دالة |
| `رودي_ينفاليد_وبيراتيون_ين_صارم_نمط` | `rodi.InvalidOperationInStrictMode` | دالة |
