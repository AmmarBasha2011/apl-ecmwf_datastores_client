"""مولّد تلقائياً — مكتبة ecmwf_datastores_client لـ APL.

مكتبة ecmwf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ecmwf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ECMWF_DATASTORES_CLIENT_FUNCS = {
    "يكموف_داتاستوريس_إعداد_اقرأ_إعداد": "ecmwf.datastores.config.read_config",
    "يكموف_داتاستوريس_إعداد_جلب_إعداد": "ecmwf.datastores.config.get_config",
    "يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس": "ecmwf.datastores.processing.ApiResponse",
    "يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_باجيناتيد": "ecmwf.datastores.processing.ApiResponsePaginated",
    "يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_خطأ": "ecmwf.datastores.processing.ApiResponse.error",
    "يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_ديبوج": "ecmwf.datastores.processing.ApiResponse.debug",
    "يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_سجل": "ecmwf.datastores.processing.ApiResponse.log",
    "يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_سجل_ميساجيس": "ecmwf.datastores.processing.ApiResponse.log_messages",
    "يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_فروم_ريكويست": "ecmwf.datastores.processing.ApiResponse.from_request",
    "يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_معلومات": "ecmwf.datastores.processing.ApiResponse.info",
    "يكموف_داتاستوريس_بروسيسينج_ابي_ريسبونس_وارنينج": "ecmwf.datastores.processing.ApiResponse.warning",
    "يكموف_داتاستوريس_بروسيسينج_بروسيس": "ecmwf.datastores.processing.Process",
    "يكموف_داتاستوريس_بروسيسينج_بروسيس_ابلي_كونسترينتس": "ecmwf.datastores.processing.Process.apply_constraints",
    "يكموف_داتاستوريس_بروسيسينج_بروسيس_سوبميت": "ecmwf.datastores.processing.Process.submit",
    "يكموف_داتاستوريس_بروسيسينج_بروسيس_يستيمات_كوستس": "ecmwf.datastores.processing.Process.estimate_costs",
    "يكموف_داتاستوريس_بروسيسينج_بروسيسيس": "ecmwf.datastores.processing.Processes",
    "يكموف_داتاستوريس_بروسيسينج_بروسيسينج": "ecmwf.datastores.processing.Processing",
    "يكموف_داتاستوريس_بروسيسينج_بروسيسينج_احذف": "ecmwf.datastores.processing.Processing.delete",
    "يكموف_داتاستوريس_بروسيسينج_بروسيسينج_جلب_بروسيس": "ecmwf.datastores.processing.Processing.get_process",
    "يكموف_داتاستوريس_بروسيسينج_بروسيسينج_جلب_بروسيسيس": "ecmwf.datastores.processing.Processing.get_processes",
    "يكموف_داتاستوريس_بروسيسينج_بروسيسينج_جلب_جوب": "ecmwf.datastores.processing.Processing.get_job",
    "يكموف_داتاستوريس_بروسيسينج_بروسيسينج_جلب_جوبس": "ecmwf.datastores.processing.Processing.get_jobs",
    "يكموف_داتاستوريس_بروسيسينج_بروسيسينج_سوبميت": "ecmwf.datastores.processing.Processing.submit",
    "يكموف_داتاستوريس_بروسيسينج_بروسيسينج_فيليد_خطأ": "ecmwf.datastores.processing.ProcessingFailedError",
    "يكموف_داتاستوريس_بروسيسينج_جلب_ليفيل_اند_ميساج": "ecmwf.datastores.processing.get_level_and_message",
    "يكموف_داتاستوريس_بروسيسينج_جوب": "ecmwf.datastores.processing.Job",
    "يكموف_داتاستوريس_بروسيسينج_جوب_جلب_ريموت": "ecmwf.datastores.processing.Job.get_remote",
    "يكموف_داتاستوريس_بروسيسينج_جوبس": "ecmwf.datastores.processing.Jobs",
    "يكموف_داتاستوريس_بروسيسينج_خطأ_جسون_إلى_ميساج": "ecmwf.datastores.processing.error_json_to_message",
    "يكموف_داتاستوريس_بروسيسينج_دونلود_خطأ": "ecmwf.datastores.processing.DownloadError",
    "يكموف_داتاستوريس_بروسيسينج_ريسولتس": "ecmwf.datastores.processing.Results",
    "يكموف_داتاستوريس_بروسيسينج_ريسولتس_دونلود": "ecmwf.datastores.processing.Results.download",
    "يكموف_داتاستوريس_بروسيسينج_ريكويست_كوارجس": "ecmwf.datastores.processing.RequestKwargs",
    "يكموف_داتاستوريس_بروسيسينج_ريموت": "ecmwf.datastores.processing.Remote",
    "يكموف_داتاستوريس_بروسيسينج_ريموت_احذف": "ecmwf.datastores.processing.Remote.delete",
    "يكموف_داتاستوريس_بروسيسينج_ريموت_جلب_ريسولتس": "ecmwf.datastores.processing.Remote.get_results",
    "يكموف_داتاستوريس_بروسيسينج_ريموت_جلب_ريسيبت": "ecmwf.datastores.processing.Remote.get_receipt",
    "يكموف_داتاستوريس_بروسيسينج_ريموت_حدّث": "ecmwf.datastores.processing.Remote.update",
    "يكموف_داتاستوريس_بروسيسينج_ريموت_خطأ": "ecmwf.datastores.processing.Remote.error",
    "يكموف_داتاستوريس_بروسيسينج_ريموت_دونلود": "ecmwf.datastores.processing.Remote.download",
    "يكموف_داتاستوريس_بروسيسينج_ريموت_ديبوج": "ecmwf.datastores.processing.Remote.debug",
    "يكموف_داتاستوريس_بروسيسينج_ريموت_ريبلي": "ecmwf.datastores.processing.Remote.reply",
    "يكموف_داتاستوريس_بروسيسينج_ريموت_سجل": "ecmwf.datastores.processing.Remote.log",
    "يكموف_داتاستوريس_بروسيسينج_ريموت_معلومات": "ecmwf.datastores.processing.Remote.info",
    "يكموف_داتاستوريس_بروسيسينج_ريموت_وارنينج": "ecmwf.datastores.processing.Remote.warning",
    "يكموف_داتاستوريس_بروسيسينج_سجل": "ecmwf.datastores.processing.log",
    "يكموف_داتاستوريس_بروسيسينج_كادس_ريس_فور_ستاتوس": "ecmwf.datastores.processing.cads_raise_for_status",
    "يكموف_داتاستوريس_بروسيسينج_لينك_خطأ": "ecmwf.datastores.processing.LinkError",
    "يكموف_داتاستوريس_بروفيل_بروفيل": "ecmwf.datastores.profile.Profile",
    "يكموف_داتاستوريس_بروفيل_بروفيل_اكسيبت_ليسينك": "ecmwf.datastores.profile.Profile.accept_licence",
    "يكموف_داتاستوريس_بروفيل_بروفيل_اكسيبتيد_ليسينسيس": "ecmwf.datastores.profile.Profile.accepted_licences",
    "يكموف_داتاستوريس_بروفيل_بروفيل_تشيك_اوثينتيكاتيون": "ecmwf.datastores.profile.Profile.check_authentication",
    "يكموف_داتاستوريس_بروفيل_بروفيل_ستار_كوليكتيون": "ecmwf.datastores.profile.Profile.star_collection",
    "يكموف_داتاستوريس_بروفيل_بروفيل_ونستار_كوليكتيون": "ecmwf.datastores.profile.Profile.unstar_collection",
    "يكموف_داتاستوريس_كاتالوجوي_كاتالوجوي": "ecmwf.datastores.catalogue.Catalogue",
    "يكموف_داتاستوريس_كاتالوجوي_كاتالوجوي_جلب_كوليكتيون": "ecmwf.datastores.catalogue.Catalogue.get_collection",
    "يكموف_داتاستوريس_كاتالوجوي_كاتالوجوي_جلب_كوليكتيونس": "ecmwf.datastores.catalogue.Catalogue.get_collections",
    "يكموف_داتاستوريس_كاتالوجوي_كاتالوجوي_جلب_ليسينسيس": "ecmwf.datastores.catalogue.Catalogue.get_licenses",
    "يكموف_داتاستوريس_كاتالوجوي_كوليكتيون": "ecmwf.datastores.catalogue.Collection",
    "يكموف_داتاستوريس_كاتالوجوي_كوليكتيون_ابلي_كونسترينتس": "ecmwf.datastores.catalogue.Collection.apply_constraints",
    "يكموف_داتاستوريس_كاتالوجوي_كوليكتيون_سوبميت": "ecmwf.datastores.catalogue.Collection.submit",
    "يكموف_داتاستوريس_كاتالوجوي_كوليكتيون_يستيمات_كوستس": "ecmwf.datastores.catalogue.Collection.estimate_costs",
    "يكموف_داتاستوريس_كاتالوجوي_كوليكتيونس": "ecmwf.datastores.catalogue.Collections",
    "يكموف_داتاستوريس_كلينت_كلينت": "ecmwf.datastores.client.Client",
    "يكموف_داتاستوريس_كلينت_كلينت_ابلي_كونسترينتس": "ecmwf.datastores.client.Client.apply_constraints",
    "يكموف_داتاستوريس_كلينت_كلينت_احذف": "ecmwf.datastores.client.Client.delete",
    "يكموف_داتاستوريس_كلينت_كلينت_اكسيبت_ليسينك": "ecmwf.datastores.client.Client.accept_licence",
    "يكموف_داتاستوريس_كلينت_كلينت_تشيك_اوثينتيكاتيون": "ecmwf.datastores.client.Client.check_authentication",
    "يكموف_داتاستوريس_كلينت_كلينت_جلب_اكسيبتيد_ليسينسيس": "ecmwf.datastores.client.Client.get_accepted_licences",
    "يكموف_داتاستوريس_كلينت_كلينت_جلب_بروسيس": "ecmwf.datastores.client.Client.get_process",
    "يكموف_داتاستوريس_كلينت_كلينت_جلب_بروسيسيس": "ecmwf.datastores.client.Client.get_processes",
    "يكموف_داتاستوريس_كلينت_كلينت_جلب_جوبس": "ecmwf.datastores.client.Client.get_jobs",
    "يكموف_داتاستوريس_كلينت_كلينت_جلب_ريسولتس": "ecmwf.datastores.client.Client.get_results",
    "يكموف_داتاستوريس_كلينت_كلينت_جلب_ريسيبت": "ecmwf.datastores.client.Client.get_receipt",
    "يكموف_داتاستوريس_كلينت_كلينت_جلب_ريموت": "ecmwf.datastores.client.Client.get_remote",
    "يكموف_داتاستوريس_كلينت_كلينت_جلب_كوليكتيون": "ecmwf.datastores.client.Client.get_collection",
    "يكموف_داتاستوريس_كلينت_كلينت_جلب_كوليكتيونس": "ecmwf.datastores.client.Client.get_collections",
    "يكموف_داتاستوريس_كلينت_كلينت_جلب_ليسينسيس": "ecmwf.datastores.client.Client.get_licences",
    "يكموف_داتاستوريس_كلينت_كلينت_دونلود_ريسولتس": "ecmwf.datastores.client.Client.download_results",
    "يكموف_داتاستوريس_كلينت_كلينت_ريتريف": "ecmwf.datastores.client.Client.retrieve",
    "يكموف_داتاستوريس_كلينت_كلينت_ستار_كوليكتيون": "ecmwf.datastores.client.Client.star_collection",
    "يكموف_داتاستوريس_كلينت_كلينت_سوبميت": "ecmwf.datastores.client.Client.submit",
    "يكموف_داتاستوريس_كلينت_كلينت_سوبميت_اند_انتظار_عند_ريسولتس": "ecmwf.datastores.client.Client.submit_and_wait_on_results",
    "يكموف_داتاستوريس_كلينت_كلينت_ونستار_كوليكتيون": "ecmwf.datastores.client.Client.unstar_collection",
    "يكموف_داتاستوريس_كلينت_كلينت_يستيمات_كوستس": "ecmwf.datastores.client.Client.estimate_costs",
    "يكموف_داتاستوريس_وتيلس_توكين_ريبر": "ecmwf.datastores.utils.token_repr",
    "يكموف_داتاستوريس_وتيلس_سانيتيس_توكين": "ecmwf.datastores.utils.sanitise_token",
    "يكموف_داتاستوريس_وتيلس_نص_إلى_تاريخ_ووقت": "ecmwf.datastores.utils.string_to_datetime",
    "يكموف_داتاستوريس_وتيلس_هيديرس_ريبر": "ecmwf.datastores.utils.headers_repr",
}

ECMWF_DATASTORES_CLIENT_CONSTS = {
    "يكموف_داتاستوريس_إعداد_إعداد_بريفيكس": "ecmwf.datastores.config.CONFIG_PREFIX",
    "يكموف_داتاستوريس_إعداد_سوبورتيد_API_فيرسيون": "ecmwf.datastores.config.SUPPORTED_API_VERSION",
}

IMPORT_MODULES = ['ecmwf', 'ecmwf.datastores.catalogue', 'ecmwf.datastores.client', 'ecmwf.datastores.config', 'ecmwf.datastores.processing', 'ecmwf.datastores.profile', 'ecmwf.datastores.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ecmwf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ECMWF_DATASTORES_CLIENT_HELP = [
    "# ecmwf_datastores_client - مكتبة ecmwf للغة APL",
]

_ECMWF_DATASTORES_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ecmwf_datastores_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ECMWF_DATASTORES_CLIENT_CONSTS:
        return ECMWF_DATASTORES_CLIENT_CONSTS[word]
    if word in ECMWF_DATASTORES_CLIENT_FUNCS:
        return ECMWF_DATASTORES_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ECMWF_DATASTORES_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ECMWF_DATASTORES_CLIENT_TOKEN.sub(_ecmwf_datastores_client_replace, text)
