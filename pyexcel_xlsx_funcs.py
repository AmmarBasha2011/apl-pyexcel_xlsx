"""مولّد تلقائياً — مكتبة pyexcel_xlsx لـ APL.

مكتبة pyexcel_xlsx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyexcel_xlsx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYEXCEL_XLSX_FUNCS = {
    "بيكسيل_كسلسكس_جلب_بيانات": "pyexcel_xlsx.get_data",
    "بيكسيل_كسلسكس_ساف_بيانات": "pyexcel_xlsx.save_data",
    "بيكسيل_كسلسكس_كسلسكسر_XLSX_بوك": "pyexcel_xlsx.xlsxr.XLSXBook",
    "بيكسيل_كسلسكس_كسلسكسر_XLSX_بوك_أغلق": "pyexcel_xlsx.xlsxr.XLSXBook.close",
    "بيكسيل_كسلسكس_كسلسكسر_XLSX_بوك_اقرأ_شيت": "pyexcel_xlsx.xlsxr.XLSXBook.read_sheet",
    "بيكسيل_كسلسكس_كسلسكسر_XLSX_بوك_ين_كونتينت": "pyexcel_xlsx.xlsxr.XLSXBookInContent",
    "بيكسيل_كسلسكس_كسلسكسر_سلو_شيت": "pyexcel_xlsx.xlsxr.SlowSheet",
    "بيكسيل_كسلسكس_كسلسكسر_سلو_شيت_رو_مكرر": "pyexcel_xlsx.xlsxr.SlowSheet.row_iterator",
    "بيكسيل_كسلسكس_كسلسكسر_سلو_شيت_كولومن_مكرر": "pyexcel_xlsx.xlsxr.SlowSheet.column_iterator",
    "بيكسيل_كسلسكس_كسلسكسر_فاست_شيت": "pyexcel_xlsx.xlsxr.FastSheet",
    "بيكسيل_كسلسكس_كسلسكسر_فاست_شيت_رو_مكرر": "pyexcel_xlsx.xlsxr.FastSheet.row_iterator",
    "بيكسيل_كسلسكس_كسلسكسر_فاست_شيت_كولومن_مكرر": "pyexcel_xlsx.xlsxr.FastSheet.column_iterator",
    "بيكسيل_كسلسكس_كسلسكسر_ميرجيد_سيل": "pyexcel_xlsx.xlsxr.MergedCell",
    "بيكسيل_كسلسكس_كسلسكسر_ميرجيد_سيل_بوتوم_رو": "pyexcel_xlsx.xlsxr.MergedCell.bottom_row",
    "بيكسيل_كسلسكس_كسلسكسر_ميرجيد_سيل_ريجيستير_سيلس": "pyexcel_xlsx.xlsxr.MergedCell.register_cells",
    "بيكسيل_كسلسكس_كسلسكسر_ميرجيد_سيل_يمين_كولومن": "pyexcel_xlsx.xlsxr.MergedCell.right_column",
    "بيكسيل_كسلسكس_كسلسكسو_XLSX_شيت_وريتير": "pyexcel_xlsx.xlsxw.XLSXSheetWriter",
    "بيكسيل_كسلسكس_كسلسكسو_XLSX_شيت_وريتير_أغلق": "pyexcel_xlsx.xlsxw.XLSXSheetWriter.close",
    "بيكسيل_كسلسكس_كسلسكسو_XLSX_شيت_وريتير_اكتب_رو": "pyexcel_xlsx.xlsxw.XLSXSheetWriter.write_row",
    "بيكسيل_كسلسكس_كسلسكسو_XLSX_وريتير": "pyexcel_xlsx.xlsxw.XLSXWriter",
    "بيكسيل_كسلسكس_كسلسكسو_XLSX_وريتير_أغلق": "pyexcel_xlsx.xlsxw.XLSXWriter.close",
    "بيكسيل_كسلسكس_كسلسكسو_XLSX_وريتير_إنشاء_شيت": "pyexcel_xlsx.xlsxw.XLSXWriter.create_sheet",
}

PYEXCEL_XLSX_CONSTS = {
}

IMPORT_MODULES = ['pyexcel_xlsx', 'pyexcel_xlsx.xlsxr', 'pyexcel_xlsx.xlsxw']
IMPORT_CHECK = r"(?<![\w.])(?:pyexcel_xlsx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYEXCEL_XLSX_HELP = [
    "# pyexcel_xlsx - مكتبة pyexcel_xlsx للغة APL",
]

_PYEXCEL_XLSX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyexcel_xlsx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYEXCEL_XLSX_CONSTS:
        return PYEXCEL_XLSX_CONSTS[word]
    if word in PYEXCEL_XLSX_FUNCS:
        return PYEXCEL_XLSX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYEXCEL_XLSX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYEXCEL_XLSX_TOKEN.sub(_pyexcel_xlsx_replace, text)
