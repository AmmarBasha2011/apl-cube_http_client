"""مولّد تلقائياً — مكتبة cube_http_client لـ APL.

مكتبة cube_http للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cube_http، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CUBE_HTTP_CLIENT_FUNCS = {
    "كوب_هتب_راوتيس_ف_1_اسينك_V_1_راوتيس": "cube_http.routes.v1.AsyncV1Routes",
    "كوب_هتب_راوتيس_ف_1_تزامن_V_1_راوتيس": "cube_http.routes.v1.SyncV1Routes",
    "كوب_هتب_راوتيس_ف_1_حمّل_اسينك_حمّل_راوت": "cube_http.routes.v1.load.AsyncLoadRoute",
    "كوب_هتب_راوتيس_ف_1_حمّل_اسينك_حمّل_راوت_حمّل": "cube_http.routes.v1.load.AsyncLoadRoute.load",
    "كوب_هتب_راوتيس_ف_1_حمّل_تزامن_حمّل_راوت": "cube_http.routes.v1.load.SyncLoadRoute",
    "كوب_هتب_راوتيس_ف_1_حمّل_تزامن_حمّل_راوت_حمّل": "cube_http.routes.v1.load.SyncLoadRoute.load",
    "كوب_هتب_راوتيس_ف_1_سقل_اسينك_سقل_راوت": "cube_http.routes.v1.sql.AsyncSqlRoute",
    "كوب_هتب_راوتيس_ف_1_سقل_اسينك_سقل_راوت_سقل": "cube_http.routes.v1.sql.AsyncSqlRoute.sql",
    "كوب_هتب_راوتيس_ف_1_سقل_تزامن_سقل_راوت": "cube_http.routes.v1.sql.SyncSqlRoute",
    "كوب_هتب_راوتيس_ف_1_سقل_تزامن_سقل_راوت_سقل": "cube_http.routes.v1.sql.SyncSqlRoute.sql",
    "كوب_هتب_راوتيس_ف_1_ميتا_اسينك_ميتا_راوت": "cube_http.routes.v1.meta.AsyncMetaRoute",
    "كوب_هتب_راوتيس_ف_1_ميتا_اسينك_ميتا_راوت_ميتا": "cube_http.routes.v1.meta.AsyncMetaRoute.meta",
    "كوب_هتب_راوتيس_ف_1_ميتا_تزامن_ميتا_راوت": "cube_http.routes.v1.meta.SyncMetaRoute",
    "كوب_هتب_راوتيس_ف_1_ميتا_تزامن_ميتا_راوت_ميتا": "cube_http.routes.v1.meta.SyncMetaRoute.meta",
    "كوب_هتب_كلينتس_أساس_كلينت": "cube_http.clients.BaseClient",
    "كوب_هتب_كلينتس_أساس_كلينت_خيارات": "cube_http.clients.BaseClientOptions",
    "كوب_هتب_كلينتس_اسينك_كلينت": "cube_http.clients.AsyncClient",
    "كوب_هتب_كلينتس_اسينك_كلينت_أغلق": "cube_http.clients.AsyncClient.close",
    "كوب_هتب_كلينتس_اسينك_كلينت_خيارات": "cube_http.clients.AsyncClientOptions",
    "كوب_هتب_كلينتس_اسينك_كلينت_ف_1": "cube_http.clients.AsyncClient.v1",
    "كوب_هتب_كلينتس_كلينت": "cube_http.clients.Client",
    "كوب_هتب_كلينتس_كلينت_أغلق": "cube_http.clients.Client.close",
    "كوب_هتب_كلينتس_كلينت_خيارات": "cube_http.clients.ClientOptions",
    "كوب_هتب_كلينتس_كلينت_ف_1": "cube_http.clients.Client.v1",
    "كوب_هتب_يكسك_ف_1_حمّل_V_1_حمّل_خطأ": "cube_http.exc.v1.load.V1LoadError",
    "كوب_هتب_يكسك_ف_1_سقل_V_1_سقل_خطأ": "cube_http.exc.v1.sql.V1SqlError",
    "كوب_هتب_يكسك_ف_1_ميتا_V_1_ميتا_خطأ": "cube_http.exc.v1.meta.V1MetaError",
}

CUBE_HTTP_CLIENT_CONSTS = {
}

IMPORT_MODULES = ['cube_http', 'cube_http.clients', 'cube_http.exc.v1.load', 'cube_http.exc.v1.meta', 'cube_http.exc.v1.sql', 'cube_http.routes.v1', 'cube_http.routes.v1.load', 'cube_http.routes.v1.meta', 'cube_http.routes.v1.sql']
IMPORT_CHECK = r"(?<![\w.])(?:cube_http)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CUBE_HTTP_CLIENT_HELP = [
    "# cube_http_client - مكتبة cube_http للغة APL",
]

_CUBE_HTTP_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cube_http_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CUBE_HTTP_CLIENT_CONSTS:
        return CUBE_HTTP_CLIENT_CONSTS[word]
    if word in CUBE_HTTP_CLIENT_FUNCS:
        return CUBE_HTTP_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CUBE_HTTP_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CUBE_HTTP_CLIENT_TOKEN.sub(_cube_http_client_replace, text)
