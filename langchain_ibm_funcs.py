"""مولّد تلقائياً — مكتبة langchain_ibm لـ APL.

مكتبة langchain_ibm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_ibm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_IBM_FUNCS = {
    "مكتبة_اجينت_تولكيتس_وتيليتي_تولكيت_واتسونكس_تول": "langchain_ibm.agent_toolkits.utility.toolkit.WatsonxTool",
    "مكتبة_اجينت_تولكيتس_وتيليتي_تولكيت_واتسونكس_تول_ضبط_تول_إعداد": "langchain_ibm.agent_toolkits.utility.toolkit.WatsonxTool.set_tool_config",
    "مكتبة_اجينت_تولكيتس_وتيليتي_تولكيت_واتسونكس_تول_فاليدات_تول": "langchain_ibm.agent_toolkits.utility.toolkit.WatsonxTool.validate_tool",
    "مكتبة_اجينت_تولكيتس_وتيليتي_تولكيت_واتسونكس_تول_موديل_بوست_ينيت": "langchain_ibm.agent_toolkits.utility.toolkit.WatsonxTool.model_post_init",
    "مكتبة_اجينت_تولكيتس_وتيليتي_تولكيت_واتسونكس_تولكيت": "langchain_ibm.agent_toolkits.utility.toolkit.WatsonxToolkit",
    "مكتبة_اجينت_تولكيتس_وتيليتي_تولكيت_واتسونكس_تولكيت_جلب_تول": "langchain_ibm.agent_toolkits.utility.toolkit.WatsonxToolkit.get_tool",
    "مكتبة_اجينت_تولكيتس_وتيليتي_تولكيت_واتسونكس_تولكيت_جلب_تولس": "langchain_ibm.agent_toolkits.utility.toolkit.WatsonxToolkit.get_tools",
    "مكتبة_اجينت_تولكيتس_وتيليتي_تولكيت_واتسونكس_تولكيت_فاليدات_ينفيرونمينت": "langchain_ibm.agent_toolkits.utility.toolkit.WatsonxToolkit.validate_environment",
    "مكتبة_اجينت_تولكيتس_وتيليتي_تولكيت_واتسونكس_تولكيت_موديل_بوست_ينيت": "langchain_ibm.agent_toolkits.utility.toolkit.WatsonxToolkit.model_post_init",
    "مكتبة_اجينت_تولكيتس_وتيليتي_وتيلس_كونفيرت_إلى_واتسونكس_تول": "langchain_ibm.agent_toolkits.utility.utils.convert_to_watsonx_tool",
    "مكتبة_تشات_موديلس_تشات_واتسونكس": "langchain_ibm.chat_models.ChatWatsonx",
    "مكتبة_تشات_موديلس_تشات_واتسونكس_بيند_تولس": "langchain_ibm.chat_models.ChatWatsonx.bind_tools",
    "مكتبة_تشات_موديلس_تشات_واتسونكس_فاليدات_ينفيرونمينت": "langchain_ibm.chat_models.ChatWatsonx.validate_environment",
    "مكتبة_تشات_موديلس_تشات_واتسونكس_هل_لك_سيرياليزابل": "langchain_ibm.chat_models.ChatWatsonx.is_lc_serializable",
    "مكتبة_تشات_موديلس_تشات_واتسونكس_ويث_ستروكتوريد_اوتبوت": "langchain_ibm.chat_models.ChatWatsonx.with_structured_output",
    "مكتبة_ريرانك_واتسونكس_ريرانك": "langchain_ibm.rerank.WatsonxRerank",
    "مكتبة_ريرانك_واتسونكس_ريرانك_ريرانك": "langchain_ibm.rerank.WatsonxRerank.rerank",
    "مكتبة_ريرانك_واتسونكس_ريرانك_فاليدات_ينفيرونمينت": "langchain_ibm.rerank.WatsonxRerank.validate_environment",
    "مكتبة_ريرانك_واتسونكس_ريرانك_كومبريس_دوكومينتس": "langchain_ibm.rerank.WatsonxRerank.compress_documents",
    "مكتبة_لمس_واتسونكس_LLM": "langchain_ibm.llms.WatsonxLLM",
    "مكتبة_لمس_واتسونكس_LLM_جلب_توكين_يدس": "langchain_ibm.llms.WatsonxLLM.get_token_ids",
    "مكتبة_لمس_واتسونكس_LLM_جلب_نوم_توكينس": "langchain_ibm.llms.WatsonxLLM.get_num_tokens",
    "مكتبة_لمس_واتسونكس_LLM_فاليدات_ينفيرونمينت": "langchain_ibm.llms.WatsonxLLM.validate_environment",
    "مكتبة_لمس_واتسونكس_LLM_هل_لك_سيرياليزابل": "langchain_ibm.llms.WatsonxLLM.is_lc_serializable",
    "مكتبة_وتيلس_اسينك_جاتيوي_خطأ_هاندلير": "langchain_ibm.utils.async_gateway_error_handler",
    "مكتبة_وتيلس_تشيك_دوبليكات_تشات_بارامس": "langchain_ibm.utils.check_duplicate_chat_params",
    "مكتبة_وتيلس_تشيك_فور_اتريبوت": "langchain_ibm.utils.check_for_attribute",
    "مكتبة_وتيلس_جاتيوي_خطأ_هاندلير": "langchain_ibm.utils.gateway_error_handler",
    "مكتبة_وتيلس_ريسولف_واتسونكس_كريدينتيالس": "langchain_ibm.utils.resolve_watsonx_credentials",
    "مكتبة_وتيلس_سيكريت_فروم_ينف_مولتي": "langchain_ibm.utils.secret_from_env_multi",
    "مكتبة_وتيلس_فاليدات_سكوب_ويث_موديل_يد": "langchain_ibm.utils.validate_scope_with_model_id",
    "مكتبة_وتيلس_نورماليز_ابي_مفتاح": "langchain_ibm.utils.normalize_api_key",
    "مكتبة_وتيلس_نورماليز_تول_ارجومينتس": "langchain_ibm.utils.normalize_tool_arguments",
    "مكتبة_وتيلس_يكستراكت_بارامس": "langchain_ibm.utils.extract_params",
    "مكتبة_وتيلس_يكستراكت_تشات_بارامس": "langchain_ibm.utils.extract_chat_params",
    "مكتبة_يمبيدينجس_واتسونكس_يمبيدينجس": "langchain_ibm.embeddings.WatsonxEmbeddings",
    "مكتبة_يمبيدينجس_واتسونكس_يمبيدينجس_ايمبيد_دوكومينتس": "langchain_ibm.embeddings.WatsonxEmbeddings.aembed_documents",
    "مكتبة_يمبيدينجس_واتسونكس_يمبيدينجس_ايمبيد_كويري": "langchain_ibm.embeddings.WatsonxEmbeddings.aembed_query",
    "مكتبة_يمبيدينجس_واتسونكس_يمبيدينجس_فاليدات_ينفيرونمينت": "langchain_ibm.embeddings.WatsonxEmbeddings.validate_environment",
    "مكتبة_يمبيدينجس_واتسونكس_يمبيدينجس_يمبيد_دوكومينتس": "langchain_ibm.embeddings.WatsonxEmbeddings.embed_documents",
    "مكتبة_يمبيدينجس_واتسونكس_يمبيدينجس_يمبيد_كويري": "langchain_ibm.embeddings.WatsonxEmbeddings.embed_query",
}

LANGCHAIN_IBM_CONSTS = {
    "مكتبة_اجينت_تولكيتس_وتيليتي_وتيلس_TYPE_تشيكينج": "langchain_ibm.agent_toolkits.utility.utils.TYPE_CHECKING",
    "مكتبة_تشات_موديلس_TYPE_تشيكينج": "langchain_ibm.chat_models.TYPE_CHECKING",
    "مكتبة_ريرانك_TYPE_تشيكينج": "langchain_ibm.rerank.TYPE_CHECKING",
    "مكتبة_لمس_TYPE_تشيكينج": "langchain_ibm.llms.TYPE_CHECKING",
}

IMPORT_MODULES = ['langchain_ibm', 'langchain_ibm.agent_toolkits.utility.toolkit', 'langchain_ibm.agent_toolkits.utility.utils', 'langchain_ibm.chat_models', 'langchain_ibm.embeddings', 'langchain_ibm.llms', 'langchain_ibm.rerank', 'langchain_ibm.utils']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_ibm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_IBM_HELP = [
    "# langchain_ibm - مكتبة langchain_ibm للغة APL",
]

_LANGCHAIN_IBM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_ibm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_IBM_CONSTS:
        return LANGCHAIN_IBM_CONSTS[word]
    if word in LANGCHAIN_IBM_FUNCS:
        return LANGCHAIN_IBM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_IBM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_IBM_TOKEN.sub(_langchain_ibm_replace, text)
