"""مولّد تلقائياً — مكتبة redash_toolbelt لـ APL.

مكتبة redash_toolbelt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية redash_toolbelt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REDASH_TOOLBELT_FUNCS = {
    "ريداش_تولبيلت_تاريخ_رانجيس_جلب_فرونتيند_فالس": "redash_toolbelt.date_ranges.get_frontend_vals",
    "ريداش_تولبيلت_تاريخ_رانجيس_كالكولات_رانجيس": "redash_toolbelt.date_ranges.calculate_ranges",
    "ريداش_تولبيلت_تاريخ_رانجيس_كالكولات_سينجليتونس": "redash_toolbelt.date_ranges.calculate_singletons",
    "ريداش_تولبيلت_كلينت_ريداش": "redash_toolbelt.client.Redash",
    "ريداش_تولبيلت_كلينت_ريداش_إنشاء_اليرت": "redash_toolbelt.client.Redash.create_alert",
    "ريداش_تولبيلت_كلينت_ريداش_إنشاء_بيانات_ساورك": "redash_toolbelt.client.Redash.create_data_source",
    "ريداش_تولبيلت_كلينت_ريداش_إنشاء_داشبورد": "redash_toolbelt.client.Redash.create_dashboard",
    "ريداش_تولبيلت_كلينت_ريداش_إنشاء_فافوريت": "redash_toolbelt.client.Redash.create_favorite",
    "ريداش_تولبيلت_كلينت_ريداش_إنشاء_كويري": "redash_toolbelt.client.Redash.create_query",
    "ريداش_تولبيلت_كلينت_ريداش_إنشاء_ويدجيت": "redash_toolbelt.client.Redash.create_widget",
    "ريداش_تولبيلت_كلينت_ريداش_اليرتس": "redash_toolbelt.client.Redash.alerts",
    "ريداش_تولبيلت_كلينت_ريداش_باجينات": "redash_toolbelt.client.Redash.paginate",
    "ريداش_تولبيلت_كلينت_ريداش_تيست_كريدينتيالس": "redash_toolbelt.client.Redash.test_credentials",
    "ريداش_تولبيلت_كلينت_ريداش_جلب_اليرت": "redash_toolbelt.client.Redash.get_alert",
    "ريداش_تولبيلت_كلينت_ريداش_جلب_بيانات_ساورسيس": "redash_toolbelt.client.Redash.get_data_sources",
    "ريداش_تولبيلت_كلينت_ريداش_جلب_بيانات_ساورك": "redash_toolbelt.client.Redash.get_data_source",
    "ريداش_تولبيلت_كلينت_ريداش_جلب_داشبورد": "redash_toolbelt.client.Redash.get_dashboard",
    "ريداش_تولبيلت_كلينت_ريداش_جلب_كويري": "redash_toolbelt.client.Redash.get_query",
    "ريداش_تولبيلت_كلينت_ريداش_حدّث_اليرت": "redash_toolbelt.client.Redash.update_alert",
    "ريداش_تولبيلت_كلينت_ريداش_حدّث_داشبورد": "redash_toolbelt.client.Redash.update_dashboard",
    "ريداش_تولبيلت_كلينت_ريداش_حدّث_فيسواليزاتيون": "redash_toolbelt.client.Redash.update_visualization",
    "ريداش_تولبيلت_كلينت_ريداش_حدّث_كويري": "redash_toolbelt.client.Redash.update_query",
    "ريداش_تولبيلت_كلينت_ريداش_داشبورد": "redash_toolbelt.client.Redash.dashboard",
    "ريداش_تولبيلت_كلينت_ريداش_داشبوردس": "redash_toolbelt.client.Redash.dashboards",
    "ريداش_تولبيلت_كلينت_ريداش_دوبليكات_داشبورد": "redash_toolbelt.client.Redash.duplicate_dashboard",
    "ريداش_تولبيلت_كلينت_ريداش_دوبليكات_كويري": "redash_toolbelt.client.Redash.duplicate_query",
    "ريداش_تولبيلت_كلينت_ريداش_ديسابل_وسير": "redash_toolbelt.client.Redash.disable_user",
    "ريداش_تولبيلت_كلينت_ريداش_ستشيدوليد_كويريس": "redash_toolbelt.client.Redash.scheduled_queries",
    "ريداش_تولبيلت_كلينت_ريداش_كويريس": "redash_toolbelt.client.Redash.queries",
    "ريداش_تولبيلت_كلينت_ريداش_وسيرس": "redash_toolbelt.client.Redash.users",
    "ريداش_تولبيلت_يكسامبليس_جد_تابل_ناميس_برينت_ديتيلس": "redash_toolbelt.examples.find_table_names.print_details",
    "ريداش_تولبيلت_يكسامبليس_جد_تابل_ناميس_برينت_سوماري": "redash_toolbelt.examples.find_table_names.print_summary",
    "ريداش_تولبيلت_يكسامبليس_جد_تابل_ناميس_تيست_1": "redash_toolbelt.examples.find_table_names.test_1",
    "ريداش_تولبيلت_يكسامبليس_جد_تابل_ناميس_تيست_2": "redash_toolbelt.examples.find_table_names.test_2",
    "ريداش_تولبيلت_يكسامبليس_جد_تابل_ناميس_تيست_3": "redash_toolbelt.examples.find_table_names.test_3",
    "ريداش_تولبيلت_يكسامبليس_جد_تابل_ناميس_تيست_4": "redash_toolbelt.examples.find_table_names.test_4",
    "ريداش_تولبيلت_يكسامبليس_جد_تابل_ناميس_تيست_5": "redash_toolbelt.examples.find_table_names.test_5",
    "ريداش_تولبيلت_يكسامبليس_جد_تابل_ناميس_تيست_6": "redash_toolbelt.examples.find_table_names.test_6",
    "ريداش_تولبيلت_يكسامبليس_جد_تابل_ناميس_تيست_7": "redash_toolbelt.examples.find_table_names.test_7",
    "ريداش_تولبيلت_يكسامبليس_جد_تابل_ناميس_تيست_8": "redash_toolbelt.examples.find_table_names.test_8",
    "ريداش_تولبيلت_يكسامبليس_جد_تابل_ناميس_تيست_9": "redash_toolbelt.examples.find_table_names.test_9",
    "ريداش_تولبيلت_يكسامبليس_جد_تابل_ناميس_جد_تابل_ناميس": "redash_toolbelt.examples.find_table_names.find_table_names",
    "ريداش_تولبيلت_يكسامبليس_جد_تابل_ناميس_فورمات_كويري": "redash_toolbelt.examples.find_table_names.format_query",
    "ريداش_تولبيلت_يكسامبليس_جد_تابل_ناميس_يكستراكت_تابل_ناميس": "redash_toolbelt.examples.find_table_names.extract_table_names",
    "ريداش_تولبيلت_يكسامبليس_جدبر_سكروب_لوكوب": "redash_toolbelt.examples.gdpr_scrub.Lookup",
    "ريداش_تولبيلت_يكسامبليس_جدبر_سكروب_لوكوب_تشيك_داشبورد": "redash_toolbelt.examples.gdpr_scrub.Lookup.check_dashboard",
    "ريداش_تولبيلت_يكسامبليس_جدبر_سكروب_لوكوب_تشيك_كويري": "redash_toolbelt.examples.gdpr_scrub.Lookup.check_query",
    "ريداش_تولبيلت_يكسامبليس_جدبر_سكروب_لوكوب_تشيك_كويري_نتيجة": "redash_toolbelt.examples.gdpr_scrub.Lookup.check_query_result",
    "ريداش_تولبيلت_يكسامبليس_جدبر_سكروب_لوكوب_لوكوب": "redash_toolbelt.examples.gdpr_scrub.Lookup.lookup",
    "ريداش_تولبيلت_يكسامبليس_ريفريش_داشبورد_جلب_كويريس_عند_داشبورد": "redash_toolbelt.examples.refresh_dashboard.get_queries_on_dashboard",
    "ريداش_تولبيلت_يكسامبليس_ريفريش_داشبورد_ريفريش_داشبورد": "redash_toolbelt.examples.refresh_dashboard.refresh_dashboard",
    "ريداش_تولبيلت_يكسامبليس_ريفريش_داشبورد_فورمات_تاريخ": "redash_toolbelt.examples.refresh_dashboard.format_date",
    "ريداش_تولبيلت_يكسامبليس_ريفريش_داشبورد_فورمات_تاريخ_مدى": "redash_toolbelt.examples.refresh_dashboard.format_date_range",
    "ريداش_تولبيلت_يكسامبليس_ريفريش_داشبورد_فيل_ديناميك_فال": "redash_toolbelt.examples.refresh_dashboard.fill_dynamic_val",
    "ريداش_تولبيلت_يكسامبليس_ريفريش_داشبورد_هل_تاريخ_مدى": "redash_toolbelt.examples.refresh_dashboard.is_date_range",
    "ريداش_تولبيلت_يكسامبليس_ريفريش_داشبورد_هل_ديناميك_بارام": "redash_toolbelt.examples.refresh_dashboard.is_dynamic_param",
    "ريداش_تولبيلت_يكسامبليس_ريفريش_كويري_بول_جوب": "redash_toolbelt.examples.refresh_query.poll_job",
    "ريداش_تولبيلت_يكسامبليس_ريفريش_كويري_جلب_فريش_كويري_نتيجة": "redash_toolbelt.examples.refresh_query.get_fresh_query_result",
    "ريداش_تولبيلت_يكسامبليس_كلون_داشبورد_اند_كويريس_دوبليكات": "redash_toolbelt.examples.clone_dashboard_and_queries.duplicate",
    "ريداش_تولبيلت_يكسامبليس_كويري_يكسبورت_ساف_كويريس": "redash_toolbelt.examples.query_export.save_queries",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_بروجريس_بار": "redash_toolbelt.examples.migrate.progress_bar",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_تشيك_بيانات_ساورسيس": "redash_toolbelt.examples.migrate.check_data_sources",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_جلب_ابي_مفتاح": "redash_toolbelt.examples.migrate.get_api_key",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_جلب_فروم_ديكتليست_حسب_مفتاح": "redash_toolbelt.examples.migrate.get_from_dictlist_by_key",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_جلب_ميتا": "redash_toolbelt.examples.migrate.get_meta",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_ديسابل_وسيرس": "redash_toolbelt.examples.migrate.disable_users",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_ساف_ميتا": "redash_toolbelt.examples.migrate.save_meta",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_ساف_ميتا_غلاف": "redash_toolbelt.examples.migrate.save_meta_wrapper",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_فاليد_وسير_ميتا": "redash_toolbelt.examples.migrate.valid_user_meta",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_فيكس_قردس_ريفس": "redash_toolbelt.examples.migrate.fix_qrds_refs",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_فيكس_كسف_كويريس": "redash_toolbelt.examples.migrate.fix_csv_queries",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_فيكس_كويريس": "redash_toolbelt.examples.migrate.fix_queries",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_كاست_مفاتيح_إلى_صحيح": "redash_toolbelt.examples.migrate.cast_keys_to_int",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_كونفيرت_ستشيدول": "redash_toolbelt.examples.migrate.convert_schedule",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_ماك_جلوبال_ميتا": "redash_toolbelt.examples.migrate.make_global_meta",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_وسير_نوت_فاوند_استثناء": "redash_toolbelt.examples.migrate.UserNotFoundException",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_وسير_ويث_ابي_مفتاح": "redash_toolbelt.examples.migrate.user_with_api_key",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_يمبورت_اليرتس": "redash_toolbelt.examples.migrate.import_alerts",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_يمبورت_بيانات_ساورسيس": "redash_toolbelt.examples.migrate.import_data_sources",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_يمبورت_جراوبس": "redash_toolbelt.examples.migrate.import_groups",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_يمبورت_داشبوردس": "redash_toolbelt.examples.migrate.import_dashboards",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_يمبورت_ديستيناتيونس": "redash_toolbelt.examples.migrate.import_destinations",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_يمبورت_فافوريتيس": "redash_toolbelt.examples.migrate.import_favorites",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_يمبورت_فيسواليزاتيونس": "redash_toolbelt.examples.migrate.import_visualizations",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_يمبورت_كويريس": "redash_toolbelt.examples.migrate.import_queries",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_يمبورت_وسيرس": "redash_toolbelt.examples.migrate.import_users",
    "ريداش_تولبيلت_يكسامبليس_ميجرات_ينيت": "redash_toolbelt.examples.migrate.init",
}

REDASH_TOOLBELT_CONSTS = {
}

IMPORT_MODULES = ['redash_toolbelt', 'redash_toolbelt.client', 'redash_toolbelt.date_ranges', 'redash_toolbelt.examples.clone_dashboard_and_queries', 'redash_toolbelt.examples.find_table_names', 'redash_toolbelt.examples.gdpr_scrub', 'redash_toolbelt.examples.migrate', 'redash_toolbelt.examples.query_export', 'redash_toolbelt.examples.refresh_dashboard', 'redash_toolbelt.examples.refresh_query']
IMPORT_CHECK = r"(?<![\w.])(?:redash_toolbelt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REDASH_TOOLBELT_HELP = [
    "# redash_toolbelt - مكتبة redash_toolbelt للغة APL",
]

_REDASH_TOOLBELT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _redash_toolbelt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REDASH_TOOLBELT_CONSTS:
        return REDASH_TOOLBELT_CONSTS[word]
    if word in REDASH_TOOLBELT_FUNCS:
        return REDASH_TOOLBELT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REDASH_TOOLBELT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REDASH_TOOLBELT_TOKEN.sub(_redash_toolbelt_replace, text)
