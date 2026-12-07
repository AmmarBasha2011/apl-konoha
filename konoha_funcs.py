"""مولّد تلقائياً — مكتبة konoha لـ APL.

مكتبة konoha للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية konoha، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KONOHA_FUNCS = {
    "كونوها_ابي_سيرفير_إنشاء_اب": "konoha.api.server.create_app",
    "كونوها_ابي_ف_1_باتش_توكينيزاتيون_باتش_توكينيز": "konoha.api.v1.batch_tokenization.batch_tokenize",
    "كونوها_ابي_ف_1_باتش_توكينيزاتيون_توكينيز_باراميتير": "konoha.api.v1.batch_tokenization.TokenizeParameter",
    "كونوها_ابي_ف_1_باتش_توكينيزاتيون_جينيرات_ذاكرة_مؤقتة_مفتاح": "konoha.api.v1.batch_tokenization.generate_cache_key",
    "كونوها_ابي_ف_1_توكينيزاتيون_توكينيز": "konoha.api.v1.tokenization.tokenize",
    "كونوها_ابي_ف_1_توكينيزاتيون_توكينيز_باراميتير": "konoha.api.v1.tokenization.TokenizeParameter",
    "كونوها_ابي_ف_1_توكينيزاتيون_جينيرات_ذاكرة_مؤقتة_مفتاح": "konoha.api.v1.tokenization.generate_cache_key",
    "كونوها_بيانات_توكين_توكين": "konoha.data.token.Token",
    "كونوها_بيانات_توكين_توكين_فروم_قاموس": "konoha.data.token.Token.from_dict",
    "كونوها_بيانات_توكين_توكين_قاموس": "konoha.data.token.Token.dict",
    "كونوها_بيانات_ريساورك_ريساورك": "konoha.data.resource.Resource",
    "كونوها_بيانات_ريساورك_ريساورك_دونلود_فروم_س_3": "konoha.data.resource.Resource.download_from_s3",
    "كونوها_سينتينك_توكينيزير_سينتينك_توكينيزير": "konoha.sentence_tokenizer.SentenceTokenizer",
    "كونوها_سينتينك_توكينيزير_سينتينك_توكينيزير_توكينيز": "konoha.sentence_tokenizer.SentenceTokenizer.tokenize",
    "كونوها_سينتينك_توكينيزير_سينتينك_توكينيزير_كونف_بيريود": "konoha.sentence_tokenizer.SentenceTokenizer.conv_period",
    "كونوها_كلمة_توكينيزير_كلمة_توكينيزير": "konoha.word_tokenizer.WordTokenizer",
    "كونوها_كلمة_توكينيزير_كلمة_توكينيزير_باتش_توكينيز": "konoha.word_tokenizer.WordTokenizer.batch_tokenize",
    "كونوها_كلمة_توكينيزير_كلمة_توكينيزير_توكينيز": "konoha.word_tokenizer.WordTokenizer.tokenize",
    "كونوها_كلمة_توكينيزير_كلمة_توكينيزير_جلب_يندبوينت": "konoha.word_tokenizer.WordTokenizer.get_endpoint",
    "كونوها_كلمة_توكينيزيرس_تشاراكتير_توكينيزير_تشاراكتير_توكينيزير": "konoha.word_tokenizers.character_tokenizer.CharacterTokenizer",
    "كونوها_كلمة_توكينيزيرس_تشاراكتير_توكينيزير_تشاراكتير_توكينيزير_توكينيز": "konoha.word_tokenizers.character_tokenizer.CharacterTokenizer.tokenize",
    "كونوها_كلمة_توكينيزيرس_توكينيزير_أساس_توكينيزير": "konoha.word_tokenizers.tokenizer.BaseTokenizer",
    "كونوها_كلمة_توكينيزيرس_توكينيزير_أساس_توكينيزير_توكينيز": "konoha.word_tokenizers.tokenizer.BaseTokenizer.tokenize",
    "كونوها_كلمة_توكينيزيرس_جانوم_توكينيزير_جانوم_توكينيزير": "konoha.word_tokenizers.janome_tokenizer.JanomeTokenizer",
    "كونوها_كلمة_توكينيزيرس_جانوم_توكينيزير_جانوم_توكينيزير_توكينيز": "konoha.word_tokenizers.janome_tokenizer.JanomeTokenizer.tokenize",
    "كونوها_كلمة_توكينيزيرس_سوداتشي_توكينيزير_سوداتشي_توكينيزير": "konoha.word_tokenizers.sudachi_tokenizer.SudachiTokenizer",
    "كونوها_كلمة_توكينيزيرس_سوداتشي_توكينيزير_سوداتشي_توكينيزير_توكينيز": "konoha.word_tokenizers.sudachi_tokenizer.SudachiTokenizer.tokenize",
    "كونوها_كلمة_توكينيزيرس_سينتينسيبيك_توكينيزير_سينتينسيبيك_توكينيزير": "konoha.word_tokenizers.sentencepiece_tokenizer.SentencepieceTokenizer",
    "كونوها_كلمة_توكينيزيرس_سينتينسيبيك_توكينيزير_سينتينسيبيك_توكينيزير_توكينيز": "konoha.word_tokenizers.sentencepiece_tokenizer.SentencepieceTokenizer.tokenize",
    "كونوها_كلمة_توكينيزيرس_كونوها_ابي_توكينيزير_كونوها_API_توكينيزير": "konoha.word_tokenizers.konoha_api_tokenizer.KonohaAPITokenizer",
    "كونوها_كلمة_توكينيزيرس_كونوها_ابي_توكينيزير_كونوها_API_توكينيزير_توكينيز": "konoha.word_tokenizers.konoha_api_tokenizer.KonohaAPITokenizer.tokenize",
    "كونوها_كلمة_توكينيزيرس_كيتي_توكينيزير_كي_تي_توكينيزير": "konoha.word_tokenizers.kytea_tokenizer.KyTeaTokenizer",
    "كونوها_كلمة_توكينيزيرس_كيتي_توكينيزير_كي_تي_توكينيزير_توكينيز": "konoha.word_tokenizers.kytea_tokenizer.KyTeaTokenizer.tokenize",
    "كونوها_كلمة_توكينيزيرس_ميكاب_توكينيزير_بارس_فيتور_فور_ونيديك": "konoha.word_tokenizers.mecab_tokenizer.parse_feature_for_unidic",
    "كونوها_كلمة_توكينيزيرس_ميكاب_توكينيزير_بارس_فيتور_فور_يباديك": "konoha.word_tokenizers.mecab_tokenizer.parse_feature_for_ipadic",
    "كونوها_كلمة_توكينيزيرس_ميكاب_توكينيزير_مي_كاب_توكينيزير": "konoha.word_tokenizers.mecab_tokenizer.MeCabTokenizer",
    "كونوها_كلمة_توكينيزيرس_ميكاب_توكينيزير_مي_كاب_توكينيزير_توكينيز": "konoha.word_tokenizers.mecab_tokenizer.MeCabTokenizer.tokenize",
    "كونوها_كلمة_توكينيزيرس_ناجيسا_توكينيزير_ناجيسا_توكينيزير": "konoha.word_tokenizers.nagisa_tokenizer.NagisaTokenizer",
    "كونوها_كلمة_توكينيزيرس_ناجيسا_توكينيزير_ناجيسا_توكينيزير_توكينيز": "konoha.word_tokenizers.nagisa_tokenizer.NagisaTokenizer.tokenize",
    "كونوها_كلمة_توكينيزيرس_وهيتيسباك_توكينيزير_وهيتيسباك_توكينيزير": "konoha.word_tokenizers.whitespace_tokenizer.WhitespaceTokenizer",
    "كونوها_كلمة_توكينيزيرس_وهيتيسباك_توكينيزير_وهيتيسباك_توكينيزير_توكينيز": "konoha.word_tokenizers.whitespace_tokenizer.WhitespaceTokenizer.tokenize",
}

KONOHA_CONSTS = {
    "كونوها_ابي_سيرفير_فورمات": "konoha.api.server.FORMAT",
    "كونوها_بيانات_ريساورك_RED": "konoha.data.resource.RED",
    "كونوها_بيانات_ريساورك_RST": "konoha.data.resource.RST",
    "كونوها_بيانات_ريساورك_ريساورك_كونوها_DIR": "konoha.data.resource.Resource.KONOHA_DIR",
    "كونوها_بيانات_ريساورك_ريساورك_نبيتيس": "konoha.data.resource.Resource.NBYTES",
    "كونوها_سينتينك_توكينيزير_سينتينك_توكينيزير_بيريود": "konoha.sentence_tokenizer.SentenceTokenizer.PERIOD",
    "كونوها_سينتينك_توكينيزير_سينتينك_توكينيزير_بيريود_سبيسيال": "konoha.sentence_tokenizer.SentenceTokenizer.PERIOD_SPECIAL",
}

IMPORT_MODULES = ['konoha', 'konoha.api.server', 'konoha.api.v1.batch_tokenization', 'konoha.api.v1.tokenization', 'konoha.data.resource', 'konoha.data.token', 'konoha.sentence_tokenizer', 'konoha.word_tokenizer', 'konoha.word_tokenizers.character_tokenizer', 'konoha.word_tokenizers.janome_tokenizer', 'konoha.word_tokenizers.konoha_api_tokenizer', 'konoha.word_tokenizers.kytea_tokenizer', 'konoha.word_tokenizers.mecab_tokenizer', 'konoha.word_tokenizers.nagisa_tokenizer', 'konoha.word_tokenizers.sentencepiece_tokenizer', 'konoha.word_tokenizers.sudachi_tokenizer', 'konoha.word_tokenizers.tokenizer', 'konoha.word_tokenizers.whitespace_tokenizer']
IMPORT_CHECK = r"(?<![\w.])(?:konoha)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KONOHA_HELP = [
    "# konoha - مكتبة konoha للغة APL",
]

_KONOHA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _konoha_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KONOHA_CONSTS:
        return KONOHA_CONSTS[word]
    if word in KONOHA_FUNCS:
        return KONOHA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KONOHA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KONOHA_TOKEN.sub(_konoha_replace, text)
