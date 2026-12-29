Last updated: 2026-12-04

# مكتبة ecmwf_datastores_client للغة APL

مكتبة ecmwf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ecmwf`.

## التثبيت

```
عمار مكتبة تحميل ecmwf_datastores_client
```

أو من داخل مشروعك:

```apl
استورد ecmwf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ecmwf`، فلازم تكون متسطبة:

```
pip install ecmwf-datastores-client
```

## الكلمات اللي بتضيفها

**91 عنصراً عربياً** (الدوال: 89، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكموف_داتاستوريس_إعداد_اقرأ_إعداد` | `ecmwf.datastores.config.read_config` | دالة |
| `يكموف_داتاستوريس_إعداد_جلب_إعداد` | `ecmwf.datastores.config.get_config` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس` | `ecmwf.datastores.processing.ApiResponse` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_باجيناتيد` | `ecmwf.datastores.processing.ApiResponsePaginated` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_خطأ` | `ecmwf.datastores.processing.ApiResponse.error` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_ديبوج` | `ecmwf.datastores.processing.ApiResponse.debug` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_سجل` | `ecmwf.datastores.processing.ApiResponse.log` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_سجل_ميساجيس` | `ecmwf.datastores.processing.ApiResponse.log_messages` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_فروم_ريكويست` | `ecmwf.datastores.processing.ApiResponse.from_request` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_معلومات` | `ecmwf.datastores.processing.ApiResponse.info` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_وارنينج` | `ecmwf.datastores.processing.ApiResponse.warning` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_بروسيس` | `ecmwf.datastores.processing.Process` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_بروسيس_ابلي_كونسترينتس` | `ecmwf.datastores.processing.Process.apply_constraints` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_بروسيس_سوبميت` | `ecmwf.datastores.processing.Process.submit` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_بروسيس_يستيمات_كوستس` | `ecmwf.datastores.processing.Process.estimate_costs` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_بروسيسيس` | `ecmwf.datastores.processing.Processes` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_بروسيسينج` | `ecmwf.datastores.processing.Processing` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_بروسيسينج_احذف` | `ecmwf.datastores.processing.Processing.delete` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_بروسيسينج_جلب_بروسيس` | `ecmwf.datastores.processing.Processing.get_process` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_بروسيسينج_جلب_بروسيسيس` | `ecmwf.datastores.processing.Processing.get_processes` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_بروسيسينج_جلب_جوب` | `ecmwf.datastores.processing.Processing.get_job` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_بروسيسينج_جلب_جوبس` | `ecmwf.datastores.processing.Processing.get_jobs` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_بروسيسينج_سوبميت` | `ecmwf.datastores.processing.Processing.submit` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_بروسيسينج_فيليد_خطأ` | `ecmwf.datastores.processing.ProcessingFailedError` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_جلب_ليفيل_اند_ميساج` | `ecmwf.datastores.processing.get_level_and_message` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_جوب` | `ecmwf.datastores.processing.Job` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_جوب_جلب_ريموت` | `ecmwf.datastores.processing.Job.get_remote` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_جوبس` | `ecmwf.datastores.processing.Jobs` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_خطأ_جسون_إلى_ميساج` | `ecmwf.datastores.processing.error_json_to_message` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_دونلود_خطأ` | `ecmwf.datastores.processing.DownloadError` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ريسولتس` | `ecmwf.datastores.processing.Results` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ريسولتس_دونلود` | `ecmwf.datastores.processing.Results.download` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ريكويست_كوارجس` | `ecmwf.datastores.processing.RequestKwargs` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ريموت` | `ecmwf.datastores.processing.Remote` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ريموت_احذف` | `ecmwf.datastores.processing.Remote.delete` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ريموت_جلب_ريسولتس` | `ecmwf.datastores.processing.Remote.get_results` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ريموت_جلب_ريسيبت` | `ecmwf.datastores.processing.Remote.get_receipt` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ريموت_حدّث` | `ecmwf.datastores.processing.Remote.update` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ريموت_خطأ` | `ecmwf.datastores.processing.Remote.error` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ريموت_دونلود` | `ecmwf.datastores.processing.Remote.download` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ريموت_ديبوج` | `ecmwf.datastores.processing.Remote.debug` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ريموت_ريبلي` | `ecmwf.datastores.processing.Remote.reply` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ريموت_سجل` | `ecmwf.datastores.processing.Remote.log` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ريموت_معلومات` | `ecmwf.datastores.processing.Remote.info` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_ريموت_وارنينج` | `ecmwf.datastores.processing.Remote.warning` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_سجل` | `ecmwf.datastores.processing.log` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_كادس_ريس_فور_ستاتوس` | `ecmwf.datastores.processing.cads_raise_for_status` | دالة |
| `يكموف_داتاستوريس_بروسيسينج_لينك_خطأ` | `ecmwf.datastores.processing.LinkError` | دالة |
| `يكموف_داتاستوريس_بروفيل_بروفيل` | `ecmwf.datastores.profile.Profile` | دالة |
| `يكموف_داتاستوريس_بروفيل_بروفيل_اكسيبت_ليسينك` | `ecmwf.datastores.profile.Profile.accept_licence` | دالة |
| `يكموف_داتاستوريس_بروفيل_بروفيل_اكسيبتيد_ليسينسيس` | `ecmwf.datastores.profile.Profile.accepted_licences` | دالة |
| `يكموف_داتاستوريس_بروفيل_بروفيل_تشيك_اوثينتيكاتيون` | `ecmwf.datastores.profile.Profile.check_authentication` | دالة |
| `يكموف_داتاستوريس_بروفيل_بروفيل_ستار_كوليكتيون` | `ecmwf.datastores.profile.Profile.star_collection` | دالة |
| `يكموف_داتاستوريس_بروفيل_بروفيل_ونستار_كوليكتيون` | `ecmwf.datastores.profile.Profile.unstar_collection` | دالة |
| `يكموف_داتاستوريس_كاتالوجوي_كاتالوجوي` | `ecmwf.datastores.catalogue.Catalogue` | دالة |
| `يكموف_داتاستوريس_كاتالوجوي_كاتالوجوي_جلب_كوليكتيون` | `ecmwf.datastores.catalogue.Catalogue.get_collection` | دالة |
| `يكموف_داتاستوريس_كاتالوجوي_كاتالوجوي_جلب_كوليكتيونس` | `ecmwf.datastores.catalogue.Catalogue.get_collections` | دالة |
| `يكموف_داتاستوريس_كاتالوجوي_كاتالوجوي_جلب_ليسينسيس` | `ecmwf.datastores.catalogue.Catalogue.get_licenses` | دالة |
| `يكموف_داتاستوريس_كاتالوجوي_كوليكتيون` | `ecmwf.datastores.catalogue.Collection` | دالة |
| `يكموف_داتاستوريس_كاتالوجوي_كوليكتيون_ابلي_كونسترينتس` | `ecmwf.datastores.catalogue.Collection.apply_constraints` | دالة |
| `يكموف_داتاستوريس_كاتالوجوي_كوليكتيون_سوبميت` | `ecmwf.datastores.catalogue.Collection.submit` | دالة |
| `يكموف_داتاستوريس_كاتالوجوي_كوليكتيون_يستيمات_كوستس` | `ecmwf.datastores.catalogue.Collection.estimate_costs` | دالة |
| `يكموف_داتاستوريس_كاتالوجوي_كوليكتيونس` | `ecmwf.datastores.catalogue.Collections` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت` | `ecmwf.datastores.client.Client` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_ابلي_كونسترينتس` | `ecmwf.datastores.client.Client.apply_constraints` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_احذف` | `ecmwf.datastores.client.Client.delete` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_اكسيبت_ليسينك` | `ecmwf.datastores.client.Client.accept_licence` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_تشيك_اوثينتيكاتيون` | `ecmwf.datastores.client.Client.check_authentication` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_جلب_اكسيبتيد_ليسينسيس` | `ecmwf.datastores.client.Client.get_accepted_licences` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_جلب_بروسيس` | `ecmwf.datastores.client.Client.get_process` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_جلب_بروسيسيس` | `ecmwf.datastores.client.Client.get_processes` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_جلب_جوبس` | `ecmwf.datastores.client.Client.get_jobs` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_جلب_ريسولتس` | `ecmwf.datastores.client.Client.get_results` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_جلب_ريسيبت` | `ecmwf.datastores.client.Client.get_receipt` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_جلب_ريموت` | `ecmwf.datastores.client.Client.get_remote` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_جلب_كوليكتيون` | `ecmwf.datastores.client.Client.get_collection` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_جلب_كوليكتيونس` | `ecmwf.datastores.client.Client.get_collections` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_جلب_ليسينسيس` | `ecmwf.datastores.client.Client.get_licences` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_دونلود_ريسولتس` | `ecmwf.datastores.client.Client.download_results` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_ريتريف` | `ecmwf.datastores.client.Client.retrieve` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_ستار_كوليكتيون` | `ecmwf.datastores.client.Client.star_collection` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_سوبميت` | `ecmwf.datastores.client.Client.submit` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_سوبميت_اند_انتظار_عند_ريسولتس` | `ecmwf.datastores.client.Client.submit_and_wait_on_results` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_ونستار_كوليكتيون` | `ecmwf.datastores.client.Client.unstar_collection` | دالة |
| `يكموف_داتاستوريس_كلينت_كلينت_يستيمات_كوستس` | `ecmwf.datastores.client.Client.estimate_costs` | دالة |
| `يكموف_داتاستوريس_وتيلس_توكين_ريبر` | `ecmwf.datastores.utils.token_repr` | دالة |
| `يكموف_داتاستوريس_وتيلس_سانيتيس_توكين` | `ecmwf.datastores.utils.sanitise_token` | دالة |
| `يكموف_داتاستوريس_وتيلس_نص_إلى_تاريخ_ووقت` | `ecmwf.datastores.utils.string_to_datetime` | دالة |
| `يكموف_داتاستوريس_وتيلس_هيديرس_ريبر` | `ecmwf.datastores.utils.headers_repr` | دالة |
| `يكموف_داتاستوريس_إعداد_إعداد_بريفيكس` | `ecmwf.datastores.config.CONFIG_PREFIX` | ثابت |
| `يكموف_داتاستوريس_إعداد_سوبورتيد_API_فيرسيون` | `ecmwf.datastores.config.SUPPORTED_API_VERSION` | ثابت |
