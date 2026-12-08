"""مولّد تلقائياً — مكتبة sphinx_lint لـ APL.

مكتبة sphinxlint للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinxlint، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_LINT_FUNCS = {
    "سفينكسلينت_تشيكيرس_تشيك_افتراضي_رول": "sphinxlint.checkers.check_default_role",
    "سفينكسلينت_تشيكيرس_تشيك_باد_ديدينت": "sphinxlint.checkers.check_bad_dedent",
    "سفينكسلينت_تشيكيرس_تشيك_باكتيك_قبل_رول": "sphinxlint.checkers.check_backtick_before_role",
    "سفينكسلينت_تشيكيرس_تشيك_بيثون_سينتاكس": "sphinxlint.checkers.check_python_syntax",
    "سفينكسلينت_تشيكيرس_تشيك_تريبل_باكتيكس": "sphinxlint.checkers.check_triple_backticks",
    "سفينكسلينت_تشيكيرس_تشيك_تريلينج_وهيتيسباك": "sphinxlint.checkers.check_trailing_whitespace",
    "سفينكسلينت_تشيكيرس_تشيك_دانجلينج_هيفين": "sphinxlint.checkers.check_dangling_hyphen",
    "سفينكسلينت_تشيكيرس_تشيك_ديريكتيف_ميسينج_كولونس": "sphinxlint.checkers.check_directive_missing_colons",
    "سفينكسلينت_تشيكيرس_تشيك_ديريكتيف_ويث_ثري_دوتس": "sphinxlint.checkers.check_directive_with_three_dots",
    "سفينكسلينت_تشيكيرس_تشيك_رول_ويث_داوبل_باكتيكس": "sphinxlint.checkers.check_role_with_double_backticks",
    "سفينكسلينت_تشيكيرس_تشيك_رول_ويث_يكسترا_باكتيك": "sphinxlint.checkers.check_role_with_extra_backtick",
    "سفينكسلينت_تشيكيرس_تشيك_رول_ويثاوت_باكتيكس": "sphinxlint.checkers.check_role_without_backticks",
    "سفينكسلينت_تشيكيرس_تشيك_سطر_تو_لونج": "sphinxlint.checkers.check_line_too_long",
    "سفينكسلينت_تشيكيرس_تشيك_كارياج_ريتورن": "sphinxlint.checkers.check_carriage_return",
    "سفينكسلينت_تشيكيرس_تشيك_ليكيد_ماركوب": "sphinxlint.checkers.check_leaked_markup",
    "سفينكسلينت_تشيكيرس_تشيك_ميسينج_باكتيك_بعد_رول": "sphinxlint.checkers.check_missing_backtick_after_role",
    "سفينكسلينت_تشيكيرس_تشيك_ميسينج_سباك_بعد_رول": "sphinxlint.checkers.check_missing_space_after_role",
    "سفينكسلينت_تشيكيرس_تشيك_ميسينج_سباك_بعد_ليتيرال": "sphinxlint.checkers.check_missing_space_after_literal",
    "سفينكسلينت_تشيكيرس_تشيك_ميسينج_سباك_قبل_افتراضي_رول": "sphinxlint.checkers.check_missing_space_before_default_role",
    "سفينكسلينت_تشيكيرس_تشيك_ميسينج_سباك_قبل_رول": "sphinxlint.checkers.check_missing_space_before_role",
    "سفينكسلينت_تشيكيرس_تشيك_ميسينج_سباك_ين_هيبيرلينك": "sphinxlint.checkers.check_missing_space_in_hyperlink",
    "سفينكسلينت_تشيكيرس_تشيك_ميسينج_فينال_نيولين": "sphinxlint.checkers.check_missing_final_newline",
    "سفينكسلينت_تشيكيرس_تشيك_ميسينج_كولون_ين_رول": "sphinxlint.checkers.check_missing_colon_in_role",
    "سفينكسلينت_تشيكيرس_تشيك_ميسينج_ونديرسكور_بعد_هيبيرلينك": "sphinxlint.checkers.check_missing_underscore_after_hyperlink",
    "سفينكسلينت_تشيكيرس_تشيك_هوريزونتال_تاب": "sphinxlint.checkers.check_horizontal_tab",
    "سفينكسلينت_تشيكيرس_تشيك_هيبيرلينك_ريفيرينك_ميسينج_باكتيك": "sphinxlint.checkers.check_hyperlink_reference_missing_backtick",
    "سفينكسلينت_تشيكيرس_تشيك_ونبالانسيد_ينلين_ليتيرالس_ديليميتيرس": "sphinxlint.checkers.check_unbalanced_inline_literals_delimiters",
    "سفينكسلينت_تشيكيرس_تشيك_ونيسيساري_بارينثيسيس": "sphinxlint.checkers.check_unnecessary_parentheses",
    "سفينكسلينت_تشيكيرس_تشيك_يكسكلاماتيون_اند_تيلد": "sphinxlint.checkers.check_exclamation_and_tilde",
    "سفينكسلينت_تشيكيرس_تشيكير": "sphinxlint.checkers.checker",
    "سفينكسلينت_سفينكسلينت_تشيك_ملف": "sphinxlint.sphinxlint.check_file",
    "سفينكسلينت_سفينكسلينت_تشيك_نص": "sphinxlint.sphinxlint.check_text",
    "سفينكسلينت_سفينكسلينت_تشيكيرس_خيارات": "sphinxlint.sphinxlint.CheckersOptions",
    "سفينكسلينت_سفينكسلينت_تشيكيرس_خيارات_فروم_ارجبارس": "sphinxlint.sphinxlint.CheckersOptions.from_argparse",
    "سفينكسلينت_سفينكسلينت_لينت_خطأ": "sphinxlint.sphinxlint.LintError",
    "سفينكسلينت_كلي_بارس_ارجس": "sphinxlint.cli.parse_args",
    "سفينكسلينت_كلي_برينت_يرورس": "sphinxlint.cli.print_errors",
    "سفينكسلينت_كلي_رتّب_فيلد": "sphinxlint.cli.SortField",
    "سفينكسلينت_كلي_رتّب_فيلد_اس_سوبورتيد_خيارات": "sphinxlint.cli.SortField.as_supported_options",
    "سفينكسلينت_كلي_رتّب_يرورس": "sphinxlint.cli.sort_errors",
    "سفينكسلينت_كلي_مين": "sphinxlint.cli.main",
    "سفينكسلينت_كلي_والك": "sphinxlint.cli.walk",
    "سفينكسلينت_وتيلس_بو_2_رست": "sphinxlint.utils.po2rst",
    "سفينكسلينت_وتيلس_بير_ملف_ذاكرة_مؤقتة": "sphinxlint.utils.per_file_cache",
    "سفينكسلينت_وتيلس_طابق_حجم": "sphinxlint.utils.match_size",
    "سفينكسلينت_وتيلس_لوكس_ليك_جلويد": "sphinxlint.utils.looks_like_glued",
    "سفينكسلينت_وتيلس_هل_مولتيلين_نون_رست_بلوك": "sphinxlint.utils.is_multiline_non_rst_block",
    "سفينكسلينت_وتيلس_هيد_نون_رست_بلوكس": "sphinxlint.utils.hide_non_rst_blocks",
}

SPHINX_LINT_CONSTS = {
    "سفينكسلينت_رست_ALL_ديريكتيفيس": "sphinxlint.rst.ALL_DIRECTIVES",
    "سفينكسلينت_رست_ASCII_الويد_AFTER_ينلين_ماركوب": "sphinxlint.rst.ASCII_ALLOWED_AFTER_INLINE_MARKUP",
    "سفينكسلينت_رست_ASCII_الويد_قبل_ينلين_ماركوب": "sphinxlint.rst.ASCII_ALLOWED_BEFORE_INLINE_MARKUP",
    "سفينكسلينت_رست_END_نص_سوفيكس": "sphinxlint.rst.END_STRING_SUFFIX",
    "سفينكسلينت_رست_QUOTE_PAIRS_نيجاتيف_لوكبيهيند": "sphinxlint.rst.QUOTE_PAIRS_NEGATIVE_LOOKBEHIND",
    "سفينكسلينت_رست_ROLE_HEAD": "sphinxlint.rst.ROLE_HEAD",
    "سفينكسلينت_رست_ROLE_TAG": "sphinxlint.rst.ROLE_TAG",
    "سفينكسلينت_رست_START_نص_بريفيكس": "sphinxlint.rst.START_STRING_PREFIX",
    "سفينكسلينت_رست_ديليميتيرس": "sphinxlint.rst.DELIMITERS",
    "سفينكسلينت_رست_سيمبلينام": "sphinxlint.rst.SIMPLENAME",
    "سفينكسلينت_رست_قبل_ROLE": "sphinxlint.rst.BEFORE_ROLE",
    "سفينكسلينت_رست_كلوسيرس": "sphinxlint.rst.CLOSERS",
    "سفينكسلينت_رست_كلوسينج_ديليميتيرس": "sphinxlint.rst.CLOSING_DELIMITERS",
    "سفينكسلينت_رست_وبينيرس": "sphinxlint.rst.OPENERS",
    "سفينكسلينت_رست_ونيكود_الويد_AFTER_ينلين_ماركوب": "sphinxlint.rst.UNICODE_ALLOWED_AFTER_INLINE_MARKUP",
    "سفينكسلينت_رست_ونيكود_الويد_قبل_ينلين_ماركوب": "sphinxlint.rst.UNICODE_ALLOWED_BEFORE_INLINE_MARKUP",
}

IMPORT_MODULES = ['sphinxlint', 'sphinxlint.checkers', 'sphinxlint.cli', 'sphinxlint.rst', 'sphinxlint.sphinxlint', 'sphinxlint.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sphinxlint)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_LINT_HELP = [
    "# sphinx_lint - مكتبة sphinxlint للغة APL",
]

_SPHINX_LINT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_lint_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_LINT_CONSTS:
        return SPHINX_LINT_CONSTS[word]
    if word in SPHINX_LINT_FUNCS:
        return SPHINX_LINT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_LINT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_LINT_TOKEN.sub(_sphinx_lint_replace, text)
