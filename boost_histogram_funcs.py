"""مولّد تلقائياً — مكتبة boost_histogram لـ APL.

مكتبة boost_histogram للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية boost_histogram، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BOOST_HISTOGRAM_FUNCS = {
    "بوست_هيستوجرام_اكسيس_M_جريد_وبتس": "boost_histogram.axis.MGridOpts",
    "بوست_هيستوجرام_اكسيس_أساس_كاتيجوري": "boost_histogram.axis.BaseCategory",
    "بوست_هيستوجرام_اكسيس_اري_صف": "boost_histogram.axis.ArrayTuple",
    "بوست_هيستوجرام_اكسيس_اري_صف_برودكاست": "boost_histogram.axis.ArrayTuple.broadcast",
    "بوست_هيستوجرام_اكسيس_اكسيس": "boost_histogram.axis.Axis",
    "بوست_هيستوجرام_اكسيس_اكسيس_بين": "boost_histogram.axis.Axis.bin",
    "بوست_هيستوجرام_اكسيس_اكسيس_صف": "boost_histogram.axis.AxesTuple",
    "بوست_هيستوجرام_اكسيس_اكسيس_صف_بين": "boost_histogram.axis.AxesTuple.bin",
    "بوست_هيستوجرام_اكسيس_اكسيس_صف_فهرس": "boost_histogram.axis.AxesTuple.index",
    "بوست_هيستوجرام_اكسيس_اكسيس_صف_قيمة": "boost_histogram.axis.AxesTuple.value",
    "بوست_هيستوجرام_اكسيس_اكسيس_فهرس": "boost_histogram.axis.Axis.index",
    "بوست_هيستوجرام_اكسيس_اكسيس_قيمة": "boost_histogram.axis.Axis.value",
    "بوست_هيستوجرام_اكسيس_بولين": "boost_histogram.axis.Boolean",
    "بوست_هيستوجرام_اكسيس_ترانسفورم_اكسيس_ترانسفورم": "boost_histogram.axis.transform.AxisTransform",
    "بوست_هيستوجرام_اكسيس_ترانسفورم_اكسيس_ترانسفورم_فوروارد": "boost_histogram.axis.transform.AxisTransform.forward",
    "بوست_هيستوجرام_اكسيس_ترانسفورم_اكسيس_ترانسفورم_ينفيرس": "boost_histogram.axis.transform.AxisTransform.inverse",
    "بوست_هيستوجرام_اكسيس_ترانسفورم_بو": "boost_histogram.axis.transform.Pow",
    "بوست_هيستوجرام_اكسيس_ترانسفورم_فونكتيون": "boost_histogram.axis.transform.Function",
    "بوست_هيستوجرام_اكسيس_تريتس": "boost_histogram.axis.Traits",
    "بوست_هيستوجرام_اكسيس_ريجولار": "boost_histogram.axis.Regular",
    "بوست_هيستوجرام_اكسيس_صحيح_كاتيجوري": "boost_histogram.axis.IntCategory",
    "بوست_هيستوجرام_اكسيس_فاريابل": "boost_histogram.axis.Variable",
    "بوست_هيستوجرام_اكسيس_نص_كاتيجوري": "boost_histogram.axis.StrCategory",
    "بوست_هيستوجرام_اكسيس_نص_كاتيجوري_فهرس": "boost_histogram.axis.StrCategory.index",
    "بوست_هيستوجرام_اكسيس_ينتيجير": "boost_histogram.axis.Integer",
    "بوست_هيستوجرام_اكومولاتورس_متوسط": "boost_histogram.accumulators.Mean",
    "بوست_هيستوجرام_اكومولاتورس_متوسط_فيل": "boost_histogram.accumulators.Mean.fill",
    "بوست_هيستوجرام_اكومولاتورس_مجموع": "boost_histogram.accumulators.Sum",
    "بوست_هيستوجرام_اكومولاتورس_مجموع_فيل": "boost_histogram.accumulators.Sum.fill",
    "بوست_هيستوجرام_اكومولاتورس_ويغتيد_متوسط": "boost_histogram.accumulators.WeightedMean",
    "بوست_هيستوجرام_اكومولاتورس_ويغتيد_متوسط_فيل": "boost_histogram.accumulators.WeightedMean.fill",
    "بوست_هيستوجرام_اكومولاتورس_ويغتيد_مجموع": "boost_histogram.accumulators.WeightedSum",
    "بوست_هيستوجرام_اكومولاتورس_ويغتيد_مجموع_فيل": "boost_histogram.accumulators.WeightedSum.fill",
    "بوست_هيستوجرام_تاج_ريبين": "boost_histogram.tag.rebin",
    "بوست_هيستوجرام_تاج_ريبين_اكسيس_مابينج": "boost_histogram.tag.rebin.axis_mapping",
    "بوست_هيستوجرام_تاج_ريبين_جمّع_مابينج": "boost_histogram.tag.rebin.group_mapping",
    "بوست_هيستوجرام_تاج_سليسير": "boost_histogram.tag.Slicer",
    "بوست_هيستوجرام_تاج_عند": "boost_histogram.tag.at",
    "بوست_هيستوجرام_تاج_لوك": "boost_histogram.tag.loc",
    "بوست_هيستوجرام_تاج_لوكاتور": "boost_histogram.tag.Locator",
    "بوست_هيستوجرام_تاج_وفيرفلو": "boost_histogram.tag.Overflow",
    "بوست_هيستوجرام_تاج_ونديرفلو": "boost_histogram.tag.Underflow",
    "بوست_هيستوجرام_تيبينج_اكسيس_ليك": "boost_histogram.typing.AxisLike",
    "بوست_هيستوجرام_تيبينج_اكسيس_ليك_فهرس": "boost_histogram.typing.AxisLike.index",
    "بوست_هيستوجرام_تيبينج_ريبين_بروتوكول": "boost_histogram.typing.RebinProtocol",
    "بوست_هيستوجرام_تيبينج_ريبين_بروتوكول_اكسيس_مابينج": "boost_histogram.typing.RebinProtocol.axis_mapping",
    "بوست_هيستوجرام_ستوراج_اتوميك_صحيح_64": "boost_histogram.storage.AtomicInt64",
    "بوست_هيستوجرام_ستوراج_داوبل": "boost_histogram.storage.Double",
    "بوست_هيستوجرام_ستوراج_ستوراج": "boost_histogram.storage.Storage",
    "بوست_هيستوجرام_ستوراج_صحيح_64": "boost_histogram.storage.Int64",
    "بوست_هيستوجرام_ستوراج_متوسط": "boost_histogram.storage.Mean",
    "بوست_هيستوجرام_ستوراج_مولتي_سيل": "boost_histogram.storage.MultiCell",
    "بوست_هيستوجرام_ستوراج_ونليميتيد": "boost_histogram.storage.Unlimited",
    "بوست_هيستوجرام_ستوراج_ويغت": "boost_histogram.storage.Weight",
    "بوست_هيستوجرام_ستوراج_ويغتيد_متوسط": "boost_histogram.storage.WeightedMean",
    "بوست_هيستوجرام_سيرياليزاتيون_إلى_وهي": "boost_histogram.serialization.to_uhi",
    "بوست_هيستوجرام_سيرياليزاتيون_احذف_وريتير_معلومات": "boost_histogram.serialization.remove_writer_info",
    "بوست_هيستوجرام_سيرياليزاتيون_فروم_وهي": "boost_histogram.serialization.from_uhi",
    "بوست_هيستوجرام_عرض_عرض": "boost_histogram.view.View",
    "بوست_هيستوجرام_عرض_فيلدس": "boost_histogram.view.fields",
    "بوست_هيستوجرام_عرض_ماك_جيتيتيم_بروبيرتي": "boost_histogram.view.make_getitem_property",
    "بوست_هيستوجرام_عرض_متوسط_عرض": "boost_histogram.view.MeanView",
    "بوست_هيستوجرام_عرض_ويغتيد_متوسط_عرض": "boost_histogram.view.WeightedMeanView",
    "بوست_هيستوجرام_عرض_ويغتيد_مجموع_عرض": "boost_histogram.view.WeightedSumView",
    "بوست_هيستوجرام_نومبي_هيستوجرام": "boost_histogram.numpy.histogram",
    "بوست_هيستوجرام_نومبي_هيستوجرام_2_د": "boost_histogram.numpy.histogram2d",
    "بوست_هيستوجرام_نومبي_هيستوجرامد": "boost_histogram.numpy.histogramdd",
    "بوست_هيستوجرام_هيستوجرام_كيند": "boost_histogram.histogram.Kind",
    "بوست_هيستوجرام_هيستوجرام_متوسط_ستوراج_عينة_تشيك": "boost_histogram.histogram.mean_storage_sample_check",
    "بوست_هيستوجرام_هيستوجرام_هيستوجرام": "boost_histogram.histogram.Histogram",
    "بوست_هيستوجرام_هيستوجرام_هيستوجرام_إلى_نومبي": "boost_histogram.histogram.Histogram.to_numpy",
    "بوست_هيستوجرام_هيستوجرام_هيستوجرام_الكلوس": "boost_histogram.histogram.Histogram.allclose",
    "بوست_هيستوجرام_هيستوجرام_هيستوجرام_انسخ": "boost_histogram.histogram.Histogram.copy",
    "بوست_هيستوجرام_هيستوجرام_هيستوجرام_بروجيكت": "boost_histogram.histogram.Histogram.project",
    "بوست_هيستوجرام_هيستوجرام_هيستوجرام_ريسيت": "boost_histogram.histogram.Histogram.reset",
    "بوست_هيستوجرام_هيستوجرام_هيستوجرام_عرض": "boost_histogram.histogram.Histogram.view",
    "بوست_هيستوجرام_هيستوجرام_هيستوجرام_فاريانسيس": "boost_histogram.histogram.Histogram.variances",
    "بوست_هيستوجرام_هيستوجرام_هيستوجرام_فيل": "boost_histogram.histogram.Histogram.fill",
    "بوست_هيستوجرام_هيستوجرام_هيستوجرام_قيم": "boost_histogram.histogram.Histogram.values",
    "بوست_هيستوجرام_هيستوجرام_هيستوجرام_كاونتس": "boost_histogram.histogram.Histogram.counts",
    "بوست_هيستوجرام_هيستوجرام_هيستوجرام_مجموع": "boost_histogram.histogram.Histogram.sum",
    "بوست_هيستوجرام_هيستوجرام_هيستوجرام_يمبتي": "boost_histogram.histogram.Histogram.empty",
}

BOOST_HISTOGRAM_CONSTS = {
    "بوست_هيستوجرام_تاج_TYPE_تشيكينج": "boost_histogram.tag.TYPE_CHECKING",
    "بوست_هيستوجرام_تاج_لوكاتور_NAME": "boost_histogram.tag.Locator.NAME",
    "بوست_هيستوجرام_تاج_وفيرفلو_NAME": "boost_histogram.tag.Overflow.NAME",
    "بوست_هيستوجرام_تاج_ونديرفلو_NAME": "boost_histogram.tag.Underflow.NAME",
    "بوست_هيستوجرام_تيبينج_TYPE_تشيكينج": "boost_histogram.typing.TYPE_CHECKING",
    "بوست_هيستوجرام_عرض_TYPE_تشيكينج": "boost_histogram.view.TYPE_CHECKING",
    "بوست_هيستوجرام_نومبي_H": "boost_histogram.numpy.H",
    "بوست_هيستوجرام_هيستوجرام_TYPE_تشيكينج": "boost_histogram.histogram.TYPE_CHECKING",
    "بوست_هيستوجرام_هيستوجرام_كيند_COUNT": "boost_histogram.histogram.Kind.COUNT",
    "بوست_هيستوجرام_هيستوجرام_كيند_MEAN": "boost_histogram.histogram.Kind.MEAN",
}

IMPORT_MODULES = ['boost_histogram', 'boost_histogram.accumulators', 'boost_histogram.axis', 'boost_histogram.axis.transform', 'boost_histogram.histogram', 'boost_histogram.numpy', 'boost_histogram.serialization', 'boost_histogram.storage', 'boost_histogram.tag', 'boost_histogram.typing', 'boost_histogram.view']
IMPORT_CHECK = r"(?<![\w.])(?:boost_histogram)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BOOST_HISTOGRAM_HELP = [
    "# boost_histogram - مكتبة boost_histogram للغة APL",
]

_BOOST_HISTOGRAM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _boost_histogram_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BOOST_HISTOGRAM_CONSTS:
        return BOOST_HISTOGRAM_CONSTS[word]
    if word in BOOST_HISTOGRAM_FUNCS:
        return BOOST_HISTOGRAM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BOOST_HISTOGRAM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BOOST_HISTOGRAM_TOKEN.sub(_boost_histogram_replace, text)
