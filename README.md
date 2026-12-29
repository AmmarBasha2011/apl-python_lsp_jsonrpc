Last updated: 2026-12-04

# مكتبة python_lsp_jsonrpc للغة APL

مكتبة pylsp_jsonrpc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pylsp_jsonrpc`.

## التثبيت

```
عمار مكتبة تحميل python_lsp_jsonrpc
```

أو من داخل مشروعك:

```apl
استورد pylsp_jsonrpc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pylsp_jsonrpc`، فلازم تكون متسطبة:

```
pip install python-lsp-jsonrpc
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 27، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيلسب_جسونربك_ديسباتشيرس_ميثود_ديسباتشير` | `pylsp_jsonrpc.dispatchers.MethodDispatcher` | دالة |
| `بيلسب_جسونربك_ستريمس_جسون_ربك_تدفق_ريدير` | `pylsp_jsonrpc.streams.JsonRpcStreamReader` | دالة |
| `بيلسب_جسونربك_ستريمس_جسون_ربك_تدفق_ريدير_أغلق` | `pylsp_jsonrpc.streams.JsonRpcStreamReader.close` | دالة |
| `بيلسب_جسونربك_ستريمس_جسون_ربك_تدفق_ريدير_ليستين` | `pylsp_jsonrpc.streams.JsonRpcStreamReader.listen` | دالة |
| `بيلسب_جسونربك_ستريمس_جسون_ربك_تدفق_وريتير` | `pylsp_jsonrpc.streams.JsonRpcStreamWriter` | دالة |
| `بيلسب_جسونربك_ستريمس_جسون_ربك_تدفق_وريتير_أغلق` | `pylsp_jsonrpc.streams.JsonRpcStreamWriter.close` | دالة |
| `بيلسب_جسونربك_ستريمس_جسون_ربك_تدفق_وريتير_اكتب` | `pylsp_jsonrpc.streams.JsonRpcStreamWriter.write` | دالة |
| `بيلسب_جسونربك_كونفيرت_فيرسيون_معلومات` | `pylsp_jsonrpc.convert_version_info` | دالة |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_استثناء` | `pylsp_jsonrpc.exceptions.JsonRpcException` | دالة |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_استثناء_إلى_قاموس` | `pylsp_jsonrpc.exceptions.JsonRpcException.to_dict` | دالة |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_استثناء_سوبورتس_كود` | `pylsp_jsonrpc.exceptions.JsonRpcException.supports_code` | دالة |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_استثناء_فروم_قاموس` | `pylsp_jsonrpc.exceptions.JsonRpcException.from_dict` | دالة |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_بارس_خطأ` | `pylsp_jsonrpc.exceptions.JsonRpcParseError` | دالة |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ريكويست_كانسيليد` | `pylsp_jsonrpc.exceptions.JsonRpcRequestCancelled` | دالة |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_سيرفير_خطأ` | `pylsp_jsonrpc.exceptions.JsonRpcServerError` | دالة |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_سيرفير_خطأ_سوبورتس_كود` | `pylsp_jsonrpc.exceptions.JsonRpcServerError.supports_code` | دالة |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ميثود_نوت_فاوند` | `pylsp_jsonrpc.exceptions.JsonRpcMethodNotFound` | دالة |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ميثود_نوت_فاوند_من` | `pylsp_jsonrpc.exceptions.JsonRpcMethodNotFound.of` | دالة |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينتيرنال_خطأ` | `pylsp_jsonrpc.exceptions.JsonRpcInternalError` | دالة |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينتيرنال_خطأ_من` | `pylsp_jsonrpc.exceptions.JsonRpcInternalError.of` | دالة |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينفاليد_بارامس` | `pylsp_jsonrpc.exceptions.JsonRpcInvalidParams` | دالة |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينفاليد_ريكويست` | `pylsp_jsonrpc.exceptions.JsonRpcInvalidRequest` | دالة |
| `بيلسب_جسونربك_يندبوينت_يندبوينت` | `pylsp_jsonrpc.endpoint.Endpoint` | دالة |
| `بيلسب_جسونربك_يندبوينت_يندبوينت_استهلك` | `pylsp_jsonrpc.endpoint.Endpoint.consume` | دالة |
| `بيلسب_جسونربك_يندبوينت_يندبوينت_ريكويست` | `pylsp_jsonrpc.endpoint.Endpoint.request` | دالة |
| `بيلسب_جسونربك_يندبوينت_يندبوينت_شوتدون` | `pylsp_jsonrpc.endpoint.Endpoint.shutdown` | دالة |
| `بيلسب_جسونربك_يندبوينت_يندبوينت_نوتيفي` | `pylsp_jsonrpc.endpoint.Endpoint.notify` | دالة |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_بارس_خطأ_CODE` | `pylsp_jsonrpc.exceptions.JsonRpcParseError.CODE` | ثابت |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_بارس_خطأ_ميساج` | `pylsp_jsonrpc.exceptions.JsonRpcParseError.MESSAGE` | ثابت |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ريكويست_كانسيليد_CODE` | `pylsp_jsonrpc.exceptions.JsonRpcRequestCancelled.CODE` | ثابت |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ريكويست_كانسيليد_ميساج` | `pylsp_jsonrpc.exceptions.JsonRpcRequestCancelled.MESSAGE` | ثابت |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ميثود_نوت_فاوند_CODE` | `pylsp_jsonrpc.exceptions.JsonRpcMethodNotFound.CODE` | ثابت |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ميثود_نوت_فاوند_ميساج` | `pylsp_jsonrpc.exceptions.JsonRpcMethodNotFound.MESSAGE` | ثابت |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينتيرنال_خطأ_CODE` | `pylsp_jsonrpc.exceptions.JsonRpcInternalError.CODE` | ثابت |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينتيرنال_خطأ_ميساج` | `pylsp_jsonrpc.exceptions.JsonRpcInternalError.MESSAGE` | ثابت |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينفاليد_بارامس_CODE` | `pylsp_jsonrpc.exceptions.JsonRpcInvalidParams.CODE` | ثابت |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينفاليد_بارامس_ميساج` | `pylsp_jsonrpc.exceptions.JsonRpcInvalidParams.MESSAGE` | ثابت |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينفاليد_ريكويست_CODE` | `pylsp_jsonrpc.exceptions.JsonRpcInvalidRequest.CODE` | ثابت |
| `بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينفاليد_ريكويست_ميساج` | `pylsp_jsonrpc.exceptions.JsonRpcInvalidRequest.MESSAGE` | ثابت |
| `بيلسب_جسونربك_يندبوينت_جسونربك_فيرسيون` | `pylsp_jsonrpc.endpoint.JSONRPC_VERSION` | ثابت |
| `بيلسب_جسونربك_يندبوينت_كانسيل_ميثود` | `pylsp_jsonrpc.endpoint.CANCEL_METHOD` | ثابت |
