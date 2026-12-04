"""مولّد تلقائياً — مكتبة python_lsp_jsonrpc لـ APL.

مكتبة pylsp_jsonrpc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylsp_jsonrpc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_LSP_JSONRPC_FUNCS = {
    "بيلسب_جسونربك_ديسباتشيرس_ميثود_ديسباتشير": "pylsp_jsonrpc.dispatchers.MethodDispatcher",
    "بيلسب_جسونربك_ستريمس_جسون_ربك_تدفق_ريدير": "pylsp_jsonrpc.streams.JsonRpcStreamReader",
    "بيلسب_جسونربك_ستريمس_جسون_ربك_تدفق_ريدير_أغلق": "pylsp_jsonrpc.streams.JsonRpcStreamReader.close",
    "بيلسب_جسونربك_ستريمس_جسون_ربك_تدفق_ريدير_ليستين": "pylsp_jsonrpc.streams.JsonRpcStreamReader.listen",
    "بيلسب_جسونربك_ستريمس_جسون_ربك_تدفق_وريتير": "pylsp_jsonrpc.streams.JsonRpcStreamWriter",
    "بيلسب_جسونربك_ستريمس_جسون_ربك_تدفق_وريتير_أغلق": "pylsp_jsonrpc.streams.JsonRpcStreamWriter.close",
    "بيلسب_جسونربك_ستريمس_جسون_ربك_تدفق_وريتير_اكتب": "pylsp_jsonrpc.streams.JsonRpcStreamWriter.write",
    "بيلسب_جسونربك_كونفيرت_فيرسيون_معلومات": "pylsp_jsonrpc.convert_version_info",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_استثناء": "pylsp_jsonrpc.exceptions.JsonRpcException",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_استثناء_إلى_قاموس": "pylsp_jsonrpc.exceptions.JsonRpcException.to_dict",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_استثناء_سوبورتس_كود": "pylsp_jsonrpc.exceptions.JsonRpcException.supports_code",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_استثناء_فروم_قاموس": "pylsp_jsonrpc.exceptions.JsonRpcException.from_dict",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_بارس_خطأ": "pylsp_jsonrpc.exceptions.JsonRpcParseError",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ريكويست_كانسيليد": "pylsp_jsonrpc.exceptions.JsonRpcRequestCancelled",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_سيرفير_خطأ": "pylsp_jsonrpc.exceptions.JsonRpcServerError",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_سيرفير_خطأ_سوبورتس_كود": "pylsp_jsonrpc.exceptions.JsonRpcServerError.supports_code",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ميثود_نوت_فاوند": "pylsp_jsonrpc.exceptions.JsonRpcMethodNotFound",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ميثود_نوت_فاوند_من": "pylsp_jsonrpc.exceptions.JsonRpcMethodNotFound.of",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينتيرنال_خطأ": "pylsp_jsonrpc.exceptions.JsonRpcInternalError",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينتيرنال_خطأ_من": "pylsp_jsonrpc.exceptions.JsonRpcInternalError.of",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينفاليد_بارامس": "pylsp_jsonrpc.exceptions.JsonRpcInvalidParams",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينفاليد_ريكويست": "pylsp_jsonrpc.exceptions.JsonRpcInvalidRequest",
    "بيلسب_جسونربك_يندبوينت_يندبوينت": "pylsp_jsonrpc.endpoint.Endpoint",
    "بيلسب_جسونربك_يندبوينت_يندبوينت_استهلك": "pylsp_jsonrpc.endpoint.Endpoint.consume",
    "بيلسب_جسونربك_يندبوينت_يندبوينت_ريكويست": "pylsp_jsonrpc.endpoint.Endpoint.request",
    "بيلسب_جسونربك_يندبوينت_يندبوينت_شوتدون": "pylsp_jsonrpc.endpoint.Endpoint.shutdown",
    "بيلسب_جسونربك_يندبوينت_يندبوينت_نوتيفي": "pylsp_jsonrpc.endpoint.Endpoint.notify",
}

PYTHON_LSP_JSONRPC_CONSTS = {
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_بارس_خطأ_CODE": "pylsp_jsonrpc.exceptions.JsonRpcParseError.CODE",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_بارس_خطأ_ميساج": "pylsp_jsonrpc.exceptions.JsonRpcParseError.MESSAGE",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ريكويست_كانسيليد_CODE": "pylsp_jsonrpc.exceptions.JsonRpcRequestCancelled.CODE",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ريكويست_كانسيليد_ميساج": "pylsp_jsonrpc.exceptions.JsonRpcRequestCancelled.MESSAGE",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ميثود_نوت_فاوند_CODE": "pylsp_jsonrpc.exceptions.JsonRpcMethodNotFound.CODE",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ميثود_نوت_فاوند_ميساج": "pylsp_jsonrpc.exceptions.JsonRpcMethodNotFound.MESSAGE",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينتيرنال_خطأ_CODE": "pylsp_jsonrpc.exceptions.JsonRpcInternalError.CODE",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينتيرنال_خطأ_ميساج": "pylsp_jsonrpc.exceptions.JsonRpcInternalError.MESSAGE",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينفاليد_بارامس_CODE": "pylsp_jsonrpc.exceptions.JsonRpcInvalidParams.CODE",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينفاليد_بارامس_ميساج": "pylsp_jsonrpc.exceptions.JsonRpcInvalidParams.MESSAGE",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينفاليد_ريكويست_CODE": "pylsp_jsonrpc.exceptions.JsonRpcInvalidRequest.CODE",
    "بيلسب_جسونربك_يكسيبتيونس_جسون_ربك_ينفاليد_ريكويست_ميساج": "pylsp_jsonrpc.exceptions.JsonRpcInvalidRequest.MESSAGE",
    "بيلسب_جسونربك_يندبوينت_جسونربك_فيرسيون": "pylsp_jsonrpc.endpoint.JSONRPC_VERSION",
    "بيلسب_جسونربك_يندبوينت_كانسيل_ميثود": "pylsp_jsonrpc.endpoint.CANCEL_METHOD",
}

IMPORT_MODULES = ['pylsp_jsonrpc', 'pylsp_jsonrpc.dispatchers', 'pylsp_jsonrpc.endpoint', 'pylsp_jsonrpc.exceptions', 'pylsp_jsonrpc.streams']
IMPORT_CHECK = r"(?<![\w.])(?:pylsp_jsonrpc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_LSP_JSONRPC_HELP = [
    "# python_lsp_jsonrpc - مكتبة pylsp_jsonrpc للغة APL",
]

_PYTHON_LSP_JSONRPC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_lsp_jsonrpc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_LSP_JSONRPC_CONSTS:
        return PYTHON_LSP_JSONRPC_CONSTS[word]
    if word in PYTHON_LSP_JSONRPC_FUNCS:
        return PYTHON_LSP_JSONRPC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_LSP_JSONRPC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_LSP_JSONRPC_TOKEN.sub(_python_lsp_jsonrpc_replace, text)
