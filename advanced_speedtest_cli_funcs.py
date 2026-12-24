"""مولّد تلقائياً — مكتبة advanced_speedtest_cli لـ APL.

مكتبة advanced_speedtest_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية advanced_speedtest_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADVANCED_SPEEDTEST_CLI_FUNCS = {
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_إعداد": "advanced_speedtest_cli.speedtest.Config",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_إعداد_جلب_كوكيس_ملف_مسار": "advanced_speedtest_cli.speedtest.Config.get_cookies_file_path",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_ابليكاتيون": "advanced_speedtest_cli.speedtest.Application",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_ابليكاتيون_شغّل": "advanced_speedtest_cli.speedtest.Application.run",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_اوث_ماناجير": "advanced_speedtest_cli.speedtest.AuthManager",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_اوث_ماناجير_لوجاوت": "advanced_speedtest_cli.speedtest.AuthManager.logout",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_اوث_ماناجير_لوجين": "advanced_speedtest_cli.speedtest.AuthManager.login",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_بينج_تيست": "advanced_speedtest_cli.speedtest.PingTest",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_بينج_تيست_جلب_بينج_كولور": "advanced_speedtest_cli.speedtest.PingTest.get_ping_color",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_بينج_تيست_شغّل_بينج_تيست": "advanced_speedtest_cli.speedtest.PingTest.run_ping_test",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_بينج_تيست_كالكولات_بينج_إحصاءات": "advanced_speedtest_cli.speedtest.PingTest.calculate_ping_stats",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_حالة": "advanced_speedtest_cli.speedtest.State",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_حالة_جلب_سيرفير_ديسبلي": "advanced_speedtest_cli.speedtest.State.get_server_display",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_حالة_ضبط_سيرفير": "advanced_speedtest_cli.speedtest.State.set_server",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_حالة_لوجاوت": "advanced_speedtest_cli.speedtest.State.logout",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_حالة_لوجين": "advanced_speedtest_cli.speedtest.State.login",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_دونلود_تيست": "advanced_speedtest_cli.speedtest.DownloadTest",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_دونلود_تيست_شغّل_دونلود_تيست": "advanced_speedtest_cli.speedtest.DownloadTest.run_download_test",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_دونلود_تيست_شغّل_وبلود_تيست": "advanced_speedtest_cli.speedtest.DownloadTest.run_upload_test",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_دونلود_تيست_كونكورينت_بينج_مونيتور": "advanced_speedtest_cli.speedtest.DownloadTest.concurrent_ping_monitor",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_دونلود_تيست_هل_سبيد_ستابل": "advanced_speedtest_cli.speedtest.DownloadTest.is_speed_stable",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_دونلود_تيست_وقت_باسيد_دونلود": "advanced_speedtest_cli.speedtest.DownloadTest.time_based_download",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_ديسبلي": "advanced_speedtest_cli.speedtest.Display",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_ديسبلي_امسح_سكرين": "advanced_speedtest_cli.speedtest.Display.clear_screen",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_ديسبلي_برينت_بانير": "advanced_speedtest_cli.speedtest.Display.print_banner",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_ديسبلي_برينت_فوتير": "advanced_speedtest_cli.speedtest.Display.print_footer",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_ديسبلي_برينت_مينو": "advanced_speedtest_cli.speedtest.Display.print_menu",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_ديسبلي_برينت_هيدير": "advanced_speedtest_cli.speedtest.Display.print_header",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سبيد_تيست": "advanced_speedtest_cli.speedtest.SpeedTest",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سبيد_تيست_شار_ريسولتس": "advanced_speedtest_cli.speedtest.SpeedTest.share_results",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سبيد_تيست_شغّل_تيست": "advanced_speedtest_cli.speedtest.SpeedTest.run_test",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سبيد_تيست_شغّل_تيست_اند_شار": "advanced_speedtest_cli.speedtest.SpeedTest.run_test_and_share",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيتينجس_ماناجير": "advanced_speedtest_cli.speedtest.SettingsManager",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيتينجس_ماناجير_سيليكت_سبيدتيست_نمط": "advanced_speedtest_cli.speedtest.SettingsManager.select_speedtest_mode",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيتينجس_ماناجير_شو_سيتينجس": "advanced_speedtest_cli.speedtest.SettingsManager.show_settings",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيتينجس_ماناجير_ضبط_باراليل_كونيكتيونس": "advanced_speedtest_cli.speedtest.SettingsManager.set_parallel_connections",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيرفير_سيليكتيون_UI": "advanced_speedtest_cli.speedtest.ServerSelectionUI",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيرفير_سيليكتيون_UI_سيرتش_سيرفير": "advanced_speedtest_cli.speedtest.ServerSelectionUI.search_server",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيرفير_سيليكتيون_UI_سيليكت_سيرفير": "advanced_speedtest_cli.speedtest.ServerSelectionUI.select_server",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيرفير_ماناجير": "advanced_speedtest_cli.speedtest.ServerManager",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيرفير_ماناجير_بيك_عشوائي_سيرفير": "advanced_speedtest_cli.speedtest.ServerManager.pick_random_server",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيرفير_ماناجير_جلب_ديستانك_كولور": "advanced_speedtest_cli.speedtest.ServerManager.get_distance_color",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيرفير_ماناجير_جلب_سيرفير_ديسبلي_اسم": "advanced_speedtest_cli.speedtest.ServerManager.get_server_display_name",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيرفير_ماناجير_جلب_ور_إنشاء_انونيماوس_وسير": "advanced_speedtest_cli.speedtest.ServerManager.get_or_create_anonymous_user",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيرفير_ماناجير_فيتش_سيرتش_ريسولتس": "advanced_speedtest_cli.speedtest.ServerManager.fetch_search_results",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيرفير_ماناجير_فيتش_سيرفير_إعداد": "advanced_speedtest_cli.speedtest.ServerManager.fetch_server_config",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_كوكي_ماناجير": "advanced_speedtest_cli.speedtest.CookieManager",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_كوكي_ماناجير_احذف_كوكيس": "advanced_speedtest_cli.speedtest.CookieManager.delete_cookies",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_كوكي_ماناجير_جلب_كوكي_يكسبيراتيون": "advanced_speedtest_cli.speedtest.CookieManager.get_cookie_expiration",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_كوكي_ماناجير_جلب_مخزّن_وسيرس": "advanced_speedtest_cli.speedtest.CookieManager.get_cached_users",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_كوكي_ماناجير_حمّل_كوكيس": "advanced_speedtest_cli.speedtest.CookieManager.load_cookies",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_كوكي_ماناجير_حمّل_وسير_بيانات": "advanced_speedtest_cli.speedtest.CookieManager.load_user_data",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_كوكي_ماناجير_ساف_كوكيس": "advanced_speedtest_cli.speedtest.CookieManager.save_cookies",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_كوكي_ماناجير_ساف_وسير_بيانات": "advanced_speedtest_cli.speedtest.CookieManager.save_user_data",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_كوكي_ماناجير_هل_كوكي_منتهي": "advanced_speedtest_cli.speedtest.CookieManager.is_cookie_expired",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_لوجين_ماناجير": "advanced_speedtest_cli.speedtest.LoginManager",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_لوجين_ماناجير_فيتش_سيسيون_كوكي": "advanced_speedtest_cli.speedtest.LoginManager.fetch_session_cookie",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_لوجين_ماناجير_فيتش_وسير_ديتيلس": "advanced_speedtest_cli.speedtest.LoginManager.fetch_user_details",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_لوجين_ماناجير_فيريفي_مخزّن_لوجين": "advanced_speedtest_cli.speedtest.LoginManager.verify_cached_login",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_لوجين_ماناجير_لوجاوت_ويث_كوكيس": "advanced_speedtest_cli.speedtest.LoginManager.logout_with_cookies",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_لوجين_ماناجير_لوجين_ويث_كريدينتيالس": "advanced_speedtest_cli.speedtest.LoginManager.login_with_credentials",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_مين": "advanced_speedtest_cli.speedtest.main",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_مينو_هاندلير": "advanced_speedtest_cli.speedtest.MenuHandler",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_مينو_هاندلير_هاندل_مينو_تشويك": "advanced_speedtest_cli.speedtest.MenuHandler.handle_menu_choice",
}

ADVANCED_SPEEDTEST_CLI_CONSTS = {
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_إعداد_EMAIL": "advanced_speedtest_cli.speedtest.Config.EMAIL",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_إعداد_اوثور": "advanced_speedtest_cli.speedtest.Config.AUTHOR",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_إعداد_بانير": "advanced_speedtest_cli.speedtest.Config.BANNER",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_إعداد_جيثوب_REPO_LINK": "advanced_speedtest_cli.speedtest.Config.GITHUB_REPO_LINK",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_إعداد_سبيدتيست_LOGIN_API": "advanced_speedtest_cli.speedtest.Config.SPEEDTEST_LOGIN_API",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_إعداد_فيرسيون": "advanced_speedtest_cli.speedtest.Config.VERSION",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيرفير_ماناجير_USER_AGENT": "advanced_speedtest_cli.speedtest.ServerManager.USER_AGENT",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_سيرفير_ماناجير_إعداد_API": "advanced_speedtest_cli.speedtest.ServerManager.CONFIG_API",
    "ادڤانسد_سبيدتست_كلي_سبيدتيست_لوجين_ماناجير_USER_AGENT": "advanced_speedtest_cli.speedtest.LoginManager.USER_AGENT",
}

IMPORT_MODULES = ['advanced_speedtest_cli', 'advanced_speedtest_cli.speedtest']
IMPORT_CHECK = r"(?<![\w.])(?:advanced_speedtest_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADVANCED_SPEEDTEST_CLI_HELP = [
    "# advanced_speedtest_cli - مكتبة advanced_speedtest_cli للغة APL",
]

_ADVANCED_SPEEDTEST_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _advanced_speedtest_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADVANCED_SPEEDTEST_CLI_CONSTS:
        return ADVANCED_SPEEDTEST_CLI_CONSTS[word]
    if word in ADVANCED_SPEEDTEST_CLI_FUNCS:
        return ADVANCED_SPEEDTEST_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADVANCED_SPEEDTEST_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADVANCED_SPEEDTEST_CLI_TOKEN.sub(_advanced_speedtest_cli_replace, text)
