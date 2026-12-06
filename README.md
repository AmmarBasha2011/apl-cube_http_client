# مكتبة cube_http_client للغة APL

مكتبة cube_http للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cube_http`.

## التثبيت

```
عمار مكتبة تحميل cube_http_client
```

أو من داخل مشروعك:

```apl
استورد cube_http
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cube_http`، فلازم تكون متسطبة:

```
pip install cube-http-client
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 27، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوب_هتب_راوتيس_ف_1_اسينك_V_1_راوتيس` | `cube_http.routes.v1.AsyncV1Routes` | دالة |
| `كوب_هتب_راوتيس_ف_1_تزامن_V_1_راوتيس` | `cube_http.routes.v1.SyncV1Routes` | دالة |
| `كوب_هتب_راوتيس_ف_1_حمّل_اسينك_حمّل_راوت` | `cube_http.routes.v1.load.AsyncLoadRoute` | دالة |
| `كوب_هتب_راوتيس_ف_1_حمّل_اسينك_حمّل_راوت_حمّل` | `cube_http.routes.v1.load.AsyncLoadRoute.load` | دالة |
| `كوب_هتب_راوتيس_ف_1_حمّل_تزامن_حمّل_راوت` | `cube_http.routes.v1.load.SyncLoadRoute` | دالة |
| `كوب_هتب_راوتيس_ف_1_حمّل_تزامن_حمّل_راوت_حمّل` | `cube_http.routes.v1.load.SyncLoadRoute.load` | دالة |
| `كوب_هتب_راوتيس_ف_1_سقل_اسينك_سقل_راوت` | `cube_http.routes.v1.sql.AsyncSqlRoute` | دالة |
| `كوب_هتب_راوتيس_ف_1_سقل_اسينك_سقل_راوت_سقل` | `cube_http.routes.v1.sql.AsyncSqlRoute.sql` | دالة |
| `كوب_هتب_راوتيس_ف_1_سقل_تزامن_سقل_راوت` | `cube_http.routes.v1.sql.SyncSqlRoute` | دالة |
| `كوب_هتب_راوتيس_ف_1_سقل_تزامن_سقل_راوت_سقل` | `cube_http.routes.v1.sql.SyncSqlRoute.sql` | دالة |
| `كوب_هتب_راوتيس_ف_1_ميتا_اسينك_ميتا_راوت` | `cube_http.routes.v1.meta.AsyncMetaRoute` | دالة |
| `كوب_هتب_راوتيس_ف_1_ميتا_اسينك_ميتا_راوت_ميتا` | `cube_http.routes.v1.meta.AsyncMetaRoute.meta` | دالة |
| `كوب_هتب_راوتيس_ف_1_ميتا_تزامن_ميتا_راوت` | `cube_http.routes.v1.meta.SyncMetaRoute` | دالة |
| `كوب_هتب_راوتيس_ف_1_ميتا_تزامن_ميتا_راوت_ميتا` | `cube_http.routes.v1.meta.SyncMetaRoute.meta` | دالة |
| `كوب_هتب_كلينتس_أساس_كلينت` | `cube_http.clients.BaseClient` | دالة |
| `كوب_هتب_كلينتس_أساس_كلينت_خيارات` | `cube_http.clients.BaseClientOptions` | دالة |
| `كوب_هتب_كلينتس_اسينك_كلينت` | `cube_http.clients.AsyncClient` | دالة |
| `كوب_هتب_كلينتس_اسينك_كلينت_أغلق` | `cube_http.clients.AsyncClient.close` | دالة |
| `كوب_هتب_كلينتس_اسينك_كلينت_خيارات` | `cube_http.clients.AsyncClientOptions` | دالة |
| `كوب_هتب_كلينتس_اسينك_كلينت_ف_1` | `cube_http.clients.AsyncClient.v1` | دالة |
| `كوب_هتب_كلينتس_كلينت` | `cube_http.clients.Client` | دالة |
| `كوب_هتب_كلينتس_كلينت_أغلق` | `cube_http.clients.Client.close` | دالة |
| `كوب_هتب_كلينتس_كلينت_خيارات` | `cube_http.clients.ClientOptions` | دالة |
| `كوب_هتب_كلينتس_كلينت_ف_1` | `cube_http.clients.Client.v1` | دالة |
| `كوب_هتب_يكسك_ف_1_حمّل_V_1_حمّل_خطأ` | `cube_http.exc.v1.load.V1LoadError` | دالة |
| `كوب_هتب_يكسك_ف_1_سقل_V_1_سقل_خطأ` | `cube_http.exc.v1.sql.V1SqlError` | دالة |
| `كوب_هتب_يكسك_ف_1_ميتا_V_1_ميتا_خطأ` | `cube_http.exc.v1.meta.V1MetaError` | دالة |
