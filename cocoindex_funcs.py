"""مولّد تلقائياً — مكتبة cocoindex لـ APL.

مكتبة cocoindex للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cocoindex، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COCOINDEX_FUNCS = {
    "كوكوينديكس_كلي_اب_سبيسيفير": "cocoindex.cli.AppSpecifier",
    "كوكوينديكس_كونيكتوركيتس_اسينك_ادابتيرس_اسينك_إلى_تزامن_تكرار": "cocoindex.connectorkits.async_adapters.async_to_sync_iter",
    "كوكوينديكس_كونيكتوركيتس_اسينك_ادابتيرس_تزامن_إلى_اسينك_تكرار": "cocoindex.connectorkits.async_adapters.sync_to_async_iter",
    "كوكوينديكس_كونيكتوركيتس_افتراضي_سوباث_اسم": "cocoindex.connectorkits.default_subpath_name",
    "كوكوينديكس_كونيكتوركيتس_تارجيت_ماناجيد_حسب": "cocoindex.connectorkits.target.ManagedBy",
    "كوكوينديكس_كونيكتوركيتس_ستاتيديف_تراكينج_ريكورد_ترانسيتيون": "cocoindex.connectorkits.statediff.TrackingRecordTransition",
    "كوكوينديكس_كونيكتوركيتس_ستاتيديف_ديف": "cocoindex.connectorkits.statediff.diff",
    "كوكوينديكس_كونيكتوركيتس_ستاتيديف_ديف_كومبوسيت": "cocoindex.connectorkits.statediff.diff_composite",
    "كوكوينديكس_كونيكتوركيتس_ستاتيديف_ريسولف_سيستيم_ترانسيتيون": "cocoindex.connectorkits.statediff.resolve_system_transition",
    "كوكوينديكس_كونيكتوركيتس_ستاتيديف_كومبوسيت_تراكينج_ريكورد": "cocoindex.connectorkits.statediff.CompositeTrackingRecord",
    "كوكوينديكس_كونيكتوركيتس_ستاتيديف_موتوال_تراكينج_ريكورد": "cocoindex.connectorkits.statediff.MutualTrackingRecord",
    "كوكوينديكس_كونيكتوركيتس_سينجل_واتشير_جوارد": "cocoindex.connectorkits.SingleWatcherGuard",
    "كوكوينديكس_كونيكتوركيتس_فينجيربرينت_فينجيربرينت_بايتات": "cocoindex.connectorkits.fingerprint.fingerprint_bytes",
    "كوكوينديكس_كونيكتوركيتس_فينجيربرينت_فينجيربرينت_نص": "cocoindex.connectorkits.fingerprint.fingerprint_str",
    "كوكوينديكس_كونيكتوركيتس_فينجيربرينت_فينجيربرينت_وبجيكت": "cocoindex.connectorkits.fingerprint.fingerprint_object",
    "كوكوينديكس_وبس_سينتينك_ترانسفورميرس_سينتينك_ترانسفورمير_يمبيدير": "cocoindex.ops.sentence_transformers.SentenceTransformerEmbedder",
    "كوكوينديكس_وبس_سينتينك_ترانسفورميرس_سينتينك_ترانسفورمير_يمبيدير_ديمينسيون": "cocoindex.ops.sentence_transformers.SentenceTransformerEmbedder.dimension",
    "كوكوينديكس_وبس_سينتينك_ترانسفورميرس_سينتينك_ترانسفورمير_يمبيدير_يمبيد": "cocoindex.ops.sentence_transformers.SentenceTransformerEmbedder.embed",
    "كوكوينديكس_وبس_كود_ريندير_طابق": "cocoindex.ops.code.render_match",
    "كوكوينديكس_وبس_كود_طابق_كود": "cocoindex.ops.code.match_code",
    "كوكوينديكس_وبس_كود_فهرس_تيرمس": "cocoindex.ops.code.index_terms",
    "كوكوينديكس_وبس_كود_كود_باتيرن": "cocoindex.ops.code.CodePattern",
    "كوكوينديكس_وبس_كود_كود_باتيرن_طابق_ساورك": "cocoindex.ops.code.CodePattern.match_source",
    "كوكوينديكس_وبس_كود_كود_باتيرن_طابق_ملف": "cocoindex.ops.code.CodePattern.match_file",
    "كوكوينديكس_وبس_كود_كود_باتيرن_ميغت_طابق": "cocoindex.ops.code.CodePattern.might_match",
    "كوكوينديكس_وبس_كود_كود_ساورك": "cocoindex.ops.code.CodeSource",
    "كوكوينديكس_وبس_كود_كود_طابق": "cocoindex.ops.code.CodeMatch",
    "كوكوينديكس_وبس_كود_ملف_طابق": "cocoindex.ops.code.FileMatch",
    "كوكوينديكس_وبس_ليتيلم_ليت_LLM_ترانسكريبير": "cocoindex.ops.litellm.LiteLLMTranscriber",
    "كوكوينديكس_وبس_ليتيلم_ليت_LLM_ترانسكريبير_ترانسكريب": "cocoindex.ops.litellm.LiteLLMTranscriber.transcribe",
    "كوكوينديكس_وبس_ليتيلم_ليت_LLM_يمبيدير": "cocoindex.ops.litellm.LiteLLMEmbedder",
    "كوكوينديكس_وبس_ليتيلم_ليت_LLM_يمبيدير_يمبيد": "cocoindex.ops.litellm.LiteLLMEmbedder.embed",
    "كوكوينديكس_وبس_نص_ديتيكت_كود_لانجواج": "cocoindex.ops.text.detect_code_language",
    "كوكوينديكس_وبس_نص_ريكورسيف_سبليتير": "cocoindex.ops.text.RecursiveSplitter",
    "كوكوينديكس_وبس_نص_ريكورسيف_سبليتير_قسّم": "cocoindex.ops.text.RecursiveSplitter.split",
    "كوكوينديكس_وبس_نص_سيباراتور_سبليتير": "cocoindex.ops.text.SeparatorSplitter",
    "كوكوينديكس_وبس_نص_سيباراتور_سبليتير_قسّم": "cocoindex.ops.text.SeparatorSplitter.split",
    "كوكوينديكس_وبس_نص_كوستوم_لانجواج_إعداد": "cocoindex.ops.text.CustomLanguageConfig",
    "كوكوينديكس_وسير_اب_لودير_حمّل_وسير_اب": "cocoindex.user_app_loader.load_user_app",
    "كوكوينديكس_وسير_اب_لودير_خطأ": "cocoindex.user_app_loader.Error",
    "كوكوينديكس_ينجين_وبجيكت_فرّغ_ينجين_وبجيكت": "cocoindex.engine_object.dump_engine_object",
}

COCOINDEX_CONSTS = {
    "كوكوينديكس_كلي_TYPE_تشيكينج": "cocoindex.cli.TYPE_CHECKING",
    "كوكوينديكس_كونيكتوركيتس_اسينك_ادابتيرس_افتراضي_QUEUE_SIZE": "cocoindex.connectorkits.async_adapters.DEFAULT_QUEUE_SIZE",
    "كوكوينديكس_كونيكتوركيتس_تارجيت_ماناجيد_حسب_USER": "cocoindex.connectorkits.target.ManagedBy.USER",
    "كوكوينديكس_كونيكتوركيتس_تارجيت_ماناجيد_حسب_سيستيم": "cocoindex.connectorkits.target.ManagedBy.SYSTEM",
}

IMPORT_MODULES = ['cocoindex', 'cocoindex.cli', 'cocoindex.connectorkits', 'cocoindex.connectorkits.async_adapters', 'cocoindex.connectorkits.fingerprint', 'cocoindex.connectorkits.statediff', 'cocoindex.connectorkits.target', 'cocoindex.engine_object', 'cocoindex.ops.code', 'cocoindex.ops.litellm', 'cocoindex.ops.sentence_transformers', 'cocoindex.ops.text', 'cocoindex.user_app_loader']
IMPORT_CHECK = r"(?<![\w.])(?:cocoindex)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COCOINDEX_HELP = [
    "# cocoindex - مكتبة cocoindex للغة APL",
]

_COCOINDEX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cocoindex_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COCOINDEX_CONSTS:
        return COCOINDEX_CONSTS[word]
    if word in COCOINDEX_FUNCS:
        return COCOINDEX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COCOINDEX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COCOINDEX_TOKEN.sub(_cocoindex_replace, text)
