Last updated: 2026-12-05

# مكتبة pyexcel_xlsx للغة APL

مكتبة pyexcel_xlsx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyexcel_xlsx`.

## التثبيت

```
عمار مكتبة تحميل pyexcel_xlsx
```

أو من داخل مشروعك:

```apl
استورد pyexcel_xlsx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyexcel_xlsx`، فلازم تكون متسطبة:

```
pip install pyexcel-xlsx
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 22، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيكسيل_كسلسكس_جلب_بيانات` | `pyexcel_xlsx.get_data` | دالة |
| `بيكسيل_كسلسكس_ساف_بيانات` | `pyexcel_xlsx.save_data` | دالة |
| `بيكسيل_كسلسكس_كسلسكسر_XLSX_بوك` | `pyexcel_xlsx.xlsxr.XLSXBook` | دالة |
| `بيكسيل_كسلسكس_كسلسكسر_XLSX_بوك_أغلق` | `pyexcel_xlsx.xlsxr.XLSXBook.close` | دالة |
| `بيكسيل_كسلسكس_كسلسكسر_XLSX_بوك_اقرأ_شيت` | `pyexcel_xlsx.xlsxr.XLSXBook.read_sheet` | دالة |
| `بيكسيل_كسلسكس_كسلسكسر_XLSX_بوك_ين_كونتينت` | `pyexcel_xlsx.xlsxr.XLSXBookInContent` | دالة |
| `بيكسيل_كسلسكس_كسلسكسر_سلو_شيت` | `pyexcel_xlsx.xlsxr.SlowSheet` | دالة |
| `بيكسيل_كسلسكس_كسلسكسر_سلو_شيت_رو_مكرر` | `pyexcel_xlsx.xlsxr.SlowSheet.row_iterator` | دالة |
| `بيكسيل_كسلسكس_كسلسكسر_سلو_شيت_كولومن_مكرر` | `pyexcel_xlsx.xlsxr.SlowSheet.column_iterator` | دالة |
| `بيكسيل_كسلسكس_كسلسكسر_فاست_شيت` | `pyexcel_xlsx.xlsxr.FastSheet` | دالة |
| `بيكسيل_كسلسكس_كسلسكسر_فاست_شيت_رو_مكرر` | `pyexcel_xlsx.xlsxr.FastSheet.row_iterator` | دالة |
| `بيكسيل_كسلسكس_كسلسكسر_فاست_شيت_كولومن_مكرر` | `pyexcel_xlsx.xlsxr.FastSheet.column_iterator` | دالة |
| `بيكسيل_كسلسكس_كسلسكسر_ميرجيد_سيل` | `pyexcel_xlsx.xlsxr.MergedCell` | دالة |
| `بيكسيل_كسلسكس_كسلسكسر_ميرجيد_سيل_بوتوم_رو` | `pyexcel_xlsx.xlsxr.MergedCell.bottom_row` | دالة |
| `بيكسيل_كسلسكس_كسلسكسر_ميرجيد_سيل_ريجيستير_سيلس` | `pyexcel_xlsx.xlsxr.MergedCell.register_cells` | دالة |
| `بيكسيل_كسلسكس_كسلسكسر_ميرجيد_سيل_يمين_كولومن` | `pyexcel_xlsx.xlsxr.MergedCell.right_column` | دالة |
| `بيكسيل_كسلسكس_كسلسكسو_XLSX_شيت_وريتير` | `pyexcel_xlsx.xlsxw.XLSXSheetWriter` | دالة |
| `بيكسيل_كسلسكس_كسلسكسو_XLSX_شيت_وريتير_أغلق` | `pyexcel_xlsx.xlsxw.XLSXSheetWriter.close` | دالة |
| `بيكسيل_كسلسكس_كسلسكسو_XLSX_شيت_وريتير_اكتب_رو` | `pyexcel_xlsx.xlsxw.XLSXSheetWriter.write_row` | دالة |
| `بيكسيل_كسلسكس_كسلسكسو_XLSX_وريتير` | `pyexcel_xlsx.xlsxw.XLSXWriter` | دالة |
| `بيكسيل_كسلسكس_كسلسكسو_XLSX_وريتير_أغلق` | `pyexcel_xlsx.xlsxw.XLSXWriter.close` | دالة |
| `بيكسيل_كسلسكس_كسلسكسو_XLSX_وريتير_إنشاء_شيت` | `pyexcel_xlsx.xlsxw.XLSXWriter.create_sheet` | دالة |
