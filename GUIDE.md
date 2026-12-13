# إزاي تتعامل مع المشروع

## 1. شغّله على جهازك

```bash
pip install -r requirements-dev.txt   # مرة واحدة
python build.py                       # يبني الصفحة في فولدر dist
python -m http.server 8000 -d dist    # يفتحها على http://localhost:8000
```

بعد أي تعديل شغّل `python build.py` تاني واعمل refresh. ما تعدلش في `dist` لأنه بيتمسح ويتكتب من جديد.

## 2. كل حاجة فين

| عايز تغيّر | الملف |
| --- | --- |
| الطلبة ودرجاتهم | `students.json` |
| الحسابات (متوسط، تقدير، إحصائيات) | `grades/core.py` |
| اختبارات الحسابات | `tests/test_grades.py` |
| محتوى الصفحة (HTML) | `build.py` |
| الألوان والمقاسات | `static/style.css` |
| البحث والترتيب والوضع الليلي | `static/script.js` |

## 3. الـ functions

| الـ function | بتعمل إيه |
| --- | --- |
| `letter_grade` | تحول الدرجة لتقدير A-F |
| `average` | المتوسط |
| `report` | صف لكل طالب مترتبين |
| `passed` | ناجح ولا لأ |
| `summary` | عدد الطلبة، متوسط الفصل، الأول، نسبة النجاح |
| `filterRows` (JS) | البحث بالاسم |
| `sortRows` (JS) | الترتيب لما تدوس على عنوان العمود |
| `setDark` (JS) | الوضع الليلي |

## 4. مثال: ضيف function بنفسك (أقل متوسط)

**أ.** في آخر `grades/core.py`:

```python
def lowest(rows: list[dict]) -> str:
    return min(rows, key=lambda row: row["average"])["name"]
```

**ب.** في `tests/test_grades.py` ضيف `lowest` للـ import، وبعدين:

```python
def test_lowest():
    assert lowest(report({"low": [40], "high": [90]})) == "low"
```

**ج.** في `build.py` ضيف `lowest` للـ import، وجوه قايمة `cards`:

```python
render_card("Needs help", lowest(rows)),
```

## 5. ارفع التعديل

```bash
ruff check .
pytest
git add -A
git commit -m "Describe your change"
git push
```

بعد الـ push تابع تبويب **Actions** في الريبو. لو اختبار فشل، النشر مش هيحصل والموقع القديم يفضل شغال.
