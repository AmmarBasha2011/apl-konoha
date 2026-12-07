# مكتبة konoha للغة APL

مكتبة konoha للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `konoha`.

## التثبيت

```
عمار مكتبة تحميل konoha
```

أو من داخل مشروعك:

```apl
استورد konoha
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `konoha`، فلازم تكون متسطبة:

```
pip install konoha
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 41، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كونوها_ابي_سيرفير_إنشاء_اب` | `konoha.api.server.create_app` | دالة |
| `كونوها_ابي_ف_1_باتش_توكينيزاتيون_باتش_توكينيز` | `konoha.api.v1.batch_tokenization.batch_tokenize` | دالة |
| `كونوها_ابي_ف_1_باتش_توكينيزاتيون_توكينيز_باراميتير` | `konoha.api.v1.batch_tokenization.TokenizeParameter` | دالة |
| `كونوها_ابي_ف_1_باتش_توكينيزاتيون_جينيرات_ذاكرة_مؤقتة_مفتاح` | `konoha.api.v1.batch_tokenization.generate_cache_key` | دالة |
| `كونوها_ابي_ف_1_توكينيزاتيون_توكينيز` | `konoha.api.v1.tokenization.tokenize` | دالة |
| `كونوها_ابي_ف_1_توكينيزاتيون_توكينيز_باراميتير` | `konoha.api.v1.tokenization.TokenizeParameter` | دالة |
| `كونوها_ابي_ف_1_توكينيزاتيون_جينيرات_ذاكرة_مؤقتة_مفتاح` | `konoha.api.v1.tokenization.generate_cache_key` | دالة |
| `كونوها_بيانات_توكين_توكين` | `konoha.data.token.Token` | دالة |
| `كونوها_بيانات_توكين_توكين_فروم_قاموس` | `konoha.data.token.Token.from_dict` | دالة |
| `كونوها_بيانات_توكين_توكين_قاموس` | `konoha.data.token.Token.dict` | دالة |
| `كونوها_بيانات_ريساورك_ريساورك` | `konoha.data.resource.Resource` | دالة |
| `كونوها_بيانات_ريساورك_ريساورك_دونلود_فروم_س_3` | `konoha.data.resource.Resource.download_from_s3` | دالة |
| `كونوها_سينتينك_توكينيزير_سينتينك_توكينيزير` | `konoha.sentence_tokenizer.SentenceTokenizer` | دالة |
| `كونوها_سينتينك_توكينيزير_سينتينك_توكينيزير_توكينيز` | `konoha.sentence_tokenizer.SentenceTokenizer.tokenize` | دالة |
| `كونوها_سينتينك_توكينيزير_سينتينك_توكينيزير_كونف_بيريود` | `konoha.sentence_tokenizer.SentenceTokenizer.conv_period` | دالة |
| `كونوها_كلمة_توكينيزير_كلمة_توكينيزير` | `konoha.word_tokenizer.WordTokenizer` | دالة |
| `كونوها_كلمة_توكينيزير_كلمة_توكينيزير_باتش_توكينيز` | `konoha.word_tokenizer.WordTokenizer.batch_tokenize` | دالة |
| `كونوها_كلمة_توكينيزير_كلمة_توكينيزير_توكينيز` | `konoha.word_tokenizer.WordTokenizer.tokenize` | دالة |
| `كونوها_كلمة_توكينيزير_كلمة_توكينيزير_جلب_يندبوينت` | `konoha.word_tokenizer.WordTokenizer.get_endpoint` | دالة |
| `كونوها_كلمة_توكينيزيرس_تشاراكتير_توكينيزير_تشاراكتير_توكينيزير` | `konoha.word_tokenizers.character_tokenizer.CharacterTokenizer` | دالة |
| `كونوها_كلمة_توكينيزيرس_تشاراكتير_توكينيزير_تشاراكتير_توكينيزير_توكينيز` | `konoha.word_tokenizers.character_tokenizer.CharacterTokenizer.tokenize` | دالة |
| `كونوها_كلمة_توكينيزيرس_توكينيزير_أساس_توكينيزير` | `konoha.word_tokenizers.tokenizer.BaseTokenizer` | دالة |
| `كونوها_كلمة_توكينيزيرس_توكينيزير_أساس_توكينيزير_توكينيز` | `konoha.word_tokenizers.tokenizer.BaseTokenizer.tokenize` | دالة |
| `كونوها_كلمة_توكينيزيرس_جانوم_توكينيزير_جانوم_توكينيزير` | `konoha.word_tokenizers.janome_tokenizer.JanomeTokenizer` | دالة |
| `كونوها_كلمة_توكينيزيرس_جانوم_توكينيزير_جانوم_توكينيزير_توكينيز` | `konoha.word_tokenizers.janome_tokenizer.JanomeTokenizer.tokenize` | دالة |
| `كونوها_كلمة_توكينيزيرس_سوداتشي_توكينيزير_سوداتشي_توكينيزير` | `konoha.word_tokenizers.sudachi_tokenizer.SudachiTokenizer` | دالة |
| `كونوها_كلمة_توكينيزيرس_سوداتشي_توكينيزير_سوداتشي_توكينيزير_توكينيز` | `konoha.word_tokenizers.sudachi_tokenizer.SudachiTokenizer.tokenize` | دالة |
| `كونوها_كلمة_توكينيزيرس_سينتينسيبيك_توكينيزير_سينتينسيبيك_توكينيزير` | `konoha.word_tokenizers.sentencepiece_tokenizer.SentencepieceTokenizer` | دالة |
| `كونوها_كلمة_توكينيزيرس_سينتينسيبيك_توكينيزير_سينتينسيبيك_توكينيزير_توكينيز` | `konoha.word_tokenizers.sentencepiece_tokenizer.SentencepieceTokenizer.tokenize` | دالة |
| `كونوها_كلمة_توكينيزيرس_كونوها_ابي_توكينيزير_كونوها_API_توكينيزير` | `konoha.word_tokenizers.konoha_api_tokenizer.KonohaAPITokenizer` | دالة |
| `كونوها_كلمة_توكينيزيرس_كونوها_ابي_توكينيزير_كونوها_API_توكينيزير_توكينيز` | `konoha.word_tokenizers.konoha_api_tokenizer.KonohaAPITokenizer.tokenize` | دالة |
| `كونوها_كلمة_توكينيزيرس_كيتي_توكينيزير_كي_تي_توكينيزير` | `konoha.word_tokenizers.kytea_tokenizer.KyTeaTokenizer` | دالة |
| `كونوها_كلمة_توكينيزيرس_كيتي_توكينيزير_كي_تي_توكينيزير_توكينيز` | `konoha.word_tokenizers.kytea_tokenizer.KyTeaTokenizer.tokenize` | دالة |
| `كونوها_كلمة_توكينيزيرس_ميكاب_توكينيزير_بارس_فيتور_فور_ونيديك` | `konoha.word_tokenizers.mecab_tokenizer.parse_feature_for_unidic` | دالة |
| `كونوها_كلمة_توكينيزيرس_ميكاب_توكينيزير_بارس_فيتور_فور_يباديك` | `konoha.word_tokenizers.mecab_tokenizer.parse_feature_for_ipadic` | دالة |
| `كونوها_كلمة_توكينيزيرس_ميكاب_توكينيزير_مي_كاب_توكينيزير` | `konoha.word_tokenizers.mecab_tokenizer.MeCabTokenizer` | دالة |
| `كونوها_كلمة_توكينيزيرس_ميكاب_توكينيزير_مي_كاب_توكينيزير_توكينيز` | `konoha.word_tokenizers.mecab_tokenizer.MeCabTokenizer.tokenize` | دالة |
| `كونوها_كلمة_توكينيزيرس_ناجيسا_توكينيزير_ناجيسا_توكينيزير` | `konoha.word_tokenizers.nagisa_tokenizer.NagisaTokenizer` | دالة |
| `كونوها_كلمة_توكينيزيرس_ناجيسا_توكينيزير_ناجيسا_توكينيزير_توكينيز` | `konoha.word_tokenizers.nagisa_tokenizer.NagisaTokenizer.tokenize` | دالة |
| `كونوها_كلمة_توكينيزيرس_وهيتيسباك_توكينيزير_وهيتيسباك_توكينيزير` | `konoha.word_tokenizers.whitespace_tokenizer.WhitespaceTokenizer` | دالة |
| `كونوها_كلمة_توكينيزيرس_وهيتيسباك_توكينيزير_وهيتيسباك_توكينيزير_توكينيز` | `konoha.word_tokenizers.whitespace_tokenizer.WhitespaceTokenizer.tokenize` | دالة |
| `كونوها_ابي_سيرفير_فورمات` | `konoha.api.server.FORMAT` | ثابت |
| `كونوها_بيانات_ريساورك_RED` | `konoha.data.resource.RED` | ثابت |
| `كونوها_بيانات_ريساورك_RST` | `konoha.data.resource.RST` | ثابت |
| `كونوها_بيانات_ريساورك_ريساورك_كونوها_DIR` | `konoha.data.resource.Resource.KONOHA_DIR` | ثابت |
| `كونوها_بيانات_ريساورك_ريساورك_نبيتيس` | `konoha.data.resource.Resource.NBYTES` | ثابت |
| `كونوها_سينتينك_توكينيزير_سينتينك_توكينيزير_بيريود` | `konoha.sentence_tokenizer.SentenceTokenizer.PERIOD` | ثابت |
| `كونوها_سينتينك_توكينيزير_سينتينك_توكينيزير_بيريود_سبيسيال` | `konoha.sentence_tokenizer.SentenceTokenizer.PERIOD_SPECIAL` | ثابت |
