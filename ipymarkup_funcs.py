"""مولّد تلقائياً — مكتبة ipymarkup لـ APL.

مكتبة ipymarkup للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ipymarkup، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPYMARKUP_FUNCS = {
    "يبيماركوب_باليت_باليت": "ipymarkup.palette.Palette",
    "يبيماركوب_باليت_باليت_2": "ipymarkup.palette.palette",
    "يبيماركوب_باليت_باليت_أضف": "ipymarkup.palette.Palette.add",
    "يبيماركوب_باليت_باليت_جلب": "ipymarkup.palette.Palette.get",
    "يبيماركوب_باليت_باليت_ضبط": "ipymarkup.palette.Palette.set",
    "يبيماركوب_باليت_بريبار_كولور": "ipymarkup.palette.prepare_color",
    "يبيماركوب_باليت_رجب": "ipymarkup.palette.Rgb",
    "يبيماركوب_باليت_كولور": "ipymarkup.palette.Color",
    "يبيماركوب_باليت_ماتيريال_رجب": "ipymarkup.palette.MaterialRgb",
    "يبيماركوب_ديب_أضف_سباك_سيكتيونس": "ipymarkup.dep.add_space_sections",
    "يبيماركوب_ديب_ارك": "ipymarkup.dep.Arc",
    "يبيماركوب_ديب_ارك_سيكتيون": "ipymarkup.dep.ArcSection",
    "يبيماركوب_ديب_ارك_لياوت_وردير": "ipymarkup.dep.Arc.layout_order",
    "يبيماركوب_ديب_ارك_ليفيل_وردير": "ipymarkup.dep.Arc.level_order",
    "يبيماركوب_ديب_بريبار_ديب": "ipymarkup.dep.prepare_dep",
    "يبيماركوب_ديب_بريبار_ديبس": "ipymarkup.dep.prepare_deps",
    "يبيماركوب_ديب_جلب_فري_ليفيل": "ipymarkup.dep.get_free_level",
    "يبيماركوب_ديب_ديب": "ipymarkup.dep.Dep",
    "يبيماركوب_ديب_ديب_ماركوب": "ipymarkup.dep.DepMarkup",
    "يبيماركوب_ديب_ديب_ماركوب_سيكتيون": "ipymarkup.dep.DepMarkupSection",
    "يبيماركوب_ديب_سباك_سيكتيون_اركس": "ipymarkup.dep.space_section_arcs",
    "يبيماركوب_ديب_سيكتيون_ماركوب": "ipymarkup.dep.section_markup",
    "يبيماركوب_ديب_شو_ديب_اسي_ماركوب": "ipymarkup.dep.show_dep_ascii_markup",
    "يبيماركوب_ديب_شو_ديب_ماركوب": "ipymarkup.dep.show_dep_markup",
    "يبيماركوب_ديب_فورمات_ديب_اسي_ماركوب": "ipymarkup.dep.format_dep_ascii_markup",
    "يبيماركوب_ديب_فورمات_ديب_ماركوب": "ipymarkup.dep.format_dep_markup",
    "يبيماركوب_ديمو_اسي_هتمل": "ipymarkup.demo.ascii_html",
    "يبيماركوب_ديمو_جينيرات_تابل": "ipymarkup.demo.generate_table",
    "يبيماركوب_ديمو_جينيرات_ديب_رو": "ipymarkup.demo.generate_dep_row",
    "يبيماركوب_ديمو_جينيرات_ديب_سيل": "ipymarkup.demo.generate_dep_cell",
    "يبيماركوب_ديمو_جينيرات_ديب_كاسيس": "ipymarkup.demo.generate_dep_cases",
    "يبيماركوب_ديمو_جينيرات_سبان_رو": "ipymarkup.demo.generate_span_row",
    "يبيماركوب_ديمو_جينيرات_سبان_سيل": "ipymarkup.demo.generate_span_cell",
    "يبيماركوب_ديمو_جينيرات_سبان_كاسيس": "ipymarkup.demo.generate_span_cases",
    "يبيماركوب_ديمو_جينيرات_سبانس": "ipymarkup.demo.generate_spans",
    "يبيماركوب_ديمو_شو_تابل": "ipymarkup.demo.show_table",
    "يبيماركوب_ديمو_فورمات_تابل": "ipymarkup.demo.format_table",
    "يبيماركوب_ديمو_فورمات_هيدير": "ipymarkup.demo.format_header",
    "يبيماركوب_ديمو_كلمة_فهرس": "ipymarkup.demo.word_index",
    "يبيماركوب_ديمو_ينيت_باليت": "ipymarkup.demo.init_palette",
    "يبيماركوب_ريكورد_ريكورد": "ipymarkup.record.Record",
    "يبيماركوب_سبان_بريبار_سبان": "ipymarkup.span.prepare_span",
    "يبيماركوب_سبان_بريبار_سبانس": "ipymarkup.span.prepare_spans",
    "يبيماركوب_سبان_جلب_فري_ليفيل": "ipymarkup.span.get_free_level",
    "يبيماركوب_سبان_جلب_مولتيلينيس": "ipymarkup.span.get_multilines",
    "يبيماركوب_سبان_ديستريبوت_مولتيلينيس": "ipymarkup.span.distribute_multilines",
    "يبيماركوب_سبان_سبان": "ipymarkup.span.Span",
    "يبيماركوب_سبان_سبان_نص_سيكتيونس": "ipymarkup.span.span_text_sections",
    "يبيماركوب_سبان_سطر": "ipymarkup.span.Line",
    "يبيماركوب_سبان_شو_سبان_اسي_ماركوب": "ipymarkup.span.show_span_ascii_markup",
    "يبيماركوب_سبان_شو_سبان_بوكس_ماركوب": "ipymarkup.span.show_span_box_markup",
    "يبيماركوب_سبان_شو_سبان_سطر_ماركوب": "ipymarkup.span.show_span_line_markup",
    "يبيماركوب_سبان_غلاف": "ipymarkup.span.Wrapper",
    "يبيماركوب_سبان_فورمات_سبان_اسي_ماركوب": "ipymarkup.span.format_span_ascii_markup",
    "يبيماركوب_سبان_فورمات_سبان_بوكس_ماركوب": "ipymarkup.span.format_span_box_markup",
    "يبيماركوب_سبان_فورمات_سبان_سطر_ماركوب": "ipymarkup.span.format_span_line_markup",
    "يبيماركوب_سبان_مولتيلين": "ipymarkup.span.Multiline",
    "يبيماركوب_سبان_وراب": "ipymarkup.span.wrap",
    "يبيماركوب_سبان_وراب_مولتيلينيس": "ipymarkup.span.wrap_multilines",
    "يبيماركوب_سبان_وردير_سبانس": "ipymarkup.span.order_spans",
    "يبيماركوب_شو_شو_هتمل": "ipymarkup.show.show_html",
}

IPYMARKUP_CONSTS = {
    "يبيماركوب_ديب_ASCII": "ipymarkup.dep.ASCII",
    "يبيماركوب_ديب_BEGIN": "ipymarkup.dep.BEGIN",
    "يبيماركوب_ديب_END": "ipymarkup.dep.END",
    "يبيماركوب_ديب_HTML": "ipymarkup.dep.HTML",
    "يبيماركوب_ديب_LEFT": "ipymarkup.dep.LEFT",
    "يبيماركوب_ديب_RIGHT": "ipymarkup.dep.RIGHT",
    "يبيماركوب_ديب_ROOT": "ipymarkup.dep.ROOT",
    "يبيماركوب_ديب_ينسيد": "ipymarkup.dep.INSIDE",
}

IMPORT_MODULES = ['ipymarkup', 'ipymarkup.demo', 'ipymarkup.dep', 'ipymarkup.palette', 'ipymarkup.record', 'ipymarkup.show', 'ipymarkup.span']
IMPORT_CHECK = r"(?<![\w.])(?:ipymarkup)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPYMARKUP_HELP = [
    "# ipymarkup - مكتبة ipymarkup للغة APL",
]

_IPYMARKUP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipymarkup_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPYMARKUP_CONSTS:
        return IPYMARKUP_CONSTS[word]
    if word in IPYMARKUP_FUNCS:
        return IPYMARKUP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPYMARKUP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPYMARKUP_TOKEN.sub(_ipymarkup_replace, text)
