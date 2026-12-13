# Лаборатори №13 — Автомат тест үүсгэлт

**Оюутан:** Ж.Булган  
**Оюутны код:** B232270062  
**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест  
**Он:** 2026

## 1. Ажлын орчин

Үйлдлийн систем: Ubuntu Linux — WSL2

Python болон сангуудын хувилбарыг дараах
командуудаар тодорхойлсон.

```bash
python3 --version
pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
```

Бодит гаралт:

```text
Python 3.14.4
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

Нотолгоо: [environment.txt](results/environment.txt)

## 2. Лабораторийн зорилго

Нэг Python модуль дээр хайлтад суурилсан,
шинж чанарт суурилсан болон LLM-д суурилсан
автомат тест үүсгэх аргуудыг туршиж,
мөрийн хамралт, салааны хамралт, алдаа
илрүүлэх чадвар болон тестийн чанарыг
харьцуулан судлах.

Туршилтын бай модуль нь calc.py бөгөөд
дараах дөрвөн функцийг агуулна.

- letter_grade()
- gpa()
- scholarship()
- total_score()

Гурван аргыг ижил нөхцөлд харьцуулахын тулд
calc.py эх кодыг лабораторийн турш өөрчлөхгүй.

Starter commit: 88765dc

## A. Pynguin — Хайлтад суурилсан тест үүсгэлт

### A.1. Автомат тест үүсгэх

```bash
export PYNGUIN_DANGER_AWARE=1

pynguin --project-path . \
    --module-name calc \
    --output-path tests_pynguin \
    --maximum-search-time 60 \
    2>&1 | tee results/pynguin-run.txt
```

Хайлтын хугацааны дээд хязгаарыг 60 секундээр
тохируулсан.

Pynguin нийт 23 тест автоматаар үүсгэсэн.

### A.2. Тест ажиллуулах

```bash
pytest tests_pynguin \
    --cov=calc \
    --cov-branch \
    --cov-report=term-missing \
    --cov-report=json:results/cov-pynguin.json \
    2>&1 | tee results/pytest-pynguin.txt
```

Бодит үр дүн:

```text
collected 23 items
23 passed in 0.58s
```

### A.3. Хамралтын хэмжилт

```bash
python covpct.py results/cov-pynguin.json
```

Бодит гаралт:

```text
Line 37/39 = 94.9%
Branch 28/30 = 93.3%
```

| Үзүүлэлт | Үр дүн |
|---|---:|
| Нийт тест | 23 |
| Passed | 23 |
| Failed | 0 |
| Xfailed | 0 |
| Нийт мөр | 39 |
| Хамрагдсан мөр | 37 |
| Line coverage | 94.9% |
| Нийт салаа | 30 |
| Хамрагдсан салаа | 28 |
| Branch coverage | 93.3% |
| Нийлмэл coverage | 94% |
| Хамрагдаагүй мөр | 51, 53 |
| Тестийн хугацаа | 0.58 секунд |

Нотолгооны файлууд:

- [pytest-pynguin.txt](results/pytest-pynguin.txt)
- [cov-pynguin.json](results/cov-pynguin.json)
- [covpct-pynguin.txt](results/covpct-pynguin.txt)

### A.4. Автоматаар үүссэн тестийн шинжилгээ

| Тест | Assertion | Ажиглалт |
|---|---|---|
| test_0 | gpa((69.02,)) == 1.0 | D үнэлгээний голчийг зөв шалгасан |
| test_18 | scholarship(4.0, 0, 0) == 50 | Тэтгэлгийн 50 хувийн нөхцөлийг шалгасан |
| test_21 | total_score болон ValueError | Хэвийн тооцоолол болон хүчингүй оролтыг шалгасан |

Pynguin нь одоогийн эх кодын зан төлөвөөс
assertion автоматаар үүсгэдэг.
Иймээс эх кодод байгаа буруу зан төлөвийг
зөв гэж баталгаажуулах эрсдэлтэй.

Үүссэн 23 тестэд xfail тэмдэглэгээ байхгүй.
Бүх тест амжилттай болсон боловч энэ нь
нуугдсан алдаа байхгүй гэсэн баталгаа биш.

Тэтгэлгийн 100 болон 70 хувийн нөхцөлийг
шалгасан тест үүсээгүй.
Line coverage 94.9%, branch coverage 93.3%
гарсан ч шаардлагын бүрэн зөв байдлыг
баталгаажуулаагүй.

Pynguin-ийн терминалын гаралтын файл хоосон
үүссэн боловч тохиргоо, статистик болон
автоматаар үүсгэсэн тестүүд хадгалагдсан.

Нэмэлт нотолгоо:

- [Pynguin statistics](pynguin-report/statistics.csv)
- [Pynguin configuration](pynguin-report/pynguin-config.txt)
- [Generated tests](tests_pynguin/test_calc.py)

