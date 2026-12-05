"""مولّد تلقائياً — مكتبة matplotlib_scalebar لـ APL.

مكتبة matplotlib_scalebar للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية matplotlib_scalebar، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MATPLOTLIB_SCALEBAR_FUNCS = {
    "ماتبلوتليب_سكاليبار_ديمينسيون_SI_طول_ديمينسيون": "matplotlib_scalebar.dimension.SILengthDimension",
    "ماتبلوتليب_سكاليبار_ديمينسيون_SI_طول_ريسيبروكال_ديمينسيون": "matplotlib_scalebar.dimension.SILengthReciprocalDimension",
    "ماتبلوتليب_سكاليبار_ديمينسيون_استرونوميكال_طول_ديمينسيون": "matplotlib_scalebar.dimension.AstronomicalLengthDimension",
    "ماتبلوتليب_سكاليبار_ديمينسيون_انجل_ديمينسيون": "matplotlib_scalebar.dimension.AngleDimension",
    "ماتبلوتليب_سكاليبار_ديمينسيون_انجل_ديمينسيون_إنشاء_لابيل": "matplotlib_scalebar.dimension.AngleDimension.create_label",
    "ماتبلوتليب_سكاليبار_ديمينسيون_بيكسيل_طول_ديمينسيون": "matplotlib_scalebar.dimension.PixelLengthDimension",
    "ماتبلوتليب_سكاليبار_ديمينسيون_يمبيريال_طول_ديمينسيون": "matplotlib_scalebar.dimension.ImperialLengthDimension",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار": "matplotlib_scalebar.scalebar.ScaleBar",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_بوردير_حشو": "matplotlib_scalebar.scalebar.ScaleBar.get_border_pad",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_بوكس_إلى_انتشور": "matplotlib_scalebar.scalebar.ScaleBar.get_bbox_to_anchor",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_بوكس_الفا": "matplotlib_scalebar.scalebar.ScaleBar.get_box_alpha",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_بوكس_ترانسفورم": "matplotlib_scalebar.scalebar.ScaleBar.get_bbox_transform",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_بوكس_كولور": "matplotlib_scalebar.scalebar.ScaleBar.get_box_color",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_ثابت_قيمة": "matplotlib_scalebar.scalebar.ScaleBar.get_fixed_value",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_ثابت_ونيتس": "matplotlib_scalebar.scalebar.ScaleBar.get_fixed_units",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_حشو": "matplotlib_scalebar.scalebar.ScaleBar.get_pad",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_دكس": "matplotlib_scalebar.scalebar.ScaleBar.get_dx",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_ديمينسيون": "matplotlib_scalebar.scalebar.ScaleBar.get_dimension",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_روتاتيون": "matplotlib_scalebar.scalebar.ScaleBar.get_rotation",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_سكال_فورماتير": "matplotlib_scalebar.scalebar.ScaleBar.get_scale_formatter",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_سكال_لوك": "matplotlib_scalebar.scalebar.ScaleBar.get_scale_loc",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_سيب": "matplotlib_scalebar.scalebar.ScaleBar.get_sep",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_طول_فراكتيون": "matplotlib_scalebar.scalebar.ScaleBar.get_length_fraction",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_فراميون": "matplotlib_scalebar.scalebar.ScaleBar.get_frameon",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_فونت_بروبيرتيس": "matplotlib_scalebar.scalebar.ScaleBar.get_font_properties",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_كولور": "matplotlib_scalebar.scalebar.ScaleBar.get_color",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_لابيل": "matplotlib_scalebar.scalebar.ScaleBar.get_label",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_لابيل_فورماتير": "matplotlib_scalebar.scalebar.ScaleBar.get_label_formatter",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_لابيل_لوك": "matplotlib_scalebar.scalebar.ScaleBar.get_label_loc",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_لوك": "matplotlib_scalebar.scalebar.ScaleBar.get_loc",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_لوكاتيون": "matplotlib_scalebar.scalebar.ScaleBar.get_location",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_هيغت_فراكتيون": "matplotlib_scalebar.scalebar.ScaleBar.get_height_fraction",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_ونيتس": "matplotlib_scalebar.scalebar.ScaleBar.get_units",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_جلب_ويدث_فراكتيون": "matplotlib_scalebar.scalebar.ScaleBar.get_width_fraction",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_دراو": "matplotlib_scalebar.scalebar.ScaleBar.draw",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط": "matplotlib_scalebar.scalebar.ScaleBar.set",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_بوردير_حشو": "matplotlib_scalebar.scalebar.ScaleBar.set_border_pad",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_بوكس_إلى_انتشور": "matplotlib_scalebar.scalebar.ScaleBar.set_bbox_to_anchor",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_بوكس_الفا": "matplotlib_scalebar.scalebar.ScaleBar.set_box_alpha",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_بوكس_ترانسفورم": "matplotlib_scalebar.scalebar.ScaleBar.set_bbox_transform",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_بوكس_كولور": "matplotlib_scalebar.scalebar.ScaleBar.set_box_color",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_ثابت_قيمة": "matplotlib_scalebar.scalebar.ScaleBar.set_fixed_value",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_ثابت_ونيتس": "matplotlib_scalebar.scalebar.ScaleBar.set_fixed_units",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_حشو": "matplotlib_scalebar.scalebar.ScaleBar.set_pad",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_دكس": "matplotlib_scalebar.scalebar.ScaleBar.set_dx",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_ديمينسيون": "matplotlib_scalebar.scalebar.ScaleBar.set_dimension",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_روتاتيون": "matplotlib_scalebar.scalebar.ScaleBar.set_rotation",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_سكال_فورماتير": "matplotlib_scalebar.scalebar.ScaleBar.set_scale_formatter",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_سكال_لوك": "matplotlib_scalebar.scalebar.ScaleBar.set_scale_loc",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_سيب": "matplotlib_scalebar.scalebar.ScaleBar.set_sep",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_طول_فراكتيون": "matplotlib_scalebar.scalebar.ScaleBar.set_length_fraction",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_فراميون": "matplotlib_scalebar.scalebar.ScaleBar.set_frameon",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_فونت_بروبيرتيس": "matplotlib_scalebar.scalebar.ScaleBar.set_font_properties",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_كولور": "matplotlib_scalebar.scalebar.ScaleBar.set_color",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_لابيل": "matplotlib_scalebar.scalebar.ScaleBar.set_label",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_لابيل_فورماتير": "matplotlib_scalebar.scalebar.ScaleBar.set_label_formatter",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_لابيل_لوك": "matplotlib_scalebar.scalebar.ScaleBar.set_label_loc",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_لوك": "matplotlib_scalebar.scalebar.ScaleBar.set_loc",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_لوكاتيون": "matplotlib_scalebar.scalebar.ScaleBar.set_location",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_هيغت_فراكتيون": "matplotlib_scalebar.scalebar.ScaleBar.set_height_fraction",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_ونيتس": "matplotlib_scalebar.scalebar.ScaleBar.set_units",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_ضبط_ويدث_فراكتيون": "matplotlib_scalebar.scalebar.ScaleBar.set_width_fraction",
    "ماتبلوتليب_سكاليبار_سكاليبار_سكال_بار_معلومات": "matplotlib_scalebar.scalebar.ScaleBarInfo",
}

MATPLOTLIB_SCALEBAR_CONSTS = {
    "ماتبلوتليب_سكاليبار_سكاليبار_ANGLE": "matplotlib_scalebar.scalebar.ANGLE",
    "ماتبلوتليب_سكاليبار_سكاليبار_ASTRO_طول": "matplotlib_scalebar.scalebar.ASTRO_LENGTH",
    "ماتبلوتليب_سكاليبار_سكاليبار_PIXEL_طول": "matplotlib_scalebar.scalebar.PIXEL_LENGTH",
    "ماتبلوتليب_سكاليبار_سكاليبار_SI_طول": "matplotlib_scalebar.scalebar.SI_LENGTH",
    "ماتبلوتليب_سكاليبار_سكاليبار_SI_طول_ريسيبروكال": "matplotlib_scalebar.scalebar.SI_LENGTH_RECIPROCAL",
    "ماتبلوتليب_سكاليبار_سكاليبار_يمبيريال_طول": "matplotlib_scalebar.scalebar.IMPERIAL_LENGTH",
}

IMPORT_MODULES = ['matplotlib_scalebar', 'matplotlib_scalebar.dimension', 'matplotlib_scalebar.scalebar']
IMPORT_CHECK = r"(?<![\w.])(?:matplotlib_scalebar)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MATPLOTLIB_SCALEBAR_HELP = [
    "# matplotlib_scalebar - مكتبة matplotlib_scalebar للغة APL",
]

_MATPLOTLIB_SCALEBAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _matplotlib_scalebar_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MATPLOTLIB_SCALEBAR_CONSTS:
        return MATPLOTLIB_SCALEBAR_CONSTS[word]
    if word in MATPLOTLIB_SCALEBAR_FUNCS:
        return MATPLOTLIB_SCALEBAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MATPLOTLIB_SCALEBAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MATPLOTLIB_SCALEBAR_TOKEN.sub(_matplotlib_scalebar_replace, text)
