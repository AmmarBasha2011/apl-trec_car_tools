"""مولّد تلقائياً — مكتبة trec_car_tools لـ APL.

مكتبة trec_car للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية trec_car، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TREC_CAR_TOOLS_FUNCS = {
    "تريك_كار_اقرأ_بيانات_ارتيكل_باج": "trec_car.read_data.ArticlePage",
    "تريك_كار_اقرأ_بيانات_اطّلع_فور_بريك": "trec_car.read_data.peek_for_break",
    "تريك_كار_اقرأ_بيانات_باج": "trec_car.read_data.Page",
    "تريك_كار_اقرأ_بيانات_باج_إلى_نص": "trec_car.read_data.Page.to_string",
    "تريك_كار_اقرأ_بيانات_باج_اوتلين": "trec_car.read_data.Page.outline",
    "تريك_كار_اقرأ_بيانات_باج_جلب_نص": "trec_car.read_data.Page.get_text",
    "تريك_كار_اقرأ_بيانات_باج_جلب_نص_ويث_هيدينجس": "trec_car.read_data.Page.get_text_with_headings",
    "تريك_كار_اقرأ_بيانات_باج_جلب_ينفوبوكسيس": "trec_car.read_data.Page.get_infoboxes",
    "تريك_كار_اقرأ_بيانات_باج_ديب_هيدينجس_قائمة": "trec_car.read_data.Page.deep_headings_list",
    "تريك_كار_اقرأ_بيانات_باج_سكيليتون": "trec_car.read_data.PageSkeleton",
    "تريك_كار_اقرأ_بيانات_باج_سكيليتون_جلب_نص": "trec_car.read_data.PageSkeleton.get_text",
    "تريك_كار_اقرأ_بيانات_باج_سكيليتون_جلب_نص_ويث_هيدينجس": "trec_car.read_data.PageSkeleton.get_text_with_headings",
    "تريك_كار_اقرأ_بيانات_باج_سكيليتون_فروم_كبور": "trec_car.read_data.PageSkeleton.from_cbor",
    "تريك_كار_اقرأ_بيانات_باج_فروم_كبور": "trec_car.read_data.Page.from_cbor",
    "تريك_كار_اقرأ_بيانات_باج_فلات_هيدينجس_قائمة": "trec_car.read_data.Page.flat_headings_list",
    "تريك_كار_اقرأ_بيانات_باج_ميتاداتا": "trec_car.read_data.PageMetadata",
    "تريك_كار_اقرأ_بيانات_باج_ميتاداتا_افتراضي": "trec_car.read_data.PageMetadata.default",
    "تريك_كار_اقرأ_بيانات_باج_ميتاداتا_فروم_كبور": "trec_car.read_data.PageMetadata.from_cbor",
    "تريك_كار_اقرأ_بيانات_باج_نوع": "trec_car.read_data.PageType",
    "تريك_كار_اقرأ_بيانات_باج_نوع_فروم_كبور": "trec_car.read_data.PageType.from_cbor",
    "تريك_كار_اقرأ_بيانات_باج_نيستيد_هيدينجس": "trec_car.read_data.Page.nested_headings",
    "تريك_كار_اقرأ_بيانات_بارا": "trec_car.read_data.Para",
    "تريك_كار_اقرأ_بيانات_بارا_بودي": "trec_car.read_data.ParaBody",
    "تريك_كار_اقرأ_بيانات_بارا_بودي_جلب_نص": "trec_car.read_data.ParaBody.get_text",
    "تريك_كار_اقرأ_بيانات_بارا_بودي_فروم_كبور": "trec_car.read_data.ParaBody.from_cbor",
    "تريك_كار_اقرأ_بيانات_بارا_جلب_نص": "trec_car.read_data.Para.get_text",
    "تريك_كار_اقرأ_بيانات_بارا_جلب_نص_ويث_هيدينجس": "trec_car.read_data.Para.get_text_with_headings",
    "تريك_كار_اقرأ_بيانات_بارا_لينك": "trec_car.read_data.ParaLink",
    "تريك_كار_اقرأ_بيانات_بارا_لينك_جلب_نص": "trec_car.read_data.ParaLink.get_text",
    "تريك_كار_اقرأ_بيانات_بارا_لينك_نص": "trec_car.read_data.ParaLink.str_",
    "تريك_كار_اقرأ_بيانات_بارا_نص": "trec_car.read_data.Para.str_",
    "تريك_كار_اقرأ_بيانات_بارا_نص_2": "trec_car.read_data.ParaText",
    "تريك_كار_اقرأ_بيانات_بارا_نص_جلب_نص": "trec_car.read_data.ParaText.get_text",
    "تريك_كار_اقرأ_بيانات_بارا_نص_نص": "trec_car.read_data.ParaText.str_",
    "تريك_كار_اقرأ_بيانات_باراجراف": "trec_car.read_data.Paragraph",
    "تريك_كار_اقرأ_بيانات_باراجراف_جلب_نص": "trec_car.read_data.Paragraph.get_text",
    "تريك_كار_اقرأ_بيانات_باراجراف_فروم_كبور": "trec_car.read_data.Paragraph.from_cbor",
    "تريك_كار_اقرأ_بيانات_باراجراف_نص": "trec_car.read_data.Paragraph.str_",
    "تريك_كار_اقرأ_بيانات_بروكين_كبور_ملف_استثناء": "trec_car.read_data.BrokenCborFileException",
    "تريك_كار_اقرأ_بيانات_تكرار_انوتاتيونس": "trec_car.read_data.iter_annotations",
    "تريك_كار_اقرأ_بيانات_تكرار_اوتلينيس": "trec_car.read_data.iter_outlines",
    "تريك_كار_اقرأ_بيانات_تكرار_باجيس": "trec_car.read_data.iter_pages",
    "تريك_كار_اقرأ_بيانات_تكرار_باراجرافس": "trec_car.read_data.iter_paragraphs",
    "تريك_كار_اقرأ_بيانات_ديسامبيجواتيون_باج": "trec_car.read_data.DisambiguationPage",
    "تريك_كار_اقرأ_بيانات_ريديريكت_باج": "trec_car.read_data.RedirectPage",
    "تريك_كار_اقرأ_بيانات_سيكتيون": "trec_car.read_data.Section",
    "تريك_كار_اقرأ_بيانات_سيكتيون_جلب_نص": "trec_car.read_data.Section.get_text",
    "تريك_كار_اقرأ_بيانات_سيكتيون_جلب_نص_ويث_هيدينجس": "trec_car.read_data.Section.get_text_with_headings",
    "تريك_كار_اقرأ_بيانات_سيكتيون_جلب_ينفوبوكسيس": "trec_car.read_data.Section.get_infoboxes",
    "تريك_كار_اقرأ_بيانات_سيكتيون_نص": "trec_car.read_data.Section.str_",
    "تريك_كار_اقرأ_بيانات_سيكتيون_نيستيد_هيدينجس": "trec_car.read_data.Section.nested_headings",
    "تريك_كار_اقرأ_بيانات_فرّغ_انوتاتيونس": "trec_car.read_data.dump_annotations",
    "تريك_كار_اقرأ_بيانات_قائمة": "trec_car.read_data.List",
    "تريك_كار_اقرأ_بيانات_قائمة_جلب_نص": "trec_car.read_data.List.get_text",
    "تريك_كار_اقرأ_بيانات_قائمة_جلب_نص_ويث_هيدينجس": "trec_car.read_data.List.get_text_with_headings",
    "تريك_كار_اقرأ_بيانات_قائمة_نص": "trec_car.read_data.List.str_",
    "تريك_كار_اقرأ_بيانات_كاتيجوري_باج": "trec_car.read_data.CategoryPage",
    "تريك_كار_اقرأ_بيانات_كبور_يليمينت_نوت_ديفينيد_استثناء": "trec_car.read_data.CborElementNotDefinedException",
    "تريك_كار_اقرأ_بيانات_معلومات_بوكس": "trec_car.read_data.InfoBox",
    "تريك_كار_اقرأ_بيانات_معلومات_بوكس_جلب_نص": "trec_car.read_data.InfoBox.get_text",
    "تريك_كار_اقرأ_بيانات_معلومات_بوكس_جلب_نص_ويث_هيدينجس": "trec_car.read_data.InfoBox.get_text_with_headings",
    "تريك_كار_اقرأ_بيانات_معلومات_بوكس_نص": "trec_car.read_data.InfoBox.str_",
    "تريك_كار_اقرأ_بيانات_ورونج_كار_ملف_استثناء": "trec_car.read_data.WrongCarFileException",
    "تريك_كار_اقرأ_بيانات_ويث_توك": "trec_car.read_data.with_toc",
    "تريك_كار_اقرأ_بيانات_يماج": "trec_car.read_data.Image",
    "تريك_كار_اقرأ_بيانات_يماج_جلب_نص": "trec_car.read_data.Image.get_text",
    "تريك_كار_اقرأ_بيانات_يماج_جلب_نص_ويث_هيدينجس": "trec_car.read_data.Image.get_text_with_headings",
    "تريك_كار_اقرأ_بيانات_يماج_نص": "trec_car.read_data.Image.str_",
    "تريك_كار_فورمات_رونس_رانكينج_ينتري": "trec_car.format_runs.RankingEntry",
    "تريك_كار_فورمات_رونس_رانكينج_ينتري_إلى_تريك_يفال_رو": "trec_car.format_runs.RankingEntry.to_trec_eval_row",
    "تريك_كار_فورمات_رونس_فورمات_شغّل": "trec_car.format_runs.format_run",
    "تريك_كار_فورمات_رونس_ينكود_باج_فقط": "trec_car.format_runs.encode_page_only",
    "تريك_كار_فورمات_رونس_ينكود_سيكتيون_مسار": "trec_car.format_runs.encode_section_path",
}

TREC_CAR_TOOLS_CONSTS = {
    "تريك_كار_فورمات_رونس_TYPE_تشيكينج": "trec_car.format_runs.TYPE_CHECKING",
}

IMPORT_MODULES = ['trec_car', 'trec_car.format_runs', 'trec_car.read_data']
IMPORT_CHECK = r"(?<![\w.])(?:trec_car)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TREC_CAR_TOOLS_HELP = [
    "# trec_car_tools - مكتبة trec_car للغة APL",
]

_TREC_CAR_TOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _trec_car_tools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TREC_CAR_TOOLS_CONSTS:
        return TREC_CAR_TOOLS_CONSTS[word]
    if word in TREC_CAR_TOOLS_FUNCS:
        return TREC_CAR_TOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TREC_CAR_TOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TREC_CAR_TOOLS_TOKEN.sub(_trec_car_tools_replace, text)
