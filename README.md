Last updated: 2026-12-08

# مكتبة sphinx_lint للغة APL

مكتبة sphinxlint للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sphinxlint`.

## التثبيت

```
عمار مكتبة تحميل sphinx_lint
```

أو من داخل مشروعك:

```apl
استورد sphinxlint
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sphinxlint`، فلازم تكون متسطبة:

```
pip install sphinx-lint
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 48، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سفينكسلينت_تشيكيرس_تشيك_افتراضي_رول` | `sphinxlint.checkers.check_default_role` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_باد_ديدينت` | `sphinxlint.checkers.check_bad_dedent` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_باكتيك_قبل_رول` | `sphinxlint.checkers.check_backtick_before_role` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_بيثون_سينتاكس` | `sphinxlint.checkers.check_python_syntax` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_تريبل_باكتيكس` | `sphinxlint.checkers.check_triple_backticks` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_تريلينج_وهيتيسباك` | `sphinxlint.checkers.check_trailing_whitespace` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_دانجلينج_هيفين` | `sphinxlint.checkers.check_dangling_hyphen` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_ديريكتيف_ميسينج_كولونس` | `sphinxlint.checkers.check_directive_missing_colons` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_ديريكتيف_ويث_ثري_دوتس` | `sphinxlint.checkers.check_directive_with_three_dots` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_رول_ويث_داوبل_باكتيكس` | `sphinxlint.checkers.check_role_with_double_backticks` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_رول_ويث_يكسترا_باكتيك` | `sphinxlint.checkers.check_role_with_extra_backtick` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_رول_ويثاوت_باكتيكس` | `sphinxlint.checkers.check_role_without_backticks` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_سطر_تو_لونج` | `sphinxlint.checkers.check_line_too_long` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_كارياج_ريتورن` | `sphinxlint.checkers.check_carriage_return` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_ليكيد_ماركوب` | `sphinxlint.checkers.check_leaked_markup` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_ميسينج_باكتيك_بعد_رول` | `sphinxlint.checkers.check_missing_backtick_after_role` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_ميسينج_سباك_بعد_رول` | `sphinxlint.checkers.check_missing_space_after_role` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_ميسينج_سباك_بعد_ليتيرال` | `sphinxlint.checkers.check_missing_space_after_literal` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_ميسينج_سباك_قبل_افتراضي_رول` | `sphinxlint.checkers.check_missing_space_before_default_role` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_ميسينج_سباك_قبل_رول` | `sphinxlint.checkers.check_missing_space_before_role` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_ميسينج_سباك_ين_هيبيرلينك` | `sphinxlint.checkers.check_missing_space_in_hyperlink` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_ميسينج_فينال_نيولين` | `sphinxlint.checkers.check_missing_final_newline` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_ميسينج_كولون_ين_رول` | `sphinxlint.checkers.check_missing_colon_in_role` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_ميسينج_ونديرسكور_بعد_هيبيرلينك` | `sphinxlint.checkers.check_missing_underscore_after_hyperlink` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_هوريزونتال_تاب` | `sphinxlint.checkers.check_horizontal_tab` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_هيبيرلينك_ريفيرينك_ميسينج_باكتيك` | `sphinxlint.checkers.check_hyperlink_reference_missing_backtick` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_ونبالانسيد_ينلين_ليتيرالس_ديليميتيرس` | `sphinxlint.checkers.check_unbalanced_inline_literals_delimiters` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_ونيسيساري_بارينثيسيس` | `sphinxlint.checkers.check_unnecessary_parentheses` | دالة |
| `سفينكسلينت_تشيكيرس_تشيك_يكسكلاماتيون_اند_تيلد` | `sphinxlint.checkers.check_exclamation_and_tilde` | دالة |
| `سفينكسلينت_تشيكيرس_تشيكير` | `sphinxlint.checkers.checker` | دالة |
| `سفينكسلينت_سفينكسلينت_تشيك_ملف` | `sphinxlint.sphinxlint.check_file` | دالة |
| `سفينكسلينت_سفينكسلينت_تشيك_نص` | `sphinxlint.sphinxlint.check_text` | دالة |
| `سفينكسلينت_سفينكسلينت_تشيكيرس_خيارات` | `sphinxlint.sphinxlint.CheckersOptions` | دالة |
| `سفينكسلينت_سفينكسلينت_تشيكيرس_خيارات_فروم_ارجبارس` | `sphinxlint.sphinxlint.CheckersOptions.from_argparse` | دالة |
| `سفينكسلينت_سفينكسلينت_لينت_خطأ` | `sphinxlint.sphinxlint.LintError` | دالة |
| `سفينكسلينت_كلي_بارس_ارجس` | `sphinxlint.cli.parse_args` | دالة |
| `سفينكسلينت_كلي_برينت_يرورس` | `sphinxlint.cli.print_errors` | دالة |
| `سفينكسلينت_كلي_رتّب_فيلد` | `sphinxlint.cli.SortField` | دالة |
| `سفينكسلينت_كلي_رتّب_فيلد_اس_سوبورتيد_خيارات` | `sphinxlint.cli.SortField.as_supported_options` | دالة |
| `سفينكسلينت_كلي_رتّب_يرورس` | `sphinxlint.cli.sort_errors` | دالة |
| `سفينكسلينت_كلي_مين` | `sphinxlint.cli.main` | دالة |
| `سفينكسلينت_كلي_والك` | `sphinxlint.cli.walk` | دالة |
| `سفينكسلينت_وتيلس_بو_2_رست` | `sphinxlint.utils.po2rst` | دالة |
| `سفينكسلينت_وتيلس_بير_ملف_ذاكرة_مؤقتة` | `sphinxlint.utils.per_file_cache` | دالة |
| `سفينكسلينت_وتيلس_طابق_حجم` | `sphinxlint.utils.match_size` | دالة |
| `سفينكسلينت_وتيلس_لوكس_ليك_جلويد` | `sphinxlint.utils.looks_like_glued` | دالة |
| `سفينكسلينت_وتيلس_هل_مولتيلين_نون_رست_بلوك` | `sphinxlint.utils.is_multiline_non_rst_block` | دالة |
| `سفينكسلينت_وتيلس_هيد_نون_رست_بلوكس` | `sphinxlint.utils.hide_non_rst_blocks` | دالة |
| `سفينكسلينت_رست_ALL_ديريكتيفيس` | `sphinxlint.rst.ALL_DIRECTIVES` | ثابت |
| `سفينكسلينت_رست_ASCII_الويد_AFTER_ينلين_ماركوب` | `sphinxlint.rst.ASCII_ALLOWED_AFTER_INLINE_MARKUP` | ثابت |
| `سفينكسلينت_رست_ASCII_الويد_قبل_ينلين_ماركوب` | `sphinxlint.rst.ASCII_ALLOWED_BEFORE_INLINE_MARKUP` | ثابت |
| `سفينكسلينت_رست_END_نص_سوفيكس` | `sphinxlint.rst.END_STRING_SUFFIX` | ثابت |
| `سفينكسلينت_رست_QUOTE_PAIRS_نيجاتيف_لوكبيهيند` | `sphinxlint.rst.QUOTE_PAIRS_NEGATIVE_LOOKBEHIND` | ثابت |
| `سفينكسلينت_رست_ROLE_HEAD` | `sphinxlint.rst.ROLE_HEAD` | ثابت |
| `سفينكسلينت_رست_ROLE_TAG` | `sphinxlint.rst.ROLE_TAG` | ثابت |
| `سفينكسلينت_رست_START_نص_بريفيكس` | `sphinxlint.rst.START_STRING_PREFIX` | ثابت |
| `سفينكسلينت_رست_ديليميتيرس` | `sphinxlint.rst.DELIMITERS` | ثابت |
| `سفينكسلينت_رست_سيمبلينام` | `sphinxlint.rst.SIMPLENAME` | ثابت |
| `سفينكسلينت_رست_قبل_ROLE` | `sphinxlint.rst.BEFORE_ROLE` | ثابت |
| `سفينكسلينت_رست_كلوسيرس` | `sphinxlint.rst.CLOSERS` | ثابت |
| `سفينكسلينت_رست_كلوسينج_ديليميتيرس` | `sphinxlint.rst.CLOSING_DELIMITERS` | ثابت |
| `سفينكسلينت_رست_وبينيرس` | `sphinxlint.rst.OPENERS` | ثابت |
| `سفينكسلينت_رست_ونيكود_الويد_AFTER_ينلين_ماركوب` | `sphinxlint.rst.UNICODE_ALLOWED_AFTER_INLINE_MARKUP` | ثابت |
| `سفينكسلينت_رست_ونيكود_الويد_قبل_ينلين_ماركوب` | `sphinxlint.rst.UNICODE_ALLOWED_BEFORE_INLINE_MARKUP` | ثابت |
